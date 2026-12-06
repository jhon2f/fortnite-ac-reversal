# Devirtualized pseudocode — chain driver_14041172a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041172a` |
| seed | `0x7a0b8a8a3ba29435` |
| insns_emulated | `4000` |
| expected_insns | `1515` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f2f58633fec5733` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1404 |
| raw mem_writes | 6313 |
| stmts after lifting | 2951 |
| constant-only writes before fold | 1387 |
| constant-only writes after fold  | 1387 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 793 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0x3f2f58633fec4445
   rcx = 0x2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3f2f58633fec5735
```

## CSE common sub-expressions

```
    t1 = (v2820 * v2805)
    t2 = zext<?>(v2828)
    t3 = zext<?>(v2831)
    t4 = zext<?>(v2839)
    t5 = zext<?>(v2842)
    t6 = (v2850 >> 0x18)
    t7 = zext<?>(v2872)
    t8 = zext<?>(v2875)
    t9 = zext<?>(v2891)
   t10 = zext<?>(v2902)
   t11 = (v2892 << 0x18)
   t12 = (v2843 | v2910)
   t13 = (v2924 >> 0x30)
   t14 = concat(extract<63:16>(v2926), (extract<15:0>(v2926) + zext<?>(v2935)))
   t15 = zext<?>(v2963)
   t16 = (v2964 << 0x30)
   t17 = (v2917 & v2973)
   t18 = (v2975 | v2966)
   t19 = (v3012 - v2982)
   t20 = (v3778 >> 0x26)
   t21 = (0x10 + v3054)
   t22 = (v3787 & v3789)
   t23 = zext<?>(v3806)
   t24 = (v3807 << 0x26)
   t25 = (v3815 | v3791)
   t26 = (v3912 & v3908)
   t27 = (v3914 + v3914)
   t28 = (v3910 + v3908)
   t29 = (v3929 - v3921)
   t30 = (v3941 & v3789)
   t31 = (v3931 & v3789)
   t32 = (v3968 >> 0x26)
   t33 = (v3990 >> 0x25)
   t34 = zext<?>(v4012)
   t35 = (v3933 & v3789)
   t36 = concat(0x0, (((~(v4036) & ~(v4040)) == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4044)
   t38 = zext<?>(v4060)
   t39 = zext<?>(v4069)
   t40 = zext<?>(v4078)
   t41 = (v4079 << 0x26)
   t42 = (v4087 | v4020)
   t43 = (v4176 & v3992)
   t44 = (v4180 + v4180)
   t45 = (v4195 - v4187)
   t46 = (v4205 + v4197)
   t47 = (v4197 + v4215)
   t48 = (v4223 | v4217)
   t49 = (v4207 - v4231)
   t50 = (v4217 & v4248)
   t51 = (v4238 & v4248)
   t52 = concat(0x0, ((v4275 == 1) ? 0x1 : 0x0))
   t53 = (v4240 & v4248)
   t54 = zext<?>(v4298)
   t55 = (v4299 << 0x26)
   t56 = (v4307 | v4283)
   t57 = zext<?>(v4393)
   t58 = zext<?>(v4396)
   t59 = (v4178 + v4404)
   t60 = (v4406 & v4408)
   t61 = zext<?>(v4427)
   t62 = zext<?>(v4430)
   t63 = zext<?>(v4447)
   t64 = zext<?>(v4469)
   t65 = (v4470 << 0x26)
   t66 = (v4478 | v4250)
   t67 = (v4485 >> 0x3f)
   t68 = (v4580 & v4178)
   t69 = (v4582 + v4582)
   t70 = (v4178 + v4597)
   t71 = (v4599 - v4589)
   t72 = (v4603 & v4613)
   t73 = zext<?>(v4624)
   t74 = zext<?>(v4627)
   t75 = zext<?>(v4643)
   t76 = zext<?>(v4646)
   t77 = (v4605 & v4613)
   t78 = zext<?>(v4670)
   t79 = zext<?>(v4679)
   t80 = (v4680 << 0x26)
   t81 = (v4688 | v4655)
   t82 = (v4757 & v4755)
   t83 = (v4759 + v4759)
   t84 = (v4755 + v4601)
   t85 = (v4774 - v4766)
   t86 = (v4776 & v4613)
   t87 = zext<?>(v4793)
   t88 = zext<?>(v4796)
   t89 = (v4778 & v4613)
   t90 = concat(0x0, (((~(v4820) & ~(v4824)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4828)
   t92 = zext<?>(v4846)
   t93 = zext<?>(v4849)
   t94 = zext<?>(v4871)
   t95 = zext<?>(v4880)
   t96 = (v4881 << 0x26)
   t97 = (v4889 | v4804)
   t98 = (v4969 & v4967)
   t99 = (v4971 + v4971)
  t100 = (v4967 + v4601)
  t101 = (v4986 - v4978)
  t102 = (v4994 & v5004)
  t103 = zext<?>(v5015)
  t104 = zext<?>(v5018)
  t105 = (v4996 & v5004)
  t106 = concat(0x0, (((~(v5042) & ~(v5046)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v5050)
  t108 = zext<?>(v5066)
  t109 = zext<?>(v5071)
  t110 = zext<?>(v5080)
  t111 = zext<?>(v5089)
  t112 = (v5090 << 0x26)
  t113 = (v5098 | v5026)
  t114 = (v5163 & v5165)
  t115 = (v5167 + v5167)
  t116 = (v5165 + v4601)
  t117 = (v5182 - v5174)
  t118 = (v5190 & v5004)
  t119 = zext<?>(v5207)
  t120 = zext<?>(v5210)
  t121 = (v5192 & v5004)
  t122 = concat(0x0, (((~(v5234) & ~(v5238)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5255)
  t124 = zext<?>(v5275)
  t125 = zext<?>(v5278)
  t126 = zext<?>(v5287)
  t127 = zext<?>(v5296)
  t128 = (v5297 << 0x26)
  t129 = (v5305 | v5218)
  t130 = (v5385 & v4601)
  t131 = (v5387 + v5387)
  t132 = (v5383 + v4601)
  t133 = (v5402 - v5394)
  t134 = (v5414 >> 0x25)
  t135 = zext<?>(v5423)
  t136 = (v5431 & v5433)
  t137 = (v5404 & v5433)
  t138 = (v5383 >> 0x26)
  t139 = zext<?>(v5464)
  t140 = (v5406 & v5433)
  t141 = zext<?>(v5488)
  t142 = (v5489 << 0x26)
  t143 = (v5497 | v5473)
  t144 = (v6630 + v3054)
  t145 = (v6646 - v6656)
  t146 = (v6757 ^ v6753)
  t147 = (v6759 * v6753)
  t148 = (v6770 >> 0x3c)
  t149 = (v6779 >> 0x20)
  t150 = (v6781 >> (zext<64>(extract<7:0>(v6772)) & 0x3f))
  t151 = (v6788 ^ v6766)
  t152 = (v6814 * v6753)
  t153 = (v6827 ^ v6825)
  t154 = (v6829 * v6825)
  t155 = (v6840 >> 0x3c)
  t156 = (v6849 >> 0x20)
  t157 = (v6851 >> (zext<64>(extract<7:0>(v6842)) & 0x3f))
  t158 = (v6858 ^ v6836)
  t159 = (v6865 * v6825)
  t160 = (v6872 ^ v6821)
  t161 = (v6883 + v6876)
  t162 = (v6895 ^ v6893)
  t163 = (v6897 * v6893)
  t164 = (v6908 >> 0x3c)
  t165 = (v6917 >> 0x20)
  t166 = (v6919 >> (zext<64>(extract<7:0>(v6910)) & 0x3f))
  t167 = (v6926 ^ v6904)
  t168 = (v6933 * v6893)
  t169 = (v6940 ^ v6821)
  t170 = (v6953 ^ v6951)
  t171 = (v6955 * v6951)
  t172 = (v6966 >> 0x3c)
  t173 = (v6975 >> 0x20)
  t174 = (v6977 >> (zext<64>(extract<7:0>(v6968)) & 0x3f))
  t175 = (v6991 ^ v6944)
  t176 = (v6984 ^ v6962)
  t177 = (v7000 * v6951)
  t178 = (v7007 ^ v6821)
  t179 = (v7018 ^ v7011)
  t180 = (v7020 | v6993)
  t181 = concat(0x0, ((v7039 == 1) ? 0x1 : 0x0))
  t182 = (v7045 ^ v7043)
  t183 = (v7047 * v7043)
  t184 = (v7058 >> 0x3c)
  t185 = (v7067 >> 0x20)
  t186 = (v7069 >> (zext<64>(extract<7:0>(v7060)) & 0x3f))
  t187 = (v7076 ^ v7054)
  t188 = (v7083 * v7043)
  t189 = (v7090 ^ v6821)
  t190 = concat(0x0, ((v7116 == 1) ? 0x1 : 0x0))
  t191 = (v7126 ^ v7122)
  t192 = (v7128 * v7122)
  t193 = (v7139 >> 0x3c)
  t194 = (v7148 >> 0x20)
  t195 = (v7150 >> (zext<64>(extract<7:0>(v7141)) & 0x3f))
  t196 = zext<?>(v7179)
  t197 = (v7157 ^ v7135)
  t198 = (v7200 * v7122)
  t199 = (v7213 ^ v7211)
  t200 = (v7215 * v7211)
  t201 = (v7226 >> 0x3c)
  t202 = (v7235 >> 0x20)
  t203 = (v7237 >> (zext<64>(extract<7:0>(v7228)) & 0x3f))
  t204 = (v7244 ^ v7222)
  t205 = (v7251 * v7211)
  t206 = (v7258 ^ v7207)
  t207 = (v7271 ^ v7269)
  t208 = (v7273 * v7269)
  t209 = (v7284 >> 0x3c)
  t210 = (v7293 >> 0x20)
  t211 = (v7295 >> (zext<64>(extract<7:0>(v7286)) & 0x3f))
  t212 = (v7309 ^ v7262)
  t213 = (v7302 ^ v7280)
  t214 = (v7318 * v7269)
  t215 = (v7325 ^ v7207)
  t216 = (v7336 ^ v7329)
  t217 = (v6885 * v7187)
  t218 = (v7386 - v7345)
  t219 = (v7338 | v7311)
  t220 = concat(0x0, ((v7405 == 1) ? 0x1 : 0x0))
  t221 = (v7411 ^ v7409)
  t222 = (v7413 * v7409)
  t223 = (v7424 >> 0x3c)
  t224 = (v7433 >> 0x20)
  t225 = (v7435 >> (zext<64>(extract<7:0>(v7426)) & 0x3f))
  t226 = (v7442 ^ v7420)
  t227 = (v7449 * v7409)
  t228 = concat(0x0, (0x1 & ((v7405 == 1) ? 0x1 : 0x0)))
  t229 = (v7456 ^ v7207)
  t230 = concat(0x0, ((v7491 == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v7498)
  t232 = (v7503 ^ v7501)
  t233 = (v7505 * v7501)
  t234 = (v7516 >> 0x3c)
  t235 = (v7525 >> 0x20)
  t236 = (v7527 >> (zext<64>(extract<7:0>(v7518)) & 0x3f))
  t237 = zext<?>(v7541)
  t238 = (v7534 ^ v7512)
  t239 = (v7560 * v7501)
  t240 = (v7567 ^ v7207)
  t241 = (v7396 + v7345)
  t242 = (v7597 - v7589)
  t243 = (v7607 + v7599)
  t244 = (v7609 * v7542)
  t245 = (v7617 + v7589)
  t246 = (v7935 - v7621)
  t247 = (v8071 - v7621)
  t248 = (v8089 + v8081)
  t249 = (v8103 ^ v8099)
  t250 = (v8105 * v8099)
  t251 = (v8116 >> 0x3c)
  t252 = (v8125 >> 0x20)
  t253 = (v8127 >> (zext<64>(extract<7:0>(v8118)) & 0x3f))
  t254 = (v8134 ^ v8112)
  t255 = (v8150 ^ v8148)
  t256 = (v8152 * v8148)
  t257 = (v8163 >> 0x3c)
  t258 = (v8172 >> 0x20)
  t259 = (v8174 >> (zext<64>(extract<7:0>(v8165)) & 0x3f))
  t260 = (v8141 * v8099)
  t261 = (v8181 ^ v8159)
  t262 = (v8192 * v8148)
  t263 = (v8228 - v8220)
  t264 = (v8199 ^ v8188)
  t265 = (v8278 ^ v8276)
  t266 = (v8280 * v8276)
  t267 = (v8291 >> 0x3c)
  t268 = (v8300 >> 0x20)
  t269 = (v8302 >> (zext<64>(extract<7:0>(v8293)) & 0x3f))
  t270 = (v8309 ^ v8287)
  t271 = (v8316 * v8276)
  t272 = (v8323 ^ v8188)
  t273 = concat(0x8921fd12fa0588, ((v8342 == 1) ? 0x1 : 0x0))
  t274 = (v8352 ^ v8350)
  t275 = (v8354 * v8350)
  t276 = (v8365 >> 0x3c)
  t277 = (v8374 >> 0x20)
  t278 = (v8376 >> (zext<64>(extract<7:0>(v8367)) & 0x3f))
  t279 = (v8383 ^ v8361)
  t280 = (v8390 * v8350)
  t281 = (v8397 ^ v8188)
  t282 = concat(0x531c8926b6b2ea, ((v8416 == 1) ? 0x1 : 0x0))
  t283 = (v8426 ^ v8424)
  t284 = (v8428 * v8424)
  t285 = (v8439 >> 0x3c)
  t286 = (v8448 >> 0x20)
  t287 = (v8450 >> (zext<64>(extract<7:0>(v8441)) & 0x3f))
  t288 = (v8457 ^ v8435)
  t289 = (v8464 * v8424)
  t290 = (v8471 ^ v8188)
  t291 = (v8475 - v7621)
  t292 = (v8514 + v8506)
  t293 = (v8220 + v2792)
  t294 = (v8540 + v8532)
  t295 = concat(0x8921fd12fa0588, (((v8342 == 1) ? 0x1 : 0x0) & ((v8270 == 1) ? 0x1 : 0x0)))
  t296 = concat(0x8921fd12fa0588, ((((v8342 == 1) ? 0x1 : 0x0) & ((v8270 == 1) ? 0x1 : 0x0)) & ((v8416 == 1) ? 0x1 : 0x0)))
  t297 = zext<?>(v8565)
  t298 = (v8630 - v8623)
  t299 = (v8640 * v8642)
  t300 = (v8623 + v8644)
  t301 = (v8658 - v8648)
  t302 = (v8673 + v8665)
  t303 = (v8685 | v8687)
  t304 = (v8675 * v8689)
  t305 = (v8644 + v8707)
  t306 = (v8632 - v8737)
  t307 = (v8730 - v8648)
  t308 = (v8648 + v8707)
  t309 = (v8753 - v8707)
  t310 = (v8870 | v8642)
  t311 = (v8886 - v8888)
  t312 = concat(extract<63:8>(v8642), 0x1)
  t313 = concat(extract<63:8>(v8642), 0xe9)
  t314 = (v8927 | v8879)
  t315 = (v8879 | v8683)
  t316 = zext<?>(v8961)
  t317 = zext<?>(v8969)
  t318 = (v8890 * v8977)
  t319 = (v8995 + v8888)
  t320 = (v8934 * v9022)
  t321 = concat(0x531c8926b6b2ea, ((v8342 == 1) ? 0x1 : 0x0))
  t322 = concat(0x531c8926b6b2ea, (((v8342 == 1) ? 0x1 : 0x0) & ((v8416 == 1) ? 0x1 : 0x0)))
  t323 = concat(0x531c8926b6b2ea, ((((v8342 == 1) ? 0x1 : 0x0) & ((v8416 == 1) ? 0x1 : 0x0)) & ((v8270 == 1) ? 0x1 : 0x0)))
  t324 = zext<?>(v9108)
  t325 = zext<?>(v9111)
  t326 = zext<?>(v9265)
  t327 = zext<?>(v9273)
  t328 = zext<?>(v9280)
  t329 = zext<?>(v9300)
  t330 = zext<?>(v9308)
  t331 = (v9318 >> 0x18)
  t332 = zext<?>(v9349)
  t333 = zext<?>(v9352)
  t334 = concat(0x0, (((~(v9369) & ~(v9373)) == 1) ? 0x1 : 0x0))
  t335 = concat(0x0, (((~(v9386) & ~(v9390)) == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v9394)
  t337 = zext<?>(v9405)
  t338 = zext<?>(v9413)
  t339 = zext<?>(v9422)
  t340 = zext<?>(v9431)
  t341 = (v9423 << 0x18)
  t342 = (v9309 | v9439)
  t343 = (v9453 >> 0x30)
  t344 = zext<?>(v9473)
  t345 = concat(0x0, (((~(v9509) & ~(v9513)) == 1) ? 0x1 : 0x0))
  t346 = zext<?>(v9517)
  t347 = concat(0x0, ((v9538 == 1) ? 0x1 : 0x0))
  t348 = zext<?>(v9542)
  t349 = zext<?>(v9550)
  t350 = concat(0x0, (((~(v9567) & ~(v9571)) == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v9653)
  t352 = zext<?>(v9662)
  t353 = concat(0x0, ((v9683 == 1) ? 0x1 : 0x0))
  t354 = zext<?>(v9687)
  t355 = zext<?>(v9695)
  t356 = zext<?>(v9703)
  t357 = zext<?>(v9712)
  t358 = zext<?>(v9717)
  t359 = zext<?>(v9726)
  t360 = zext<?>(v9735)
  t361 = (v9446 & v9744)
  t362 = (v9736 << 0x30)
  t363 = (v9746 | v9753)
  t364 = (v9769 | v9771)
  t365 = (v9767 + v9771)
  t366 = (v9780 - v9773)
  t367 = (v9792 - v9760)
  t368 = (v9802 * v9794)
  t369 = (v9808 & v9810)
  t370 = (v9782 & v9810)
  t371 = (v9771 >> 0x21)
  t372 = zext<?>(v9842)
  t373 = zext<?>(v9858)
  t374 = (v9784 & v9810)
  t375 = zext<?>(v9882)
  t376 = (v9883 << 0x21)
  t377 = (v9891 | v9867)
  t378 = (v9898 - v9760)
  t379 = (v9804 + v9760)
  t380 = (v9905 - v9804)
  t381 = (v9923 - v9804)
  t382 = (v10032 * v10040)
  t383 = -(v10042)
  t384 = (v10012 + v10046)
  t385 = (v10018 + v10046)
  t386 = (v10040 * v10175)
  t387 = (v10183 * v10177)
  t388 = (v10185 + v2822)
  t389 = (v10177 * v10197)
  t390 = (v10181 * v10175)
  t391 = (v10212 + v10199)
  t392 = (v10224 + v10216)
  t393 = (v10205 + v10216)
  t394 = (v10254 + v10246)
  t395 = (v10264 * v10175)
  t396 = (v10278 + v10266)
  t397 = (v10339 - v10341)
  t398 = (v10343 * v8977)
  t399 = (v10351 + v10341)
  t400 = (v10374 - v10376)
  t401 = (v10390 - v10376)
  t402 = (v10410 + v10408)
  t403 = (v10376 + v2792)
  t404 = (v10436 + v10428)
  t405 = (v10469 * v10471)
  t406 = (v10477 * v10471)
  t407 = (v10483 + v10479)
  t408 = (v10479 - v10493)
  t409 = (v10505 + v10497)
  t410 = (v10507 * v7542)
  t411 = (v10497 - v10515)
  t412 = (v10527 + v10519)
  t413 = (v10549 + v10541)
  t414 = (v10571 + v10563)
  t415 = (v10593 + v10585)
  t416 = (v10473 + v3084)
  t417 = (v10607 + v10493)
  t418 = (v10615 + v10515)
  t419 = (v10663 + v10655)
  t420 = (v10665 + v8581)
  t421 = extract<63:56>(v2048)
  t422 = extract<55:48>(v2048)
  t423 = extract<47:40>(v2048)
  t424 = extract<39:32>(v2048)
  t425 = extract<31:24>(v2048)
  t426 = extract<23:16>(v2048)
  t427 = extract<15:8>(v2048)
  t428 = extract<63:56>(v2050)
  t429 = extract<55:48>(v2050)
  t430 = extract<47:40>(v2050)
  t431 = extract<39:32>(v2050)
  t432 = extract<31:24>(v2050)
  t433 = extract<23:16>(v2050)
  t434 = extract<15:8>(v2050)
  t435 = extract<63:56>(v2054)
  t436 = extract<55:48>(v2054)
  t437 = extract<47:40>(v2054)
  t438 = extract<39:32>(v2054)
  t439 = extract<31:24>(v2054)
  t440 = extract<23:16>(v2054)
  t441 = extract<15:8>(v2054)
  t442 = extract<63:56>(v2058)
  t443 = extract<55:48>(v2058)
  t444 = extract<47:40>(v2058)
  t445 = extract<39:32>(v2058)
  t446 = extract<31:24>(v2058)
  t447 = extract<23:16>(v2058)
  t448 = extract<15:8>(v2058)
  t449 = extract<63:56>(v2056)
  t450 = extract<55:48>(v2056)
  t451 = extract<47:40>(v2056)
  t452 = extract<39:32>(v2056)
  t453 = extract<31:24>(v2056)
  t454 = extract<23:16>(v2056)
  t455 = extract<15:8>(v2056)
  t456 = extract<63:56>(v2051)
  t457 = extract<55:48>(v2051)
  t458 = extract<47:40>(v2051)
  t459 = extract<39:32>(v2051)
  t460 = extract<31:24>(v2051)
  t461 = extract<23:16>(v2051)
  t462 = extract<15:8>(v2051)
  t463 = extract<63:56>(v2053)
  t464 = extract<55:48>(v2053)
  t465 = extract<47:40>(v2053)
  t466 = extract<39:32>(v2053)
  t467 = extract<31:24>(v2053)
  t468 = extract<23:16>(v2053)
  t469 = extract<15:8>(v2053)
  t470 = extract<63:56>(v2055)
  t471 = extract<55:48>(v2055)
  t472 = extract<47:40>(v2055)
  t473 = extract<39:32>(v2055)
  t474 = extract<31:24>(v2055)
  t475 = extract<23:16>(v2055)
  t476 = extract<15:8>(v2055)
  t477 = extract<63:56>(v2057)
  t478 = extract<55:48>(v2057)
  t479 = extract<47:40>(v2057)
  t480 = extract<39:32>(v2057)
  t481 = extract<31:24>(v2057)
  t482 = extract<23:16>(v2057)
  t483 = extract<15:8>(v2057)
  t484 = extract<63:56>(v2403)
  t485 = extract<55:48>(v2403)
  t486 = extract<47:40>(v2403)
  t487 = extract<39:32>(v2403)
  t488 = extract<31:24>(v2403)
  t489 = extract<23:16>(v2403)
  t490 = extract<15:8>(v2403)
  t491 = extract<63:56>(v2059)
  t492 = extract<55:48>(v2059)
  t493 = extract<47:40>(v2059)
  t494 = extract<39:32>(v2059)
  t495 = extract<31:24>(v2059)
  t496 = extract<23:16>(v2059)
  t497 = extract<15:8>(v2059)
  t498 = extract<63:56>(v2049)
  t499 = extract<55:48>(v2049)
  t500 = extract<47:40>(v2049)
  t501 = extract<39:32>(v2049)
  t502 = extract<31:24>(v2049)
  t503 = extract<23:16>(v2049)
  t504 = extract<15:8>(v2049)
  t505 = extract<63:56>(v2805)
  t506 = extract<55:48>(v2805)
  t507 = extract<47:40>(v2805)
  t508 = extract<39:32>(v2805)
  t509 = extract<31:24>(v2805)
  t510 = extract<23:16>(v2805)
  t511 = extract<15:8>(v2805)
  t512 = extract<31:0>(v2822)
  t513 = (v2828 & 0xffffff)
  t514 = extract<31:0>((0x8 + v2822))
  t515 = (v2839 & 0xffffff)
  t516 = extract<63:56>(v2822)
  t517 = extract<55:48>(v2822)
  t518 = extract<47:40>(v2822)
  t519 = extract<39:32>(v2822)
  t520 = extract<31:24>(v2822)
  t521 = extract<23:16>(v2822)
  t522 = extract<15:8>(v2822)
  t523 = extract<31:0>(v2865)
  t524 = (v2872 & 0xffffff)
  t525 = (v2842 - v2831)
  t526 = (extract<31:0>(v2865) + zext<?>(v2885))
  t527 = (v2891 & 0xffffff)
  t528 = (v2902 - v2875)
  t529 = extract<63:56>(v2949)
  t530 = extract<55:48>(v2949)
  t531 = extract<47:40>(v2949)
  t532 = extract<39:32>(v2949)
  t533 = extract<31:24>(v2949)
  t534 = extract<23:16>(v2949)
  t535 = extract<15:8>(v2949)
  t536 = (extract<15:0>(v2926) + zext<?>(v2935))
  t537 = zext<?>(v2962)
  t538 = extract<63:56>(v3028)
  t539 = extract<55:48>(v3028)
  t540 = extract<47:40>(v3028)
  t541 = extract<39:32>(v3028)
  t542 = extract<31:24>(v3028)
  t543 = extract<23:16>(v3028)
  t544 = extract<15:8>(v3028)
  t545 = extract<63:56>(v3056)
  t546 = extract<55:48>(v3056)
  t547 = extract<47:40>(v3056)
  t548 = extract<39:32>(v3056)
  t549 = extract<31:24>(v3056)
  t550 = extract<23:16>(v3056)
  t551 = extract<15:8>(v3056)
  t552 = extract<63:56>(v3112)
  t553 = extract<55:48>(v3112)
  t554 = extract<47:40>(v3112)
  t555 = extract<39:32>(v3112)
  t556 = extract<31:24>(v3112)
  t557 = extract<23:16>(v3112)
  t558 = extract<15:8>(v3112)
  t559 = extract<63:56>(v3138)
  t560 = extract<55:48>(v3138)
  t561 = extract<47:40>(v3138)
  t562 = extract<39:32>(v3138)
  t563 = extract<31:24>(v3138)
  t564 = extract<23:16>(v3138)
  t565 = extract<15:8>(v3138)
  t566 = extract<63:56>(v3151)
  t567 = extract<55:48>(v3151)
  t568 = extract<47:40>(v3151)
  t569 = extract<39:32>(v3151)
  t570 = extract<31:24>(v3151)
  t571 = extract<23:16>(v3151)
  t572 = extract<15:8>(v3151)
  t573 = extract<63:56>(v3164)
  t574 = extract<55:48>(v3164)
  t575 = extract<47:40>(v3164)
  t576 = extract<39:32>(v3164)
  t577 = extract<31:24>(v3164)
  t578 = extract<23:16>(v3164)
  t579 = extract<15:8>(v3164)
  t580 = extract<63:56>(v3177)
  t581 = extract<55:48>(v3177)
  t582 = extract<47:40>(v3177)
  t583 = extract<39:32>(v3177)
  t584 = extract<31:24>(v3177)
  t585 = extract<23:16>(v3177)
  t586 = extract<15:8>(v3177)
  t587 = extract<63:56>(v3190)
  t588 = extract<55:48>(v3190)
  t589 = extract<47:40>(v3190)
  t590 = extract<39:32>(v3190)
  t591 = extract<31:24>(v3190)
  t592 = extract<23:16>(v3190)
  t593 = extract<15:8>(v3190)
  t594 = extract<63:56>(v3054)
  t595 = extract<55:48>(v3054)
  t596 = extract<47:40>(v3054)
  t597 = extract<39:32>(v3054)
  t598 = extract<31:24>(v3054)
  t599 = extract<23:16>(v3054)
  t600 = extract<15:8>(v3054)
  t601 = (v3791 - 0x10)
  t602 = (extract<31:0>(v3780) + zext<?>(v3800))
  t603 = extract<63:56>(v3822)
  t604 = extract<55:48>(v3822)
  t605 = extract<47:40>(v3822)
  t606 = extract<39:32>(v3822)
  t607 = extract<31:24>(v3822)
  t608 = extract<23:16>(v3822)
  t609 = extract<15:8>(v3822)
  t610 = extract<63:56>(v3943)
  t611 = extract<55:48>(v3943)
  t612 = extract<47:40>(v3943)
  t613 = extract<39:32>(v3943)
  t614 = extract<31:24>(v3943)
  t615 = extract<23:16>(v3943)
  t616 = extract<15:8>(v3943)
  t617 = extract<63:56>(v3970)
  t618 = extract<55:48>(v3970)
  t619 = extract<47:40>(v3970)
  t620 = extract<39:32>(v3970)
  t621 = extract<31:24>(v3970)
  t622 = extract<23:16>(v3970)
  t623 = extract<15:8>(v3970)
  t624 = extract<63:56>(v3994)
  t625 = extract<55:48>(v3994)
  t626 = extract<47:40>(v3994)
  t627 = extract<39:32>(v3994)
  t628 = extract<31:24>(v3994)
  t629 = extract<23:16>(v3994)
  t630 = extract<15:8>(v3994)
  t631 = (extract<31:0>(v3994) & 0x2cf342a)
  t632 = (v4020 - v3961)
  t633 = (extract<31:0>(v4042) | v4012)
  t634 = (v3961 - v3908)
  t635 = (extract<31:0>(v3977) + zext<?>(v4054))
  t636 = (v4060 - v4044)
  t637 = (v4069 + 0x1679a15)
  t638 = (v4257 - v4264)
  t639 = (v4257 - v4283)
  t640 = (extract<31:0>(v4281) - zext<?>(v4292))
  t641 = extract<31:0>(v4391)
  t642 = (v4393 & 0x1376d8f)
  t643 = (v4410 - v4404)
  t644 = extract<31:0>(v4425)
  t645 = (v4427 + zext<?>(v4419))
  t646 = (v4410 - v4250)
  t647 = (v4430 - (v4396 + zext<?>(v4441)))
  t648 = extract<63:56>(v4094)
  t649 = extract<55:48>(v4094)
  t650 = extract<47:40>(v4094)
  t651 = extract<39:32>(v4094)
  t652 = extract<31:24>(v4094)
  t653 = extract<23:16>(v4094)
  t654 = extract<15:8>(v4094)
  t655 = (v4447 + 0x29bb6c7)
  t656 = extract<63:56>(v4314)
  t657 = extract<55:48>(v4314)
  t658 = extract<47:40>(v4314)
  t659 = extract<39:32>(v4314)
  t660 = extract<31:24>(v4314)
  t661 = extract<23:16>(v4314)
  t662 = extract<15:8>(v4314)
  t663 = extract<63:56>(v4492)
  t664 = extract<55:48>(v4492)
  t665 = extract<47:40>(v4492)
  t666 = extract<39:32>(v4492)
  t667 = extract<31:24>(v4492)
  t668 = extract<23:16>(v4492)
  t669 = extract<15:8>(v4492)
  t670 = extract<31:0>(v4622)
  t671 = (v4624 & 0x21cf727)
  t672 = (v4615 - v4597)
  t673 = (v4643 + zext<?>(v4637))
  t674 = (v4615 - v4655)
  t675 = (v4646 - (v4627 + zext<?>(v4664)))
  t676 = (v4670 + 0x30e7b93)
  t677 = (v4793 & 0x26e35e)
  t678 = (v4804 - v4786)
  t679 = (extract<31:0>(v4826) | v4796)
  t680 = (v4786 - v4755)
  t681 = extract<31:0>(v4844)
  t682 = (v4846 + zext<?>(v4838))
  t683 = extract<63:56>(v4695)
  t684 = extract<55:48>(v4695)
  t685 = extract<47:40>(v4695)
  t686 = extract<39:32>(v4695)
  t687 = extract<31:24>(v4695)
  t688 = extract<23:16>(v4695)
  t689 = extract<15:8>(v4695)
  t690 = (v4849 - v4828)
  t691 = (v4871 + 0x21371af)
  t692 = extract<63:56>(v4896)
  t693 = extract<55:48>(v4896)
  t694 = extract<47:40>(v4896)
  t695 = extract<39:32>(v4896)
  t696 = extract<31:24>(v4896)
  t697 = extract<23:16>(v4896)
  t698 = extract<15:8>(v4896)
  t699 = extract<31:0>(v5013)
  t700 = (v5015 & 0x20a3596)
  t701 = (v5026 - v5006)
  t702 = (extract<31:0>(v5048) | v5018)
  t703 = (v5006 - v3943)
  t704 = (v5066 + zext<?>(v5060))
  t705 = (v5071 - v5050)
  t706 = (v5080 + 0x3051acb)
  t707 = (v5207 & 0x304d06e)
  t708 = (v5218 - v5200)
  t709 = extract<63:56>(v5105)
  t710 = extract<55:48>(v5105)
  t711 = extract<47:40>(v5105)
  t712 = extract<39:32>(v5105)
  t713 = extract<31:24>(v5105)
  t714 = extract<23:16>(v5105)
  t715 = extract<15:8>(v5105)
  t716 = (extract<31:0>(v5240) | v5210)
  t717 = (v5200 - v5263)
  t718 = extract<31:0>(v5273)
  t719 = (v5275 + zext<?>(v5267))
  t720 = (v5278 - v5255)
  t721 = (v5287 + 0x1826837)
  t722 = extract<63:56>(v5312)
  t723 = extract<55:48>(v5312)
  t724 = extract<47:40>(v5312)
  t725 = extract<39:32>(v5312)
  t726 = extract<31:24>(v5312)
  t727 = extract<23:16>(v5312)
  t728 = extract<15:8>(v5312)
  t729 = (extract<31:0>(v5416) & extract<31:0>(v3994))
  t730 = (v5442 - v5435)
  t731 = ((extract<31:0>(v5449) + extract<31:0>(v5273)) + zext<?>(v5458))
  t732 = (v5442 - v5473)
  t733 = (v5464 - (v5423 + zext<?>(v5482)))
  t734 = extract<63:56>(v5504)
  t735 = extract<55:48>(v5504)
  t736 = extract<47:40>(v5504)
  t737 = extract<39:32>(v5504)
  t738 = extract<31:24>(v5504)
  t739 = extract<23:16>(v5504)
  t740 = extract<15:8>(v5504)
  t741 = extract<63:56>(v4601)
  t742 = extract<55:48>(v4601)
  t743 = extract<47:40>(v4601)
  t744 = extract<39:32>(v4601)
  t745 = extract<31:24>(v4601)
  t746 = extract<23:16>(v4601)
  t747 = extract<15:8>(v4601)
  t748 = (v7094 - v7101)
  t749 = extract<63:56>(v7124)
  t750 = extract<55:48>(v7124)
  t751 = extract<47:40>(v7124)
  t752 = extract<39:32>(v7124)
  t753 = extract<31:24>(v7124)
  t754 = extract<23:16>(v7124)
  t755 = extract<15:8>(v7124)
  t756 = (extract<31:0>(v7120) & extract<31:0>(v7041))
  t757 = extract<63:56>(v7180)
  t758 = extract<55:48>(v7180)
  t759 = extract<47:40>(v7180)
  t760 = extract<39:32>(v7180)
  t761 = extract<31:24>(v7179)
  t762 = extract<23:16>(v7179)
  t763 = extract<15:8>(v7179)
  t764 = (v7469 - v7476)
  t765 = (0x1 & ((v7405 == 1) ? 0x1 : 0x0))
  t766 = zext<?>(v7497)
  t767 = (extract<31:0>(v7495) & v7498)
  t768 = extract<63:56>(v7542)
  t769 = extract<55:48>(v7542)
  t770 = extract<47:40>(v7542)
  t771 = extract<39:32>(v7542)
  t772 = extract<31:24>(v7541)
  t773 = extract<23:16>(v7541)
  t774 = extract<15:8>(v7541)
  t775 = extract<63:56>(v7571)
  t776 = extract<55:48>(v7571)
  t777 = extract<47:40>(v7571)
  t778 = extract<39:32>(v7571)
  t779 = extract<31:24>(v7571)
  t780 = extract<23:16>(v7571)
  t781 = extract<15:8>(v7571)
  t782 = (v8255 - v8262)
  t783 = (v8327 - v8334)
  t784 = ((v8342 == 1) ? 0x1 : 0x0)
  t785 = (v8401 - v8408)
  t786 = ((v8416 == 1) ? 0x1 : 0x0)
  t787 = ((((v8342 == 1) ? 0x1 : 0x0) & ((v8270 == 1) ? 0x1 : 0x0)) & ((v8416 == 1) ? 0x1 : 0x0))
  t788 = zext<?>(v8564)
  t789 = extract<63:56>(v8581)
  t790 = extract<55:48>(v8581)
  t791 = extract<47:40>(v8581)
  t792 = extract<39:32>(v8581)
  t793 = extract<31:24>(v8581)
  t794 = extract<23:16>(v8581)
  t795 = extract<15:8>(v8581)
  t796 = extract<63:56>(v8689)
  t797 = extract<55:48>(v8689)
  t798 = extract<47:40>(v8689)
  t799 = extract<39:32>(v8689)
  t800 = extract<31:24>(v8689)
  t801 = extract<23:16>(v8689)
  t802 = extract<15:8>(v8689)
  t803 = extract<63:56>(v8851)
  t804 = extract<55:48>(v8851)
  t805 = extract<47:40>(v8851)
  t806 = extract<39:32>(v8851)
  t807 = extract<31:24>(v8851)
  t808 = extract<23:16>(v8851)
  t809 = extract<15:8>(v8851)
  t810 = extract<63:56>(v8941)
  t811 = extract<55:48>(v8941)
  t812 = extract<47:40>(v8941)
  t813 = extract<39:32>(v8941)
  t814 = extract<31:24>(v8941)
  t815 = extract<23:16>(v8941)
  t816 = extract<15:8>(v8941)
  t817 = (0xe9 & extract<31:0>(v8941))
  t818 = (v8961 & 0x1)
  t819 = extract<63:56>(v8977)
  t820 = extract<55:48>(v8977)
  t821 = extract<47:40>(v8977)
  t822 = extract<39:32>(v8977)
  t823 = extract<31:24>(v8969)
  t824 = extract<23:16>(v8969)
  t825 = extract<15:8>(v8969)
  t826 = extract<63:56>(v8999)
  t827 = extract<55:48>(v8999)
  t828 = extract<47:40>(v8999)
  t829 = extract<39:32>(v8999)
  t830 = extract<31:24>(v8999)
  t831 = extract<23:16>(v8999)
  t832 = extract<15:8>(v8999)
  t833 = ((((v8342 == 1) ? 0x1 : 0x0) & ((v8416 == 1) ? 0x1 : 0x0)) & ((v8270 == 1) ? 0x1 : 0x0))
  t834 = zext<?>(v9107)
  t835 = (v9108 | 0x1e389ee9)
  t836 = (0xda1a2cf8 | extract<31:0>(v9263))
  t837 = extract<31:0>((v8619 + v9263))
  t838 = (v9273 - v9265)
  t839 = (v9273 & 0xffffff)
  t840 = (v9280 & 0xffffff)
  t841 = extract<31:0>((v9333 + v9322))
  t842 = (0x9f83a5da | extract<31:0>(v9322))
  t843 = (0x1a2cf8 - v9300)
  t844 = (v9308 - v9300)
  t845 = (v9349 + extract<31:0>(v9375))
  t846 = (v9394 & 0xffffff)
  t847 = (v9394 - v9352)
  t848 = (v9413 - extract<31:0>(v9392))
  t849 = (0xffffff & v9422)
  t850 = (0xe99f | extract<31:0>(v9455))
  t851 = (0x83a5da - v9405)
  t852 = (extract<31:0>(v9322) + extract<31:0>(v9375))
  t853 = (v9517 & 0xffffff)
  t854 = (extract<31:0>(v9540) & extract<31:0>(v9375))
  t855 = (v9542 | extract<31:0>(v9515))
  t856 = (v9431 - v9405)
  t857 = extract<63:56>(v9575)
  t858 = extract<55:48>(v9575)
  t859 = extract<47:40>(v9575)
  t860 = extract<39:32>(v9575)
  t861 = extract<31:24>(v9575)
  t862 = extract<23:16>(v9575)
  t863 = extract<15:8>(v9575)
  t864 = extract<63:56>(v9588)
  t865 = extract<55:48>(v9588)
  t866 = extract<47:40>(v9588)
  t867 = extract<39:32>(v9588)
  t868 = extract<31:24>(v9588)
  t869 = extract<23:16>(v9588)
  t870 = extract<15:8>(v9588)
  t871 = extract<63:56>(v9601)
  t872 = extract<55:48>(v9601)
  t873 = extract<47:40>(v9601)
  t874 = extract<39:32>(v9601)
  t875 = extract<31:24>(v9601)
  t876 = extract<23:16>(v9601)
  t877 = extract<15:8>(v9601)
  t878 = extract<63:56>(v9034)
  t879 = extract<55:48>(v9034)
  t880 = extract<47:40>(v9034)
  t881 = extract<39:32>(v9034)
  t882 = extract<31:24>(v9034)
  t883 = extract<23:16>(v9034)
  t884 = extract<15:8>(v9034)
  t885 = (v9352 + extract<31:0>(v9392))
  t886 = -(v9653)
  t887 = (v9662 & 0xffffff)
  t888 = (extract<31:0>(v9685) & extract<31:0>(v9392))
  t889 = (v9687 | extract<31:0>(v9651))
  t890 = (v9695 + v9473)
  t891 = (v9703 * 0x1e3858ef)
  t892 = (0xe99f + extract<31:0>(v9455))
  t893 = (v9717 + v9550)
  t894 = (v9726 + v9712)
  t895 = (0x74cfc1d2 | extract<31:0>(v9833))
  t896 = (v9819 - v9812)
  t897 = ((0x74cfc1d2 + extract<31:0>(v9833)) + zext<?>(v9852))
  t898 = (v9819 - v9867)
  t899 = (v9858 - (v9842 + zext<?>(v9876)))
  t900 = extract<63:56>(v9961)
  t901 = extract<55:48>(v9961)
  t902 = extract<47:40>(v9961)
  t903 = extract<39:32>(v9961)
  t904 = extract<31:24>(v9961)
  t905 = extract<23:16>(v9961)
  t906 = extract<15:8>(v9961)
  t907 = extract<63:56>(v10156)
  t908 = extract<55:48>(v10156)
  t909 = extract<47:40>(v10156)
  t910 = extract<39:32>(v10156)
  t911 = extract<31:24>(v10156)
  t912 = extract<23:16>(v10156)
  t913 = extract<15:8>(v10156)
  t914 = extract<63:56>(v10320)
  t915 = extract<55:48>(v10320)
  t916 = extract<47:40>(v10320)
  t917 = extract<39:32>(v10320)
  t918 = extract<31:24>(v10320)
  t919 = extract<23:16>(v10320)
  t920 = extract<15:8>(v10320)
  t921 = extract<63:56>(v10355)
  t922 = extract<55:48>(v10355)
  t923 = extract<47:40>(v10355)
  t924 = extract<39:32>(v10355)
  t925 = extract<31:24>(v10355)
  t926 = extract<23:16>(v10355)
  t927 = extract<15:8>(v10355)
  t928 = extract<63:56>(v10450)
  t929 = extract<55:48>(v10450)
  t930 = extract<47:40>(v10450)
  t931 = extract<39:32>(v10450)
  t932 = extract<31:24>(v10450)
  t933 = extract<23:16>(v10450)
  t934 = extract<15:8>(v10450)
  t935 = extract<7:0>(v10741)
  t936 = (0x2 * extract<7:0>(v10741))
  t937 = (0x3 * extract<7:0>(v10741))
  t938 = (0x4 * extract<7:0>(v10741))
  t939 = (0x5 * extract<7:0>(v10741))
  t940 = (0x6 * extract<7:0>(v10741))
  t941 = (0x7 * extract<7:0>(v10741))
  t942 = (0x8 * extract<7:0>(v10741))
  t943 = (0x9 * extract<7:0>(v10741))
  t944 = (0xa * extract<7:0>(v10741))
  t945 = (0xb * extract<7:0>(v10741))
  t946 = (0xc * extract<7:0>(v10741))
  t947 = (0xd * extract<7:0>(v10741))
  t948 = (0xe * extract<7:0>(v10741))
  t949 = (0xf * extract<7:0>(v10741))
  t950 = (0x10 * extract<7:0>(v10741))
  t951 = (0x11 * extract<7:0>(v10741))
  t952 = (0x12 * extract<7:0>(v10741))
  t953 = (0x13 * extract<7:0>(v10741))
  t954 = (0x14 * extract<7:0>(v10741))
  t955 = (0x15 * extract<7:0>(v10741))
  t956 = (0x16 * extract<7:0>(v10741))
  t957 = (0x17 * extract<7:0>(v10741))
  t958 = (0x18 * extract<7:0>(v10741))
  t959 = (0x19 * extract<7:0>(v10741))
  t960 = (0x1a * extract<7:0>(v10741))
  t961 = (0x1b * extract<7:0>(v10741))
  t962 = (0x1c * extract<7:0>(v10741))
  t963 = (0x1d * extract<7:0>(v10741))
  t964 = (0x1e * extract<7:0>(v10741))
  t965 = (0x1f * extract<7:0>(v10741))
  t966 = (0x20 * extract<7:0>(v10741))
  t967 = (0x21 * extract<7:0>(v10741))
  t968 = (0x22 * extract<7:0>(v10741))
  t969 = (0x23 * extract<7:0>(v10741))
  t970 = (0x24 * extract<7:0>(v10741))
  t971 = (0x25 * extract<7:0>(v10741))
  t972 = (0x26 * extract<7:0>(v10741))
  t973 = (0x27 * extract<7:0>(v10741))
  t974 = (0x28 * extract<7:0>(v10741))
  t975 = (0x29 * extract<7:0>(v10741))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b36dc1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141130315: mov rbp, rsp
    rbp = v2770;

    // 0x14113031f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14113032a: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141130347: imul rsi, rcx
    rsi = t1;

    // 0x141130350: mov ecx, esi
    rcx = t2;

    // 0x141130352: and ecx, ebx
    rcx = t3;

    // 0x141130354: lea eax, [rsi + 8]
    rax = t4;

    // 0x141130357: and eax, ebx
    rax = t5;

    // 0x141130359: mov rdx, rsi
    rdx = v2822;

    // 0x14113035c: mov rdi, rsi
    rdi = v2822;

    // 0x141130366: shr rdx, 0x18
    rdx = t6;

    // 0x14113036a: mov esi, edx
    rsi = t7;

    // 0x14113036c: and esi, ebx
    rsi = t8;

    // 0x141130370: adc edx, 0
    rdx = t9;

    // 0x141130373: mov ecx, edx
    rcx = t9;

    // 0x141130375: and ecx, ebx
    rcx = t10;

    // 0x141130377: shl rdx, 0x18
    rdx = t11;

    // 0x14113037b: or rax, rdx
    rax = t12;

    // 0x14113037e: mov rdx, rdi
    rdx = v2852;

    // 0x141130381: shr rdx, 0x30
    rdx = t13;

    // 0x141130387: adc dx, 0
    rdx = t14;

    // 0x14113038b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141130397: movzx ecx, dx
    rcx = t15;

    // 0x14113039a: shl rcx, 0x30
    rcx = t16;

    // 0x1411303a8: and rax, rdx
    rax = t17;

    // 0x1411303ab: or rax, rcx
    rax = t18;

    // 0x1411303ae: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1411303cf: mov rcx, r13
    rcx = v3010;

    // 0x1411303d2: sub rcx, rax
    rcx = t19;

    // 0x1411303d5: imul rcx, rdx
    rcx = v3014;

    // 0x1411303d9: mov r8, rdx
    r8 = v3008;

    // 0x1411303dc: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1411303f1: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x1411303f6: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141130402: mov rdx, r12
    rdx = v2673;

    // 0x14113040c: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x141130414: mov rdi, qword ptr [rdx + 0xc0]
    rdi = v2390;

    // 0x141130437: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x141130445: mov r11, qword ptr [rdx + 0xf0]
    r11 = v2406;

    // 0x141130453: mov rsi, qword ptr [rdx + 0xf8]
    rsi = v2053;

    // 0x14113045e: mov rsi, qword ptr [rdx + 0x120]
    rsi = v2057;

    // 0x14113046c: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x14113047a: mov rsi, qword ptr [rdx + 0x158]
    rsi = v2059;

    // 0x141130485: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x1411304c4: mov r10, rcx
    r10 = v3247;

    // 0x1411304d4: mov rcx, r12
    rcx = v3082;

    // 0x141130519: mov rax, r13
    rax = v3010;

    // 0x14113051f: mov rdx, rax
    rdx = v3333;

    // 0x141130532: mov rbx, r8
    rbx = v3026;

    // 0x141130539: imul rsi, r8
    rsi = v3353;

    // 0x14113056e: add rcx, r8
    rcx = v3432;

    // 0x14113057b: mov rcx, qword ptr [rdx + rcx]
    rcx = v3299;

    // 0x1411305a3: imul rdx, rbx
    rdx = v3486;

    // 0x1411305d5: add rcx, rsi
    rcx = v3541;

    // 0x1411305e2: mov rax, qword ptr [rax + rcx]
    rax = v3299;

    // 0x141130625: mov rdi, r12
    rdi = v3082;

    // 0x14113062b: mov rcx, r13
    rcx = v3644;

    // 0x141130646: imul rdx, rcx
    rdx = v3664;

    // 0x14113064a: mov rsi, rcx
    rsi = v3681;

    // 0x14113066e: mov rcx, r13
    rcx = v3644;

    // 0x141130681: imul rdx, rsi
    rdx = v3739;

    // 0x14113068f: mov rcx, r15
    rcx = v3054;

    // 0x141130692: shr rcx, 0x26
    rcx = t20;

    // 0x141130696: lea rdx, [r15 + 0x10]
    rdx = t21;

    // 0x1411306a4: and rdx, r8
    rdx = t22;

    // 0x1411306ab: adc ecx, 0
    rcx = t23;

    // 0x1411306ae: shl rcx, 0x26
    rcx = t24;

    // 0x1411306b2: or rcx, rdx
    rcx = t25;

    // 0x1411306d0: mov rax, r13
    rax = v3644;

    // 0x1411306d3: mov r12, r13
    r12 = v3644;

    // 0x1411306ea: imul rcx, rsi
    rcx = v3876;

    // 0x1411306ee: mov r15, rsi
    r15 = v3687;

    // 0x1411306f4: mov r10, rdi
    r10 = v3642;

    // 0x141130704: mov r11, qword ptr [rbp - 0x40]
    r11 = v3056;

    // 0x141130708: mov rdx, r11
    rdx = v3910;

    // 0x14113070b: and rdx, rcx
    rdx = t26;

    // 0x14113070e: add rdx, rdx
    rdx = t27;

    // 0x141130711: lea rax, [r11 + rcx]
    rax = t28;

    // 0x141130715: mov rsi, rax
    rsi = v3929;

    // 0x141130718: sub rax, rdx
    rax = t29;

    // 0x14113071b: mov rdx, r11
    rdx = v3910;

    // 0x14113071e: and rdx, r8
    rdx = t30;

    // 0x141130725: and rsi, r8
    rsi = t31;

    // 0x141130728: mov rdx, r11
    rdx = v3910;

    // 0x14113072b: shr rdx, 0x26
    rdx = t32;

    // 0x14113072f: mov r9, rdx
    r9 = v3970;

    // 0x141130736: mov rdx, r11
    rdx = v3910;

    // 0x141130739: mov r13, r11
    r13 = v3910;

    // 0x14113073c: shr rdx, 0x25
    rdx = t33;

    // 0x141130744: and edx, 0x2cf342a
    rdx = t34;

    // 0x14113074a: and rax, r8
    rax = t35;

    // 0x141130753: seta r11b
    r11 = t36;

    // 0x141130757: or r11d, edx
    r11 = t37;

    // 0x14113075d: adc r9d, 0
    r9 = t38;

    // 0x141130761: sub r9d, r11d
    r9 = t39;

    // 0x141130764: add r9d, 0x1679a15
    r9 = t40;

    // 0x14113076b: shl r9, 0x26
    r9 = t41;

    // 0x14113076f: or r9, rax
    r9 = t42;

    // 0x14113077f: mov rax, r12
    rax = v3853;

    // 0x141130792: mov r11, r15
    r11 = v3888;

    // 0x141130799: imul rcx, r15
    rcx = v4122;

    // 0x1411307a0: mov r12, r10
    r12 = v3898;

    // 0x1411307b4: mov r10, r13
    r10 = v3992;

    // 0x1411307b7: and rax, r13
    rax = t43;

    // 0x1411307ba: add rax, rax
    rax = t44;

    // 0x1411307bd: mov rcx, r13
    rcx = v3992;

    // 0x1411307c0: sub rcx, rax
    rcx = t45;

    // 0x1411307cd: add rax, rcx
    rax = t46;

    // 0x1411307da: lea r8, [rcx + rdx]
    r8 = t47;

    // 0x1411307f5: or rcx, r8
    rcx = t48;

    // 0x1411307f8: mov rdx, rax
    rdx = v4207;

    // 0x1411307fb: sub rax, rcx
    rax = t49;

    // 0x141130808: and r8, rsi
    r8 = t50;

    // 0x14113080b: and rdx, rsi
    rdx = t51;

    // 0x14113081e: setb r15b
    r15 = t52;

    // 0x141130822: and rax, rsi
    rax = t53;

    // 0x141130828: sbb r15d, 0
    r15 = t54;

    // 0x14113082c: shl r15, 0x26
    r15 = t55;

    // 0x141130830: or r15, rax
    r15 = t56;

    // 0x141130840: mov r13, qword ptr [rbp - 0x78]
    r13 = v3644;

    // 0x141130844: mov rcx, r13
    rcx = v4330;

    // 0x141130857: imul rdx, r11
    rdx = v4344;

    // 0x141130864: mov r12, r14
    r12 = v2989;

    // 0x14113086d: mov rax, qword ptr [rbp - 0x10]
    rax = v3994;

    // 0x141130871: mov edx, eax
    rdx = t57;

    // 0x141130873: and edx, 0x1376d8f
    rdx = t58;

    // 0x141130883: lea rax, [r10 + r14]
    rax = t59;

    // 0x141130891: and rax, r11
    rax = t60;

    // 0x141130897: mov r14, qword ptr [rbp - 0x20]
    r14 = v3970;

    // 0x14113089b: mov r11d, r14d
    r11 = t61;

    // 0x14113089e: adc r11d, 0
    r11 = t62;

    // 0x1411308a5: sbb r11d, edx
    r11 = t63;

    // 0x1411308b6: add r11d, 0x29bb6c7
    r11 = t64;

    // 0x1411308bd: shl r11, 0x26
    r11 = t65;

    // 0x1411308c1: or r11, r8
    r11 = t66;

    // 0x1411308c4: shr r11, cl
    r11 = t67;

    // 0x1411308f0: mov rbx, r13
    rbx = v4330;

    // 0x1411308f3: mov rcx, r13
    rcx = v4330;

    // 0x141130906: mov r9, qword ptr [rbp - 0x70]
    r9 = v3888;

    // 0x14113090a: imul rdx, r9
    rdx = v4548;

    // 0x14113090e: mov r11, qword ptr [rbp - 0x18]
    r11 = v3898;

    // 0x141130922: and rcx, r10
    rcx = t68;

    // 0x141130925: add rcx, rcx
    rcx = t69;

    // 0x141130932: lea rsi, [r10 + rdx]
    rsi = t70;

    // 0x141130936: mov r13, r10
    r13 = v4178;

    // 0x141130939: mov rdi, rsi
    rdi = v4599;

    // 0x14113093c: sub rsi, rcx
    rsi = t71;

    // 0x141130949: and rdi, r10
    rdi = t72;

    // 0x14113094c: mov r15, qword ptr [rbp - 0x10]
    r15 = v3994;

    // 0x141130950: mov r8d, r15d
    r8 = t73;

    // 0x141130953: and r8d, 0x21cf727
    r8 = t74;

    // 0x14113095d: mov ecx, r14d
    rcx = t75;

    // 0x141130960: adc ecx, 0
    rcx = t76;

    // 0x141130963: and rsi, r10
    rsi = t77;

    // 0x141130969: sbb ecx, r8d
    rcx = t78;

    // 0x14113096c: add ecx, 0x30e7b93
    rcx = t79;

    // 0x141130972: shl rcx, 0x26
    rcx = t80;

    // 0x141130976: or rcx, rsi
    rcx = t81;

    // 0x141130986: mov rsi, rbx
    rsi = v4534;

    // 0x141130989: mov r14, rbx
    r14 = v4534;

    // 0x14113099c: imul rdi, r9
    rdi = v4725;

    // 0x1411309a0: mov rbx, r9
    rbx = v4556;

    // 0x1411309b3: mov r8, r13
    r8 = v4601;

    // 0x1411309b6: and r8, rdi
    r8 = t82;

    // 0x1411309b9: add r8, r8
    r8 = t83;

    // 0x1411309bc: lea rsi, [rdi + r13]
    rsi = t84;

    // 0x1411309c0: mov r9, rsi
    r9 = v4774;

    // 0x1411309c3: sub rsi, r8
    rsi = t85;

    // 0x1411309c6: and r9, r10
    r9 = t86;

    // 0x1411309c9: mov r8d, r15d
    r8 = t87;

    // 0x1411309cc: and r8d, 0x26e35e
    r8 = t88;

    // 0x1411309d3: and rsi, r10
    rsi = t89;

    // 0x1411309dc: seta r10b
    r10 = t90;

    // 0x1411309e0: or r10d, r8d
    r10 = t91;

    // 0x1411309e6: mov r11, qword ptr [rbp - 0x20]
    r11 = v3970;

    // 0x1411309ea: mov edi, r11d
    rdi = t92;

    // 0x1411309ed: adc edi, 0
    rdi = t93;

    // 0x1411309fe: sub edi, r10d
    rdi = t94;

    // 0x141130a01: add edi, 0x21371af
    rdi = t95;

    // 0x141130a07: shl rdi, 0x26
    rdi = t96;

    // 0x141130a0b: or rdi, rsi
    rdi = t97;

    // 0x141130a29: mov rcx, r14
    rcx = v4713;

    // 0x141130a3c: imul rdx, rbx
    rdx = v4937;

    // 0x141130a40: mov r8, qword ptr [rbp - 0x18]
    r8 = v3898;

    // 0x141130a54: mov rdx, r13
    rdx = v4601;

    // 0x141130a57: and rdx, rcx
    rdx = t98;

    // 0x141130a5a: add rdx, rdx
    rdx = t99;

    // 0x141130a5d: add rcx, r13
    rcx = t100;

    // 0x141130a60: mov rsi, rcx
    rsi = v4986;

    // 0x141130a63: sub rcx, rdx
    rcx = t101;

    // 0x141130a70: and rsi, r10
    rsi = t102;

    // 0x141130a73: mov r9, r15
    r9 = v4622;

    // 0x141130a76: mov edx, r9d
    rdx = t103;

    // 0x141130a79: and edx, 0x20a3596
    rdx = t104;

    // 0x141130a7f: and rcx, r10
    rcx = t105;

    // 0x141130a87: seta dil
    rdi = t106;

    // 0x141130a8b: or edi, edx
    rdi = t107;

    // 0x141130a91: mov edx, r11d
    rdx = t108;

    // 0x141130a94: mov r15, r11
    r15 = v4844;

    // 0x141130a97: adc edx, 0
    rdx = t109;

    // 0x141130a9a: sub edx, edi
    rdx = t110;

    // 0x141130a9c: add edx, 0x3051acb
    rdx = t111;

    // 0x141130aa2: shl rdx, 0x26
    rdx = t112;

    // 0x141130aa6: or rdx, rcx
    rdx = t113;

    // 0x141130ab6: mov rsi, r14
    rsi = v4713;

    // 0x141130ac9: imul rdi, rbx
    rdi = v5133;

    // 0x141130ad0: mov r11, r8
    r11 = v4949;

    // 0x141130ad6: mov rdi, r13
    rdi = v4601;

    // 0x141130ae3: and rdi, rsi
    rdi = t114;

    // 0x141130ae6: add rdi, rdi
    rdi = t115;

    // 0x141130ae9: add rsi, r13
    rsi = t116;

    // 0x141130aec: mov r8, rsi
    r8 = v5182;

    // 0x141130aef: sub rsi, rdi
    rsi = t117;

    // 0x141130af2: and r8, r10
    r8 = t118;

    // 0x141130af5: mov edi, r9d
    rdi = t119;

    // 0x141130af8: and edi, 0x304d06e
    rdi = t120;

    // 0x141130afe: and rsi, r10
    rsi = t121;

    // 0x141130b07: seta r9b
    r9 = t122;

    // 0x141130b19: or r9d, edi
    r9 = t123;

    // 0x141130b29: mov r10, r15
    r10 = v5069;

    // 0x141130b2c: mov eax, r10d
    rax = t124;

    // 0x141130b2f: adc eax, 0
    rax = t125;

    // 0x141130b32: sub eax, r9d
    rax = t126;

    // 0x141130b35: add eax, 0x1826837
    rax = t127;

    // 0x141130b3a: shl rax, 0x26
    rax = t128;

    // 0x141130b3e: or rax, rsi
    rax = t129;

    // 0x141130b5c: mov rcx, r14
    rcx = v4713;

    // 0x141130b6f: imul rdx, rbx
    rdx = v5353;

    // 0x141130b73: mov r15, rbx
    r15 = v4737;

    // 0x141130b7c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2805;

    // 0x141130b83: mov rdx, r8
    rdx = v5383;

    // 0x141130b86: and rdx, r13
    rdx = t130;

    // 0x141130b89: add rdx, rdx
    rdx = t131;

    // 0x141130b8c: lea rcx, [r8 + r13]
    rcx = t132;

    // 0x141130b90: mov rsi, rcx
    rsi = v5402;

    // 0x141130b93: sub rcx, rdx
    rcx = t133;

    // 0x141130b96: mov rdx, r8
    rdx = v5383;

    // 0x141130b99: shr rdx, 0x25
    rdx = t134;

    // 0x141130b9d: and edx, dword ptr [rbp - 0x10]
    rdx = t135;

    // 0x141130ba0: mov rdi, r8
    rdi = v5383;

    // 0x141130bad: and rdi, r9
    rdi = t136;

    // 0x141130bb0: and rsi, r9
    rsi = t137;

    // 0x141130bb3: shr r8, 0x26
    r8 = t138;

    // 0x141130bba: adc r8d, r10d
    r8 = t139;

    // 0x141130bbd: and rcx, r9
    rcx = t140;

    // 0x141130bc3: sbb r8d, edx
    r8 = t141;

    // 0x141130bc6: shl r8, 0x26
    r8 = t142;

    // 0x141130bca: or r8, rcx
    r8 = t143;

    // 0x141130be8: mov rcx, r14
    rcx = v4713;

    // 0x141130bfb: imul rdx, r15
    rdx = v5545;

    // 0x141130c05: mov rcx, r12
    rcx = v4374;

    // 0x141130c42: mov rsi, rdx
    rsi = v5624;

    // 0x141130c56: mov rcx, r14
    rcx = v4713;

    // 0x141130c69: imul rdx, r15
    rdx = v5671;

    // 0x141130c9e: mov rcx, r14
    rcx = v4713;

    // 0x141130cb1: imul rdx, r15
    rdx = v5753;

    // 0x141130cd6: mov rcx, r14
    rcx = v4713;

    // 0x141130ce9: imul rdx, r15
    rdx = v5815;

    // 0x141130cfd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3041;

    // 0x141130d22: imul rax, r15
    rax = v5877;

    // 0x141130d5a: imul rsi, qword ptr [rbp - 0x30]
    rsi = v5944;

    // 0x141130d91: mov r8, r12
    r8 = v4374;

    // 0x141130d9b: sub rax, rcx
    rax = v6017;

    // 0x141130dae: add rsi, rcx
    rsi = v6043;

    // 0x141130db6: add rsi, rdx
    rsi = v6051;

    // 0x141130dc2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3125;

    // 0x141130dc9: mov rcx, rdx
    rcx = v6084;

    // 0x141130dcf: mov r10, rdx
    r10 = v6084;

    // 0x141130dd2: mov r12, rdx
    r12 = v6084;

    // 0x141130dea: mov rcx, r14
    rcx = v6117;

    // 0x141130df8: mov rax, r13
    rax = v6130;

    // 0x141130dff: add rax, r9
    rax = v6113;

    // 0x141130e02: mov r11, rax
    r11 = v6143;

    // 0x141130e05: add rax, rcx
    rax = v6123;

    // 0x141130e5a: mov rax, r12
    rax = v6097;

    // 0x141130e83: mov r10, rcx
    r10 = v6179;

    // 0x141130f1e: or rcx, rax
    rcx = v6590;

    // 0x141130f25: mov rax, qword ptr [rbp - 0xc0]
    rax = v3084;

    // 0x141130f40: add rax, qword ptr [rbp - 0x68]
    rax = t144;

    // 0x141130f44: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3026;

    // 0x141130f48: imul rcx, rbx
    rcx = v6638;

    // 0x141130f56: mov r12, qword ptr [rbp - 0x60]
    r12 = v4374;

    // 0x141130f63: sub rax, rcx
    rax = t145;

    // 0x141130f66: mov r14, qword ptr [rbp - 0x28]
    r14 = v3613;

    // 0x141130f6e: sub rdi, rax
    rdi = v6679;

    // 0x141130f81: add rcx, rax
    rcx = v6719;

    // 0x141130f91: mov r8, rax
    r8 = v6737;

    // 0x141130f94: mov r11, qword ptr [rbp - 0x48]
    r11 = v3249;

    // 0x141130fa6: mov r10, qword ptr [rbp - 0x50]
    r10 = v3138;

    // 0x141130faa: mov rdi, r10
    rdi = v6755;

    // 0x141130fad: xor rdi, rax
    rdi = t146;

    // 0x141130fb0: imul rdi, rax
    rdi = t147;

    // 0x141130fb4: mov rcx, rdi
    rcx = v6766;

    // 0x141130fb7: shr rcx, 0x3c
    rcx = t148;

    // 0x141130fbb: mov rdx, rdi
    rdx = v6766;

    // 0x141130fbe: shr rdx, 0x20
    rdx = t149;

    // 0x141130fc2: shr rdx, cl
    rdx = t150;

    // 0x141130fc5: add r8, rsi
    r8 = v6745;

    // 0x141130fcf: xor rdx, rdi
    rdx = t151;

    // 0x141130fd2: imul rdx, rax
    rdx = t152;

    // 0x141130fe0: mov rsi, r10
    rsi = v6755;

    // 0x141130fe3: xor rsi, rax
    rsi = t153;

    // 0x141130fe6: imul rsi, rax
    rsi = t154;

    // 0x141130fea: mov rcx, rsi
    rcx = v6836;

    // 0x141130fed: shr rcx, 0x3c
    rcx = t155;

    // 0x141130ff1: mov rdi, rsi
    rdi = v6836;

    // 0x141130ff4: shr rdi, 0x20
    rdi = t156;

    // 0x141130ff8: shr rdi, cl
    rdi = t157;

    // 0x141130ffb: xor rdi, rsi
    rdi = t158;

    // 0x141130ffe: imul rdi, rax
    rdi = t159;

    // 0x141131002: xor rdi, rdx
    rdi = t160;

    // 0x14113100f: add rax, rdi
    rax = t161;

    // 0x14113101c: mov r8, r10
    r8 = v6755;

    // 0x14113101f: xor r8, rdi
    r8 = t162;

    // 0x141131022: imul r8, rdi
    r8 = t163;

    // 0x141131026: mov rcx, r8
    rcx = v6904;

    // 0x141131029: shr rcx, 0x3c
    rcx = t164;

    // 0x14113102d: mov rsi, r8
    rsi = v6904;

    // 0x141131030: shr rsi, 0x20
    rsi = t165;

    // 0x141131034: shr rsi, cl
    rsi = t166;

    // 0x141131037: xor rsi, r8
    rsi = t167;

    // 0x14113103a: imul rsi, rdi
    rsi = t168;

    // 0x14113103e: xor rsi, rdx
    rsi = t169;

    // 0x14113104b: mov r8, r10
    r8 = v6755;

    // 0x14113104e: xor r8, rdi
    r8 = t170;

    // 0x141131051: imul r8, rdi
    r8 = t171;

    // 0x141131055: mov rcx, r8
    rcx = v6962;

    // 0x141131058: shr rcx, 0x3c
    rcx = t172;

    // 0x14113105c: mov r9, r8
    r9 = v6962;

    // 0x14113105f: shr r9, 0x20
    r9 = t173;

    // 0x141131063: shr r9, cl
    r9 = t174;

    // 0x141131070: xor rcx, rsi
    rcx = t175;

    // 0x141131073: xor r9, r8
    r9 = t176;

    // 0x141131076: imul r9, rdi
    r9 = t177;

    // 0x14113107a: xor r9, rdx
    r9 = t178;

    // 0x141131087: xor rdi, r9
    rdi = t179;

    // 0x14113108c: or rdi, rcx
    rdi = t180;

    // 0x14113108f: sete sil
    rsi = t181;

    // 0x14113109d: mov r9, r10
    r9 = v6755;

    // 0x1411310a0: xor r9, rdi
    r9 = t182;

    // 0x1411310a3: imul r9, rdi
    r9 = t183;

    // 0x1411310a7: mov rcx, r9
    rcx = v7054;

    // 0x1411310aa: shr rcx, 0x3c
    rcx = t184;

    // 0x1411310ae: mov r8, r9
    r8 = v7054;

    // 0x1411310b1: shr r8, 0x20
    r8 = t185;

    // 0x1411310b5: shr r8, cl
    r8 = t186;

    // 0x1411310b8: xor r8, r9
    r8 = t187;

    // 0x1411310bb: imul r8, rdi
    r8 = t188;

    // 0x1411310bf: xor r8, rdx
    r8 = t189;

    // 0x1411310d1: sete dl
    rdx = t190;

    // 0x1411310d4: mov r9, rdx
    r9 = v7118;

    // 0x1411310e1: mov r10, qword ptr [rbp - 0x58]
    r10 = v3177;

    // 0x1411310e5: mov r8, r10
    r8 = v7124;

    // 0x1411310e8: xor r8, rdi
    r8 = t191;

    // 0x1411310eb: imul r8, rdi
    r8 = t192;

    // 0x1411310ef: mov rcx, r8
    rcx = v7135;

    // 0x1411310f2: shr rcx, 0x3c
    rcx = t193;

    // 0x1411310f6: mov rdx, r8
    rdx = v7135;

    // 0x1411310f9: shr rdx, 0x20
    rdx = t194;

    // 0x1411310fd: shr rdx, cl
    rdx = t195;

    // 0x14113110a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5897;

    // 0x141131112: and r9d, esi
    r9 = t196;

    // 0x141131115: mov r15, r9
    r15 = v7180;

    // 0x14113111c: xor rdx, r8
    rdx = t197;

    // 0x14113111f: imul rdx, rdi
    rdx = t198;

    // 0x14113112d: mov r8, r10
    r8 = v7124;

    // 0x141131130: xor r8, rdi
    r8 = t199;

    // 0x141131133: imul r8, rdi
    r8 = t200;

    // 0x141131137: mov rcx, r8
    rcx = v7222;

    // 0x14113113a: shr rcx, 0x3c
    rcx = t201;

    // 0x14113113e: mov rsi, r8
    rsi = v7222;

    // 0x141131141: shr rsi, 0x20
    rsi = t202;

    // 0x141131145: shr rsi, cl
    rsi = t203;

    // 0x141131148: xor rsi, r8
    rsi = t204;

    // 0x14113114b: imul rsi, rdi
    rsi = t205;

    // 0x14113114f: xor rsi, rdx
    rsi = t206;

    // 0x14113115c: mov r8, r10
    r8 = v7124;

    // 0x14113115f: xor r8, rdi
    r8 = t207;

    // 0x141131162: imul r8, rdi
    r8 = t208;

    // 0x141131166: mov rcx, r8
    rcx = v7280;

    // 0x141131169: shr rcx, 0x3c
    rcx = t209;

    // 0x14113116d: mov r9, r8
    r9 = v7280;

    // 0x141131170: shr r9, 0x20
    r9 = t210;

    // 0x141131174: shr r9, cl
    r9 = t211;

    // 0x141131181: xor rcx, rsi
    rcx = t212;

    // 0x141131184: xor r9, r8
    r9 = t213;

    // 0x141131187: imul r9, rdi
    r9 = t214;

    // 0x14113118b: xor r9, rdx
    r9 = t215;

    // 0x141131198: xor rdi, r9
    rdi = t216;

    // 0x14113119b: imul rax, r15
    rax = t217;

    // 0x14113119f: mov rsi, r12
    rsi = v6662;

    // 0x1411311b0: mov r15, rbx
    r15 = v6654;

    // 0x1411311c4: sub rsi, rax
    rsi = t218;

    // 0x1411311c7: imul rsi, r8
    rsi = v7388;

    // 0x1411311cb: or rdi, rcx
    rdi = t219;

    // 0x1411311ce: sete bl
    rbx = t220;

    // 0x1411311db: mov r8, r10
    r8 = v7124;

    // 0x1411311de: xor r8, rdi
    r8 = t221;

    // 0x1411311e1: imul r8, rdi
    r8 = t222;

    // 0x1411311e5: mov rcx, r8
    rcx = v7420;

    // 0x1411311e8: shr rcx, 0x3c
    rcx = t223;

    // 0x1411311ec: mov r9, r8
    r9 = v7420;

    // 0x1411311ef: shr r9, 0x20
    r9 = t224;

    // 0x1411311f3: shr r9, cl
    r9 = t225;

    // 0x1411311f6: xor r9, r8
    r9 = t226;

    // 0x1411311f9: imul r9, rdi
    r9 = t227;

    // 0x1411311fd: mov rdi, r15
    rdi = v7366;

    // 0x141131200: and dil, bl
    rdi = t228;

    // 0x141131203: xor r9, rdx
    r9 = t229;

    // 0x141131216: sete r8b
    r8 = t230;

    // 0x14113121a: mov rbx, r8
    rbx = v7493;

    // 0x14113121d: movzx edi, dil
    rdi = t231;

    // 0x14113122b: mov r9, r10
    r9 = v7124;

    // 0x14113122e: xor r9, r8
    r9 = t232;

    // 0x141131231: imul r9, r8
    r9 = t233;

    // 0x141131235: mov rcx, r9
    rcx = v7512;

    // 0x141131238: shr rcx, 0x3c
    rcx = t234;

    // 0x14113123c: mov r10, r9
    r10 = v7512;

    // 0x14113123f: shr r10, 0x20
    r10 = t235;

    // 0x141131243: shr r10, cl
    r10 = t236;

    // 0x141131246: and ebx, edi
    rbx = t237;

    // 0x14113124c: xor r10, r9
    r10 = t238;

    // 0x14113124f: imul r10, r8
    r10 = t239;

    // 0x141131253: xor r10, rdx
    r10 = t240;

    // 0x14113125a: add rsi, rax
    rsi = t241;

    // 0x14113125d: mov rax, r10
    rax = v7571;

    // 0x141131260: sub rax, rsi
    rax = t242;

    // 0x14113126d: add rdi, rax
    rdi = t243;

    // 0x141131270: imul rdi, rbx
    rdi = t244;

    // 0x141131274: add rdi, rsi
    rdi = t245;

    // 0x141131281: mov r10, qword ptr [rbp - 0x38]
    r10 = v3041;

    // 0x141131285: mov rdx, r10
    rdx = v7631;

    // 0x14113128f: mov rcx, rdx
    rcx = v7642;

    // 0x141131296: mov rax, rdx
    rax = v7642;

    // 0x1411312ad: mov r9, r10
    r9 = v7631;

    // 0x1411312b7: mov rcx, r9
    rcx = v7689;

    // 0x1411312be: mov rdx, r9
    rdx = v7689;

    // 0x1411312e0: mov r8, r10
    r8 = v7631;

    // 0x1411312ea: mov rcx, r8
    rcx = v7751;

    // 0x1411312f1: mov r9, r8
    r9 = v7751;

    // 0x141131308: mov rbx, rcx
    rbx = v7782;

    // 0x141131329: mov r8, rax
    r8 = v7822;

    // 0x14113133d: mov rsi, r10
    rsi = v7631;

    // 0x141131347: mov rcx, rsi
    rcx = v7853;

    // 0x14113134e: mov r9, rsi
    r9 = v7853;

    // 0x14113136f: mov r9, rax
    r9 = v7902;

    // 0x141131379: mov rcx, r14
    rcx = v6695;

    // 0x14113137e: mov r15, r12
    r15 = v6662;

    // 0x14113138e: sub rsi, rdi
    rsi = t246;

    // 0x14113139c: mov rax, r8
    rax = v7829;

    // 0x1411313af: mov r14, rax
    r14 = v7982;

    // 0x1411313c0: mov r9, r10
    r9 = v7631;

    // 0x1411313ca: mov rcx, r9
    rcx = v8013;

    // 0x1411313d1: mov r10, r9
    r10 = v8013;

    // 0x1411313ec: mov rax, r10
    rax = v8053;

    // 0x1411313ef: sub rax, rdi
    rax = t247;

    // 0x1411313f2: sub rax, rsi
    rax = v8073;

    // 0x1411313ff: add r9, rax
    r9 = t248;

    // 0x14113140c: mov r12, qword ptr [rbp - 0x40]
    r12 = v3056;

    // 0x141131410: mov rdx, r12
    rdx = v8101;

    // 0x141131413: xor rdx, rax
    rdx = t249;

    // 0x141131416: imul rdx, rax
    rdx = t250;

    // 0x14113141a: mov rcx, rdx
    rcx = v8112;

    // 0x14113141d: shr rcx, 0x3c
    rcx = t251;

    // 0x141131421: mov r13, rdx
    r13 = v8112;

    // 0x141131424: shr r13, 0x20
    r13 = t252;

    // 0x141131428: shr r13, cl
    r13 = t253;

    // 0x14113142b: xor r13, rdx
    r13 = t254;

    // 0x141131438: mov r10, r12
    r10 = v8101;

    // 0x14113143b: xor r10, rdx
    r10 = t255;

    // 0x14113143e: imul r10, rdx
    r10 = t256;

    // 0x141131442: mov rcx, r10
    rcx = v8159;

    // 0x141131445: shr rcx, 0x3c
    rcx = t257;

    // 0x141131449: mov rbx, r10
    rbx = v8159;

    // 0x14113144c: shr rbx, 0x20
    rbx = t258;

    // 0x141131450: shr rbx, cl
    rbx = t259;

    // 0x141131453: imul r13, rax
    r13 = t260;

    // 0x141131457: xor rbx, r10
    rbx = t261;

    // 0x14113145a: imul rbx, rdx
    rbx = t262;

    // 0x141131465: mov r15, r11
    r15 = v6747;

    // 0x14113146f: add r11, rdi
    r11 = v7621;

    // 0x14113147c: sub rax, r11
    rax = t263;

    // 0x14113148a: xor rbx, r13
    rbx = t264;

    // 0x1411314a8: mov r10, r12
    r10 = v8101;

    // 0x1411314ab: xor r10, rdx
    r10 = t265;

    // 0x1411314ae: imul r10, rdx
    r10 = t266;

    // 0x1411314b2: mov rcx, r10
    rcx = v8287;

    // 0x1411314b5: shr rcx, 0x3c
    rcx = t267;

    // 0x1411314b9: mov rbx, r10
    rbx = v8287;

    // 0x1411314bc: shr rbx, 0x20
    rbx = t268;

    // 0x1411314c0: shr rbx, cl
    rbx = t269;

    // 0x1411314c3: xor rbx, r10
    rbx = t270;

    // 0x1411314c6: imul rbx, rdx
    rbx = t271;

    // 0x1411314ca: xor rbx, r13
    rbx = t272;

    // 0x1411314da: sete r8b
    r8 = t273;

    // 0x1411314ec: mov rbx, r12
    rbx = v8101;

    // 0x1411314ef: xor rbx, r10
    rbx = t274;

    // 0x1411314f2: imul rbx, r10
    rbx = t275;

    // 0x1411314f6: mov rcx, rbx
    rcx = v8361;

    // 0x1411314f9: shr rcx, 0x3c
    rcx = t276;

    // 0x1411314fd: mov r14, rbx
    r14 = v8361;

    // 0x141131500: shr r14, 0x20
    r14 = t277;

    // 0x141131504: shr r14, cl
    r14 = t278;

    // 0x141131507: xor r14, rbx
    r14 = t279;

    // 0x14113150a: imul r14, r10
    r14 = t280;

    // 0x14113150e: xor r14, r13
    r14 = t281;

    // 0x14113151e: sete dl
    rdx = t282;

    // 0x14113152e: mov rbx, r12
    rbx = v8101;

    // 0x141131531: xor rbx, r10
    rbx = t283;

    // 0x141131534: imul rbx, r10
    rbx = t284;

    // 0x141131538: mov rcx, rbx
    rcx = v8435;

    // 0x14113153b: shr rcx, 0x3c
    rcx = t285;

    // 0x14113153f: mov r14, rbx
    r14 = v8435;

    // 0x141131542: shr r14, 0x20
    r14 = t286;

    // 0x141131546: shr r14, cl
    r14 = t287;

    // 0x141131549: xor r14, rbx
    r14 = t288;

    // 0x14113154c: imul r14, r10
    r14 = t289;

    // 0x141131550: xor r14, r13
    r14 = t290;

    // 0x141131553: sub r14, rdi
    r14 = t291;

    // 0x141131556: sub r14, rsi
    r14 = v8482;

    // 0x141131559: sub r14, r9
    r14 = v8490;

    // 0x14113155c: sub r14, rax
    r14 = v8498;

    // 0x141131569: add rcx, r14
    rcx = t292;

    // 0x14113156c: add r11, qword ptr [rbp - 0xc8]
    r11 = t293;

    // 0x141131573: add r11, rax
    r11 = v8524;

    // 0x141131580: add rsi, r11
    rsi = t294;

    // 0x141131583: and r8b, byte ptr [rbp - 0x50]
    r8 = t295;

    // 0x141131587: and r8b, dl
    r8 = t296;

    // 0x14113158a: movzx eax, r8b
    rax = t297;

    // 0x141131595: mov r15, rax
    r15 = v8568;

    // 0x141131598: add rsi, rcx
    rsi = v8542;

    // 0x14113159f: mov r12, qword ptr [rbp - 0x60]
    r12 = v4374;

    // 0x1411315ac: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3454;

    // 0x1411315b3: mov rax, r10
    rax = v8619;

    // 0x1411315b6: shr rax, cl
    rax = v8621;

    // 0x1411315b9: mov r11, qword ptr [rbp - 0x90]
    r11 = v2949;

    // 0x1411315c0: sub r11, rax
    r11 = t298;

    // 0x1411315c3: mov rsi, r11
    rsi = v8632;

    // 0x1411315c6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7180;

    // 0x1411315ca: imul rsi, rbx
    rsi = t299;

    // 0x1411315ce: add rax, rsi
    rax = t300;

    // 0x1411315de: sub rcx, rax
    rcx = t301;

    // 0x1411315eb: add rdi, rcx
    rdi = t302;

    // 0x1411315ee: mov r14, qword ptr [rbp - 0x58]
    r14 = v7542;

    // 0x1411315f2: mov rcx, r14
    rcx = v8683;

    // 0x1411315f5: mov r8, qword ptr [rbp - 0x20]
    r8 = v7368;

    // 0x1411315f9: or rcx, r8
    rcx = t303;

    // 0x141131603: imul rdi, rcx
    rdi = t304;

    // 0x141131610: mov r9, r10
    r9 = v8619;

    // 0x141131616: add rsi, rdi
    rsi = t305;

    // 0x141131619: sub r11, rsi
    r11 = t306;

    // 0x14113161c: sub r9, rax
    r9 = t307;

    // 0x14113161f: lea rcx, [rax + rdi]
    rcx = t308;

    // 0x141131623: sub r9, rdi
    r9 = t309;

    // 0x141131626: mov rax, qword ptr [rbp - 0x30]
    rax = v7982;

    // 0x14113162a: or rax, qword ptr [rbp - 0x10]
    rax = v7945;

    // 0x14113162e: mov rsi, r11
    rsi = v8745;

    // 0x141131635: add rcx, rsi
    rcx = v8761;

    // 0x141131638: sub r9, rsi
    r9 = v8763;

    // 0x14113163b: sub r11, rsi
    r11 = v8745;

    // 0x14113163e: mov r13, qword ptr [rbp - 0x28]
    r13 = v8238;

    // 0x141131646: add rcx, r9
    rcx = v8786;

    // 0x141131649: mov rsi, r11
    rsi = v8802;

    // 0x14113164c: sub rsi, r9
    rsi = v8824;

    // 0x14113164f: mov r9, r15
    r9 = v8579;

    // 0x14113165d: add rsi, rcx
    rsi = v8816;

    // 0x141131667: mov r15, r8
    r15 = v8687;

    // 0x14113166a: or r15, rbx
    r15 = t310;

    // 0x14113166d: or r15, rax
    r15 = v8872;

    // 0x141131670: mov rax, qword ptr [rbp - 0x98]
    rax = v3028;

    // 0x141131677: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3164;

    // 0x14113167e: sub rax, rcx
    rax = t311;

    // 0x141131681: mov bl, byte ptr [rbp - 0x88]
    rbx = t312;

    // 0x14113168b: or bl, r8b
    rbx = t313;

    // 0x14113168e: or r13, r9
    r13 = v8834;

    // 0x141131698: or r13, r14
    r13 = v8683;

    // 0x14113169b: or r13, r15
    r13 = t314;

    // 0x14113169e: or r15, r14
    r15 = t315;

    // 0x1411316ab: and esi, r15d
    rsi = t316;

    // 0x1411316ae: and esi, 1
    rsi = t317;

    // 0x1411316b1: or esi, r9d
    rsi = t317;

    // 0x1411316bb: imul rax, rsi
    rax = t318;

    // 0x1411316bf: add rax, rcx
    rax = t319;

    // 0x1411316c9: mov rax, qword ptr [rbp - 0x120]
    rax = v3203;

    // 0x1411316d0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3056;

    // 0x1411316d4: sub rcx, rax
    rcx = v9020;

    // 0x1411316d7: imul r13, rcx
    r13 = t320;

    // 0x1411316db: add r13, rax
    r13 = v9030;

    // 0x1411316eb: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3099;

    // 0x1411316ff: mov r9, qword ptr [rbp - 0x130]
    r9 = v3086;

    // 0x141131719: mov dl, byte ptr [rbp - 2]
    rdx = t321;

    // 0x14113171c: and dl, byte ptr [rbp - 1]
    rdx = t322;

    // 0x14113171f: and dl, byte ptr [rbp - 0x50]
    rdx = t323;

    // 0x141131722: movzx edx, dl
    rdx = t324;

    // 0x141131725: or edx, r12d
    rdx = t325;

    // 0x14113172b: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v7902;

    // 0x141131753: or rdi, rdx
    rdi = v9167;

    // 0x141131756: imul r9, rdi
    r9 = v9083;

    // 0x14113175a: imul rdi, rsi
    rdi = v9075;

    // 0x14113176e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6063;

    // 0x141131772: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6795;

    // 0x14113179f: mov rdx, r10
    rdx = v8619;

    // 0x1411317a4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3151;

    // 0x1411317ab: or eax, ecx
    rax = t326;

    // 0x1411317ad: lea edi, [r10 + rcx]
    rdi = t327;

    // 0x1411317b1: mov r8, rcx
    r8 = v9263;

    // 0x1411317b4: mov esi, edi
    rsi = t327;

    // 0x1411317b6: sub edi, eax
    rdi = t328;

    // 0x1411317c1: and esi, ecx
    rsi = t329;

    // 0x1411317c3: and edi, ecx
    rdi = t330;

    // 0x1411317cb: mov rdx, r8
    rdx = v9276;

    // 0x1411317ce: mov rcx, r8
    rcx = v9276;

    // 0x1411317d1: shr rdx, 0x18
    rdx = t331;

    // 0x1411317d5: mov r8, r10
    r8 = v8619;

    // 0x1411317d8: mov r15, r10
    r15 = v8619;

    // 0x1411317e5: lea r9d, [r8 + rdx]
    r9 = t332;

    // 0x1411317e9: or r8d, edx
    r8 = t333;

    // 0x1411317f0: seta bl
    rbx = t334;

    // 0x1411317f8: seta r12b
    r12 = t335;

    // 0x1411317fc: add r9d, ebx
    r9 = t336;

    // 0x1411317ff: mov r11d, r9d
    r11 = t336;

    // 0x141131802: and r11d, r14d
    r11 = t337;

    // 0x141131805: sub r9d, r8d
    r9 = t338;

    // 0x141131808: sub r9d, r12d
    r9 = t339;

    // 0x14113180b: and r14d, r9d
    r14 = t340;

    // 0x14113180e: shl r9, 0x18
    r9 = t341;

    // 0x141131812: or rdi, r9
    rdi = t342;

    // 0x141131815: mov r9, rcx
    r9 = v9320;

    // 0x141131818: shr r9, 0x30
    r9 = t343;

    // 0x14113181c: mov rax, r15
    rax = v9331;

    // 0x141131826: or r15d, r9d
    r15 = t344;

    // 0x141131829: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4374;

    // 0x141131840: seta cl
    rcx = t345;

    // 0x141131843: add edx, ebx
    rdx = t346;

    // 0x14113184e: sete r10b
    r10 = t347;

    // 0x141131852: and r10d, ebx
    r10 = t348;

    // 0x141131855: or r10d, ecx
    r10 = t349;

    // 0x14113185d: mov r14, qword ptr [rbp - 0x138]
    r14 = v2673;

    // 0x141131864: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8581;

    // 0x14113186b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8851;

    // 0x141131876: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8999;

    // 0x141131888: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9240;

    // 0x141131893: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9219;

    // 0x14113189e: seta cl
    rcx = t350;

    // 0x1411318a1: add r8d, r12d
    r8 = t351;

    // 0x1411318a4: neg r8d
    r8 = t352;

    // 0x1411318b0: sete dl
    rdx = t353;

    // 0x1411318b3: and edx, r12d
    rdx = t354;

    // 0x1411318b6: or edx, ecx
    rdx = t355;

    // 0x1411318b8: add edx, r15d
    rdx = t356;

    // 0x1411318bb: imul edx, esi
    rdx = t357;

    // 0x1411318be: add eax, r9d
    rax = t358;

    // 0x1411318c1: add eax, r10d
    rax = t359;

    // 0x1411318c4: add eax, edx
    rax = t360;

    // 0x1411318d0: and rdi, rcx
    rdi = t361;

    // 0x1411318d3: shl rax, 0x30
    rax = t362;

    // 0x1411318d7: or rdi, rax
    rdi = t363;

    // 0x1411318da: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3454;

    // 0x1411318e1: mov rcx, r10
    rcx = v9767;

    // 0x1411318e4: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3151;

    // 0x1411318eb: or rcx, r9
    rcx = t364;

    // 0x1411318ee: lea rax, [r10 + r9]
    rax = t365;

    // 0x1411318f2: mov rdx, rax
    rdx = v9780;

    // 0x1411318f5: sub rax, rcx
    rax = t366;

    // 0x1411318f8: mov r8, qword ptr [rbp - 0x140]
    r8 = v3112;

    // 0x1411318ff: sub r8, rdi
    r8 = t367;

    // 0x141131902: mov r11, qword ptr [rbp - 0xd0]
    r11 = v8941;

    // 0x141131909: imul r11, r8
    r11 = t368;

    // 0x14113190d: mov rcx, r9
    rcx = v9771;

    // 0x14113191a: and rcx, rbx
    rcx = t369;

    // 0x14113191d: and rdx, rbx
    rdx = t370;

    // 0x141131924: shr r9, 0x21
    r9 = t371;

    // 0x14113192b: or esi, r9d
    rsi = t372;

    // 0x141131931: adc r10d, r9d
    r10 = t373;

    // 0x141131934: and rax, rbx
    rax = t374;

    // 0x14113193a: sbb r10d, esi
    r10 = t375;

    // 0x14113193d: shl r10, 0x21
    r10 = t376;

    // 0x141131941: or r10, rax
    r10 = t377;

    // 0x141131944: sub r10, rdi
    r10 = t378;

    // 0x141131947: lea rax, [r11 + rdi]
    rax = t379;

    // 0x14113194b: sub r10, r11
    r10 = t380;

    // 0x14113194e: mov rcx, r8
    rcx = v9794;

    // 0x141131951: sub rcx, r11
    rcx = t381;

    // 0x141131954: mov r15, qword ptr [rbp - 0x28]
    r15 = v8238;

    // 0x14113195c: add rax, r10
    rax = v9913;

    // 0x14113195f: sub rcx, r10
    rcx = v9925;

    // 0x141131962: mov r12, qword ptr [rbp - 0xd8]
    r12 = v8579;

    // 0x14113196d: add rcx, rax
    rcx = v9939;

    // 0x141131981: mov r11, qword ptr [rbp - 0x60]
    r11 = v4374;

    // 0x141131995: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5624;

    // 0x1411319c2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3125;

    // 0x1411319cd: mov r8, qword ptr [rbp - 0x78]
    r8 = v6606;

    // 0x1411319d1: add r8, rdx
    r8 = v10030;

    // 0x1411319d4: mov rbx, qword ptr [rbp - 0x100]
    rbx = v8689;

    // 0x1411319db: imul r8, rbx
    r8 = t382;

    // 0x1411319df: sub rdx, r8
    rdx = t383;

    // 0x1411319e2: add rax, rdx
    rax = t384;

    // 0x1411319e5: add rcx, rdx
    rcx = t385;

    // 0x141131a04: mov r10, qword ptr [rbp - 0x10]
    r10 = v7945;

    // 0x141131a0c: sub rsi, r8
    rsi = t383;

    // 0x141131a0f: sub rsi, rax
    rsi = v10088;

    // 0x141131a12: add r8, rdx
    r8 = v10042;

    // 0x141131a15: sub rcx, rax
    rcx = v10062;

    // 0x141131a18: add r8, rax
    r8 = v10104;

    // 0x141131a1b: mov r9, qword ptr [rbp - 0x30]
    r9 = v7982;

    // 0x141131a23: sub rsi, rcx
    rsi = v10096;

    // 0x141131a26: add r8, rcx
    r8 = v10120;

    // 0x141131a29: mov r13, qword ptr [rbp - 0xe0]
    r13 = v8909;

    // 0x141131a34: add r8, rsi
    r8 = v10142;

    // 0x141131a3e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2805;

    // 0x141131a45: imul rbx, rdi
    rbx = t386;

    // 0x141131a57: imul rax, rbx
    rax = t387;

    // 0x141131a5b: add rax, qword ptr [rbp - 0x150]
    rax = t388;

    // 0x141131a6c: imul rbx, rdx
    rbx = t389;

    // 0x141131a7d: imul rcx, rdi
    rcx = t390;

    // 0x141131a81: add rcx, rbx
    rcx = t391;

    // 0x141131a8e: add rsi, rcx
    rsi = t392;

    // 0x141131a91: add rdx, rcx
    rdx = t393;

    // 0x141131a98: sub rdx, rsi
    rdx = v10234;

    // 0x141131aa5: add rcx, rdx
    rcx = t394;

    // 0x141131ab2: imul rdx, rdi
    rdx = t395;

    // 0x141131ab6: add rax, rsi
    rax = v10189;

    // 0x141131ab9: sub rbx, rsi
    rbx = v10199;

    // 0x141131abc: add rbx, rdx
    rbx = t396;

    // 0x141131ac3: add rax, rcx
    rax = v10270;

    // 0x141131ac6: sub rbx, rcx
    rbx = v10286;

    // 0x141131ac9: mov rcx, rbx
    rcx = v10306;

    // 0x141131ad0: add rcx, rax
    rcx = v10298;

    // 0x141131ada: mov rax, qword ptr [rbp - 0x158]
    rax = v3190;

    // 0x141131ae1: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3574;

    // 0x141131ae8: sub rax, rcx
    rax = t397;

    // 0x141131aeb: imul rax, qword ptr [rbp - 0x88]
    rax = t398;

    // 0x141131af3: add rax, rcx
    rax = t399;

    // 0x141131b07: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7571;

    // 0x141131b0b: sub rax, rdx
    rax = t400;

    // 0x141131b12: mov rcx, qword ptr [rbp - 0x108]
    rcx = v8053;

    // 0x141131b19: sub rcx, rdx
    rcx = t401;

    // 0x141131b1c: sub rcx, rax
    rcx = v10392;

    // 0x141131b1f: mov rdi, rcx
    rdi = v10400;

    // 0x141131b2c: add rcx, rdi
    rcx = t402;

    // 0x141131b2f: add rdx, qword ptr [rbp - 0xc8]
    rdx = t403;

    // 0x141131b36: add rdx, rax
    rdx = v10420;

    // 0x141131b43: add rax, rdx
    rax = t404;

    // 0x141131b4a: add rax, rcx
    rax = v10438;

    // 0x141131b5e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7180;

    // 0x141131b62: imul rax, rcx
    rax = t405;

    // 0x141131b70: imul rdx, rcx
    rdx = t406;

    // 0x141131b7e: add rcx, rdx
    rcx = t407;

    // 0x141131b81: imul rcx, qword ptr [rbp - 0x20]
    rcx = v10485;

    // 0x141131b86: sub rdx, rcx
    rdx = t408;

    // 0x141131b93: add rsi, rdx
    rsi = t409;

    // 0x141131b96: imul rsi, qword ptr [rbp - 0x58]
    rsi = t410;

    // 0x141131b9b: sub rdx, rsi
    rdx = t411;

    // 0x141131ba8: add rdi, rdx
    rdi = t412;

    // 0x141131baf: sub rdx, rdi
    rdx = v10519;

    // 0x141131bbc: add r8, rdx
    r8 = t413;

    // 0x141131bc3: sub rdx, r8
    rdx = v10541;

    // 0x141131bd0: add r9, rdx
    r9 = t414;

    // 0x141131bd7: sub rdx, r9
    rdx = v10563;

    // 0x141131be4: add r10, rdx
    r10 = t415;

    // 0x141131beb: add rax, qword ptr [rbp - 0xc0]
    rax = t416;

    // 0x141131bf2: add rax, rcx
    rax = t417;

    // 0x141131bf5: add rax, rsi
    rax = t418;

    // 0x141131bf8: add rax, rdi
    rax = v10623;

    // 0x141131bfb: add rax, r8
    rax = v10631;

    // 0x141131bfe: add rax, r9
    rax = v10639;

    // 0x141131c01: add rax, r10
    rax = v10647;

    // 0x141131c0e: add rcx, rax
    rcx = t419;

    // 0x141131c11: add rcx, qword ptr [rbp - 0x38]
    rcx = t420;

    // 0x141131c15: mov r12, r14
    r12 = v9573;

    // 0x141131c1f: pop rbp
    rbp = v2057;

    // 0x1403fdb41: mov rsp, r12
    rsp = v10681;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9588;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9601;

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
    rsi = v9034;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9961;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10156;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10320;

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
    rdx = v10355;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fdb51: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t421;
    *(uint8_t*)0x7fff001fee4e = t422;
    *(uint8_t*)0x7fff001fee4d = t423;
    *(uint8_t*)0x7fff001fee4c = t424;
    *(uint8_t*)0x7fff001fee4b = t425;
    *(uint8_t*)0x7fff001fee4a = t426;
    *(uint8_t*)0x7fff001fee49 = t427;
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
    *(uint8_t*)0x7fff001fee77 = t428;
    *(uint8_t*)0x7fff001fee76 = t429;
    *(uint8_t*)0x7fff001fee75 = t430;
    *(uint8_t*)0x7fff001fee74 = t431;
    *(uint8_t*)0x7fff001fee73 = t432;
    *(uint8_t*)0x7fff001fee72 = t433;
    *(uint8_t*)0x7fff001fee71 = t434;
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
    *(uint8_t*)0x7fff001fee97 = t435;
    *(uint8_t*)0x7fff001fee96 = t436;
    *(uint8_t*)0x7fff001fee95 = t437;
    *(uint8_t*)0x7fff001fee94 = t438;
    *(uint8_t*)0x7fff001fee93 = t439;
    *(uint8_t*)0x7fff001fee92 = t440;
    *(uint8_t*)0x7fff001fee91 = t441;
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
    *(uint8_t*)0x7fff001feecf = t442;
    *(uint8_t*)0x7fff001feece = t443;
    *(uint8_t*)0x7fff001feecd = t444;
    *(uint8_t*)0x7fff001feecc = t445;
    *(uint8_t*)0x7fff001feecb = t446;
    *(uint8_t*)0x7fff001feeca = t447;
    *(uint8_t*)0x7fff001feec9 = t448;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t449;
    *(uint8_t*)0x7fff001fee26 = t450;
    *(uint8_t*)0x7fff001fee25 = t451;
    *(uint8_t*)0x7fff001fee24 = t452;
    *(uint8_t*)0x7fff001fee23 = t453;
    *(uint8_t*)0x7fff001fee22 = t454;
    *(uint8_t*)0x7fff001fee21 = t455;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t456;
    *(uint8_t*)0x7fff001fef2e = t457;
    *(uint8_t*)0x7fff001fef2d = t458;
    *(uint8_t*)0x7fff001fef2c = t459;
    *(uint8_t*)0x7fff001fef2b = t460;
    *(uint8_t*)0x7fff001fef2a = t461;
    *(uint8_t*)0x7fff001fef29 = t462;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t463;
    *(uint8_t*)0x7fff001fef3e = t464;
    *(uint8_t*)0x7fff001fef3d = t465;
    *(uint8_t*)0x7fff001fef3c = t466;
    *(uint8_t*)0x7fff001fef3b = t467;
    *(uint8_t*)0x7fff001fef3a = t468;
    *(uint8_t*)0x7fff001fef39 = t469;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t470;
    *(uint8_t*)0x7fff001fef46 = t471;
    *(uint8_t*)0x7fff001fef45 = t472;
    *(uint8_t*)0x7fff001fef44 = t473;
    *(uint8_t*)0x7fff001fef43 = t474;
    *(uint8_t*)0x7fff001fef42 = t475;
    *(uint8_t*)0x7fff001fef41 = t476;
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
    *(uint8_t*)0x7fff001fef67 = t477;
    *(uint8_t*)0x7fff001fef66 = t478;
    *(uint8_t*)0x7fff001fef65 = t479;
    *(uint8_t*)0x7fff001fef64 = t480;
    *(uint8_t*)0x7fff001fef63 = t481;
    *(uint8_t*)0x7fff001fef62 = t482;
    *(uint8_t*)0x7fff001fef61 = t483;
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
    *(uint8_t*)0x7fff001fef97 = t484;
    *(uint8_t*)0x7fff001fef96 = t485;
    *(uint8_t*)0x7fff001fef95 = t486;
    *(uint8_t*)0x7fff001fef94 = t487;
    *(uint8_t*)0x7fff001fef93 = t488;
    *(uint8_t*)0x7fff001fef92 = t489;
    *(uint8_t*)0x7fff001fef91 = t490;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t491;
    *(uint8_t*)0x7fff001fef9e = t492;
    *(uint8_t*)0x7fff001fef9d = t493;
    *(uint8_t*)0x7fff001fef9c = t494;
    *(uint8_t*)0x7fff001fef9b = t495;
    *(uint8_t*)0x7fff001fef9a = t496;
    *(uint8_t*)0x7fff001fef99 = t497;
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
    *(uint8_t*)0x7fff001fefb7 = t498;
    *(uint8_t*)0x7fff001fefb6 = t499;
    *(uint8_t*)0x7fff001fefb5 = t500;
    *(uint8_t*)0x7fff001fefb4 = t501;
    *(uint8_t*)0x7fff001fefb3 = t502;
    *(uint8_t*)0x7fff001fefb2 = t503;
    *(uint8_t*)0x7fff001fefb1 = t504;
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

    // 0x140411741: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b36dd2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b36de3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141130314: push rbp
    *(uint8_t*)0x7fff001fee37 = t477;
    *(uint8_t*)0x7fff001fee36 = t478;
    *(uint8_t*)0x7fff001fee35 = t479;
    *(uint8_t*)0x7fff001fee34 = t480;
    *(uint8_t*)0x7fff001fee33 = t481;
    *(uint8_t*)0x7fff001fee32 = t482;
    *(uint8_t*)0x7fff001fee31 = t483;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141130323: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xf3;
    *(uint8_t*)0x7fff001fed6e = 0x79;
    *(uint8_t*)0x7fff001fed6d = 0xa7;
    *(uint8_t*)0x7fff001fed6c = 0x7b;
    *(uint8_t*)0x7fff001fed6b = 0x35;
    *(uint8_t*)0x7fff001fed6a = 0xa0;
    *(uint8_t*)0x7fff001fed69 = 0xe7;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141130332: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t505;
    *(uint8_t*)0x7fff001fed8e = t506;
    *(uint8_t*)0x7fff001fed8d = t507;
    *(uint8_t*)0x7fff001fed8c = t508;
    *(uint8_t*)0x7fff001fed8b = t509;
    *(uint8_t*)0x7fff001fed8a = t510;
    *(uint8_t*)0x7fff001fed89 = t511;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x141130350: mov ecx, esi
    *(bytes<0>*)<sym> = t512;

    // 0x141130352: and ecx, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x141130354: lea eax, [rsi + 8]
    *(bytes<0>*)<sym> = t514;

    // 0x141130357: and eax, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x14113035f: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t516;
    *(uint8_t*)0x7fff001fece6 = t517;
    *(uint8_t*)0x7fff001fece5 = t518;
    *(uint8_t*)0x7fff001fece4 = t519;
    *(uint8_t*)0x7fff001fece3 = t520;
    *(uint8_t*)0x7fff001fece2 = t521;
    *(uint8_t*)0x7fff001fece1 = t522;
    *(uint64_t*)0x7fff001fece0 = v2822;

    // 0x14113036a: mov esi, edx
    *(bytes<0>*)<sym> = t523;

    // 0x14113036c: and esi, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x14113036e: cmp eax, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x141130370: adc edx, 0
    *(bytes<0>*)<sym> = t526;

    // 0x141130375: and ecx, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x141130385: cmp ecx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x141130390: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t529;
    *(uint8_t*)0x7fff001feda6 = t530;
    *(uint8_t*)0x7fff001feda5 = t531;
    *(uint8_t*)0x7fff001feda4 = t532;
    *(uint8_t*)0x7fff001feda3 = t533;
    *(uint8_t*)0x7fff001feda2 = t534;
    *(uint8_t*)0x7fff001feda1 = t535;
    *(uint64_t*)0x7fff001feda0 = v2949;

    // 0x141130397: movzx ecx, dx
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x1411303c2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3c3e8136029191bc;

    // 0x1411303e1: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t538;
    *(uint8_t*)0x7fff001fed9e = t539;
    *(uint8_t*)0x7fff001fed9d = t540;
    *(uint8_t*)0x7fff001fed9c = t541;
    *(uint8_t*)0x7fff001fed9b = t542;
    *(uint8_t*)0x7fff001fed9a = t543;
    *(uint8_t*)0x7fff001fed99 = t544;
    *(uint64_t*)0x7fff001fed98 = v3028;

    // 0x1411303ed: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3041;

    // 0x1411303fe: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t545;
    *(uint8_t*)0x7fff001fedf6 = t546;
    *(uint8_t*)0x7fff001fedf5 = t547;
    *(uint8_t*)0x7fff001fedf4 = t548;
    *(uint8_t*)0x7fff001fedf3 = t549;
    *(uint8_t*)0x7fff001fedf2 = t550;
    *(uint8_t*)0x7fff001fedf1 = t551;
    *(uint64_t*)0x7fff001fedf0 = v3056;

    // 0x141130405: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x141130422: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3086;

    // 0x141130430: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3099;

    // 0x14113043e: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t552;
    *(uint8_t*)0x7fff001fecf6 = t553;
    *(uint8_t*)0x7fff001fecf5 = t554;
    *(uint8_t*)0x7fff001fecf4 = t555;
    *(uint8_t*)0x7fff001fecf3 = t556;
    *(uint8_t*)0x7fff001fecf2 = t557;
    *(uint8_t*)0x7fff001fecf1 = t558;
    *(uint64_t*)0x7fff001fecf0 = v3112;

    // 0x14113044c: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3125;

    // 0x14113045a: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t559;
    *(uint8_t*)0x7fff001fede6 = t560;
    *(uint8_t*)0x7fff001fede5 = t561;
    *(uint8_t*)0x7fff001fede4 = t562;
    *(uint8_t*)0x7fff001fede3 = t563;
    *(uint8_t*)0x7fff001fede2 = t564;
    *(uint8_t*)0x7fff001fede1 = t565;
    *(uint64_t*)0x7fff001fede0 = v3138;

    // 0x141130465: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t566;
    *(uint8_t*)0x7fff001fed7e = t567;
    *(uint8_t*)0x7fff001fed7d = t568;
    *(uint8_t*)0x7fff001fed7c = t569;
    *(uint8_t*)0x7fff001fed7b = t570;
    *(uint8_t*)0x7fff001fed7a = t571;
    *(uint8_t*)0x7fff001fed79 = t572;
    *(uint64_t*)0x7fff001fed78 = v3151;

    // 0x141130473: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t573;
    *(uint8_t*)0x7fff001fed1e = t574;
    *(uint8_t*)0x7fff001fed1d = t575;
    *(uint8_t*)0x7fff001fed1c = t576;
    *(uint8_t*)0x7fff001fed1b = t577;
    *(uint8_t*)0x7fff001fed1a = t578;
    *(uint8_t*)0x7fff001fed19 = t579;
    *(uint64_t*)0x7fff001fed18 = v3164;

    // 0x141130481: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t580;
    *(uint8_t*)0x7fff001fedde = t581;
    *(uint8_t*)0x7fff001feddd = t582;
    *(uint8_t*)0x7fff001feddc = t583;
    *(uint8_t*)0x7fff001feddb = t584;
    *(uint8_t*)0x7fff001fedda = t585;
    *(uint8_t*)0x7fff001fedd9 = t586;
    *(uint64_t*)0x7fff001fedd8 = v3177;

    // 0x14113048c: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t587;
    *(uint8_t*)0x7fff001fecde = t588;
    *(uint8_t*)0x7fff001fecdd = t589;
    *(uint8_t*)0x7fff001fecdc = t590;
    *(uint8_t*)0x7fff001fecdb = t591;
    *(uint8_t*)0x7fff001fecda = t592;
    *(uint8_t*)0x7fff001fecd9 = t593;
    *(uint64_t*)0x7fff001fecd8 = v3190;

    // 0x141130497: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3203;

    // 0x1411304a8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbf56bd25c8a88883;

    // 0x1411304be: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbf56bd25c8a88884;

    // 0x141130508: mov qword ptr [rax + r13], rdx
    *(uint64_t*)0x7fff001fecd0 = v3299;

    // 0x141130535: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3026;

    // 0x141130560: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3084;

    // 0x14113057f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xe9;
    *(uint8_t*)0x7fff001fed86 = 0x9f;
    *(uint8_t*)0x7fff001fed85 = 0x83;
    *(uint8_t*)0x7fff001fed84 = 0xa5;
    *(uint8_t*)0x7fff001fed83 = 0xda;
    *(uint8_t*)0x7fff001fed82 = 0x1a;
    *(uint8_t*)0x7fff001fed81 = 0x2c;
    *(uint64_t*)0x7fff001fed80 = v3454;

    // 0x1411305cd: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3249;

    // 0x1411305e6: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xe9;
    *(uint8_t*)0x7fff001fecee = 0x9f;
    *(uint8_t*)0x7fff001feced = 0x83;
    *(uint8_t*)0x7fff001fecec = 0xa5;
    *(uint8_t*)0x7fff001feceb = 0xda;
    *(uint8_t*)0x7fff001fecea = 0x1a;
    *(uint8_t*)0x7fff001fece9 = 0x2c;
    *(uint64_t*)0x7fff001fece8 = v3574;

    // 0x141130606: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe42cb6f4a8a7a380;

    // 0x14113060c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3613;

    // 0x14113061a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe42cb6f4a8a7a37f;

    // 0x141130621: mov byte ptr [rbp - 4], sil
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14113065d: mov qword ptr [rcx + rax], r11
    *(uint64_t*)0x7fff001fecd0 = v3125;

    // 0x14113068b: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t594;
    *(uint8_t*)0x7fff001fedce = t595;
    *(uint8_t*)0x7fff001fedcd = t596;
    *(uint8_t*)0x7fff001fedcc = t597;
    *(uint8_t*)0x7fff001fedcb = t598;
    *(uint8_t*)0x7fff001fedca = t599;
    *(uint8_t*)0x7fff001fedc9 = t600;
    *(uint64_t*)0x7fff001fedc8 = v3054;

    // 0x1411306a7: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t601;

    // 0x1411306ab: adc ecx, 0
    *(bytes<0>*)<sym> = t602;

    // 0x1411306bf: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecd7 = t603;
    *(uint8_t*)0x7fff001fecd6 = t604;
    *(uint8_t*)0x7fff001fecd5 = t605;
    *(uint8_t*)0x7fff001fecd4 = t606;
    *(uint8_t*)0x7fff001fecd3 = t607;
    *(uint8_t*)0x7fff001fecd2 = t608;
    *(uint8_t*)0x7fff001fecd1 = t609;
    *(uint64_t*)0x7fff001fecd0 = v3822;

    // 0x1411306d6: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v3644;

    // 0x141130721: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t610;
    *(uint8_t*)0x7fff001fedb6 = t611;
    *(uint8_t*)0x7fff001fedb5 = t612;
    *(uint8_t*)0x7fff001fedb4 = t613;
    *(uint8_t*)0x7fff001fedb3 = t614;
    *(uint8_t*)0x7fff001fedb2 = t615;
    *(uint8_t*)0x7fff001fedb1 = t616;
    *(uint64_t*)0x7fff001fedb0 = v3943;

    // 0x141130732: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t617;
    *(uint8_t*)0x7fff001fee16 = t618;
    *(uint8_t*)0x7fff001fee15 = t619;
    *(uint8_t*)0x7fff001fee14 = t620;
    *(uint8_t*)0x7fff001fee13 = t621;
    *(uint8_t*)0x7fff001fee12 = t622;
    *(uint8_t*)0x7fff001fee11 = t623;
    *(uint64_t*)0x7fff001fee10 = v3970;

    // 0x141130740: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t624;
    *(uint8_t*)0x7fff001fee26 = t625;
    *(uint8_t*)0x7fff001fee25 = t626;
    *(uint8_t*)0x7fff001fee24 = t627;
    *(uint8_t*)0x7fff001fee23 = t628;
    *(uint8_t*)0x7fff001fee22 = t629;
    *(uint8_t*)0x7fff001fee21 = t630;
    *(uint64_t*)0x7fff001fee20 = v3994;

    // 0x141130744: and edx, 0x2cf342a
    *(bytes<0>*)<sym> = t631;

    // 0x141130750: cmp rax, rsi
    *(bytes<0>*)<sym> = t632;

    // 0x141130757: or r11d, edx
    *(bytes<0>*)<sym> = t633;

    // 0x14113075a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t634;

    // 0x14113075d: adc r9d, 0
    *(bytes<0>*)<sym> = t635;

    // 0x141130761: sub r9d, r11d
    *(bytes<0>*)<sym> = t636;

    // 0x141130764: add r9d, 0x1679a15
    *(bytes<0>*)<sym> = t637;

    // 0x141130795: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v3888;

    // 0x1411307a3: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3898;

    // 0x14113081b: cmp rdx, rcx
    *(bytes<0>*)<sym> = t638;

    // 0x141130825: cmp rdx, rax
    *(bytes<0>*)<sym> = t639;

    // 0x141130828: sbb r15d, 0
    *(bytes<0>*)<sym> = t640;

    // 0x141130871: mov edx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x141130873: and edx, 0x1376d8f
    *(bytes<0>*)<sym> = t642;

    // 0x141130894: cmp rax, r14
    *(bytes<0>*)<sym> = t643;

    // 0x14113089b: mov r11d, r14d
    *(bytes<0>*)<sym> = t644;

    // 0x14113089e: adc r11d, 0
    *(bytes<0>*)<sym> = t645;

    // 0x1411308a2: cmp rax, r8
    *(bytes<0>*)<sym> = t646;

    // 0x1411308a5: sbb r11d, edx
    *(bytes<0>*)<sym> = t647;

    // 0x1411308b2: mov qword ptr [rax + rbx], r9
    *(uint8_t*)0x7fff001fecd7 = t648;
    *(uint8_t*)0x7fff001fecd6 = t649;
    *(uint8_t*)0x7fff001fecd5 = t650;
    *(uint8_t*)0x7fff001fecd4 = t651;
    *(uint8_t*)0x7fff001fecd3 = t652;
    *(uint8_t*)0x7fff001fecd2 = t653;
    *(uint8_t*)0x7fff001fecd1 = t654;
    *(uint64_t*)0x7fff001fecd0 = v4094;

    // 0x1411308b6: add r11d, 0x29bb6c7
    *(bytes<0>*)<sym> = t655;

    // 0x1411308d1: mov qword ptr [rax + rdi], r15
    *(uint8_t*)0x7fff001fecd7 = t656;
    *(uint8_t*)0x7fff001fecd6 = t657;
    *(uint8_t*)0x7fff001fecd5 = t658;
    *(uint8_t*)0x7fff001fecd4 = t659;
    *(uint8_t*)0x7fff001fecd3 = t660;
    *(uint8_t*)0x7fff001fecd2 = t661;
    *(uint8_t*)0x7fff001fecd1 = t662;
    *(uint64_t*)0x7fff001fecd0 = v4314;

    // 0x1411308df: mov qword ptr [rax + rsi], r11
    *(uint8_t*)0x7fff001fecd7 = t663;
    *(uint8_t*)0x7fff001fecd6 = t664;
    *(uint8_t*)0x7fff001fecd5 = t665;
    *(uint8_t*)0x7fff001fecd4 = t666;
    *(uint8_t*)0x7fff001fecd3 = t667;
    *(uint8_t*)0x7fff001fecd2 = t668;
    *(uint8_t*)0x7fff001fecd1 = t669;
    *(uint64_t*)0x7fff001fecd0 = v4492;

    // 0x141130950: mov r8d, r15d
    *(bytes<0>*)<sym> = t670;

    // 0x141130953: and r8d, 0x21cf727
    *(bytes<0>*)<sym> = t671;

    // 0x14113095a: cmp rdi, rdx
    *(bytes<0>*)<sym> = t672;

    // 0x14113095d: mov ecx, r14d
    *(bytes<0>*)<sym> = t644;

    // 0x141130960: adc ecx, 0
    *(bytes<0>*)<sym> = t673;

    // 0x141130966: cmp rdi, rsi
    *(bytes<0>*)<sym> = t674;

    // 0x141130969: sbb ecx, r8d
    *(bytes<0>*)<sym> = t675;

    // 0x14113096c: add ecx, 0x30e7b93
    *(bytes<0>*)<sym> = t676;

    // 0x1411309c9: mov r8d, r15d
    *(bytes<0>*)<sym> = t670;

    // 0x1411309cc: and r8d, 0x26e35e
    *(bytes<0>*)<sym> = t677;

    // 0x1411309d9: cmp rsi, r9
    *(bytes<0>*)<sym> = t678;

    // 0x1411309e0: or r10d, r8d
    *(bytes<0>*)<sym> = t679;

    // 0x1411309e3: cmp r9, rdi
    *(bytes<0>*)<sym> = t680;

    // 0x1411309ea: mov edi, r11d
    *(bytes<0>*)<sym> = t681;

    // 0x1411309ed: adc edi, 0
    *(bytes<0>*)<sym> = t682;

    // 0x1411309fa: mov qword ptr [r8 + rax], rcx
    *(uint8_t*)0x7fff001fecd7 = t683;
    *(uint8_t*)0x7fff001fecd6 = t684;
    *(uint8_t*)0x7fff001fecd5 = t685;
    *(uint8_t*)0x7fff001fecd4 = t686;
    *(uint8_t*)0x7fff001fecd3 = t687;
    *(uint8_t*)0x7fff001fecd2 = t688;
    *(uint8_t*)0x7fff001fecd1 = t689;
    *(uint64_t*)0x7fff001fecd0 = v4695;

    // 0x1411309fe: sub edi, r10d
    *(bytes<0>*)<sym> = t690;

    // 0x141130a01: add edi, 0x21371af
    *(bytes<0>*)<sym> = t691;

    // 0x141130a18: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001fecd7 = t692;
    *(uint8_t*)0x7fff001fecd6 = t693;
    *(uint8_t*)0x7fff001fecd5 = t694;
    *(uint8_t*)0x7fff001fecd4 = t695;
    *(uint8_t*)0x7fff001fecd3 = t696;
    *(uint8_t*)0x7fff001fecd2 = t697;
    *(uint8_t*)0x7fff001fecd1 = t698;
    *(uint64_t*)0x7fff001fecd0 = v4896;

    // 0x141130a76: mov edx, r9d
    *(bytes<0>*)<sym> = t699;

    // 0x141130a79: and edx, 0x20a3596
    *(bytes<0>*)<sym> = t700;

    // 0x141130a84: cmp rcx, rsi
    *(bytes<0>*)<sym> = t701;

    // 0x141130a8b: or edi, edx
    *(bytes<0>*)<sym> = t702;

    // 0x141130a8d: cmp rsi, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t703;

    // 0x141130a91: mov edx, r11d
    *(bytes<0>*)<sym> = t681;

    // 0x141130a97: adc edx, 0
    *(bytes<0>*)<sym> = t704;

    // 0x141130a9a: sub edx, edi
    *(bytes<0>*)<sym> = t705;

    // 0x141130a9c: add edx, 0x3051acb
    *(bytes<0>*)<sym> = t706;

    // 0x141130af5: mov edi, r9d
    *(bytes<0>*)<sym> = t699;

    // 0x141130af8: and edi, 0x304d06e
    *(bytes<0>*)<sym> = t707;

    // 0x141130b04: cmp rsi, r8
    *(bytes<0>*)<sym> = t708;

    // 0x141130b15: mov qword ptr [r10 + rax], rdx
    *(uint8_t*)0x7fff001fecd7 = t709;
    *(uint8_t*)0x7fff001fecd6 = t710;
    *(uint8_t*)0x7fff001fecd5 = t711;
    *(uint8_t*)0x7fff001fecd4 = t712;
    *(uint8_t*)0x7fff001fecd3 = t713;
    *(uint8_t*)0x7fff001fecd2 = t714;
    *(uint8_t*)0x7fff001fecd1 = t715;
    *(uint64_t*)0x7fff001fecd0 = v5105;

    // 0x141130b19: or r9d, edi
    *(bytes<0>*)<sym> = t716;

    // 0x141130b26: cmp r8, rax
    *(bytes<0>*)<sym> = t717;

    // 0x141130b2c: mov eax, r10d
    *(bytes<0>*)<sym> = t718;

    // 0x141130b2f: adc eax, 0
    *(bytes<0>*)<sym> = t719;

    // 0x141130b32: sub eax, r9d
    *(bytes<0>*)<sym> = t720;

    // 0x141130b35: add eax, 0x1826837
    *(bytes<0>*)<sym> = t721;

    // 0x141130b4b: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fecd7 = t722;
    *(uint8_t*)0x7fff001fecd6 = t723;
    *(uint8_t*)0x7fff001fecd5 = t724;
    *(uint8_t*)0x7fff001fecd4 = t725;
    *(uint8_t*)0x7fff001fecd3 = t726;
    *(uint8_t*)0x7fff001fecd2 = t727;
    *(uint8_t*)0x7fff001fecd1 = t728;
    *(uint64_t*)0x7fff001fecd0 = v5312;

    // 0x141130b9d: and edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t729;

    // 0x141130bb7: cmp rsi, rdi
    *(bytes<0>*)<sym> = t730;

    // 0x141130bba: adc r8d, r10d
    *(bytes<0>*)<sym> = t731;

    // 0x141130bc0: cmp rsi, rcx
    *(bytes<0>*)<sym> = t732;

    // 0x141130bc3: sbb r8d, edx
    *(bytes<0>*)<sym> = t733;

    // 0x141130bd7: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fecd7 = t734;
    *(uint8_t*)0x7fff001fecd6 = t735;
    *(uint8_t*)0x7fff001fecd5 = t736;
    *(uint8_t*)0x7fff001fecd4 = t737;
    *(uint8_t*)0x7fff001fecd3 = t738;
    *(uint8_t*)0x7fff001fecd2 = t739;
    *(uint8_t*)0x7fff001fecd1 = t740;
    *(uint64_t*)0x7fff001fecd0 = v5504;

    // 0x141130c45: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x3b;
    *(uint8_t*)0x7fff001fedb2 = 0xa0;
    *(uint8_t*)0x7fff001fedb1 = 0xd3;
    *(uint64_t*)0x7fff001fedb0 = v5624;

    // 0x141130c8e: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x1a43733a;

    // 0x141130cc5: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fecd7 = t741;
    *(uint8_t*)0x7fff001fecd6 = t742;
    *(uint8_t*)0x7fff001fecd5 = t743;
    *(uint8_t*)0x7fff001fecd4 = t744;
    *(uint8_t*)0x7fff001fecd3 = t745;
    *(uint8_t*)0x7fff001fecd2 = t746;
    *(uint8_t*)0x7fff001fecd1 = t747;
    *(uint64_t*)0x7fff001fecd0 = v4601;

    // 0x141130d01: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fecd0 = v5845;

    // 0x141130d2c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5897;

    // 0x141130d94: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x9d;
    *(uint8_t*)0x7fff001fedd6 = 0x8e;
    *(uint8_t*)0x7fff001fedd5 = 0xc7;
    *(uint8_t*)0x7fff001fedd4 = 0xb5;
    *(uint8_t*)0x7fff001fedd3 = 0x1e;
    *(uint8_t*)0x7fff001fedd2 = 0x38;
    *(uint8_t*)0x7fff001fedd1 = 0x9e;
    *(uint64_t*)0x7fff001fedd0 = v4374;

    // 0x141130db9: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x2e;
    *(uint8_t*)0x7fff001fedc6 = 0xd1;
    *(uint8_t*)0x7fff001fedc5 = 0x2;
    *(uint8_t*)0x7fff001fedc4 = 0x5f;
    *(uint8_t*)0x7fff001fedc3 = 0xb2;
    *(uint8_t*)0x7fff001fedc2 = 0x4;
    *(uint8_t*)0x7fff001fedc1 = 0x76;
    *(uint64_t*)0x7fff001fedc0 = v6063;

    // 0x141130e4d: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141130e8d: cmp r9, r11
    *(bytes<0>*)<sym> = v6113;

    // 0x141130e94: cmp rcx, r11
    *(bytes<0>*)<sym> = v6179;

    // 0x141130ebe: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x3fec4445;

    // 0x141130ee3: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141130eed: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141130efc: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x7e5eb0c6;

    // 0x141130f21: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x3f;
    *(uint8_t*)0x7fff001fedbe = 0x2f;
    *(uint8_t*)0x7fff001fedbd = 0x58;
    *(uint8_t*)0x7fff001fedbc = 0x63;
    *(uint8_t*)0x7fff001fedbb = 0x3f;
    *(uint8_t*)0x7fff001fedba = 0xec;
    *(uint8_t*)0x7fff001fedb9 = 0x44;
    *(uint64_t*)0x7fff001fedb8 = v6606;

    // 0x141130fc8: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x3f;
    *(uint8_t*)0x7fff001fed26 = 0x2f;
    *(uint8_t*)0x7fff001fed25 = 0x58;
    *(uint8_t*)0x7fff001fed24 = 0x63;
    *(uint8_t*)0x7fff001fed23 = 0x3f;
    *(uint8_t*)0x7fff001fed22 = 0xec;
    *(uint8_t*)0x7fff001fed21 = 0x44;
    *(uint64_t*)0x7fff001fed20 = v6795;

    // 0x1411310ce: cmp r8, rcx
    *(bytes<0>*)<sym> = t748;

    // 0x14113110e: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x7fff001fecd7 = t749;
    *(uint8_t*)0x7fff001fecd6 = t750;
    *(uint8_t*)0x7fff001fecd5 = t751;
    *(uint8_t*)0x7fff001fecd4 = t752;
    *(uint8_t*)0x7fff001fecd3 = t753;
    *(uint8_t*)0x7fff001fecd2 = t754;
    *(uint8_t*)0x7fff001fecd1 = t755;
    *(uint64_t*)0x7fff001fecd0 = v7124;

    // 0x141131112: and r9d, esi
    *(bytes<0>*)<sym> = t756;

    // 0x141131118: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t757;
    *(uint8_t*)0x7fff001fee1e = t758;
    *(uint8_t*)0x7fff001fee1d = t759;
    *(uint8_t*)0x7fff001fee1c = t760;
    *(uint8_t*)0x7fff001fee1b = t761;
    *(uint8_t*)0x7fff001fee1a = t762;
    *(uint8_t*)0x7fff001fee19 = t763;
    *(uint64_t*)0x7fff001fee18 = v7180;

    // 0x1411311a9: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0xe8;

    // 0x1411311b6: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7368;

    // 0x141131213: cmp r9, rcx
    *(bytes<0>*)<sym> = t764;

    // 0x14113121d: movzx edi, dil
    *(bytes<0>*)<sym> = t765;
    *(bytes<0>*)<sym> = t766;

    // 0x141131246: and ebx, edi
    *(bytes<0>*)<sym> = t767;

    // 0x141131248: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t768;
    *(uint8_t*)0x7fff001fedde = t769;
    *(uint8_t*)0x7fff001feddd = t770;
    *(uint8_t*)0x7fff001feddc = t771;
    *(uint8_t*)0x7fff001feddb = t772;
    *(uint8_t*)0x7fff001fedda = t773;
    *(uint8_t*)0x7fff001fedd9 = t774;
    *(uint64_t*)0x7fff001fedd8 = v7542;

    // 0x141131256: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t775;
    *(uint8_t*)0x7fff001fedce = t776;
    *(uint8_t*)0x7fff001fedcd = t777;
    *(uint8_t*)0x7fff001fedcc = t778;
    *(uint8_t*)0x7fff001fedcb = t779;
    *(uint8_t*)0x7fff001fedca = t780;
    *(uint8_t*)0x7fff001fedc9 = t781;
    *(uint64_t*)0x7fff001fedc8 = v7571;

    // 0x14113130b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x1f;
    *(uint8_t*)0x7fff001fed46 = 0x68;
    *(uint8_t*)0x7fff001fed45 = 0x14;
    *(uint8_t*)0x7fff001fed44 = 0x37;
    *(uint8_t*)0x7fff001fed43 = 0x36;
    *(uint8_t*)0x7fff001fed42 = 0xa4;
    *(uint8_t*)0x7fff001fed41 = 0x2a;
    *(uint64_t*)0x7fff001fed40 = v7782;

    // 0x14113132c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x89;
    *(uint8_t*)0x7fff001fed3e = 0x21;
    *(uint8_t*)0x7fff001fed3d = 0xfd;
    *(uint8_t*)0x7fff001fed3c = 0x12;
    *(uint8_t*)0x7fff001fed3b = 0xfa;
    *(uint8_t*)0x7fff001fed3a = 0x5;
    *(uint8_t*)0x7fff001fed39 = 0x88;
    *(uint64_t*)0x7fff001fed38 = v7822;

    // 0x141131372: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x9a;
    *(uint8_t*)0x7fff001fed4e = 0xb;
    *(uint8_t*)0x7fff001fed4d = 0x5f;
    *(uint8_t*)0x7fff001fed4c = 0x11;
    *(uint8_t*)0x7fff001fed4b = 0x92;
    *(uint8_t*)0x7fff001fed4a = 0x4;
    *(uint8_t*)0x7fff001fed49 = 0x2b;
    *(uint64_t*)0x7fff001fed48 = v7902;

    // 0x141131394: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7945;

    // 0x1411313b2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7982;

    // 0x1411313e5: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x42;
    *(uint8_t*)0x7fff001fed2e = 0xd5;
    *(uint8_t*)0x7fff001fed2d = 0xb2;
    *(uint8_t*)0x7fff001fed2c = 0x70;
    *(uint8_t*)0x7fff001fed2b = 0x63;
    *(uint8_t*)0x7fff001fed2a = 0xaa;
    *(uint8_t*)0x7fff001fed29 = 0x59;
    *(uint64_t*)0x7fff001fed28 = v8053;

    // 0x141131482: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8238;

    // 0x141131497: cmp rbx, rcx
    *(bytes<0>*)<sym> = t782;

    // 0x1411314d7: cmp rbx, rcx
    *(bytes<0>*)<sym> = t783;

    // 0x1411314de: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = t784;
    *(uint8_t*)0x7fff001fee2e = t784;

    // 0x14113151b: cmp r14, rcx
    *(bytes<0>*)<sym> = t785;

    // 0x141131521: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t786;
    *(uint8_t*)0x7fff001fee2f = t786;

    // 0x14113158a: movzx eax, r8b
    *(bytes<0>*)<sym> = t787;
    *(bytes<0>*)<sym> = t788;

    // 0x14113159b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t789;
    *(uint8_t*)0x7fff001fedfe = t790;
    *(uint8_t*)0x7fff001fedfd = t791;
    *(uint8_t*)0x7fff001fedfc = t792;
    *(uint8_t*)0x7fff001fedfb = t793;
    *(uint8_t*)0x7fff001fedfa = t794;
    *(uint8_t*)0x7fff001fedf9 = t795;
    *(uint64_t*)0x7fff001fedf8 = v8581;

    // 0x1411315fc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t796;
    *(uint8_t*)0x7fff001fed36 = t797;
    *(uint8_t*)0x7fff001fed35 = t798;
    *(uint8_t*)0x7fff001fed34 = t799;
    *(uint8_t*)0x7fff001fed33 = t800;
    *(uint8_t*)0x7fff001fed32 = t801;
    *(uint8_t*)0x7fff001fed31 = t802;
    *(uint64_t*)0x7fff001fed30 = v8689;

    // 0x141131652: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8579;

    // 0x141131660: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t803;
    *(uint8_t*)0x7fff001feda6 = t804;
    *(uint8_t*)0x7fff001feda5 = t805;
    *(uint8_t*)0x7fff001feda4 = t806;
    *(uint8_t*)0x7fff001feda3 = t807;
    *(uint8_t*)0x7fff001feda2 = t808;
    *(uint8_t*)0x7fff001feda1 = t809;
    *(uint64_t*)0x7fff001feda0 = v8851;

    // 0x141131691: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8909;

    // 0x1411316a1: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t810;
    *(uint8_t*)0x7fff001fed66 = t811;
    *(uint8_t*)0x7fff001fed65 = t812;
    *(uint8_t*)0x7fff001fed64 = t813;
    *(uint8_t*)0x7fff001fed63 = t814;
    *(uint8_t*)0x7fff001fed62 = t815;
    *(uint8_t*)0x7fff001fed61 = t816;
    *(uint64_t*)0x7fff001fed60 = v8941;

    // 0x1411316ab: and esi, r15d
    *(bytes<0>*)<sym> = t817;

    // 0x1411316ae: and esi, 1
    *(bytes<0>*)<sym> = t818;

    // 0x1411316b4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t819;
    *(uint8_t*)0x7fff001fedae = t820;
    *(uint8_t*)0x7fff001fedad = t821;
    *(uint8_t*)0x7fff001fedac = t822;
    *(uint8_t*)0x7fff001fedab = t823;
    *(uint8_t*)0x7fff001fedaa = t824;
    *(uint8_t*)0x7fff001feda9 = t825;
    *(uint64_t*)0x7fff001feda8 = v8977;

    // 0x1411316c2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t826;
    *(uint8_t*)0x7fff001fed9e = t827;
    *(uint8_t*)0x7fff001fed9d = t828;
    *(uint8_t*)0x7fff001fed9c = t829;
    *(uint8_t*)0x7fff001fed9b = t830;
    *(uint8_t*)0x7fff001fed9a = t831;
    *(uint8_t*)0x7fff001fed99 = t832;
    *(uint64_t*)0x7fff001fed98 = v8999;

    // 0x141131722: movzx edx, dl
    *(bytes<0>*)<sym> = t833;
    *(bytes<0>*)<sym> = t834;

    // 0x141131725: or edx, r12d
    *(bytes<0>*)<sym> = t835;

    // 0x141131779: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x3f;
    *(uint8_t*)0x7fff001ff00e = 0x2f;
    *(uint8_t*)0x7fff001ff00d = 0x58;
    *(uint8_t*)0x7fff001ff00c = 0x63;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0xec;
    *(uint8_t*)0x7fff001ff009 = 0x44;
    *(uint64_t*)0x7fff001ff008 = v9204;

    // 0x14113178a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9219;

    // 0x14113179b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9240;

    // 0x1411317ab: or eax, ecx
    *(bytes<0>*)<sym> = t836;

    // 0x1411317ad: lea edi, [r10 + rcx]
    *(bytes<0>*)<sym> = t837;

    // 0x1411317b6: sub edi, eax
    *(bytes<0>*)<sym> = t838;

    // 0x1411317c1: and esi, ecx
    *(bytes<0>*)<sym> = t839;

    // 0x1411317c3: and edi, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x1411317e5: lea r9d, [r8 + rdx]
    *(bytes<0>*)<sym> = t841;

    // 0x1411317e9: or r8d, edx
    *(bytes<0>*)<sym> = t842;

    // 0x1411317ee: cmp eax, esi
    *(bytes<0>*)<sym> = t843;

    // 0x1411317f6: cmp edi, esi
    *(bytes<0>*)<sym> = t844;

    // 0x1411317fc: add r9d, ebx
    *(bytes<0>*)<sym> = t845;

    // 0x141131802: and r11d, r14d
    *(bytes<0>*)<sym> = t846;

    // 0x141131805: sub r9d, r8d
    *(bytes<0>*)<sym> = t847;

    // 0x141131808: sub r9d, r12d
    *(bytes<0>*)<sym> = t848;

    // 0x14113180b: and r14d, r9d
    *(bytes<0>*)<sym> = t849;

    // 0x141131826: or r15d, r9d
    *(bytes<0>*)<sym> = t850;

    // 0x14113183d: cmp r10d, r11d
    *(bytes<0>*)<sym> = t851;

    // 0x141131843: add edx, ebx
    *(bytes<0>*)<sym> = t852;

    // 0x141131848: test edx, 0xffffff
    *(bytes<0>*)<sym> = t853;

    // 0x141131852: and r10d, ebx
    *(bytes<0>*)<sym> = t854;

    // 0x141131855: or r10d, ecx
    *(bytes<0>*)<sym> = t855;

    // 0x14113185a: cmp r14d, r11d
    *(bytes<0>*)<sym> = t856;

    // 0x141131868: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t857;
    *(uint8_t*)0x7fff001fee46 = t858;
    *(uint8_t*)0x7fff001fee45 = t859;
    *(uint8_t*)0x7fff001fee44 = t860;
    *(uint8_t*)0x7fff001fee43 = t861;
    *(uint8_t*)0x7fff001fee42 = t862;
    *(uint8_t*)0x7fff001fee41 = t863;
    *(uint64_t*)0x7fff001fee40 = v9575;

    // 0x141131872: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t864;
    *(uint8_t*)0x7fff001fee4e = t865;
    *(uint8_t*)0x7fff001fee4d = t866;
    *(uint8_t*)0x7fff001fee4c = t867;
    *(uint8_t*)0x7fff001fee4b = t868;
    *(uint8_t*)0x7fff001fee4a = t869;
    *(uint8_t*)0x7fff001fee49 = t870;
    *(uint64_t*)0x7fff001fee48 = v9588;

    // 0x14113187d: mov qword ptr [r14 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t871;
    *(uint8_t*)0x7fff001fee76 = t872;
    *(uint8_t*)0x7fff001fee75 = t873;
    *(uint8_t*)0x7fff001fee74 = t874;
    *(uint8_t*)0x7fff001fee73 = t875;
    *(uint8_t*)0x7fff001fee72 = t876;
    *(uint8_t*)0x7fff001fee71 = t877;
    *(uint64_t*)0x7fff001fee70 = v9601;

    // 0x141131881: mov qword ptr [r14 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t878;
    *(uint8_t*)0x7fff001feece = t879;
    *(uint8_t*)0x7fff001feecd = t880;
    *(uint8_t*)0x7fff001feecc = t881;
    *(uint8_t*)0x7fff001feecb = t882;
    *(uint8_t*)0x7fff001feeca = t883;
    *(uint8_t*)0x7fff001feec9 = t884;
    *(uint64_t*)0x7fff001feec8 = v9034;

    // 0x14113188c: mov qword ptr [r14 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v9625;

    // 0x141131897: mov qword ptr [r14 + 0xd8], rdx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v9638;

    // 0x1411318a1: add r8d, r12d
    *(bytes<0>*)<sym> = t885;

    // 0x1411318a4: neg r8d
    *(bytes<0>*)<sym> = t886;

    // 0x1411318a9: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t887;

    // 0x1411318b3: and edx, r12d
    *(bytes<0>*)<sym> = t888;

    // 0x1411318b6: or edx, ecx
    *(bytes<0>*)<sym> = t889;

    // 0x1411318b8: add edx, r15d
    *(bytes<0>*)<sym> = t890;

    // 0x1411318bb: imul edx, esi
    *(bytes<0>*)<sym> = t891;

    // 0x1411318be: add eax, r9d
    *(bytes<0>*)<sym> = t892;

    // 0x1411318c1: add eax, r10d
    *(bytes<0>*)<sym> = t893;

    // 0x1411318c4: add eax, edx
    *(bytes<0>*)<sym> = t894;

    // 0x14113192b: or esi, r9d
    *(bytes<0>*)<sym> = t895;

    // 0x14113192e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t896;

    // 0x141131931: adc r10d, r9d
    *(bytes<0>*)<sym> = t897;

    // 0x141131937: cmp rdx, rax
    *(bytes<0>*)<sym> = t898;

    // 0x14113193a: sbb r10d, esi
    *(bytes<0>*)<sym> = t899;

    // 0x141131970: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t900;
    *(uint8_t*)0x7fff001fef2e = t901;
    *(uint8_t*)0x7fff001fef2d = t902;
    *(uint8_t*)0x7fff001fef2c = t903;
    *(uint8_t*)0x7fff001fef2b = t904;
    *(uint8_t*)0x7fff001fef2a = t905;
    *(uint8_t*)0x7fff001fef29 = t906;
    *(uint64_t*)0x7fff001fef28 = v9961;

    // 0x141131a37: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t907;
    *(uint8_t*)0x7fff001fef36 = t908;
    *(uint8_t*)0x7fff001fef35 = t909;
    *(uint8_t*)0x7fff001fef34 = t910;
    *(uint8_t*)0x7fff001fef33 = t911;
    *(uint8_t*)0x7fff001fef32 = t912;
    *(uint8_t*)0x7fff001fef31 = t913;
    *(uint64_t*)0x7fff001fef30 = v10156;

    // 0x141131ad3: mov qword ptr [r14 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t914;
    *(uint8_t*)0x7fff001fef46 = t915;
    *(uint8_t*)0x7fff001fef45 = t916;
    *(uint8_t*)0x7fff001fef44 = t917;
    *(uint8_t*)0x7fff001fef43 = t918;
    *(uint8_t*)0x7fff001fef42 = t919;
    *(uint8_t*)0x7fff001fef41 = t920;
    *(uint64_t*)0x7fff001fef40 = v10320;

    // 0x141131af6: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t921;
    *(uint8_t*)0x7fff001fefb6 = t922;
    *(uint8_t*)0x7fff001fefb5 = t923;
    *(uint8_t*)0x7fff001fefb4 = t924;
    *(uint8_t*)0x7fff001fefb3 = t925;
    *(uint8_t*)0x7fff001fefb2 = t926;
    *(uint8_t*)0x7fff001fefb1 = t927;
    *(uint64_t*)0x7fff001fefb0 = v10355;

    // 0x141131b4d: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t928;
    *(uint8_t*)0x7fff001fefde = t929;
    *(uint8_t*)0x7fff001fefdd = t930;
    *(uint8_t*)0x7fff001fefdc = t931;
    *(uint8_t*)0x7fff001fefdb = t932;
    *(uint8_t*)0x7fff001fefda = t933;
    *(uint8_t*)0x7fff001fefd9 = t934;
    *(uint64_t*)0x7fff001fefd8 = v10450;

    // 0x1403fdb44: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x1403fdb49;

    // 0x1403fdb51: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x1403fdb55;

    // 0x3f2f58633fec4445: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t935;
    *(uint8_t*)0x3f2f58633fec4445 = t935;

    // 0x3f2f58633fec4447: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t936;
    *(uint8_t*)0x3f2f58633fec4445 = t936;

    // 0x3f2f58633fec4449: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t937;
    *(uint8_t*)0x3f2f58633fec4445 = t937;

    // 0x3f2f58633fec444b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t938;
    *(uint8_t*)0x3f2f58633fec4445 = t938;

    // 0x3f2f58633fec444d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t939;
    *(uint8_t*)0x3f2f58633fec4445 = t939;

    // 0x3f2f58633fec444f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t940;
    *(uint8_t*)0x3f2f58633fec4445 = t940;

    // 0x3f2f58633fec4451: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t941;
    *(uint8_t*)0x3f2f58633fec4445 = t941;

    // 0x3f2f58633fec4453: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t942;
    *(uint8_t*)0x3f2f58633fec4445 = t942;

    // 0x3f2f58633fec4455: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t943;
    *(uint8_t*)0x3f2f58633fec4445 = t943;

    // 0x3f2f58633fec4457: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t944;
    *(uint8_t*)0x3f2f58633fec4445 = t944;

    // 0x3f2f58633fec4459: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t945;
    *(uint8_t*)0x3f2f58633fec4445 = t945;

    // 0x3f2f58633fec445b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t946;
    *(uint8_t*)0x3f2f58633fec4445 = t946;

    // 0x3f2f58633fec445d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t947;
    *(uint8_t*)0x3f2f58633fec4445 = t947;

    // 0x3f2f58633fec445f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t948;
    *(uint8_t*)0x3f2f58633fec4445 = t948;

    // 0x3f2f58633fec4461: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t949;
    *(uint8_t*)0x3f2f58633fec4445 = t949;

    // 0x3f2f58633fec4463: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t950;
    *(uint8_t*)0x3f2f58633fec4445 = t950;

    // 0x3f2f58633fec4465: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t951;
    *(uint8_t*)0x3f2f58633fec4445 = t951;

    // 0x3f2f58633fec4467: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t952;
    *(uint8_t*)0x3f2f58633fec4445 = t952;

    // 0x3f2f58633fec4469: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t953;
    *(uint8_t*)0x3f2f58633fec4445 = t953;

    // 0x3f2f58633fec446b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t954;
    *(uint8_t*)0x3f2f58633fec4445 = t954;

    // 0x3f2f58633fec446d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t955;
    *(uint8_t*)0x3f2f58633fec4445 = t955;

    // 0x3f2f58633fec446f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t956;
    *(uint8_t*)0x3f2f58633fec4445 = t956;

    // 0x3f2f58633fec4471: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t957;
    *(uint8_t*)0x3f2f58633fec4445 = t957;

    // 0x3f2f58633fec4473: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t958;
    *(uint8_t*)0x3f2f58633fec4445 = t958;

    // 0x3f2f58633fec4475: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t959;
    *(uint8_t*)0x3f2f58633fec4445 = t959;

    // 0x3f2f58633fec4477: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t960;
    *(uint8_t*)0x3f2f58633fec4445 = t960;

    // 0x3f2f58633fec4479: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t961;
    *(uint8_t*)0x3f2f58633fec4445 = t961;

    // 0x3f2f58633fec447b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t962;
    *(uint8_t*)0x3f2f58633fec4445 = t962;

    // 0x3f2f58633fec447d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t963;
    *(uint8_t*)0x3f2f58633fec4445 = t963;

    // 0x3f2f58633fec447f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t964;
    *(uint8_t*)0x3f2f58633fec4445 = t964;

    // 0x3f2f58633fec4481: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t965;
    *(uint8_t*)0x3f2f58633fec4445 = t965;

    // 0x3f2f58633fec4483: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t966;
    *(uint8_t*)0x3f2f58633fec4445 = t966;

    // 0x3f2f58633fec4485: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t967;
    *(uint8_t*)0x3f2f58633fec4445 = t967;

    // 0x3f2f58633fec4487: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t968;
    *(uint8_t*)0x3f2f58633fec4445 = t968;

    // 0x3f2f58633fec4489: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t969;
    *(uint8_t*)0x3f2f58633fec4445 = t969;

    // 0x3f2f58633fec448b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t970;
    *(uint8_t*)0x3f2f58633fec4445 = t970;

    // 0x3f2f58633fec448d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t971;
    *(uint8_t*)0x3f2f58633fec4445 = t971;

    // 0x3f2f58633fec448f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t972;
    *(uint8_t*)0x3f2f58633fec4445 = t972;

    // 0x3f2f58633fec4491: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t973;
    *(uint8_t*)0x3f2f58633fec4445 = t973;

    // 0x3f2f58633fec4493: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t974;
    *(uint8_t*)0x3f2f58633fec4445 = t974;

    // 0x3f2f58633fec4495: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t975;
    *(uint8_t*)0x3f2f58633fec4445 = t975;
```

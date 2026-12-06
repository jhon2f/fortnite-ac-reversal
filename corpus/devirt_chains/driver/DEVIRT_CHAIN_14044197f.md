# Devirtualized pseudocode — chain driver_14044197f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044197f` |
| seed | `0xac81d7c559bbf806` |
| insns_emulated | `4000` |
| expected_insns | `1413` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1307 |
| raw mem_writes | 6663 |
| stmts after lifting | 7970 |
| constant-only writes before fold | 6737 |
| constant-only writes after fold  | 6737 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 5976 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff02c
   rcx = 0x0
   rdx = 0x7fff001ff040
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13bc
```

## CSE common sub-expressions

```
    t1 = (v3798 * v3145)
    t2 = zext<?>(v3804)
    t3 = zext<?>(v3807)
    t4 = zext<?>(v3822)
    t5 = zext<?>(v3827)
    t6 = (v3835 >> 0x18)
    t7 = (v3844 >> 0x18)
    t8 = zext<?>(v3866)
    t9 = zext<?>(v3869)
   t10 = concat(0x0, (((~(v3895) & ~(v3899)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3903)
   t12 = zext<?>(v3923)
   t13 = (v3924 << 0x18)
   t14 = (v3828 | v3928)
   t15 = zext<?>(v3944)
   t16 = (v3740 >> 0x30)
   t17 = (v3959 >> 0x30)
   t18 = zext<?>(v3979)
   t19 = concat(0x0, (((~(v3997) & ~(v4001)) == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, ((v4017 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v4021)
   t22 = zext<?>(v4029)
   t23 = zext<?>(v4037)
   t24 = (v4038 << 0x30)
   t25 = (v3935 & v4053)
   t26 = (v4055 | v4046)
   t27 = (v4071 - v4062)
   t28 = zext<?>(v4085)
   t29 = (v4106 - v4108)
   t30 = (v4110 + v4097)
   t31 = (v4126 - v4108)
   t32 = (v4152 + v4144)
   t33 = zext<?>(v4478)
   t34 = zext<?>(v4483)
   t35 = concat(0x0, (((~(v4522) & ~(v4526)) == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v4530)
   t37 = zext<?>(v4539)
   t38 = (v4540 << 0x18)
   t39 = (v4484 | v4550)
   t40 = zext<?>(v4573)
   t41 = zext<?>(v4582)
   t42 = concat(0x0, (((~(v4599) & ~(v4603)) == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, ((v4619 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4623)
   t45 = zext<?>(v4631)
   t46 = zext<?>(v4639)
   t47 = (v4557 & v4648)
   t48 = (v4640 << 0x30)
   t49 = (v4650 - v4664)
   t50 = (v4666 + v4657)
   t51 = zext<?>(v4749)
   t52 = zext<?>(v4754)
   t53 = zext<?>(v4759)
   t54 = zext<?>(v4762)
   t55 = zext<?>(v4773)
   t56 = zext<?>(v4783)
   t57 = zext<?>(v4791)
   t58 = zext<?>(v4799)
   t59 = zext<?>(v4809)
   t60 = zext<?>(v4817)
   t61 = zext<?>(v4826)
   t62 = zext<?>(v4829)
   t63 = zext<?>(v4832)
   t64 = zext<?>(v4853)
   t65 = zext<?>(v4864)
   t66 = zext<?>(v4874)
   t67 = zext<?>(v4885)
   t68 = zext<?>(v4896)
   t69 = zext<?>(v4913)
   t70 = zext<?>(v4921)
   t71 = zext<?>(v4929)
   t72 = zext<?>(v4941)
   t73 = zext<?>(v4949)
   t74 = zext<?>(v4959)
   t75 = zext<?>(v4967)
   t76 = zext<?>(v4975)
   t77 = zext<?>(v5008)
   t78 = zext<?>(v5018)
   t79 = zext<?>(v5028)
   t80 = zext<?>(v5036)
   t81 = concat(extract<63:16>(v4950), (extract<15:0>(v4949) + zext<?>(v5046)))
   t82 = zext<?>(v5060)
   t83 = concat(extract<63:16>(v5061), ((extract<15:0>(v5060) + extract<15:0>(v5008)) + zext<?>(v5070)))
   t84 = zext<?>(v5084)
   t85 = zext<?>(v5093)
   t86 = zext<?>(v5101)
   t87 = zext<?>(v5133)
   t88 = (v6474 * v3145)
   t89 = (v6482 ^ v6480)
   t90 = (v6486 * v6480)
   t91 = (v6497 >> 0x3c)
   t92 = (v6534 >> 0x3e)
   t93 = zext<?>(v6545)
   t94 = (v6538 >> (zext<64>(extract<7:0>(v6499)) & 0x3f))
   t95 = (v6548 ^ v6493)
   t96 = (v6555 * v6480)
   t97 = (v6568 ^ v6566)
   t98 = (v6570 * v6566)
   t99 = (v6581 >> 0x3c)
  t100 = (v6590 >> 0x3e)
  t101 = zext<?>(v6601)
  t102 = (v6594 >> (zext<64>(extract<7:0>(v6583)) & 0x3f))
  t103 = (v6604 ^ v6577)
  t104 = (v6611 * v6566)
  t105 = (v6562 ^ v6618)
  t106 = (v6678 ^ v6671)
  t107 = concat(0x0, ((v6692 == 0) ? 0x1 : 0x0))
  t108 = (v6709 ^ v6707)
  t109 = (v6724 * v6707)
  t110 = (v6735 >> 0x3c)
  t111 = (v6744 >> 0x3e)
  t112 = zext<?>(v6755)
  t113 = (v6748 >> (zext<64>(extract<7:0>(v6737)) & 0x3f))
  t114 = (v6758 ^ v6731)
  t115 = (v6765 * v6707)
  t116 = (v6772 ^ v6618)
  t117 = (v6783 ^ v6776)
  t118 = concat(0x0, ((v6797 == 0) ? 0x1 : 0x0))
  t119 = (v6792 | v6687)
  t120 = concat(extract<63:8>(v6776), ((v6817 == 1) ? 0x1 : 0x0))
  t121 = (v6823 ^ v6821)
  t122 = (v6825 * v6821)
  t123 = (v6836 >> 0x3c)
  t124 = (v6845 >> 0x3e)
  t125 = zext<?>(v6856)
  t126 = (v6849 >> (zext<64>(extract<7:0>(v6838)) & 0x3f))
  t127 = (v6859 ^ v6832)
  t128 = (v6866 * v6821)
  t129 = (v6873 ^ v6618)
  t130 = concat(extract<63:8>(v6838), 0x4)
  t131 = concat(0x0, ((v6899 == 0) ? 0x1 : 0x0))
  t132 = concat(0x8ab1251113b933, ((v6899 == 1) ? 0x1 : 0x0))
  t133 = (v7353 ^ v7351)
  t134 = (v7355 * v7351)
  t135 = (v7366 >> 0x3c)
  t136 = (v7375 >> 0x3e)
  t137 = zext<?>(v7386)
  t138 = (v7379 >> (zext<64>(extract<7:0>(v7368)) & 0x3f))
  t139 = (v7389 ^ v7362)
  t140 = (v7396 * v7351)
  t141 = (v7403 ^ v6618)
  t142 = (v7447 + v7439)
  t143 = (v7461 ^ v7457)
  t144 = (v7463 * v7457)
  t145 = (v7474 >> 0x3c)
  t146 = (v7483 >> 0x14)
  t147 = zext<?>(v7496)
  t148 = (v7489 >> (zext<64>(extract<7:0>(v7476)) & 0x3f))
  t149 = (v7499 ^ v7470)
  t150 = (v7506 * v7457)
  t151 = (v7519 ^ v7517)
  t152 = (v7521 * v7517)
  t153 = (v7532 >> 0x3c)
  t154 = (v7541 >> 0x14)
  t155 = zext<?>(v7552)
  t156 = (v7545 >> (zext<64>(extract<7:0>(v7534)) & 0x3f))
  t157 = (v7555 ^ v7528)
  t158 = (v7562 * v7517)
  t159 = (v7569 ^ v7513)
  t160 = concat(0x0, ((v7655 == 1) ? 0x1 : 0x0))
  t161 = (v7661 ^ v7659)
  t162 = (v7663 * v7659)
  t163 = (v7674 >> 0x3c)
  t164 = (v7683 >> 0x14)
  t165 = zext<?>(v7694)
  t166 = (v7687 >> (zext<64>(extract<7:0>(v7676)) & 0x3f))
  t167 = (v7697 ^ v7670)
  t168 = (v7711 * v7659)
  t169 = (v7718 ^ v7513)
  t170 = concat(0x0, ((v7744 == 1) ? 0x1 : 0x0))
  t171 = (v7750 ^ v7748)
  t172 = (v7752 * v7748)
  t173 = (v7763 >> 0x3c)
  t174 = (v7772 >> 0x14)
  t175 = zext<?>(v7783)
  t176 = (v7776 >> (zext<64>(extract<7:0>(v7765)) & 0x3f))
  t177 = (v7786 ^ v7759)
  t178 = (v7793 * v7748)
  t179 = (v7800 ^ v7513)
  t180 = concat(0x0, ((v7819 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v7825)
  t182 = (v7459 ^ v7853)
  t183 = (v7855 * v7853)
  t184 = (v7866 >> 0x3c)
  t185 = (v7875 >> 0x14)
  t186 = zext<?>(v7886)
  t187 = (v7879 >> (zext<64>(extract<7:0>(v7868)) & 0x3f))
  t188 = (v7889 ^ v7862)
  t189 = (v7896 * v7853)
  t190 = (v7903 ^ v7513)
  t191 = (v7946 + v7938)
  t192 = (v7995 - v7997)
  t193 = zext<?>(v8043)
  t194 = zext<?>(v8053)
  t195 = zext<?>(v8061)
  t196 = (v8075 ^ v8071)
  t197 = (v8077 * v8071)
  t198 = (v8088 >> 0x3c)
  t199 = (v8097 >> 0x3e)
  t200 = zext<?>(v8110)
  t201 = (v8103 >> (zext<64>(extract<7:0>(v8090)) & 0x3f))
  t202 = (v8120 * v8069)
  t203 = (v8073 ^ v8126)
  t204 = (v8128 * v8126)
  t205 = (v8139 >> 0x3c)
  t206 = (v8148 >> 0x3e)
  t207 = zext<?>(v8159)
  t208 = (v8152 >> (zext<64>(extract<7:0>(v8141)) & 0x3f))
  t209 = (v8113 ^ v8084)
  t210 = (v8169 * v8071)
  t211 = (v8162 ^ v8135)
  t212 = (v8180 * v8126)
  t213 = (v8187 ^ v8176)
  t214 = (v8198 ^ v8191)
  t215 = (v8200 + v8207)
  t216 = (v8217 * v8209)
  t217 = (v8122 - v8031)
  t218 = (v8219 - v8031)
  t219 = (v8253 + v8245)
  t220 = (v8282 - v8031)
  t221 = (v8310 + v8302)
  t222 = (v8320 - v8031)
  t223 = (v8424 + v8426)
  t224 = (v8428 + v8416)
  t225 = (v8557 - v8559)
  t226 = (v8674 + (v3158 + v3762))
  t227 = (v8961 | v6694)
  t228 = (v8963 | v8972)
  t229 = (v8979 | v6799)
  t230 = (v9011 * v8993)
  t231 = (v9017 + v9013)
  t232 = concat(extract<63:8>(v9013), 0x1)
  t233 = concat(extract<63:8>(v9115), 0x1)
  t234 = (v9190 - v9192)
  t235 = (v9208 - v9206)
  t236 = (v9272 * v8993)
  t237 = (v9278 + v9274)
  t238 = (v9363 ^ v9206)
  t239 = (v9371 + v9390)
  t240 = (v9188 + v9380)
  t241 = (v9426 + v9418)
  t242 = (v9390 + v6484)
  t243 = (v9709 - v9701)
  t244 = (v9719 + v9711)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2403)
  t309 = extract<55:48>(v2403)
  t310 = extract<47:40>(v2403)
  t311 = extract<39:32>(v2403)
  t312 = extract<31:24>(v2403)
  t313 = extract<23:16>(v2403)
  t314 = extract<15:8>(v2403)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v2985)
  t330 = extract<55:48>(v2985)
  t331 = extract<47:40>(v2985)
  t332 = extract<39:32>(v2985)
  t333 = extract<31:24>(v2985)
  t334 = extract<23:16>(v2985)
  t335 = extract<15:8>(v2985)
  t336 = extract<63:56>(v3002)
  t337 = extract<55:48>(v3002)
  t338 = extract<47:40>(v3002)
  t339 = extract<39:32>(v3002)
  t340 = extract<31:24>(v3002)
  t341 = extract<23:16>(v3002)
  t342 = extract<15:8>(v3002)
  t343 = extract<63:56>(v3015)
  t344 = extract<55:48>(v3015)
  t345 = extract<47:40>(v3015)
  t346 = extract<39:32>(v3015)
  t347 = extract<31:24>(v3015)
  t348 = extract<23:16>(v3015)
  t349 = extract<15:8>(v3015)
  t350 = extract<63:56>(v3028)
  t351 = extract<55:48>(v3028)
  t352 = extract<47:40>(v3028)
  t353 = extract<39:32>(v3028)
  t354 = extract<31:24>(v3028)
  t355 = extract<23:16>(v3028)
  t356 = extract<15:8>(v3028)
  t357 = extract<63:56>(v3067)
  t358 = extract<55:48>(v3067)
  t359 = extract<47:40>(v3067)
  t360 = extract<39:32>(v3067)
  t361 = extract<31:24>(v3067)
  t362 = extract<23:16>(v3067)
  t363 = extract<15:8>(v3067)
  t364 = extract<63:56>(v3093)
  t365 = extract<55:48>(v3093)
  t366 = extract<47:40>(v3093)
  t367 = extract<39:32>(v3093)
  t368 = extract<31:24>(v3093)
  t369 = extract<23:16>(v3093)
  t370 = extract<15:8>(v3093)
  t371 = extract<63:56>(v3119)
  t372 = extract<55:48>(v3119)
  t373 = extract<47:40>(v3119)
  t374 = extract<39:32>(v3119)
  t375 = extract<31:24>(v3119)
  t376 = extract<23:16>(v3119)
  t377 = extract<15:8>(v3119)
  t378 = extract<63:56>(v3132)
  t379 = extract<55:48>(v3132)
  t380 = extract<47:40>(v3132)
  t381 = extract<39:32>(v3132)
  t382 = extract<31:24>(v3132)
  t383 = extract<23:16>(v3132)
  t384 = extract<15:8>(v3132)
  t385 = extract<63:56>(v3145)
  t386 = extract<55:48>(v3145)
  t387 = extract<47:40>(v3145)
  t388 = extract<39:32>(v3145)
  t389 = extract<31:24>(v3145)
  t390 = extract<23:16>(v3145)
  t391 = extract<15:8>(v3145)
  t392 = extract<63:56>(v3158)
  t393 = extract<55:48>(v3158)
  t394 = extract<47:40>(v3158)
  t395 = extract<39:32>(v3158)
  t396 = extract<31:24>(v3158)
  t397 = extract<23:16>(v3158)
  t398 = extract<15:8>(v3158)
  t399 = extract<63:56>((v3158 + v3762))
  t400 = extract<55:48>((v3158 + v3762))
  t401 = extract<47:40>((v3158 + v3762))
  t402 = extract<39:32>((v3158 + v3762))
  t403 = extract<31:24>((v3158 + v3762))
  t404 = extract<23:16>((v3158 + v3762))
  t405 = extract<15:8>((v3158 + v3762))
  t406 = (v3158 + v3762)
  t407 = extract<31:0>(v3800)
  t408 = (v3804 & 0xfffffc)
  t409 = extract<31:24>(v3807)
  t410 = extract<23:16>(v3807)
  t411 = extract<15:8>(v3807)
  t412 = extract<31:0>((v3740 + v3800))
  t413 = (v3822 & 0xffffff)
  t414 = extract<63:56>(v3800)
  t415 = extract<55:48>(v3800)
  t416 = extract<47:40>(v3800)
  t417 = extract<39:32>(v3800)
  t418 = extract<31:24>(v3800)
  t419 = extract<23:16>(v3800)
  t420 = extract<15:8>(v3800)
  t421 = extract<31:0>(v3859)
  t422 = (v3866 & 0xffffff)
  t423 = extract<31:24>(v3869)
  t424 = extract<23:16>(v3869)
  t425 = extract<15:8>(v3869)
  t426 = (v3807 - v3827)
  t427 = (extract<31:0>(v3837) + extract<31:0>(v3901))
  t428 = extract<31:0>((v3859 + v3904))
  t429 = (v3923 & 0xffffff)
  t430 = extract<63:56>(v3961)
  t431 = extract<55:48>(v3961)
  t432 = extract<47:40>(v3961)
  t433 = extract<39:32>(v3961)
  t434 = extract<31:24>(v3961)
  t435 = extract<23:16>(v3961)
  t436 = extract<15:8>(v3961)
  t437 = (extract<31:0>(v3952) + extract<31:0>(v3961))
  t438 = (v3869 - v3944)
  t439 = (v3903 & 0xffffff)
  t440 = (extract<31:0>(v4019) & extract<31:0>(v3901))
  t441 = (v4021 | extract<31:0>(v4003))
  t442 = (v4029 + v3979)
  t443 = extract<31:0>(v3119)
  t444 = extract<31:0>(v4476)
  t445 = (v4478 & 0xffffff)
  t446 = (v3807 - v4483)
  t447 = extract<31:0>(v4528)
  t448 = (extract<31:0>(v3859) + v4530)
  t449 = extract<31:0>(v3961)
  t450 = (v4539 & 0xffffff)
  t451 = (v3869 - v4582)
  t452 = (v4530 & 0xffffff)
  t453 = (extract<31:0>(v4621) & extract<31:0>(v4528))
  t454 = (v4623 | extract<31:0>(v4605))
  t455 = (v4631 + v4573)
  t456 = (0xe2984bdb * extract<31:0>(v2985))
  t457 = (v4749 * 0x85de10b1)
  t458 = extract<31:0>((v4723 + v4755))
  t459 = (v4759 + 0x56f2e249)
  t460 = (v4762 >> 0x18)
  t461 = (v4762 >> 0x8)
  t462 = (v4783 & 0xffff00)
  t463 = (v4791 | v4773)
  t464 = (v4762 << 0x8)
  t465 = (v4809 & 0xffff0000)
  t466 = extract<15:0>(v4799)
  t467 = zext<?>(v4825)
  t468 = extract<31:0>((v4818 + v4827))
  t469 = (v4817 | v4826)
  t470 = extract<63:56>(v4833)
  t471 = extract<55:48>(v4833)
  t472 = extract<47:40>(v4833)
  t473 = extract<39:32>(v4833)
  t474 = extract<31:24>(v4832)
  t475 = extract<23:16>(v4832)
  t476 = extract<15:8>(v4832)
  t477 = (v4829 + v4085)
  t478 = (v4832 & v4085)
  t479 = (v4864 + v4864)
  t480 = (v4853 - v4874)
  t481 = (v4762 >> 0xa)
  t482 = extract<31:24>(v4762)
  t483 = extract<23:16>(v4762)
  t484 = extract<15:8>(v4762)
  t485 = extract<7:0>(v4762)
  t486 = (v4762 << 0x6)
  t487 = (v4896 & 0x3f)
  t488 = (v4921 | v4913)
  t489 = (v4085 >> 0x12)
  t490 = (v4929 & v4941)
  t491 = (v4085 & 0x7ffff)
  t492 = (v4853 & 0x7ffff)
  t493 = (v4885 & 0x7ffff)
  t494 = (v4085 >> 0x13)
  t495 = (v4762 >> 0xb)
  t496 = (v4762 << 0x5)
  t497 = (v5018 & 0x1f)
  t498 = (v4967 - v4975)
  t499 = (v5036 | v5028)
  t500 = (v4967 - v4959)
  t501 = (extract<31:0>(v5076) - extract<31:0>(v5052))
  t502 = (v5084 << 0x13)
  t503 = (v5093 | v4975)
  t504 = (0x2424a214 - v5101)
  t505 = extract<31:24>(v5101)
  t506 = extract<23:16>(v5101)
  t507 = extract<15:8>(v5101)
  t508 = extract<31:0>(v6499)
  t509 = extract<31:0>(v6583)
  t510 = extract<63:56>(v6484)
  t511 = extract<55:48>(v6484)
  t512 = extract<47:40>(v6484)
  t513 = extract<39:32>(v6484)
  t514 = extract<31:24>(v6484)
  t515 = extract<23:16>(v6484)
  t516 = extract<15:8>(v6484)
  t517 = extract<31:0>(v6737)
  t518 = extract<31:0>(v6838)
  t519 = (v6877 - v6884)
  t520 = extract<31:0>(v7368)
  t521 = extract<63:56>(v7407)
  t522 = extract<55:48>(v7407)
  t523 = extract<47:40>(v7407)
  t524 = extract<39:32>(v7407)
  t525 = extract<31:24>(v7407)
  t526 = extract<23:16>(v7407)
  t527 = extract<15:8>(v7407)
  t528 = extract<31:0>(v7476)
  t529 = extract<31:0>(v7534)
  t530 = (v7633 - v7640)
  t531 = extract<31:0>(v7676)
  t532 = (v7722 - v7729)
  t533 = extract<31:0>(v7765)
  t534 = (v7804 - v7811)
  t535 = (extract<31:0>(v7823) & extract<31:0>(v7746))
  t536 = extract<31:0>(v7868)
  t537 = (v4832 & 0xffffff)
  t538 = (v4762 << 0x18)
  t539 = (v8043 | v8053)
  t540 = extract<31:0>(v8090)
  t541 = extract<31:0>(v8141)
  t542 = extract<63:56>(v8384)
  t543 = extract<55:48>(v8384)
  t544 = extract<47:40>(v8384)
  t545 = extract<39:32>(v8384)
  t546 = extract<31:24>(v8384)
  t547 = extract<23:16>(v8384)
  t548 = extract<15:8>(v8384)
  t549 = extract<63:56>(v8573)
  t550 = extract<55:48>(v8573)
  t551 = extract<47:40>(v8573)
  t552 = extract<39:32>(v8573)
  t553 = extract<31:24>(v8573)
  t554 = extract<23:16>(v8573)
  t555 = extract<15:8>(v8573)
  t556 = extract<63:56>(v8993)
  t557 = extract<55:48>(v8993)
  t558 = extract<47:40>(v8993)
  t559 = extract<39:32>(v8993)
  t560 = extract<31:24>(v8993)
  t561 = extract<23:16>(v8993)
  t562 = extract<15:8>(v8993)
  t563 = extract<63:56>(v9091)
  t564 = extract<55:48>(v9091)
  t565 = extract<47:40>(v9091)
  t566 = extract<39:32>(v9091)
  t567 = extract<31:24>(v9091)
  t568 = extract<23:16>(v9091)
  t569 = extract<15:8>(v9091)
  t570 = extract<63:56>(v9115)
  t571 = extract<55:48>(v9115)
  t572 = extract<47:40>(v9115)
  t573 = extract<39:32>(v9115)
  t574 = extract<31:24>(v9115)
  t575 = extract<23:16>(v9115)
  t576 = extract<15:8>(v9115)
  t577 = extract<63:56>(v9253)
  t578 = extract<55:48>(v9253)
  t579 = extract<47:40>(v9253)
  t580 = extract<39:32>(v9253)
  t581 = extract<31:24>(v9253)
  t582 = extract<23:16>(v9253)
  t583 = extract<15:8>(v9253)
  t584 = extract<63:56>(v9303)
  t585 = extract<55:48>(v9303)
  t586 = extract<47:40>(v9303)
  t587 = extract<39:32>(v9303)
  t588 = extract<31:24>(v9303)
  t589 = extract<23:16>(v9303)
  t590 = extract<15:8>(v9303)
  t591 = extract<63:56>(v9322)
  t592 = extract<55:48>(v9322)
  t593 = extract<47:40>(v9322)
  t594 = extract<39:32>(v9322)
  t595 = extract<31:24>(v9322)
  t596 = extract<23:16>(v9322)
  t597 = extract<15:8>(v9322)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417feeab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141edeb9e: mov rbp, rsp
    rbp = v2770;

    // 0x141edeba8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141edebb3: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141edebbb: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141edec43: mov rsi, r15
    rsi = v2805;

    // 0x141edec66: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141edec76: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141edec82: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x141edec8e: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x141edec9d: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141edecac: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141edecbb: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x141edecd6: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141edecf4: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x141eded03: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141eded12: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141eded21: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141eded76: mov r9, rdx
    r9 = v2944;

    // 0x141ededf0: mov r11, r13
    r11 = v2946;

    // 0x141edee07: mov rax, r11
    rax = v3416;

    // 0x141edee2c: mov rax, r14
    rax = v3450;

    // 0x141edee32: sub rax, rdi
    rax = v3459;

    // 0x141edee45: add rdx, rdi
    rdx = v3485;

    // 0x141edee4c: add rdx, r8
    rdx = v3493;

    // 0x141edee69: mov rax, r15
    rax = v2805;

    // 0x141edee7c: mov r13, rax
    r13 = v3534;

    // 0x141edee7f: mov rcx, rax
    rcx = v3534;

    // 0x141edeec0: add rdi, rax
    rdi = v3640;

    // 0x141edeede: mov rdx, r11
    rdx = v3416;

    // 0x141edeef1: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2884;

    // 0x141edeef8: or rsi, r9
    rsi = v3709;

    // 0x141edeefb: imul rdi, rsi
    rdi = v3701;

    // 0x141edef0f: mov r9, qword ptr [rdi + rax]
    r9 = v3119;

    // 0x141edef42: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t1;

    // 0x141edef4a: mov eax, ecx
    rax = t2;

    // 0x141edef4c: and eax, 0xfffffc
    rax = t3;

    // 0x141edef54: lea ebx, [r9 + rcx]
    rbx = t4;

    // 0x141edef5d: and ebx, edx
    rbx = t5;

    // 0x141edef5f: mov r13, r9
    r13 = v3740;

    // 0x141edef62: shr r13, 0x18
    r13 = t6;

    // 0x141edef66: mov r8, rcx
    r8 = v3800;

    // 0x141edef69: mov r15, rcx
    r15 = v3800;

    // 0x141edef70: shr r8, 0x18
    r8 = t7;

    // 0x141edef74: mov ecx, r8d
    rcx = t8;

    // 0x141edef77: and ecx, edx
    rcx = t9;

    // 0x141edef79: mov edi, ecx
    rdi = t9;

    // 0x141edef82: seta dl
    rdx = t10;

    // 0x141edef85: add r13d, edx
    r13 = t11;

    // 0x141edef8f: lea r12d, [r8 + r13]
    r12 = t12;

    // 0x141edef93: mov ecx, r12d
    rcx = t12;

    // 0x141edef96: shl r12, 0x18
    r12 = t13;

    // 0x141edef9a: or rbx, r12
    rbx = t14;

    // 0x141edefa2: and ecx, eax
    rcx = t15;

    // 0x141edefa4: shr r9, 0x30
    r9 = t16;

    // 0x141edefa8: mov rax, r15
    rax = v3846;

    // 0x141edefab: shr rax, 0x30
    rax = t17;

    // 0x141edefb3: add r9d, eax
    r9 = t18;

    // 0x141edefba: seta al
    rax = t19;

    // 0x141edefc6: sete cl
    rcx = t20;

    // 0x141edefc9: and ecx, edx
    rcx = t21;

    // 0x141edefcb: or ecx, eax
    rcx = t22;

    // 0x141edefcd: add ecx, r9d
    rcx = t23;

    // 0x141edefd0: shl rcx, 0x30
    rcx = t24;

    // 0x141edefde: and rbx, rax
    rbx = t25;

    // 0x141edefe1: or rbx, rcx
    rbx = t26;

    // 0x141edefeb: mov rax, rdx
    rax = v4069;

    // 0x141edefee: sub rax, rbx
    rax = t27;

    // 0x141edeff1: imul rax, rsi
    rax = v4073;

    // 0x141edeff5: mov eax, dword ptr [rax + rbx]
    rax = t28;

    // 0x141edf008: mov r15, qword ptr [rbp - 0x78]
    r15 = v2805;

    // 0x141edf00c: mov rcx, r15
    rcx = v4104;

    // 0x141edf00f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3067;

    // 0x141edf013: sub rcx, rbx
    rcx = t29;

    // 0x141edf016: add rcx, rax
    rcx = t30;

    // 0x141edf019: mov rax, rdx
    rax = v4069;

    // 0x141edf01c: sub rax, rbx
    rax = t31;

    // 0x141edf01f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2914;

    // 0x141edf023: mov rsi, rdx
    rsi = v4136;

    // 0x141edf02a: sub rcx, rsi
    rcx = v4118;

    // 0x141edf037: add r9, rcx
    r9 = t32;

    // 0x141edf03a: sub rax, rsi
    rax = v4128;

    // 0x141edf03d: lea rcx, [rsi + rbx]
    rcx = v4108;

    // 0x141edf041: mov r13, qword ptr [rbp - 0x40]
    r13 = v2854;

    // 0x141edf049: add rcx, r9
    rcx = v4170;

    // 0x141edf04c: sub rax, r9
    rax = v4162;

    // 0x141edf04f: mov r9, qword ptr [rbp - 0x30]
    r9 = v3251;

    // 0x141edf065: mov r12, r10
    r12 = v2807;

    // 0x141edf08c: mov rbx, rdx
    rbx = v4136;

    // 0x141edf08f: add rsi, rax
    rsi = v4206;

    // 0x141edf095: mov rdx, rsi
    rdx = v4246;

    // 0x141edf0b2: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3041;

    // 0x141edf0b9: mov rsi, r11
    rsi = v4283;

    // 0x141edf0c9: sub rsi, rax
    rsi = v4303;

    // 0x141edf0dc: add rdx, rax
    rdx = v4333;

    // 0x141edf0e3: add rdx, rcx
    rdx = v4341;

    // 0x141edf0fa: sub rax, rdi
    rax = v4381;

    // 0x141edf111: sub r14, rdi
    r14 = v4411;

    // 0x141edf114: sub r14, rcx
    r14 = v4419;

    // 0x141edf124: add rcx, rdi
    rcx = v4200;

    // 0x141edf12b: add rax, rcx
    rax = v4445;

    // 0x141edf132: mov rax, qword ptr [rbp - 0x38]
    rax = v3800;

    // 0x141edf136: lea r13d, [rdi + rax]
    r13 = t33;

    // 0x141edf13f: and r13d, eax
    r13 = t34;

    // 0x141edf142: mov rsi, rdi
    rsi = v4200;

    // 0x141edf145: mov rdx, rdi
    rdx = v4200;

    // 0x141edf159: seta cl
    rcx = t35;

    // 0x141edf15c: add esi, ecx
    rsi = t36;

    // 0x141edf15e: add r8d, esi
    r8 = t37;

    // 0x141edf161: mov edi, r8d
    rdi = t37;

    // 0x141edf164: shl r8, 0x18
    r8 = t38;

    // 0x141edf168: or r13, r8
    r13 = t39;

    // 0x141edf16b: mov r8, rdx
    r8 = v4493;

    // 0x141edf172: add r8d, dword ptr [rbp - 0x20]
    r8 = t40;

    // 0x141edf176: and edi, eax
    rdi = t41;

    // 0x141edf17e: seta r10b
    r10 = t42;

    // 0x141edf18a: sete dil
    rdi = t43;

    // 0x141edf18e: and edi, ecx
    rdi = t44;

    // 0x141edf190: or edi, r10d
    rdi = t45;

    // 0x141edf193: add edi, r8d
    rdi = t46;

    // 0x141edf1a0: and r13, rax
    r13 = t47;

    // 0x141edf1a3: shl rdi, 0x30
    rdi = t48;

    // 0x141edf1ae: sub r13, r15
    r13 = t49;

    // 0x141edf1b1: add r13, rdi
    r13 = t50;

    // 0x141edf1ca: sub rcx, r13
    rcx = v4695;

    // 0x141edf1e6: mov rbx, r12
    rbx = v4204;

    // 0x141edf1f5: imul esi, dword ptr [rbp - 0xa0]
    rsi = t51;

    // 0x141edf1fc: imul esi, esi, 0x85de10b1
    rsi = t52;

    // 0x141edf202: lea edi, [rcx + rsi]
    rdi = t53;

    // 0x141edf205: add edi, 0x56f2e249
    rdi = t54;

    // 0x141edf20b: mov ecx, edi
    rcx = t54;

    // 0x141edf20d: shr ecx, 0x18
    rcx = t55;

    // 0x141edf210: mov esi, edi
    rsi = t54;

    // 0x141edf212: shr esi, 8
    rsi = t56;

    // 0x141edf215: and esi, 0xffff00
    rsi = t57;

    // 0x141edf21b: or esi, ecx
    rsi = t58;

    // 0x141edf21d: mov eax, edi
    rax = t54;

    // 0x141edf21f: shl eax, 8
    rax = t59;

    // 0x141edf222: and eax, 0xffff0000
    rax = t60;

    // 0x141edf227: movzx ecx, si
    rcx = t61;

    // 0x141edf22a: lea esi, [rax + rcx]
    rsi = t62;

    // 0x141edf22d: or eax, ecx
    rax = t63;

    // 0x141edf236: mov r8d, dword ptr [rbp - 0x10]
    r8 = t28;

    // 0x141edf23a: add esi, r8d
    rsi = t64;

    // 0x141edf23d: mov ecx, eax
    rcx = t63;

    // 0x141edf23f: and ecx, r8d
    rcx = t65;

    // 0x141edf242: mov eax, r8d
    rax = t28;

    // 0x141edf245: add ecx, ecx
    rcx = t66;

    // 0x141edf247: mov r8d, esi
    r8 = t64;

    // 0x141edf24a: sub esi, ecx
    rsi = t67;

    // 0x141edf24c: mov r11d, edi
    r11 = t54;

    // 0x141edf24f: shr r11d, 0xa
    r11 = t68;

    // 0x141edf253: mov ecx, edi
    rcx = t54;

    // 0x141edf25b: shl ecx, 6
    rcx = t69;

    // 0x141edf25e: and r11d, 0x3f
    r11 = t70;

    // 0x141edf262: or r11d, ecx
    r11 = t71;

    // 0x141edf265: mov r10d, eax
    r10 = t28;

    // 0x141edf268: mov r14d, eax
    r14 = t28;

    // 0x141edf26b: shr eax, 0x12
    rax = t72;

    // 0x141edf26e: and r11d, eax
    r11 = t73;

    // 0x141edf276: and r10d, ecx
    r10 = t74;

    // 0x141edf279: and r8d, ecx
    r8 = t75;

    // 0x141edf27c: and esi, ecx
    rsi = t76;

    // 0x141edf27e: add r13, r15
    r13 = v4664;

    // 0x141edf281: mov rax, qword ptr [rbp - 0x30]
    rax = v3251;

    // 0x141edf28d: shr r14d, 0x13
    r14 = t77;

    // 0x141edf291: mov ecx, edi
    rcx = t54;

    // 0x141edf293: shr ecx, 0xb
    rcx = t78;

    // 0x141edf296: mov edx, edi
    rdx = t54;

    // 0x141edf298: shl edx, 5
    rdx = t79;

    // 0x141edf29b: and ecx, 0x1f
    rcx = t80;

    // 0x141edf2a1: adc r11w, 0
    r11 = t81;

    // 0x141edf2a6: or ecx, edx
    rcx = t82;

    // 0x141edf2ab: adc cx, r14w
    rcx = t83;

    // 0x141edf2af: sub ecx, r11d
    rcx = t84;

    // 0x141edf2b2: shl ecx, 0x13
    rcx = t85;

    // 0x141edf2b5: or ecx, esi
    rcx = t86;

    // 0x141edf2cf: sub r8d, ecx
    r8 = t87;

    // 0x141edf2d2: mov rdx, rax
    rdx = v4991;

    // 0x141edf2d9: add r8d, ecx
    r8 = t86;

    // 0x141edf344: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2950;

    // 0x141edf3b0: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3054;

    // 0x141edf3b7: mov r10, r9
    r10 = v5396;

    // 0x141edf3ba: xor r10, r15
    r10 = v5394;

    // 0x141edf3c1: mov rsi, r10
    rsi = v5407;

    // 0x141edf3d0: mov rax, r10
    rax = v5407;

    // 0x141edf3e0: mov rdi, rax
    rdi = v5457;

    // 0x141edf3ed: mov r12, r9
    r12 = v5396;

    // 0x141edf3f0: xor r12, r14
    r12 = v5466;

    // 0x141edf3f7: mov rsi, r12
    rsi = v5477;

    // 0x141edf3fe: mov r11, r12
    r11 = v5477;

    // 0x141edf419: mov rsi, r9
    rsi = v5396;

    // 0x141edf41c: xor rsi, r10
    rsi = v5514;

    // 0x141edf423: mov rax, rsi
    rax = v5525;

    // 0x141edf42a: mov r15, rsi
    r15 = v5525;

    // 0x141edf452: mov r10, r9
    r10 = v5396;

    // 0x141edf455: xor r10, rax
    r10 = v5587;

    // 0x141edf45c: mov rsi, r10
    rsi = v5598;

    // 0x141edf463: mov r14, r10
    r14 = v5598;

    // 0x141edf46d: shr r14, cl
    r14 = v5615;

    // 0x141edf494: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3251;

    // 0x141edf498: mov r10, qword ptr [rbp - 0x18]
    r10 = v5294;

    // 0x141edf4a4: mov r12, rbx
    r12 = v4732;

    // 0x141edf4b6: mov r10, qword ptr [rbp - 0x20]
    r10 = v5337;

    // 0x141edf4f1: mov r10, qword ptr [rbp - 0x10]
    r10 = v5375;

    // 0x141edf528: mov rsi, r9
    rsi = v5396;

    // 0x141edf52b: xor rsi, rdi
    rsi = v5836;

    // 0x141edf532: mov rax, rsi
    rax = v5847;

    // 0x141edf539: mov r10, rsi
    r10 = v5847;

    // 0x141edf550: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4457;

    // 0x141edf554: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4353;

    // 0x141edf55c: mov rax, qword ptr [rbp - 0x38]
    rax = v4993;

    // 0x141edf586: mov r11, rax
    r11 = v5938;

    // 0x141edf597: mov r8, r9
    r8 = v5396;

    // 0x141edf59a: xor r8, rdi
    r8 = v5958;

    // 0x141edf5a1: mov rsi, r8
    rsi = v5969;

    // 0x141edf5ae: mov rax, r8
    rax = v5969;

    // 0x141edf5cc: mov r8, r9
    r8 = v5396;

    // 0x141edf5cf: mov r10, r9
    r10 = v5396;

    // 0x141edf5d2: xor r8, rdi
    r8 = v6022;

    // 0x141edf5d9: mov rsi, r8
    rsi = v6035;

    // 0x141edf5e0: mov r9, r8
    r9 = v6035;

    // 0x141edf60e: mov r9, r10
    r9 = v6026;

    // 0x141edf611: mov r15, r10
    r15 = v6026;

    // 0x141edf614: xor r9, rdi
    r9 = v6095;

    // 0x141edf61b: mov rsi, r9
    rsi = v6108;

    // 0x141edf622: mov r10, r9
    r10 = v6108;

    // 0x141edf64d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2914;

    // 0x141edf661: sub rdi, r14
    rdi = v6194;

    // 0x141edf680: mov r10, r15
    r10 = v6099;

    // 0x141edf683: xor r10, r9
    r10 = v6228;

    // 0x141edf68a: mov rsi, r10
    rsi = v6239;

    // 0x141edf691: mov r11, r10
    r11 = v6239;

    // 0x141edf6a5: mov rsi, rbx
    rsi = v6174;

    // 0x141edf6c7: mov r11, rcx
    r11 = v6326;

    // 0x141edf6d8: mov r10, r15
    r10 = v6099;

    // 0x141edf6db: xor r10, r9
    r10 = v6332;

    // 0x141edf6e2: mov rsi, r10
    rsi = v6343;

    // 0x141edf6e9: mov rbx, r10
    rbx = v6343;

    // 0x141edf70e: add rdi, r14
    rdi = v6168;

    // 0x141edf711: mov rcx, rbx
    rcx = v6405;

    // 0x141edf714: sub rcx, rdi
    rcx = v6431;

    // 0x141edf728: add rax, rdi
    rax = v6423;

    // 0x141edf73c: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t88;

    // 0x141edf74e: mov r9, rcx
    r9 = v6476;

    // 0x141edf751: mov r11, rcx
    r11 = v6476;

    // 0x141edf754: xor r9, rdi
    r9 = t89;

    // 0x141edf757: imul r9, rdi
    r9 = t90;

    // 0x141edf75b: mov rsi, r9
    rsi = v6493;

    // 0x141edf75e: shr rsi, 0x3c
    rsi = t91;

    // 0x141edf772: mov r8, r9
    r8 = v6493;

    // 0x141edf777: shr r8, cl
    r8 = t92;

    // 0x141edf77a: mov ecx, esi
    rcx = t93;

    // 0x141edf77c: shr r8, cl
    r8 = t94;

    // 0x141edf77f: xor r8, r9
    r8 = t95;

    // 0x141edf782: imul r8, rdi
    r8 = t96;

    // 0x141edf790: mov r10, r11
    r10 = v6484;

    // 0x141edf793: xor r10, r9
    r10 = t97;

    // 0x141edf796: imul r10, r9
    r10 = t98;

    // 0x141edf79a: mov rsi, r10
    rsi = v6577;

    // 0x141edf79d: shr rsi, 0x3c
    rsi = t99;

    // 0x141edf7a1: mov rdi, r10
    rdi = v6577;

    // 0x141edf7a6: shr rdi, cl
    rdi = t100;

    // 0x141edf7a9: mov ecx, esi
    rcx = t101;

    // 0x141edf7ab: shr rdi, cl
    rdi = t102;

    // 0x141edf7ae: xor rdi, r10
    rdi = t103;

    // 0x141edf7b1: imul rdi, r9
    rdi = t104;

    // 0x141edf7b5: mov r14, qword ptr [rbp - 0x40]
    r14 = v2854;

    // 0x141edf7c9: sub rsi, rax
    rsi = v6633;

    // 0x141edf7db: xor r8, rdi
    r8 = t105;

    // 0x141edf7ea: xor r9, r8
    r9 = t106;

    // 0x141edf7ed: setne al
    rax = t107;

    // 0x141edf801: mov r10, r11
    r10 = v6484;

    // 0x141edf804: mov rbx, r11
    rbx = v6484;

    // 0x141edf80b: xor r10, r8
    r10 = t108;

    // 0x141edf80e: imul r10, r8
    r10 = t109;

    // 0x141edf812: mov rsi, r10
    rsi = v6731;

    // 0x141edf815: shr rsi, 0x3c
    rsi = t110;

    // 0x141edf819: mov r11, r10
    r11 = v6731;

    // 0x141edf81e: shr r11, cl
    r11 = t111;

    // 0x141edf821: mov ecx, esi
    rcx = t112;

    // 0x141edf823: shr r11, cl
    r11 = t113;

    // 0x141edf826: xor r11, r10
    r11 = t114;

    // 0x141edf829: imul r11, r8
    r11 = t115;

    // 0x141edf82d: xor r11, rdi
    r11 = t116;

    // 0x141edf83c: xor rcx, r11
    rcx = t117;

    // 0x141edf83f: setne al
    rax = t118;

    // 0x141edf849: or rcx, r9
    rcx = t119;

    // 0x141edf84c: sete r11b
    r11 = t120;

    // 0x141edf85a: mov r9, rbx
    r9 = v6711;

    // 0x141edf85d: xor r9, r8
    r9 = t121;

    // 0x141edf860: imul r9, r8
    r9 = t122;

    // 0x141edf864: mov rsi, r9
    rsi = v6832;

    // 0x141edf867: shr rsi, 0x3c
    rsi = t123;

    // 0x141edf86b: mov r10, r9
    r10 = v6832;

    // 0x141edf870: shr r10, cl
    r10 = t124;

    // 0x141edf873: mov ecx, esi
    rcx = t125;

    // 0x141edf875: shr r10, cl
    r10 = t126;

    // 0x141edf878: xor r10, r9
    r10 = t127;

    // 0x141edf87b: imul r10, r8
    r10 = t128;

    // 0x141edf87f: xor r10, rdi
    r10 = t129;

    // 0x141edf8a8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5202;

    // 0x141edf8b3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5671;

    // 0x141edf8b7: mov sil, byte ptr [rbp - 1]
    rsi = t130;

    // 0x141edf8bf: setne al
    rax = t131;

    // 0x141edf8c6: sete r8b
    r8 = t132;

    // 0x141edf8d4: mov rax, qword ptr [rbp - 0x90]
    rax = v4200;

    // 0x141edf8db: mov r12, rax
    r12 = v6955;

    // 0x141edf8de: xor r12, r15
    r12 = v6953;

    // 0x141edf8e5: mov rsi, r12
    rsi = v6966;

    // 0x141edf8ec: mov r9, r12
    r9 = v6966;

    // 0x141edf906: mov r13, rax
    r13 = v6955;

    // 0x141edf909: xor r13, r10
    r13 = v7006;

    // 0x141edf910: mov rsi, r13
    rsi = v7017;

    // 0x141edf917: mov r14, r13
    r14 = v7017;

    // 0x141edf924: xor r9, r12
    r9 = v6966;

    // 0x141edf92b: xor r14, r13
    r14 = v7017;

    // 0x141edf93c: mov r15, rax
    r15 = v6955;

    // 0x141edf93f: xor r15, r10
    r15 = v7072;

    // 0x141edf946: mov rsi, r15
    rsi = v7083;

    // 0x141edf94d: mov r12, r15
    r12 = v7083;

    // 0x141edf96a: mov r13, rcx
    r13 = v7125;

    // 0x141edf971: xor r12, r15
    r12 = v7083;

    // 0x141edf9a1: mov rcx, rax
    rcx = v6955;

    // 0x141edf9a4: xor rcx, r10
    rcx = v7199;

    // 0x141edf9ab: mov rsi, rcx
    rsi = v7210;

    // 0x141edf9b2: mov r11, rcx
    r11 = v7210;

    // 0x141edf9b5: mov r15, rcx
    r15 = v7210;

    // 0x141edf9c5: mov rax, qword ptr [rbp - 0x20]
    rax = v5711;

    // 0x141edf9c9: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5756;

    // 0x141edf9d4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5175;

    // 0x141edf9d8: mov rax, qword ptr [rbp - 0x10]
    rax = v5777;

    // 0x141edf9e0: xor r11, r15
    r11 = v7225;

    // 0x141edfa0c: mov r13, rax
    r13 = v7342;

    // 0x141edfa19: mov r9, qword ptr [rbp - 0x58]
    r9 = v6484;

    // 0x141edfa1d: xor r9, r8
    r9 = t133;

    // 0x141edfa20: imul r9, r8
    r9 = t134;

    // 0x141edfa24: mov rsi, r9
    rsi = v7362;

    // 0x141edfa27: shr rsi, 0x3c
    rsi = t135;

    // 0x141edfa2b: mov rax, r9
    rax = v7362;

    // 0x141edfa30: shr rax, cl
    rax = t136;

    // 0x141edfa33: mov ecx, esi
    rcx = t137;

    // 0x141edfa35: shr rax, cl
    rax = t138;

    // 0x141edfa38: xor rax, r9
    rax = t139;

    // 0x141edfa3b: imul rax, r8
    rax = t140;

    // 0x141edfa3f: xor rax, rdi
    rax = t141;

    // 0x141edfa46: mov rcx, rax
    rcx = v7407;

    // 0x141edfa49: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6455;

    // 0x141edfa50: sub rcx, rbx
    rcx = v7425;

    // 0x141edfa53: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6656;

    // 0x141edfa57: sub rcx, rdx
    rcx = v7429;

    // 0x141edfa64: add r14, rcx
    r14 = t142;

    // 0x141edfa71: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2985;

    // 0x141edfa78: mov r8, r11
    r8 = v7459;

    // 0x141edfa7b: xor r8, rdi
    r8 = t143;

    // 0x141edfa7e: imul r8, rdi
    r8 = t144;

    // 0x141edfa82: mov rsi, r8
    rsi = v7470;

    // 0x141edfa85: shr rsi, 0x3c
    rsi = t145;

    // 0x141edfa89: mov r12, r8
    r12 = v7470;

    // 0x141edfa94: shr r12, cl
    r12 = t146;

    // 0x141edfa97: mov ecx, esi
    rcx = t147;

    // 0x141edfa99: shr r12, cl
    r12 = t148;

    // 0x141edfa9c: xor r12, r8
    r12 = t149;

    // 0x141edfa9f: imul r12, rdi
    r12 = t150;

    // 0x141edfaad: mov r8, r11
    r8 = v7459;

    // 0x141edfab0: xor r8, rdi
    r8 = t151;

    // 0x141edfab3: imul r8, rdi
    r8 = t152;

    // 0x141edfab7: mov rsi, r8
    rsi = v7528;

    // 0x141edfaba: shr rsi, 0x3c
    rsi = t153;

    // 0x141edfabe: mov r10, r8
    r10 = v7528;

    // 0x141edfac3: shr r10, cl
    r10 = t154;

    // 0x141edfac6: mov ecx, esi
    rcx = t155;

    // 0x141edfac8: shr r10, cl
    r10 = t156;

    // 0x141edfacb: xor r10, r8
    r10 = t157;

    // 0x141edface: imul r10, rdi
    r10 = t158;

    // 0x141edfad6: mov rdi, r13
    rdi = v7349;

    // 0x141edfad9: mov r8, qword ptr [rbp - 0x30]
    r8 = v3251;

    // 0x141edfae6: add rdx, r14
    rdx = v7573;

    // 0x141edfae9: add rdx, rbx
    rdx = v7427;

    // 0x141edfaf6: sub rbx, rdx
    rbx = v7606;

    // 0x141edfb04: xor r10, r12
    r10 = t159;

    // 0x141edfb17: sete r9b
    r9 = t160;

    // 0x141edfb25: mov r13, r11
    r13 = v7459;

    // 0x141edfb28: xor r13, r10
    r13 = t161;

    // 0x141edfb2b: imul r13, r10
    r13 = t162;

    // 0x141edfb2f: mov rsi, r13
    rsi = v7670;

    // 0x141edfb32: shr rsi, 0x3c
    rsi = t163;

    // 0x141edfb36: mov r15, r13
    r15 = v7670;

    // 0x141edfb3b: shr r15, cl
    r15 = t164;

    // 0x141edfb3e: mov ecx, esi
    rcx = t165;

    // 0x141edfb40: shr r15, cl
    r15 = t166;

    // 0x141edfb46: xor r15, r13
    r15 = t167;

    // 0x141edfb49: imul r15, r10
    r15 = t168;

    // 0x141edfb4d: xor r15, r12
    r15 = t169;

    // 0x141edfb60: sete r13b
    r13 = t170;

    // 0x141edfb6e: mov r8, r11
    r8 = v7459;

    // 0x141edfb71: xor r8, r10
    r8 = t171;

    // 0x141edfb74: imul r8, r10
    r8 = t172;

    // 0x141edfb78: mov rsi, r8
    rsi = v7759;

    // 0x141edfb7b: shr rsi, 0x3c
    rsi = t173;

    // 0x141edfb7f: mov r15, r8
    r15 = v7759;

    // 0x141edfb84: shr r15, cl
    r15 = t174;

    // 0x141edfb87: mov ecx, esi
    rcx = t175;

    // 0x141edfb89: shr r15, cl
    r15 = t176;

    // 0x141edfb8c: xor r15, r8
    r15 = t177;

    // 0x141edfb8f: imul r15, r10
    r15 = t178;

    // 0x141edfb93: xor r15, r12
    r15 = t179;

    // 0x141edfba8: sete cl
    rcx = t180;

    // 0x141edfbab: and ecx, r13d
    rcx = t181;

    // 0x141edfbb1: mov r8, rcx
    r8 = v7833;

    // 0x141edfbc2: xor r11, r9
    r11 = t182;

    // 0x141edfbc5: imul r11, r9
    r11 = t183;

    // 0x141edfbc9: mov rsi, r11
    rsi = v7862;

    // 0x141edfbcc: shr rsi, 0x3c
    rsi = t184;

    // 0x141edfbd0: mov r15, r11
    r15 = v7862;

    // 0x141edfbd5: shr r15, cl
    r15 = t185;

    // 0x141edfbd8: mov ecx, esi
    rcx = t186;

    // 0x141edfbda: shr r15, cl
    r15 = t187;

    // 0x141edfbdd: xor r15, r11
    r15 = t188;

    // 0x141edfbe0: imul r15, r9
    r15 = t189;

    // 0x141edfbe4: xor r15, r12
    r15 = t190;

    // 0x141edfbe7: sub r15, qword ptr [rbp - 0xc8]
    r15 = v7907;

    // 0x141edfbee: sub r15, qword ptr [rbp - 0x60]
    r15 = v7914;

    // 0x141edfbf2: sub r15, r14
    r15 = v7922;

    // 0x141edfbf5: sub r15, rbx
    r15 = v7930;

    // 0x141edfc02: add rax, r15
    rax = t191;

    // 0x141edfc05: add rdx, qword ptr [rbp - 0xf0]
    rdx = v2792;

    // 0x141edfc0c: add rdx, rbx
    rdx = v7956;

    // 0x141edfc13: add rdx, rax
    rdx = v7964;

    // 0x141edfc1a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3067;

    // 0x141edfc1e: mov rax, qword ptr [rbp - 0x160]
    rax = v3015;

    // 0x141edfc25: sub rsi, rax
    rsi = t192;

    // 0x141edfc28: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6376;

    // 0x141edfc2c: or rcx, qword ptr [rbp - 0x48]
    rcx = v6176;

    // 0x141edfc38: add rsi, rax
    rsi = v7997;

    // 0x141edfc40: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4833;

    // 0x141edfc47: and ecx, eax
    rcx = t193;

    // 0x141edfc49: mov eax, dword ptr [rbp - 0xc0]
    rax = t54;

    // 0x141edfc4f: shl eax, 0x18
    rax = t194;

    // 0x141edfc52: or ecx, eax
    rcx = t195;

    // 0x141edfc54: mov r8, rcx
    r8 = v8062;

    // 0x141edfc61: mov r15, qword ptr [rbp - 0x58]
    r15 = v6484;

    // 0x141edfc65: mov r14, r15
    r14 = v8073;

    // 0x141edfc68: xor r14, rbx
    r14 = t196;

    // 0x141edfc6b: imul r14, rbx
    r14 = t197;

    // 0x141edfc6f: mov rax, r14
    rax = v8084;

    // 0x141edfc72: shr rax, 0x3c
    rax = t198;

    // 0x141edfc76: mov r12, r14
    r12 = v8084;

    // 0x141edfc7e: shr r12, cl
    r12 = t199;

    // 0x141edfc81: mov ecx, eax
    rcx = t200;

    // 0x141edfc83: shr r12, cl
    r12 = t201;

    // 0x141edfc90: imul r9, r8
    r9 = t202;

    // 0x141edfc9e: xor r15, r10
    r15 = t203;

    // 0x141edfca1: imul r15, r10
    r15 = t204;

    // 0x141edfca5: mov rax, r15
    rax = v8135;

    // 0x141edfca8: shr rax, 0x3c
    rax = t205;

    // 0x141edfcac: mov r13, r15
    r13 = v8135;

    // 0x141edfcb1: shr r13, cl
    r13 = t206;

    // 0x141edfcb4: mov ecx, eax
    rcx = t207;

    // 0x141edfcb6: shr r13, cl
    r13 = t208;

    // 0x141edfcb9: xor r12, r14
    r12 = t209;

    // 0x141edfcbc: imul r12, rbx
    r12 = t210;

    // 0x141edfcc0: xor r13, r15
    r13 = t211;

    // 0x141edfcc3: imul r13, r10
    r13 = t212;

    // 0x141edfcc7: xor r13, r12
    r13 = t213;

    // 0x141edfcd4: xor rax, r13
    rax = t214;

    // 0x141edfcd7: mov r12, qword ptr [rbp - 0x78]
    r12 = v2805;

    // 0x141edfcdb: add rax, r12
    rax = t215;

    // 0x141edfce8: imul rcx, rax
    rcx = t216;

    // 0x141edfcec: sub r9, rsi
    r9 = t217;

    // 0x141edfcef: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6643;

    // 0x141edfcf7: sub rcx, rsi
    rcx = t218;

    // 0x141edfcfa: sub rcx, r9
    rcx = v8237;

    // 0x141edfd07: add rax, rcx
    rax = t219;

    // 0x141edfd0a: mov r11, rdi
    r11 = v7577;

    // 0x141edfd26: sub rcx, rsi
    rcx = t220;

    // 0x141edfd29: sub rcx, r9
    rcx = v8286;

    // 0x141edfd2c: sub rcx, rax
    rcx = v8294;

    // 0x141edfd39: add rdx, rcx
    rdx = t221;

    // 0x141edfd3c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5175;

    // 0x141edfd40: sub rdi, rsi
    rdi = t222;

    // 0x141edfd43: lea rcx, [rsi + r9]
    rcx = v8031;

    // 0x141edfd47: sub rdi, r9
    rdi = v8322;

    // 0x141edfd4a: add rcx, rax
    rcx = v8330;

    // 0x141edfd4d: sub rdi, rax
    rdi = v8332;

    // 0x141edfd50: mov r15, qword ptr [rbp - 0x40]
    r15 = v7616;

    // 0x141edfd58: add rcx, rdx
    rcx = v8340;

    // 0x141edfd5b: sub rdi, rdx
    rdi = v8348;

    // 0x141edfd5e: mov r13, qword ptr [rbp - 0x30]
    r13 = v7833;

    // 0x141edfd66: add rdi, rcx
    rdi = v8362;

    // 0x141edfd77: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5686;

    // 0x141edfd81: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3534;

    // 0x141edfd95: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3002;

    // 0x141edfd9c: add rcx, rsi
    rcx = t223;

    // 0x141edfd9f: add rcx, rdx
    rcx = t224;

    // 0x141edfdb2: mov r9, qword ptr [rbp - 0x48]
    r9 = v6176;

    // 0x141edfdb6: or r9, rbx
    r9 = v8231;

    // 0x141edfdb9: or r9, qword ptr [rbp - 0x28]
    r9 = v6376;

    // 0x141edfdbd: or r9, r11
    r9 = v8263;

    // 0x141edfdc4: sub r10, rcx
    r10 = v8453;

    // 0x141edfdd7: add rax, rcx
    rax = v8506;

    // 0x141edfde7: mov r8, r13
    r8 = v8378;

    // 0x141edfdea: mov rdx, r13
    rdx = v8378;

    // 0x141edfded: or rdx, r15
    rdx = v8356;

    // 0x141edfdf0: mov r13, r15
    r13 = v8356;

    // 0x141edfdf7: add r14, rbx
    r14 = v8524;

    // 0x141edfdfa: mov rax, rsi
    rax = v8426;

    // 0x141edfdfd: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3028;

    // 0x141edfe04: sub rax, rcx
    rax = t225;

    // 0x141edfe0b: add rax, rcx
    rax = v8559;

    // 0x141edfe1f: mov r11, r12
    r11 = v8207;

    // 0x141edfe33: mov rsi, rdi
    rsi = v8405;

    // 0x141edfe4b: or r10, r8
    r10 = v8632;

    // 0x141edfe4e: imul r10, rcx
    r10 = v8602;

    // 0x141edfe7a: add rcx, qword ptr [rbp - 0xd8]
    rcx = t226;

    // 0x141edfe92: mov rbx, qword ptr [rbp - 0x168]
    rbx = v3762;

    // 0x141edfe9c: sub rbx, rcx
    rbx = v8697;

    // 0x141edfeac: mov rax, r13
    rax = v8543;

    // 0x141edfeb3: sub r10, rcx
    r10 = v8699;

    // 0x141edfeb6: sub r10, r15
    r10 = v8731;

    // 0x141edfec6: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3744;

    // 0x141edfed0: add rsi, rcx
    rsi = v8759;

    // 0x141edfed3: add rsi, r15
    rsi = v8767;

    // 0x141edfee3: mov r15, r8
    r15 = v8532;

    // 0x141edfeea: add rbx, r13
    rbx = v8785;

    // 0x141edfef7: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3054;

    // 0x141edfefe: add rcx, r8
    rcx = v8807;

    // 0x141edff08: or r9, qword ptr [rbp - 0x38]
    r9 = v5938;

    // 0x141edff1e: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3544;

    // 0x141edff25: add rsi, r9
    rsi = v8844;

    // 0x141edff38: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5315;

    // 0x141edff46: sub rcx, r10
    rcx = v8874;

    // 0x141edff49: mov rsi, rcx
    rsi = v8886;

    // 0x141edff59: add r9, qword ptr [rbp - 0x198]
    r9 = v3640;

    // 0x141edff60: add r9, r10
    r9 = v8906;

    // 0x141edff67: add r9, rcx
    r9 = v8914;

    // 0x141edff6c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7299;

    // 0x141edff77: mov r10, qword ptr [rbp - 0x88]
    r10 = v7186;

    // 0x141edff81: mov rax, qword ptr [rbp - 0x18]
    rax = v6938;

    // 0x141edff85: or rax, qword ptr [rbp - 0x120]
    rax = t227;

    // 0x141edff8c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2884;

    // 0x141edff93: or rcx, rdx
    rcx = v8970;

    // 0x141edff96: or rax, rcx
    rax = t228;

    // 0x141edff99: or rax, qword ptr [rbp - 0x118]
    rax = t229;

    // 0x141edffa0: or rax, r10
    rax = v8986;

    // 0x141edffb1: imul rcx, rax
    rcx = t230;

    // 0x141edffbf: add r10, rcx
    r10 = t231;

    // 0x141edffcd: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3093;

    // 0x141edffd4: sub rsi, r11
    rsi = v9033;

    // 0x141edffd7: mov cl, byte ptr [rbp - 4]
    rcx = t232;

    // 0x141edffdd: mov r8, qword ptr [rbp - 0x128]
    r8 = v6308;

    // 0x141edfff5: mov rax, qword ptr [rbp - 0x60]
    rax = v7976;

    // 0x141ee0005: mov r15, qword ptr [rbp - 0x190]
    r15 = v2673;

    // 0x141ee000f: mov rax, qword ptr [rbp - 0x50]
    rax = v8384;

    // 0x141ee001b: mov rax, qword ptr [rbp - 0xb0]
    rax = v8573;

    // 0x141ee0045: setne al
    rax = t233;

    // 0x141ee0048: or al, cl
    rax = t233;

    // 0x141ee004a: and al, r12b
    rax = t233;

    // 0x141ee004d: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3145;

    // 0x141ee0054: mov r9, r10
    r9 = v9188;

    // 0x141ee0057: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v3119;

    // 0x141ee005e: sub r9, r12
    r9 = t234;

    // 0x141ee0065: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v3132;

    // 0x141ee006c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2985;

    // 0x141ee0073: sub r14, rbx
    r14 = t235;

    // 0x141ee007a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6643;

    // 0x141ee007e: or rdx, rdi
    rdx = v9222;

    // 0x141ee0084: or rdx, rax
    rdx = v9231;

    // 0x141ee0087: mov r13, qword ptr [rbp - 0x90]
    r13 = v7577;

    // 0x141ee008e: or rdx, r13
    rdx = v9233;

    // 0x141ee0091: imul rdx, rsi
    rdx = v9035;

    // 0x141ee0095: add rdx, r11
    rdx = v9249;

    // 0x141ee00a9: imul rax, qword ptr [rbp - 0x18]
    rax = t236;

    // 0x141ee00b8: add rdx, rax
    rdx = t237;

    // 0x141ee00ca: add r9, r12
    r9 = v9192;

    // 0x141ee00d4: add r14, rbx
    r14 = v9206;

    // 0x141ee00e8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5686;

    // 0x141ee010c: xor rdx, rbx
    rdx = t238;

    // 0x141ee010f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3534;

    // 0x141ee0126: add rdx, r9
    rdx = t239;

    // 0x141ee012e: add r10, rcx
    r10 = t240;

    // 0x141ee0131: sub r10, rdx
    r10 = v9410;

    // 0x141ee013e: add rsi, r10
    rsi = t241;

    // 0x141ee0141: add r9, qword ptr [rbp - 0x58]
    r9 = t242;

    // 0x141ee0145: mov r12, rdi
    r12 = v9222;

    // 0x141ee014c: sub r9, rdx
    r9 = v9436;

    // 0x141ee014f: sub r9, rsi
    r9 = v9450;

    // 0x141ee0160: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3041;

    // 0x141ee016e: sub rbx, rdx
    rbx = v9478;

    // 0x141ee0171: sub rbx, rsi
    rbx = v9486;

    // 0x141ee0174: sub rbx, r9
    rbx = v9494;

    // 0x141ee018b: mov r11, qword ptr [rbp - 0x40]
    r11 = v7616;

    // 0x141ee0193: sub rcx, rdx
    rcx = v9520;

    // 0x141ee0196: sub rcx, rsi
    rcx = v9534;

    // 0x141ee0199: sub rcx, r9
    rcx = v9542;

    // 0x141ee019c: sub rcx, r10
    rcx = v9550;

    // 0x141ee01b0: add rax, rdx
    rax = v9576;

    // 0x141ee01b3: add rax, rsi
    rax = v9584;

    // 0x141ee01b6: add rax, r9
    rax = v9592;

    // 0x141ee01b9: add rax, r10
    rax = v9600;

    // 0x141ee01c9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7833;

    // 0x141ee01d1: add rdx, rbx
    rdx = v9618;

    // 0x141ee01db: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5792;

    // 0x141ee01e2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6405;

    // 0x141ee01f9: mov r10, qword ptr [rbp - 0x28]
    r10 = v6376;

    // 0x141ee0201: add rax, rcx
    rax = v9651;

    // 0x141ee0215: add rdx, rax
    rdx = v9679;

    // 0x141ee0218: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7407;

    // 0x141ee021c: sub rcx, rdx
    rcx = t243;

    // 0x141ee0229: add rax, rcx
    rax = t244;

    // 0x141ee0230: add rax, rdx
    rax = v9701;

    // 0x141ee0258: add rsi, rdx
    rsi = v9761;

    // 0x141ee0273: mov r9, qword ptr [rbp - 0x38]
    r9 = v5938;

    // 0x141ee0285: add rdx, rcx
    rdx = v9808;

    // 0x141ee0297: sub rcx, rdx
    rcx = v9804;

    // 0x141ee029a: lea rsi, [rcx + rax]
    rsi = v9822;

    // 0x141ee02a2: sub rcx, rsi
    rcx = v9824;

    // 0x141ee02a5: add r8, rcx
    r8 = v9061;

    // 0x141ee02ac: sub rcx, r8
    rcx = v9838;

    // 0x141ee02b9: add r10, rcx
    r10 = v9866;

    // 0x141ee02c4: sub rcx, r10
    rcx = v9858;

    // 0x141ee02c7: add rax, rcx
    rax = v9822;

    // 0x141ee02ce: sub rcx, rax
    rcx = v9884;

    // 0x141ee02db: add rbx, rcx
    rbx = v9912;

    // 0x141ee02e2: add r9, r14
    r9 = v9472;

    // 0x141ee02e5: add r9, rdx
    r9 = v9926;

    // 0x141ee02e8: add r9, rsi
    r9 = v9934;

    // 0x141ee02eb: add r9, r8
    r9 = v9942;

    // 0x141ee02ee: add r9, r10
    r9 = v9950;

    // 0x141ee02f1: add r9, rax
    r9 = v9958;

    // 0x141ee02f4: add r9, rbx
    r9 = v9966;

    // 0x141ee0308: mov r12, r15
    r12 = v9078;

    // 0x141ee0312: pop rbp
    rbp = v2057;

    // 0x14045a999: mov rsp, r12
    rsp = v10000;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9091;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8549;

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
    rsi = v9115;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8799;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8926;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9027;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9253;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9288;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9303;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9322;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9632;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045a9a9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee77 = t252;
    *(uint8_t*)0x7fff001fee76 = t253;
    *(uint8_t*)0x7fff001fee75 = t254;
    *(uint8_t*)0x7fff001fee74 = t255;
    *(uint8_t*)0x7fff001fee73 = t256;
    *(uint8_t*)0x7fff001fee72 = t257;
    *(uint8_t*)0x7fff001fee71 = t258;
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
    *(uint8_t*)0x7fff001fee97 = t259;
    *(uint8_t*)0x7fff001fee96 = t260;
    *(uint8_t*)0x7fff001fee95 = t261;
    *(uint8_t*)0x7fff001fee94 = t262;
    *(uint8_t*)0x7fff001fee93 = t263;
    *(uint8_t*)0x7fff001fee92 = t264;
    *(uint8_t*)0x7fff001fee91 = t265;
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
    *(uint8_t*)0x7fff001feecf = t266;
    *(uint8_t*)0x7fff001feece = t267;
    *(uint8_t*)0x7fff001feecd = t268;
    *(uint8_t*)0x7fff001feecc = t269;
    *(uint8_t*)0x7fff001feecb = t270;
    *(uint8_t*)0x7fff001feeca = t271;
    *(uint8_t*)0x7fff001feec9 = t272;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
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
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t308;
    *(uint8_t*)0x7fff001fef96 = t309;
    *(uint8_t*)0x7fff001fef95 = t310;
    *(uint8_t*)0x7fff001fef94 = t311;
    *(uint8_t*)0x7fff001fef93 = t312;
    *(uint8_t*)0x7fff001fef92 = t313;
    *(uint8_t*)0x7fff001fef91 = t314;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t315;
    *(uint8_t*)0x7fff001fef9e = t316;
    *(uint8_t*)0x7fff001fef9d = t317;
    *(uint8_t*)0x7fff001fef9c = t318;
    *(uint8_t*)0x7fff001fef9b = t319;
    *(uint8_t*)0x7fff001fef9a = t320;
    *(uint8_t*)0x7fff001fef99 = t321;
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
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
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

    // 0x140441996: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417feebc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417feecd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141edeb9d: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141edebac: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xd9;
    *(uint8_t*)0x7fff001fed46 = 0x8c;
    *(uint8_t*)0x7fff001fed45 = 0x12;
    *(uint8_t*)0x7fff001fed44 = 0x8;
    *(uint8_t*)0x7fff001fed43 = 0x37;
    *(uint8_t*)0x7fff001fed42 = 0x5b;
    *(uint8_t*)0x7fff001fed41 = 0xe2;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x141edebcd: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf356b00884fe8bff;

    // 0x141edebd0: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141edebde: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb235da0c280dc3df;

    // 0x141edebe1: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141edebf1: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb953f2ab0cc2abd8;

    // 0x141edebf7: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2854;

    // 0x141edec07: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb953f2ab0cc2abd7;

    // 0x141edec0d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2884;

    // 0x141edec20: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf356b00884fe8c00;

    // 0x141edec26: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2914;

    // 0x141edec36: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb235da0c280dc3e0;

    // 0x141edec6b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t329;
    *(uint8_t*)0x7fff001fed96 = t330;
    *(uint8_t*)0x7fff001fed95 = t331;
    *(uint8_t*)0x7fff001fed94 = t332;
    *(uint8_t*)0x7fff001fed93 = t333;
    *(uint8_t*)0x7fff001fed92 = t334;
    *(uint8_t*)0x7fff001fed91 = t335;
    *(uint64_t*)0x7fff001fed90 = v2985;

    // 0x141edec7b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t336;
    *(uint8_t*)0x7fff001fed86 = t337;
    *(uint8_t*)0x7fff001fed85 = t338;
    *(uint8_t*)0x7fff001fed84 = t339;
    *(uint8_t*)0x7fff001fed83 = t340;
    *(uint8_t*)0x7fff001fed82 = t341;
    *(uint8_t*)0x7fff001fed81 = t342;
    *(uint64_t*)0x7fff001fed80 = v3002;

    // 0x141edec87: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t343;
    *(uint8_t*)0x7fff001fecd6 = t344;
    *(uint8_t*)0x7fff001fecd5 = t345;
    *(uint8_t*)0x7fff001fecd4 = t346;
    *(uint8_t*)0x7fff001fecd3 = t347;
    *(uint8_t*)0x7fff001fecd2 = t348;
    *(uint8_t*)0x7fff001fecd1 = t349;
    *(uint64_t*)0x7fff001fecd0 = v3015;

    // 0x141edec96: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t350;
    *(uint8_t*)0x7fff001fecb6 = t351;
    *(uint8_t*)0x7fff001fecb5 = t352;
    *(uint8_t*)0x7fff001fecb4 = t353;
    *(uint8_t*)0x7fff001fecb3 = t354;
    *(uint8_t*)0x7fff001fecb2 = t355;
    *(uint8_t*)0x7fff001fecb1 = t356;
    *(uint64_t*)0x7fff001fecb0 = v3028;

    // 0x141edeca5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3041;

    // 0x141edecb4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3054;

    // 0x141edecc3: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t357;
    *(uint8_t*)0x7fff001fedc6 = t358;
    *(uint8_t*)0x7fff001fedc5 = t359;
    *(uint8_t*)0x7fff001fedc4 = t360;
    *(uint8_t*)0x7fff001fedc3 = t361;
    *(uint8_t*)0x7fff001fedc2 = t362;
    *(uint8_t*)0x7fff001fedc1 = t363;
    *(uint64_t*)0x7fff001fedc0 = v3067;

    // 0x141edeccf: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3080;

    // 0x141edecde: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t364;
    *(uint8_t*)0x7fff001fec96 = t365;
    *(uint8_t*)0x7fff001fec95 = t366;
    *(uint8_t*)0x7fff001fec94 = t367;
    *(uint8_t*)0x7fff001fec93 = t368;
    *(uint8_t*)0x7fff001fec92 = t369;
    *(uint8_t*)0x7fff001fec91 = t370;
    *(uint64_t*)0x7fff001fec90 = v3093;

    // 0x141edeced: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3106;

    // 0x141edecfc: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = t371;
    *(uint8_t*)0x7fff001fec8e = t372;
    *(uint8_t*)0x7fff001fec8d = t373;
    *(uint8_t*)0x7fff001fec8c = t374;
    *(uint8_t*)0x7fff001fec8b = t375;
    *(uint8_t*)0x7fff001fec8a = t376;
    *(uint8_t*)0x7fff001fec89 = t377;
    *(uint64_t*)0x7fff001fec88 = v3119;

    // 0x141eded0b: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = t378;
    *(uint8_t*)0x7fff001fec7e = t379;
    *(uint8_t*)0x7fff001fec7d = t380;
    *(uint8_t*)0x7fff001fec7c = t381;
    *(uint8_t*)0x7fff001fec7b = t382;
    *(uint8_t*)0x7fff001fec7a = t383;
    *(uint8_t*)0x7fff001fec79 = t384;
    *(uint64_t*)0x7fff001fec78 = v3132;

    // 0x141eded1a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t385;
    *(uint8_t*)0x7fff001fed7e = t386;
    *(uint8_t*)0x7fff001fed7d = t387;
    *(uint8_t*)0x7fff001fed7c = t388;
    *(uint8_t*)0x7fff001fed7b = t389;
    *(uint8_t*)0x7fff001fed7a = t390;
    *(uint8_t*)0x7fff001fed79 = t391;
    *(uint64_t*)0x7fff001fed78 = v3145;

    // 0x141eded29: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t392;
    *(uint8_t*)0x7fff001fed5e = t393;
    *(uint8_t*)0x7fff001fed5d = t394;
    *(uint8_t*)0x7fff001fed5c = t395;
    *(uint8_t*)0x7fff001fed5b = t396;
    *(uint8_t*)0x7fff001fed5a = t397;
    *(uint8_t*)0x7fff001fed59 = t398;
    *(uint64_t*)0x7fff001fed58 = v3158;

    // 0x141eded30: mov qword ptr [rcx + r13], r9
    *(uint8_t*)0x7fff001fed37 = t357;
    *(uint8_t*)0x7fff001fed36 = t358;
    *(uint8_t*)0x7fff001fed35 = t359;
    *(uint8_t*)0x7fff001fed34 = t360;
    *(uint8_t*)0x7fff001fed33 = t361;
    *(uint8_t*)0x7fff001fed32 = t362;
    *(uint8_t*)0x7fff001fed31 = t363;
    *(uint64_t*)0x7fff001fed30 = v3067;

    // 0x141eded55: mov qword ptr [rcx + r13], r14
    *(uint8_t*)0x7fff001fed37 = t343;
    *(uint8_t*)0x7fff001fed36 = t344;
    *(uint8_t*)0x7fff001fed35 = t345;
    *(uint8_t*)0x7fff001fed34 = t346;
    *(uint8_t*)0x7fff001fed33 = t347;
    *(uint8_t*)0x7fff001fed32 = t348;
    *(uint8_t*)0x7fff001fed31 = t349;
    *(uint64_t*)0x7fff001fed30 = v3015;

    // 0x141eded7d: mov qword ptr [rcx + r13], r11
    *(uint8_t*)0x7fff001fed37 = t350;
    *(uint8_t*)0x7fff001fed36 = t351;
    *(uint8_t*)0x7fff001fed35 = t352;
    *(uint8_t*)0x7fff001fed34 = t353;
    *(uint8_t*)0x7fff001fed33 = t354;
    *(uint8_t*)0x7fff001fed32 = t355;
    *(uint8_t*)0x7fff001fed31 = t356;
    *(uint64_t*)0x7fff001fed30 = v3028;

    // 0x141ededa2: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001fed37 = t378;
    *(uint8_t*)0x7fff001fed36 = t379;
    *(uint8_t*)0x7fff001fed35 = t380;
    *(uint8_t*)0x7fff001fed34 = t381;
    *(uint8_t*)0x7fff001fed33 = t382;
    *(uint8_t*)0x7fff001fed32 = t383;
    *(uint8_t*)0x7fff001fed31 = t384;
    *(uint64_t*)0x7fff001fed30 = v3132;

    // 0x141ededb3: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2950;

    // 0x141ededcb: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001fed37 = t364;
    *(uint8_t*)0x7fff001fed36 = t365;
    *(uint8_t*)0x7fff001fed35 = t366;
    *(uint8_t*)0x7fff001fed34 = t367;
    *(uint8_t*)0x7fff001fed33 = t368;
    *(uint8_t*)0x7fff001fed32 = t369;
    *(uint8_t*)0x7fff001fed31 = t370;
    *(uint64_t*)0x7fff001fed30 = v3093;

    // 0x141ededf3: mov qword ptr [rcx + r13], rbx
    *(uint8_t*)0x7fff001fed37 = t371;
    *(uint8_t*)0x7fff001fed36 = t372;
    *(uint8_t*)0x7fff001fed35 = t373;
    *(uint8_t*)0x7fff001fed34 = t374;
    *(uint8_t*)0x7fff001fed33 = t375;
    *(uint8_t*)0x7fff001fed32 = t376;
    *(uint8_t*)0x7fff001fed31 = t377;
    *(uint64_t*)0x7fff001fed30 = v3119;

    // 0x141edee82: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0x80;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xe0;
    *(uint8_t*)0x7fff001fed49 = 0x10;
    *(uint64_t*)0x7fff001fed48 = v3534;

    // 0x141edee8c: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = 0x69;
    *(uint8_t*)0x7fff001fecbe = 0x16;
    *(uint8_t*)0x7fff001fecbd = 0xf3;
    *(uint8_t*)0x7fff001fecbc = 0xfb;
    *(uint8_t*)0x7fff001fecbb = 0xde;
    *(uint8_t*)0x7fff001fecba = 0xf8;
    *(uint8_t*)0x7fff001fecb9 = 0x94;
    *(uint64_t*)0x7fff001fecb8 = v3566;

    // 0x141edee93: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x96;
    *(uint8_t*)0x7fff001fecae = 0xe8;
    *(uint8_t*)0x7fff001fecad = 0x8c;
    *(uint8_t*)0x7fff001fecac = 0x5;
    *(uint8_t*)0x7fff001fecab = 0x20;
    *(uint8_t*)0x7fff001fecaa = 0xe7;
    *(uint8_t*)0x7fff001feca9 = 0x7b;
    *(uint64_t*)0x7fff001feca8 = v3544;

    // 0x141edee9d: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3251;

    // 0x141edeeb2: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x141edeeb9: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xf0;
    *(uint64_t*)0x7fff001fec98 = v3640;

    // 0x141edeecd: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v3659;

    // 0x141edef20: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x9f;
    *(uint8_t*)0x7fff001fecc6 = 0x52;
    *(uint8_t*)0x7fff001fecc5 = 0x48;
    *(uint8_t*)0x7fff001fecc4 = 0xfe;
    *(uint8_t*)0x7fff001fecc3 = 0x81;
    *(uint8_t*)0x7fff001fecc2 = 0x22;
    *(uint8_t*)0x7fff001fecc1 = 0xa9;
    *(uint64_t*)0x7fff001fecc0 = v3744;

    // 0x141edef2a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x60;
    *(uint8_t*)0x7fff001fecce = 0xad;
    *(uint8_t*)0x7fff001feccd = 0x37;
    *(uint8_t*)0x7fff001feccc = 0x2;
    *(uint8_t*)0x7fff001feccb = 0x7e;
    *(uint8_t*)0x7fff001fecca = 0xbd;
    *(uint8_t*)0x7fff001fecc9 = 0x66;
    *(uint64_t*)0x7fff001fecc8 = v3762;

    // 0x141edef31: add qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t399;
    *(uint8_t*)0x7fff001fed5e = t400;
    *(uint8_t*)0x7fff001fed5d = t401;
    *(uint8_t*)0x7fff001fed5c = t402;
    *(uint8_t*)0x7fff001fed5b = t403;
    *(uint8_t*)0x7fff001fed5a = t404;
    *(uint8_t*)0x7fff001fed59 = t405;
    *(uint64_t*)0x7fff001fed58 = t406;

    // 0x141edef4a: mov eax, ecx
    *(bytes<0>*)<sym> = t407;

    // 0x141edef4c: and eax, 0xfffffc
    *(bytes<0>*)<sym> = t408;

    // 0x141edef51: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = t409;
    *(uint8_t*)0x7fff001fede2 = t410;
    *(uint8_t*)0x7fff001fede1 = t411;
    *(uint32_t*)0x7fff001fede0 = v3807;

    // 0x141edef54: lea ebx, [r9 + rcx]
    *(bytes<0>*)<sym> = t412;

    // 0x141edef5d: and ebx, edx
    *(bytes<0>*)<sym> = t413;

    // 0x141edef6c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t414;
    *(uint8_t*)0x7fff001fedfe = t415;
    *(uint8_t*)0x7fff001fedfd = t416;
    *(uint8_t*)0x7fff001fedfc = t417;
    *(uint8_t*)0x7fff001fedfb = t418;
    *(uint8_t*)0x7fff001fedfa = t419;
    *(uint8_t*)0x7fff001fedf9 = t420;
    *(uint64_t*)0x7fff001fedf8 = v3800;

    // 0x141edef74: mov ecx, r8d
    *(bytes<0>*)<sym> = t421;

    // 0x141edef77: and ecx, edx
    *(bytes<0>*)<sym> = t422;

    // 0x141edef7b: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t423;
    *(uint8_t*)0x7fff001fee1a = t424;
    *(uint8_t*)0x7fff001fee19 = t425;
    *(uint32_t*)0x7fff001fee18 = v3869;

    // 0x141edef80: cmp eax, ebx
    *(bytes<0>*)<sym> = t426;

    // 0x141edef85: add r13d, edx
    *(bytes<0>*)<sym> = t427;

    // 0x141edef88: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x141edef8f: lea r12d, [r8 + r13]
    *(bytes<0>*)<sym> = t428;

    // 0x141edefa2: and ecx, eax
    *(bytes<0>*)<sym> = t429;

    // 0x141edefaf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t430;
    *(uint8_t*)0x7fff001fee16 = t431;
    *(uint8_t*)0x7fff001fee15 = t432;
    *(uint8_t*)0x7fff001fee14 = t433;
    *(uint8_t*)0x7fff001fee13 = t434;
    *(uint8_t*)0x7fff001fee12 = t435;
    *(uint8_t*)0x7fff001fee11 = t436;
    *(uint64_t*)0x7fff001fee10 = v3961;

    // 0x141edefb3: add r9d, eax
    *(bytes<0>*)<sym> = t437;

    // 0x141edefb8: cmp edi, ecx
    *(bytes<0>*)<sym> = t438;

    // 0x141edefbf: test r13d, 0xffffff
    *(bytes<0>*)<sym> = t439;

    // 0x141edefc9: and ecx, edx
    *(bytes<0>*)<sym> = t440;

    // 0x141edefcb: or ecx, eax
    *(bytes<0>*)<sym> = t441;

    // 0x141edefcd: add ecx, r9d
    *(bytes<0>*)<sym> = t442;

    // 0x141edeff5: mov eax, dword ptr [rax + rbx]
    *(bytes<0>*)<sym> = t443;

    // 0x141edeff8: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
    *(uint32_t*)0x7fff001fee20 = v4085;

    // 0x141edf0e6: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4353;

    // 0x141edf12e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4457;

    // 0x141edf136: lea r13d, [rdi + rax]
    *(bytes<0>*)<sym> = t444;

    // 0x141edf13f: and r13d, eax
    *(bytes<0>*)<sym> = t445;

    // 0x141edf148: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4200;

    // 0x141edf155: cmp dword ptr [rbp - 0x50], r13d
    *(bytes<0>*)<sym> = t446;

    // 0x141edf15c: add esi, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x141edf15e: add r8d, esi
    *(bytes<0>*)<sym> = t448;

    // 0x141edf172: add r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t449;

    // 0x141edf176: and edi, eax
    *(bytes<0>*)<sym> = t450;

    // 0x141edf17b: cmp dword ptr [rbp - 0x18], edi
    *(bytes<0>*)<sym> = t451;

    // 0x141edf184: test esi, 0xffffff
    *(bytes<0>*)<sym> = t452;

    // 0x141edf18e: and edi, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x141edf190: or edi, r10d
    *(bytes<0>*)<sym> = t454;

    // 0x141edf193: add edi, r8d
    *(bytes<0>*)<sym> = t455;

    // 0x141edf1f5: imul esi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t456;

    // 0x141edf1fc: imul esi, esi, 0x85de10b1
    *(bytes<0>*)<sym> = t457;

    // 0x141edf202: lea edi, [rcx + rsi]
    *(bytes<0>*)<sym> = t458;

    // 0x141edf205: add edi, 0x56f2e249
    *(bytes<0>*)<sym> = t459;

    // 0x141edf20d: shr ecx, 0x18
    *(bytes<0>*)<sym> = t460;

    // 0x141edf212: shr esi, 8
    *(bytes<0>*)<sym> = t461;

    // 0x141edf215: and esi, 0xffff00
    *(bytes<0>*)<sym> = t462;

    // 0x141edf21b: or esi, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x141edf21f: shl eax, 8
    *(bytes<0>*)<sym> = t464;

    // 0x141edf222: and eax, 0xffff0000
    *(bytes<0>*)<sym> = t465;

    // 0x141edf227: movzx ecx, si
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t467;

    // 0x141edf22a: lea esi, [rax + rcx]
    *(bytes<0>*)<sym> = t468;

    // 0x141edf22d: or eax, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x141edf22f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t470;
    *(uint8_t*)0x7fff001fecfe = t471;
    *(uint8_t*)0x7fff001fecfd = t472;
    *(uint8_t*)0x7fff001fecfc = t473;
    *(uint8_t*)0x7fff001fecfb = t474;
    *(uint8_t*)0x7fff001fecfa = t475;
    *(uint8_t*)0x7fff001fecf9 = t476;
    *(uint64_t*)0x7fff001fecf8 = v4833;

    // 0x141edf23a: add esi, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x141edf23f: and ecx, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x141edf245: add ecx, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x141edf24a: sub esi, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x141edf24f: shr r11d, 0xa
    *(bytes<0>*)<sym> = t481;

    // 0x141edf255: mov dword ptr [rbp - 0xc0], edi
    *(uint8_t*)0x7fff001fed73 = t482;
    *(uint8_t*)0x7fff001fed72 = t483;
    *(uint8_t*)0x7fff001fed71 = t484;
    *(uint8_t*)0x7fff001fed70 = t485;
    *(uint32_t*)0x7fff001fed70 = v4762;

    // 0x141edf25b: shl ecx, 6
    *(bytes<0>*)<sym> = t486;

    // 0x141edf25e: and r11d, 0x3f
    *(bytes<0>*)<sym> = t487;

    // 0x141edf262: or r11d, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x141edf26b: shr eax, 0x12
    *(bytes<0>*)<sym> = t489;

    // 0x141edf26e: and r11d, eax
    *(bytes<0>*)<sym> = t490;

    // 0x141edf276: and r10d, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x141edf279: and r8d, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x141edf27c: and esi, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x141edf289: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4993;

    // 0x141edf28d: shr r14d, 0x13
    *(bytes<0>*)<sym> = t494;

    // 0x141edf293: shr ecx, 0xb
    *(bytes<0>*)<sym> = t495;

    // 0x141edf298: shl edx, 5
    *(bytes<0>*)<sym> = t496;

    // 0x141edf29b: and ecx, 0x1f
    *(bytes<0>*)<sym> = t497;

    // 0x141edf29e: cmp r8d, esi
    *(bytes<0>*)<sym> = t498;

    // 0x141edf2a6: or ecx, edx
    *(bytes<0>*)<sym> = t499;

    // 0x141edf2a8: cmp r8d, r10d
    *(bytes<0>*)<sym> = t500;

    // 0x141edf2af: sub ecx, r11d
    *(bytes<0>*)<sym> = t501;

    // 0x141edf2b2: shl ecx, 0x13
    *(bytes<0>*)<sym> = t502;

    // 0x141edf2b5: or ecx, esi
    *(bytes<0>*)<sym> = t503;

    // 0x141edf2c8: mov dword ptr [rbp - 0xbc], r8d
    *(uint8_t*)0x7fff001fed77 = 0x24;
    *(uint8_t*)0x7fff001fed76 = 0x24;
    *(uint8_t*)0x7fff001fed75 = 0xa2;
    *(uint8_t*)0x7fff001fed74 = 0x14;
    *(uint32_t*)0x7fff001fed74 = 0x2424a214;

    // 0x141edf2cf: sub r8d, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x141edf2fa: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5175;

    // 0x141edf305: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5202;

    // 0x141edf328: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5235;

    // 0x141edf330: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5254;

    // 0x141edf358: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5294;

    // 0x141edf369: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xee;
    *(uint8_t*)0x7fff001fecee = 0xc;
    *(uint8_t*)0x7fff001feced = 0x28;
    *(uint8_t*)0x7fff001fecec = 0xb6;
    *(uint8_t*)0x7fff001feceb = 0x68;
    *(uint8_t*)0x7fff001fecea = 0xdc;
    *(uint8_t*)0x7fff001fece9 = 0x78;
    *(uint64_t*)0x7fff001fece8 = v5315;

    // 0x141edf381: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5337;

    // 0x141edf3a2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5375;

    // 0x141edf4a0: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5671;

    // 0x141edf4b2: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x4;

    // 0x141edf4be: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5711;

    // 0x141edf4d6: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x9b;
    *(uint8_t*)0x7fff001fece6 = 0x86;
    *(uint8_t*)0x7fff001fece5 = 0x7c;
    *(uint8_t*)0x7fff001fece4 = 0x5c;
    *(uint8_t*)0x7fff001fece3 = 0xb6;
    *(uint8_t*)0x7fff001fece2 = 0xb3;
    *(uint8_t*)0x7fff001fece1 = 0x58;
    *(uint64_t*)0x7fff001fece0 = v5735;

    // 0x141edf4ea: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x2a;
    *(uint8_t*)0x7fff001fed2e = 0xf2;
    *(uint8_t*)0x7fff001fed2d = 0x90;
    *(uint8_t*)0x7fff001fed2c = 0x31;
    *(uint8_t*)0x7fff001fed2b = 0x24;
    *(uint8_t*)0x7fff001fed2a = 0x44;
    *(uint8_t*)0x7fff001fed29 = 0x89;
    *(uint64_t*)0x7fff001fed28 = v5756;

    // 0x141edf4f9: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5777;

    // 0x141edf500: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x7b;
    *(uint8_t*)0x7fff001fecde = 0x14;
    *(uint8_t*)0x7fff001fecdd = 0x64;
    *(uint8_t*)0x7fff001fecdc = 0x8d;
    *(uint8_t*)0x7fff001fecdb = 0x95;
    *(uint8_t*)0x7fff001fecda = 0x99;
    *(uint8_t*)0x7fff001fecd9 = 0xa1;
    *(uint64_t*)0x7fff001fecd8 = v5792;

    // 0x141edf558: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5882;

    // 0x141edf560: mov dword ptr [rax + r13], r8d
    *(uint8_t*)0x7fff001fed33 = t505;
    *(uint8_t*)0x7fff001fed32 = t506;
    *(uint8_t*)0x7fff001fed31 = t507;
    *(uint32_t*)0x7fff001fed30 = v5101;

    // 0x141edf578: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd8040df08cea94c;

    // 0x141edf589: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5938;

    // 0x141edf653: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6176;

    // 0x141edf66b: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0x19;
    *(uint8_t*)0x7fff001fed05 = 0x74;
    *(uint8_t*)0x7fff001fed04 = 0x77;
    *(uint8_t*)0x7fff001fed03 = 0xbf;
    *(uint8_t*)0x7fff001fed02 = 0xcf;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v6208;

    // 0x141edf6bd: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xf7;
    *(uint8_t*)0x7fff001fed0e = 0xb2;
    *(uint8_t*)0x7fff001fed0d = 0x50;
    *(uint8_t*)0x7fff001fed0c = 0xab;
    *(uint8_t*)0x7fff001fed0b = 0xf5;
    *(uint8_t*)0x7fff001fed0a = 0xfa;
    *(uint8_t*)0x7fff001fed09 = 0x98;
    *(uint64_t*)0x7fff001fed08 = v6308;

    // 0x141edf6f9: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6376;

    // 0x141edf707: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x19;
    *(uint8_t*)0x7fff001fecf6 = 0x82;
    *(uint8_t*)0x7fff001fecf5 = 0xd0;
    *(uint8_t*)0x7fff001fecf4 = 0x71;
    *(uint8_t*)0x7fff001fecf3 = 0xf6;
    *(uint8_t*)0x7fff001fecf2 = 0x47;
    *(uint8_t*)0x7fff001fecf1 = 0x2d;
    *(uint64_t*)0x7fff001fecf0 = v6405;

    // 0x141edf72b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6455;

    // 0x141edf762: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x5e;
    *(uint8_t*)0x7fff001fed9e = 0xc1;
    *(uint8_t*)0x7fff001fed9d = 0xc;
    *(uint8_t*)0x7fff001fed9c = 0x54;
    *(uint8_t*)0x7fff001fed9b = 0xc;
    *(uint8_t*)0x7fff001fed9a = 0x30;
    *(uint8_t*)0x7fff001fed99 = 0xc3;
    *(uint64_t*)0x7fff001fed98 = v5686;

    // 0x141edf77a: mov ecx, esi
    *(bytes<0>*)<sym> = t508;

    // 0x141edf7a9: mov ecx, esi
    *(bytes<0>*)<sym> = t509;

    // 0x141edf7cf: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6643;

    // 0x141edf7d7: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v6656;

    // 0x141edf7f0: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6694;

    // 0x141edf807: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t510;
    *(uint8_t*)0x7fff001fedde = t511;
    *(uint8_t*)0x7fff001feddd = t512;
    *(uint8_t*)0x7fff001feddc = t513;
    *(uint8_t*)0x7fff001feddb = t514;
    *(uint8_t*)0x7fff001fedda = t515;
    *(uint8_t*)0x7fff001fedd9 = t516;
    *(uint64_t*)0x7fff001fedd8 = v6484;

    // 0x141edf821: mov ecx, esi
    *(bytes<0>*)<sym> = t517;

    // 0x141edf842: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6799;

    // 0x141edf873: mov ecx, esi
    *(bytes<0>*)<sym> = t518;

    // 0x141edf88e: cmp r10, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x141edf8af: movups xmmword ptr [rcx + rbx], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x2b0d70309c139de4;

    // 0x141edf8c2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6938;

    // 0x141edf96d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x32;
    *(uint8_t*)0x7fff001fedb6 = 0xb4;
    *(uint8_t*)0x7fff001fedb5 = 0xa4;
    *(uint8_t*)0x7fff001fedb4 = 0x3d;
    *(uint8_t*)0x7fff001fedb3 = 0xa4;
    *(uint8_t*)0x7fff001fedb2 = 0x41;
    *(uint8_t*)0x7fff001fedb1 = 0x64;
    *(uint64_t*)0x7fff001fedb0 = v7125;

    // 0x141edf990: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7186;

    // 0x141edf9b8: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x3e;

    // 0x141edf9d0: mov qword ptr [rax + rbx], rcx
    *(uint64_t*)0x7fff001fed30 = v7251;

    // 0x141edf9dc: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7fff001fed37 = 0x6a;
    *(uint8_t*)0x7fff001fed36 = 0xf5;
    *(uint8_t*)0x7fff001fed35 = 0xf;
    *(uint8_t*)0x7fff001fed34 = 0xcf;
    *(uint8_t*)0x7fff001fed33 = 0xa3;
    *(uint8_t*)0x7fff001fed32 = 0xf4;
    *(uint8_t*)0x7fff001fed31 = 0x51;
    *(uint64_t*)0x7fff001fed30 = v7264;

    // 0x141edf9f7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7299;

    // 0x141edfa33: mov ecx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x141edfa42: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t521;
    *(uint8_t*)0x7fff001fee16 = t522;
    *(uint8_t*)0x7fff001fee15 = t523;
    *(uint8_t*)0x7fff001fee14 = t524;
    *(uint8_t*)0x7fff001fee13 = t525;
    *(uint8_t*)0x7fff001fee12 = t526;
    *(uint8_t*)0x7fff001fee11 = t527;
    *(uint64_t*)0x7fff001fee10 = v7407;

    // 0x141edfa97: mov ecx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x141edfac6: mov ecx, esi
    *(bytes<0>*)<sym> = t529;

    // 0x141edfafc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7616;

    // 0x141edfb14: cmp r10, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x141edfb3e: mov ecx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x141edfb5d: cmp r15, rcx
    *(bytes<0>*)<sym> = t532;

    // 0x141edfb87: mov ecx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x141edfba0: cmp r15, rcx
    *(bytes<0>*)<sym> = t534;

    // 0x141edfbab: and ecx, r13d
    *(bytes<0>*)<sym> = t535;

    // 0x141edfbb4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7833;

    // 0x141edfbd8: mov ecx, esi
    *(bytes<0>*)<sym> = t536;

    // 0x141edfc16: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xd9;
    *(uint8_t*)0x7fff001fedd6 = 0x8c;
    *(uint8_t*)0x7fff001fedd5 = 0x12;
    *(uint8_t*)0x7fff001fedd4 = 0x8;
    *(uint8_t*)0x7fff001fedd3 = 0x37;
    *(uint8_t*)0x7fff001fedd2 = 0x5b;
    *(uint8_t*)0x7fff001fedd1 = 0xe2;
    *(uint64_t*)0x7fff001fedd0 = v7976;

    // 0x141edfc30: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8009;

    // 0x141edfc47: and ecx, eax
    *(bytes<0>*)<sym> = t537;

    // 0x141edfc4f: shl eax, 0x18
    *(bytes<0>*)<sym> = t538;

    // 0x141edfc52: or ecx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x141edfc81: mov ecx, eax
    *(bytes<0>*)<sym> = t540;

    // 0x141edfcb4: mov ecx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x141edfd0d: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7577;

    // 0x141edfd69: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t542;
    *(uint8_t*)0x7fff001fede6 = t543;
    *(uint8_t*)0x7fff001fede5 = t544;
    *(uint8_t*)0x7fff001fede4 = t545;
    *(uint8_t*)0x7fff001fede3 = t546;
    *(uint8_t*)0x7fff001fede2 = t547;
    *(uint8_t*)0x7fff001fede1 = t548;
    *(uint64_t*)0x7fff001fede0 = v8384;

    // 0x141edfe0e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t549;
    *(uint8_t*)0x7fff001fed86 = t550;
    *(uint8_t*)0x7fff001fed85 = t551;
    *(uint8_t*)0x7fff001fed84 = t552;
    *(uint8_t*)0x7fff001fed83 = t553;
    *(uint8_t*)0x7fff001fed82 = t554;
    *(uint8_t*)0x7fff001fed81 = t555;
    *(uint64_t*)0x7fff001fed80 = v8573;

    // 0x141edffa3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t556;
    *(uint8_t*)0x7fff001fee1e = t557;
    *(uint8_t*)0x7fff001fee1d = t558;
    *(uint8_t*)0x7fff001fee1c = t559;
    *(uint8_t*)0x7fff001fee1b = t560;
    *(uint8_t*)0x7fff001fee1a = t561;
    *(uint8_t*)0x7fff001fee19 = t562;
    *(uint64_t*)0x7fff001fee18 = v8993;

    // 0x141ee0001: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x3d;
    *(uint8_t*)0x7fff001fee26 = 0x49;
    *(uint8_t*)0x7fff001fee25 = 0xc6;
    *(uint8_t*)0x7fff001fee24 = 0xf9;
    *(uint8_t*)0x7fff001fee23 = 0xc5;
    *(uint8_t*)0x7fff001fee22 = 0x6b;
    *(uint8_t*)0x7fff001fee21 = 0x80;
    *(uint64_t*)0x7fff001fee20 = v9065;

    // 0x141ee000c: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = 0x3d;
    *(uint8_t*)0x7fff001fee46 = 0x49;
    *(uint8_t*)0x7fff001fee45 = 0xc6;
    *(uint8_t*)0x7fff001fee44 = 0xf9;
    *(uint8_t*)0x7fff001fee43 = 0xc5;
    *(uint8_t*)0x7fff001fee42 = 0x6b;
    *(uint8_t*)0x7fff001fee41 = 0x80;
    *(uint64_t*)0x7fff001fee40 = v9065;

    // 0x141ee0013: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t563;
    *(uint8_t*)0x7fff001fee4e = t564;
    *(uint8_t*)0x7fff001fee4d = t565;
    *(uint8_t*)0x7fff001fee4c = t566;
    *(uint8_t*)0x7fff001fee4b = t567;
    *(uint8_t*)0x7fff001fee4a = t568;
    *(uint8_t*)0x7fff001fee49 = t569;
    *(uint64_t*)0x7fff001fee48 = v9091;

    // 0x141ee0017: mov qword ptr [r15 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v8549;

    // 0x141ee0022: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t570;
    *(uint8_t*)0x7fff001feece = t571;
    *(uint8_t*)0x7fff001feecd = t572;
    *(uint8_t*)0x7fff001feecc = t573;
    *(uint8_t*)0x7fff001feecb = t574;
    *(uint8_t*)0x7fff001feeca = t575;
    *(uint8_t*)0x7fff001feec9 = t576;
    *(uint64_t*)0x7fff001feec8 = v9115;

    // 0x141ee0029: mov qword ptr [r15 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8666;

    // 0x141ee0030: mov qword ptr [r15 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v8799;

    // 0x141ee0037: mov qword ptr [r15 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v8926;

    // 0x141ee003e: mov qword ptr [r15 + 0x108], r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9027;

    // 0x141ee0098: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t577;
    *(uint8_t*)0x7fff001fef66 = t578;
    *(uint8_t*)0x7fff001fef65 = t579;
    *(uint8_t*)0x7fff001fef64 = t580;
    *(uint8_t*)0x7fff001fef63 = t581;
    *(uint8_t*)0x7fff001fef62 = t582;
    *(uint8_t*)0x7fff001fef61 = t583;
    *(uint64_t*)0x7fff001fef60 = v9253;

    // 0x141ee00c3: mov qword ptr [r15 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9288;

    // 0x141ee00cd: mov qword ptr [r15 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t584;
    *(uint8_t*)0x7fff001fef96 = t585;
    *(uint8_t*)0x7fff001fef95 = t586;
    *(uint8_t*)0x7fff001fef94 = t587;
    *(uint8_t*)0x7fff001fef93 = t588;
    *(uint8_t*)0x7fff001fef92 = t589;
    *(uint8_t*)0x7fff001fef91 = t590;
    *(uint64_t*)0x7fff001fef90 = v9303;

    // 0x141ee00d7: mov qword ptr [r15 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t591;
    *(uint8_t*)0x7fff001fef9e = t592;
    *(uint8_t*)0x7fff001fef9d = t593;
    *(uint8_t*)0x7fff001fef9c = t594;
    *(uint8_t*)0x7fff001fef9b = t595;
    *(uint8_t*)0x7fff001fef9a = t596;
    *(uint8_t*)0x7fff001fef99 = t597;
    *(uint64_t*)0x7fff001fef98 = v9322;

    // 0x141ee01d4: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v9632;

    // 0x141ee025b: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xd6;
    *(uint8_t*)0x7fff001fefde = 0xdb;
    *(uint8_t*)0x7fff001fefdd = 0x59;
    *(uint8_t*)0x7fff001fefdc = 0xf8;
    *(uint8_t*)0x7fff001fefdb = 0x46;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0x91;
    *(uint64_t*)0x7fff001fefd8 = v9773;

    // 0x14045a99c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xa9;
    *(uint64_t*)0x7fff001fee38 = 0x14045a9a1;

    // 0x14045a9a9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xa9;
    *(uint64_t*)0x7fff001feff8 = 0x14045a9ad;

    // 0x13ba: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff02c = 0x28;
```

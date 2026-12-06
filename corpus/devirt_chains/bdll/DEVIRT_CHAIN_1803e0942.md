# Devirtualized pseudocode — chain bdll_1803e0942

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e0942` |
| seed | `0x11dc0c89e85a8ad3` |
| insns_emulated | `3989` |
| expected_insns | `1288` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd889a12d761300a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1209 |
| raw mem_writes | 6712 |
| stmts after lifting | 2801 |
| constant-only writes before fold | 1534 |
| constant-only writes after fold  | 1534 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 888 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0xe55367472cd1949a
   rcx = 0x6082b64dec6f5400
   rdx = 0x12
   r12 = 0xe7a88834d2c40f4a
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xd889a12d761300a4
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2878)
    t2 = (v2901 + v2880)
    t3 = (v2927 + v2919)
    t4 = (v2991 + v2805)
    t5 = (v3003 >> 0x28)
    t6 = (v3103 & v3023)
    t7 = concat(0x0, (((~(v3132) & ~(v3136)) == 1) ? 0x1 : 0x0))
    t8 = (v3149 >> 0x17)
    t9 = (v3151 & v3158)
   t10 = (v3191 & v3158)
   t11 = (v3147 >> 0x2e)
   t12 = (v3901 - 0x1)
   t13 = (v3899 & v3620)
   t14 = zext<?>(v3940)
   t15 = zext<?>(v3978)
   t16 = (v3909 & v3620)
   t17 = zext<?>(v4099)
   t18 = zext<?>(v4191)
   t19 = zext<?>(v4199)
   t20 = zext<?>(v4207)
   t21 = (v4215 >> 0x3f)
   t22 = zext<?>(v4224)
   t23 = concat(extract<63:8>(v4225), (extract<7:0>(v4217) ^ extract<7:0>(v4207)))
   t24 = concat(0x0, extract<7:0>(v4217))
   t25 = concat(0x0, (extract<7:0>(v4217) ^ extract<7:0>(v4207)))
   t26 = concat(0x0, ((extract<7:0>(v4217) ^ extract<7:0>(v4207)) & extract<7:0>(v4217)))
   t27 = concat(0x0, (((extract<7:0>(v4217) ^ extract<7:0>(v4207)) & extract<7:0>(v4217)) ^ extract<7:0>(v4207)))
   t28 = (v4097 << 0x28)
   t29 = (v4663 + v3923)
   t30 = (v4680 ^ v4678)
   t31 = (v4682 * v4678)
   t32 = (v4693 >> 0x3c)
   t33 = (v4702 >> 0x20)
   t34 = (v4704 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
   t35 = (v4711 ^ v4689)
   t36 = (v4727 ^ v4725)
   t37 = (v4729 * v4725)
   t38 = (v4740 >> 0x3c)
   t39 = (v4749 >> 0x20)
   t40 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t41 = (v4718 * v4678)
   t42 = (v4758 ^ v4736)
   t43 = (v4769 * v4725)
   t44 = (v4765 ^ v4776)
   t45 = (v4789 ^ v4787)
   t46 = (v4791 * v4787)
   t47 = (v4802 >> 0x3c)
   t48 = (v4811 >> 0x20)
   t49 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t50 = (v4827 ^ v4780)
   t51 = (v4820 ^ v4798)
   t52 = (v4836 * v4787)
   t53 = (v4843 ^ v4776)
   t54 = (v4854 ^ v4847)
   t55 = (v4856 | v4829)
   t56 = (v4670 ^ v4870)
   t57 = (v4872 * v4870)
   t58 = (v4883 >> 0x3c)
   t59 = (v4892 >> 0x20)
   t60 = (v4894 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
   t61 = (v4901 ^ v4879)
   t62 = (v4908 * v4870)
   t63 = (v4915 ^ v4776)
   t64 = (v4926 ^ v4919)
   t65 = (v4928 | v4863)
   t66 = concat(0x0, ~((((extract<7:0>(v4217) ^ extract<7:0>(v4207)) & extract<7:0>(v4217)) ^ extract<7:0>(v4207))))
   t67 = concat(extract<63:8>(v4935), ((v4940 == 0) ? 0x1 : 0x0))
   t68 = concat(extract<63:8>(v4935), (((v4940 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4217) ^ extract<7:0>(v4207)) & extract<7:0>(v4217)) ^ extract<7:0>(v4207)))))
   t69 = concat(extract<63:8>(v4217), (extract<7:0>(v4217) ^ (((v4940 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4217) ^ extract<7:0>(v4207)) & extract<7:0>(v4217)) ^ extract<7:0>(v4207))))))
   t70 = concat(extract<63:8>(v4217), ((extract<7:0>(v4217) ^ (((v4940 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4217) ^ extract<7:0>(v4207)) & extract<7:0>(v4217)) ^ extract<7:0>(v4207))))) & extract<7:0>(v4217)))
   t71 = concat(extract<63:8>(v4217), (((extract<7:0>(v4217) ^ (((v4940 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4217) ^ extract<7:0>(v4207)) & extract<7:0>(v4217)) ^ extract<7:0>(v4207))))) & extract<7:0>(v4217)) ^ (((v4940 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4217) ^ extract<7:0>(v4207)) & extract<7:0>(v4217)) ^ extract<7:0>(v4207))))))
   t72 = zext<?>(v5029)
   t73 = (v5038 * v5030)
   t74 = -(v5046)
   t75 = (v5084 + v5065)
   t76 = (v5263 ^ v2054)
   t77 = (v5468 * v5150)
   t78 = (v5687 * v5491)
   t79 = (v5677 + v5695)
   t80 = (v5763 ^ v5759)
   t81 = (v5765 * v5759)
   t82 = (v5776 >> 0x3c)
   t83 = (v5785 >> 0x20)
   t84 = (v5787 >> (zext<64>(extract<7:0>(v5778)) & 0x3f))
   t85 = (v5794 ^ v5772)
   t86 = (v5801 * v5759)
   t87 = (v5814 ^ v5812)
   t88 = (v5816 * v5812)
   t89 = (v5827 >> 0x3c)
   t90 = (v5836 >> 0x20)
   t91 = (v5838 >> (zext<64>(extract<7:0>(v5829)) & 0x3f))
   t92 = (v5845 ^ v5823)
   t93 = (v5852 * v5812)
   t94 = (v5808 ^ v5859)
   t95 = (v5872 ^ v5870)
   t96 = (v5874 * v5870)
   t97 = (v5885 >> 0x3c)
   t98 = (v5894 >> 0x20)
   t99 = (v5896 >> (zext<64>(extract<7:0>(v5887)) & 0x3f))
  t100 = (v5910 ^ v5863)
  t101 = (v5903 ^ v5881)
  t102 = (v5930 * v5870)
  t103 = (v5937 ^ v5859)
  t104 = (v5948 ^ v5941)
  t105 = (v5996 + v5988)
  t106 = (v5912 | v5950)
  t107 = concat(0x0, ((v6015 == 1) ? 0x1 : 0x0))
  t108 = (v6021 ^ v6019)
  t109 = (v6023 * v6019)
  t110 = (v6034 >> 0x3c)
  t111 = (v6043 >> 0x20)
  t112 = (v6045 >> (zext<64>(extract<7:0>(v6036)) & 0x3f))
  t113 = (v6052 ^ v6030)
  t114 = (v6059 * v6019)
  t115 = concat(0x0, (0x1 & ((v6015 == 1) ? 0x1 : 0x0)))
  t116 = (v6066 ^ v5859)
  t117 = (v6084 ^ v6077)
  t118 = concat(0x0, ((v6098 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v6116)
  t120 = (v5761 ^ v6119)
  t121 = (v6121 * v6119)
  t122 = (v6132 >> 0x3c)
  t123 = (v6141 >> 0x20)
  t124 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
  t125 = zext<?>(v6157)
  t126 = (v6150 ^ v6128)
  t127 = (v6176 * v6119)
  t128 = (v6183 ^ v5859)
  t129 = (v6187 + v5988)
  t130 = (v6194 - v6006)
  t131 = (v6223 + v6215)
  t132 = (v6225 * v6158)
  t133 = (v6006 + v6420)
  t134 = (v6448 - v6435)
  t135 = (v6469 + v6450)
  t136 = (v6760 + v5988)
  t137 = (v6767 - v6006)
  t138 = (v6775 - v6420)
  t139 = (v6783 - v6496)
  t140 = (v6799 + v6791)
  t141 = (v8308 - v8306)
  t142 = (v8328 + v8320)
  t143 = (v8338 + v6595)
  t144 = (v8348 + v6435)
  t145 = (v8356 + v8306)
  t146 = (v8382 + v8380)
  t147 = (v8384 + v8392)
  t148 = (v8415 - v8417)
  t149 = (v8427 + v8417)
  t150 = (v8450 | v5970)
  t151 = (v8474 + v5065)
  t152 = (v8502 | v8452)
  t153 = (v8516 * v8509)
  t154 = (v8481 - v8518)
  t155 = (v8532 + v8522)
  t156 = (v8544 + v8530)
  t157 = (v8552 + v8560)
  t158 = (v8660 * v8509)
  t159 = (v8652 - v8662)
  t160 = (v8674 + v8682)
  t161 = (v8696 | v5912)
  t162 = (v8707 - v8705)
  t163 = (v8698 | v5950)
  t164 = concat(extract<63:8>(v8741), ((v8746 == 0) ? 0x1 : 0x0))
  t165 = concat(extract<63:8>(v8741), (((v8746 == 0) ? 0x1 : 0x0) & 0xe8))
  t166 = zext<?>(v8815)
  t167 = (v8816 | v8721)
  t168 = (v8818 | v8299)
  t169 = (v8825 * v8709)
  t170 = (v8832 + v8705)
  t171 = (v8855 - v8857)
  t172 = (v8867 + v8857)
  t173 = -(v8939)
  t174 = (v8939 + v8949)
  t175 = (v8955 - v8949)
  t176 = (v8988 + v8963)
  t177 = (v9030 | v8509)
  t178 = concat(extract<63:8>(v9041), (v5028 ^ 0x1))
  t179 = zext<?>(v9051)
  t180 = (v9052 | v9032)
  t181 = (v9054 * v9063)
  t182 = (v9071 + v9028)
  t183 = (v9344 * v9346)
  t184 = (v9348 + v6621)
  t185 = (v9342 * v9360)
  t186 = (v9366 + v9362)
  t187 = (v9368 * v8452)
  t188 = (v9362 - v9376)
  t189 = (v9388 + v9380)
  t190 = (v9380 - v9398)
  t191 = (v9346 + v9402)
  t192 = (v9434 + v9432)
  t193 = (v9376 + v9352)
  t194 = (v9448 + v9398)
  t195 = (v9464 + v9444)
  t196 = (v9480 + v9472)
  t197 = (v9482 + v8396)
  t198 = (v9692 * v9690)
  t199 = (v9698 >> 0x20)
  t200 = (v9707 >> 0x3c)
  t201 = (v9700 >> (zext<64>(extract<7:0>(v9709)) & 0x3f))
  t202 = (v9716 ^ v9694)
  t203 = (v9723 * v9690)
  t204 = (v9730 ^ v9552)
  t205 = (v9688 << 0x2b)
  t206 = (v9686 | v9741)
  t207 = (v9765 * v9734)
  t208 = (v9771 ^ v9552)
  t209 = (v9773 ^ v9767)
  t210 = (v9787 * v9734)
  t211 = (v9793 - v9789)
  t212 = extract<63:56>(v2059)
  t213 = extract<55:48>(v2059)
  t214 = extract<47:40>(v2059)
  t215 = extract<39:32>(v2059)
  t216 = extract<31:24>(v2059)
  t217 = extract<23:16>(v2059)
  t218 = extract<15:8>(v2059)
  t219 = extract<63:56>(v2050)
  t220 = extract<55:48>(v2050)
  t221 = extract<47:40>(v2050)
  t222 = extract<39:32>(v2050)
  t223 = extract<31:24>(v2050)
  t224 = extract<23:16>(v2050)
  t225 = extract<15:8>(v2050)
  t226 = extract<63:56>(v2056)
  t227 = extract<55:48>(v2056)
  t228 = extract<47:40>(v2056)
  t229 = extract<39:32>(v2056)
  t230 = extract<31:24>(v2056)
  t231 = extract<23:16>(v2056)
  t232 = extract<15:8>(v2056)
  t233 = extract<63:56>(v2048)
  t234 = extract<55:48>(v2048)
  t235 = extract<47:40>(v2048)
  t236 = extract<39:32>(v2048)
  t237 = extract<31:24>(v2048)
  t238 = extract<23:16>(v2048)
  t239 = extract<15:8>(v2048)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v2055)
  t248 = extract<55:48>(v2055)
  t249 = extract<47:40>(v2055)
  t250 = extract<39:32>(v2055)
  t251 = extract<31:24>(v2055)
  t252 = extract<23:16>(v2055)
  t253 = extract<15:8>(v2055)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2051)
  t262 = extract<55:48>(v2051)
  t263 = extract<47:40>(v2051)
  t264 = extract<39:32>(v2051)
  t265 = extract<31:24>(v2051)
  t266 = extract<23:16>(v2051)
  t267 = extract<15:8>(v2051)
  t268 = extract<63:56>(v2247)
  t269 = extract<55:48>(v2247)
  t270 = extract<47:40>(v2247)
  t271 = extract<39:32>(v2247)
  t272 = extract<31:24>(v2247)
  t273 = extract<23:16>(v2247)
  t274 = extract<15:8>(v2247)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2057)
  t290 = extract<55:48>(v2057)
  t291 = extract<47:40>(v2057)
  t292 = extract<39:32>(v2057)
  t293 = extract<31:24>(v2057)
  t294 = extract<23:16>(v2057)
  t295 = extract<15:8>(v2057)
  t296 = extract<63:56>(v2805)
  t297 = extract<55:48>(v2805)
  t298 = extract<47:40>(v2805)
  t299 = extract<39:32>(v2805)
  t300 = extract<31:24>(v2805)
  t301 = extract<23:16>(v2805)
  t302 = extract<15:8>(v2805)
  t303 = extract<63:56>(v2831)
  t304 = extract<55:48>(v2831)
  t305 = extract<47:40>(v2831)
  t306 = extract<39:32>(v2831)
  t307 = extract<31:24>(v2831)
  t308 = extract<23:16>(v2831)
  t309 = extract<15:8>(v2831)
  t310 = extract<63:56>(v2880)
  t311 = extract<55:48>(v2880)
  t312 = extract<47:40>(v2880)
  t313 = extract<39:32>(v2880)
  t314 = extract<31:24>(v2880)
  t315 = extract<23:16>(v2880)
  t316 = extract<15:8>(v2880)
  t317 = extract<63:56>(v2937)
  t318 = extract<55:48>(v2937)
  t319 = extract<47:40>(v2937)
  t320 = extract<39:32>(v2937)
  t321 = extract<31:24>(v2937)
  t322 = extract<23:16>(v2937)
  t323 = extract<15:8>(v2937)
  t324 = extract<63:56>(v3005)
  t325 = extract<55:48>(v3005)
  t326 = extract<47:40>(v3005)
  t327 = extract<39:32>(v3005)
  t328 = extract<31:24>(v3005)
  t329 = extract<23:16>(v3005)
  t330 = extract<15:8>(v3005)
  t331 = extract<63:56>(v3084)
  t332 = extract<55:48>(v3084)
  t333 = extract<47:40>(v3084)
  t334 = extract<39:32>(v3084)
  t335 = extract<31:24>(v3084)
  t336 = extract<23:16>(v3084)
  t337 = extract<15:8>(v3084)
  t338 = extract<63:56>(v3105)
  t339 = extract<55:48>(v3105)
  t340 = extract<47:40>(v3105)
  t341 = extract<39:32>(v3105)
  t342 = extract<31:24>(v3105)
  t343 = extract<23:16>(v3105)
  t344 = extract<15:8>(v3105)
  t345 = -(v3105)
  t346 = extract<31:0>(v3138)
  t347 = ((extract<31:0>(v3938) + 0xffffffff) + 0x1)
  t348 = (v3923 - v3105)
  t349 = extract<63:56>(v3923)
  t350 = extract<55:48>(v3923)
  t351 = extract<47:40>(v3923)
  t352 = extract<39:32>(v3923)
  t353 = extract<31:24>(v3923)
  t354 = extract<23:16>(v3923)
  t355 = extract<15:8>(v3923)
  t356 = ((v3940 + extract<31:0>(v3138)) + zext<?>(v3959))
  t357 = (v3989 - v3965)
  t358 = (v3978 + zext<?>(v4091))
  t359 = (v4099 - 0x1)
  t360 = (v4191 >> 0x17)
  t361 = (v4199 & 0x1)
  t362 = extract<31:0>(v4217)
  t363 = (((extract<7:0>(v4217) ^ (((v4940 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4217) ^ extract<7:0>(v4207)) & extract<7:0>(v4217)) ^ extract<7:0>(v4207))))) & extract<7:0>(v4217)) ^ (((v4940 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4217) ^ extract<7:0>(v4207)) & extract<7:0>(v4217)) ^ extract<7:0>(v4207)))))
  t364 = zext<?>(v5028)
  t365 = extract<63:56>(v5046)
  t366 = extract<55:48>(v5046)
  t367 = extract<47:40>(v5046)
  t368 = extract<39:32>(v5046)
  t369 = extract<31:24>(v5046)
  t370 = extract<23:16>(v5046)
  t371 = extract<15:8>(v5046)
  t372 = extract<63:56>(v5065)
  t373 = extract<55:48>(v5065)
  t374 = extract<47:40>(v5065)
  t375 = extract<39:32>(v5065)
  t376 = extract<31:24>(v5065)
  t377 = extract<23:16>(v5065)
  t378 = extract<15:8>(v5065)
  t379 = extract<63:56>(v5086)
  t380 = extract<55:48>(v5086)
  t381 = extract<47:40>(v5086)
  t382 = extract<39:32>(v5086)
  t383 = extract<31:24>(v5086)
  t384 = extract<23:16>(v5086)
  t385 = extract<15:8>(v5086)
  t386 = extract<63:56>(v5410)
  t387 = extract<55:48>(v5410)
  t388 = extract<47:40>(v5410)
  t389 = extract<39:32>(v5410)
  t390 = extract<31:24>(v5410)
  t391 = extract<23:16>(v5410)
  t392 = extract<15:8>(v5410)
  t393 = extract<63:56>(v5430)
  t394 = extract<55:48>(v5430)
  t395 = extract<47:40>(v5430)
  t396 = extract<39:32>(v5430)
  t397 = extract<31:24>(v5430)
  t398 = extract<23:16>(v5430)
  t399 = extract<15:8>(v5430)
  t400 = extract<63:56>(v5451)
  t401 = extract<55:48>(v5451)
  t402 = extract<47:40>(v5451)
  t403 = extract<39:32>(v5451)
  t404 = extract<31:24>(v5451)
  t405 = extract<23:16>(v5451)
  t406 = extract<15:8>(v5451)
  t407 = extract<63:56>(v5476)
  t408 = extract<55:48>(v5476)
  t409 = extract<47:40>(v5476)
  t410 = extract<39:32>(v5476)
  t411 = extract<31:24>(v5476)
  t412 = extract<23:16>(v5476)
  t413 = extract<15:8>(v5476)
  t414 = extract<63:56>(v5150)
  t415 = extract<55:48>(v5150)
  t416 = extract<47:40>(v5150)
  t417 = extract<39:32>(v5150)
  t418 = extract<31:24>(v5029)
  t419 = extract<23:16>(v5029)
  t420 = extract<15:8>(v5029)
  t421 = extract<63:56>(v5912)
  t422 = extract<55:48>(v5912)
  t423 = extract<47:40>(v5912)
  t424 = extract<39:32>(v5912)
  t425 = extract<31:24>(v5912)
  t426 = extract<23:16>(v5912)
  t427 = extract<15:8>(v5912)
  t428 = extract<63:56>(v5950)
  t429 = extract<55:48>(v5950)
  t430 = extract<47:40>(v5950)
  t431 = extract<39:32>(v5950)
  t432 = extract<31:24>(v5950)
  t433 = extract<23:16>(v5950)
  t434 = extract<15:8>(v5950)
  t435 = extract<63:56>(v6093)
  t436 = extract<55:48>(v6093)
  t437 = extract<47:40>(v6093)
  t438 = extract<39:32>(v6093)
  t439 = extract<31:24>(v6093)
  t440 = extract<23:16>(v6093)
  t441 = extract<15:8>(v6093)
  t442 = (0x1 & ((v6015 == 1) ? 0x1 : 0x0))
  t443 = zext<?>(v6115)
  t444 = (extract<31:0>(v6113) & v6116)
  t445 = extract<63:56>(v6158)
  t446 = extract<55:48>(v6158)
  t447 = extract<47:40>(v6158)
  t448 = extract<39:32>(v6158)
  t449 = extract<31:24>(v6157)
  t450 = extract<23:16>(v6157)
  t451 = extract<15:8>(v6157)
  t452 = extract<63:56>(v5988)
  t453 = extract<55:48>(v5988)
  t454 = extract<47:40>(v5988)
  t455 = extract<39:32>(v5988)
  t456 = extract<31:24>(v5988)
  t457 = extract<23:16>(v5988)
  t458 = extract<15:8>(v5988)
  t459 = extract<63:56>(v6435)
  t460 = extract<55:48>(v6435)
  t461 = extract<47:40>(v6435)
  t462 = extract<39:32>(v6435)
  t463 = extract<31:24>(v6435)
  t464 = extract<23:16>(v6435)
  t465 = extract<15:8>(v6435)
  t466 = extract<63:56>(v6450)
  t467 = extract<55:48>(v6450)
  t468 = extract<47:40>(v6450)
  t469 = extract<39:32>(v6450)
  t470 = extract<31:24>(v6450)
  t471 = extract<23:16>(v6450)
  t472 = extract<15:8>(v6450)
  t473 = extract<63:56>(v6492)
  t474 = extract<55:48>(v6492)
  t475 = extract<47:40>(v6492)
  t476 = extract<39:32>(v6492)
  t477 = extract<31:24>(v6492)
  t478 = extract<23:16>(v6492)
  t479 = extract<15:8>(v6492)
  t480 = extract<63:56>(v6608)
  t481 = extract<55:48>(v6608)
  t482 = extract<47:40>(v6608)
  t483 = extract<39:32>(v6608)
  t484 = extract<31:24>(v6608)
  t485 = extract<23:16>(v6608)
  t486 = extract<15:8>(v6608)
  t487 = extract<63:56>(v6634)
  t488 = extract<55:48>(v6634)
  t489 = extract<47:40>(v6634)
  t490 = extract<39:32>(v6634)
  t491 = extract<31:24>(v6634)
  t492 = extract<23:16>(v6634)
  t493 = extract<15:8>(v6634)
  t494 = extract<63:56>(v6647)
  t495 = extract<55:48>(v6647)
  t496 = extract<47:40>(v6647)
  t497 = extract<39:32>(v6647)
  t498 = extract<31:24>(v6647)
  t499 = extract<23:16>(v6647)
  t500 = extract<15:8>(v6647)
  t501 = extract<63:56>(v8396)
  t502 = extract<55:48>(v8396)
  t503 = extract<47:40>(v8396)
  t504 = extract<39:32>(v8396)
  t505 = extract<31:24>(v8396)
  t506 = extract<23:16>(v8396)
  t507 = extract<15:8>(v8396)
  t508 = extract<63:56>(v8431)
  t509 = extract<55:48>(v8431)
  t510 = extract<47:40>(v8431)
  t511 = extract<39:32>(v8431)
  t512 = extract<31:24>(v8431)
  t513 = extract<23:16>(v8431)
  t514 = extract<15:8>(v8431)
  t515 = extract<63:56>(v8452)
  t516 = extract<55:48>(v8452)
  t517 = extract<47:40>(v8452)
  t518 = extract<39:32>(v8452)
  t519 = extract<31:24>(v8452)
  t520 = extract<23:16>(v8452)
  t521 = extract<15:8>(v8452)
  t522 = extract<63:56>(v8750)
  t523 = extract<55:48>(v8750)
  t524 = extract<47:40>(v8750)
  t525 = extract<39:32>(v8750)
  t526 = extract<31:24>(v8750)
  t527 = extract<23:16>(v8750)
  t528 = extract<15:8>(v8750)
  t529 = extract<63:56>(v8763)
  t530 = extract<55:48>(v8763)
  t531 = extract<47:40>(v8763)
  t532 = extract<39:32>(v8763)
  t533 = extract<31:24>(v8763)
  t534 = extract<23:16>(v8763)
  t535 = extract<15:8>(v8763)
  t536 = extract<63:56>(v8564)
  t537 = extract<55:48>(v8564)
  t538 = extract<47:40>(v8564)
  t539 = extract<39:32>(v8564)
  t540 = extract<31:24>(v8564)
  t541 = extract<23:16>(v8564)
  t542 = extract<15:8>(v8564)
  t543 = extract<63:56>(v8694)
  t544 = extract<55:48>(v8694)
  t545 = extract<47:40>(v8694)
  t546 = extract<39:32>(v8694)
  t547 = extract<31:24>(v8694)
  t548 = extract<23:16>(v8694)
  t549 = extract<15:8>(v8694)
  t550 = (((v8746 == 0) ? 0x1 : 0x0) & 0xe8)
  t551 = zext<?>(v8814)
  t552 = extract<63:56>(v8836)
  t553 = extract<55:48>(v8836)
  t554 = extract<47:40>(v8836)
  t555 = extract<39:32>(v8836)
  t556 = extract<31:24>(v8836)
  t557 = extract<23:16>(v8836)
  t558 = extract<15:8>(v8836)
  t559 = extract<63:56>(v8871)
  t560 = extract<55:48>(v8871)
  t561 = extract<47:40>(v8871)
  t562 = extract<39:32>(v8871)
  t563 = extract<31:24>(v8871)
  t564 = extract<23:16>(v8871)
  t565 = extract<15:8>(v8871)
  t566 = extract<63:56>(v8992)
  t567 = extract<55:48>(v8992)
  t568 = extract<47:40>(v8992)
  t569 = extract<39:32>(v8992)
  t570 = extract<31:24>(v8992)
  t571 = extract<23:16>(v8992)
  t572 = extract<15:8>(v8992)
  t573 = (v5028 ^ 0x1)
  t574 = zext<?>(v9050)
  t575 = extract<63:56>(v9075)
  t576 = extract<55:48>(v9075)
  t577 = extract<47:40>(v9075)
  t578 = extract<39:32>(v9075)
  t579 = extract<31:24>(v9075)
  t580 = extract<23:16>(v9075)
  t581 = extract<15:8>(v9075)
  t582 = extract<63:56>(v9546)
  t583 = extract<55:48>(v9546)
  t584 = extract<47:40>(v9546)
  t585 = extract<39:32>(v9546)
  t586 = extract<31:24>(v9546)
  t587 = extract<23:16>(v9546)
  t588 = extract<15:8>(v9546)
  t589 = extract<63:56>(v9550)
  t590 = extract<55:48>(v9550)
  t591 = extract<47:40>(v9550)
  t592 = extract<39:32>(v9550)
  t593 = extract<31:24>(v9550)
  t594 = extract<23:16>(v9550)
  t595 = extract<15:8>(v9550)
  t596 = extract<63:56>(v9560)
  t597 = extract<55:48>(v9560)
  t598 = extract<47:40>(v9560)
  t599 = extract<39:32>(v9560)
  t600 = extract<31:24>(v9560)
  t601 = extract<23:16>(v9560)
  t602 = extract<15:8>(v9560)
  t603 = extract<63:56>(v9566)
  t604 = extract<55:48>(v9566)
  t605 = extract<47:40>(v9566)
  t606 = extract<39:32>(v9566)
  t607 = extract<31:24>(v9566)
  t608 = extract<23:16>(v9566)
  t609 = extract<15:8>(v9566)
  t610 = extract<63:56>(v9524)
  t611 = extract<55:48>(v9524)
  t612 = extract<47:40>(v9524)
  t613 = extract<39:32>(v9524)
  t614 = extract<31:24>(v9524)
  t615 = extract<23:16>(v9524)
  t616 = extract<15:8>(v9524)
  t617 = extract<63:56>(v9558)
  t618 = extract<55:48>(v9558)
  t619 = extract<47:40>(v9558)
  t620 = extract<39:32>(v9558)
  t621 = extract<31:24>(v9558)
  t622 = extract<23:16>(v9558)
  t623 = extract<15:8>(v9558)
  t624 = extract<7:0>(v9789)
  t625 = (0x2 * extract<7:0>(v9789))
  t626 = (0x3 * extract<7:0>(v9789))
  t627 = (0x4 * extract<7:0>(v9789))
  t628 = (0x5 * extract<7:0>(v9789))
  t629 = (0x6 * extract<7:0>(v9789))
  t630 = (0x7 * extract<7:0>(v9789))
  t631 = (0x8 * extract<7:0>(v9789))
  t632 = (0x9 * extract<7:0>(v9789))
  t633 = (0xa * extract<7:0>(v9789))
  t634 = (0xb * extract<7:0>(v9789))
  t635 = (0xc * extract<7:0>(v9789))
  t636 = (0xd * extract<7:0>(v9789))
  t637 = (0xe * extract<7:0>(v9789))
  t638 = (0xf * extract<7:0>(v9789))
  t639 = (0x10 * extract<7:0>(v9789))
  t640 = (0x11 * extract<7:0>(v9789))
  t641 = (0x12 * extract<7:0>(v9789))
  t642 = (0x13 * extract<7:0>(v9789))
  t643 = (0x14 * extract<7:0>(v9789))
  t644 = (0x15 * extract<7:0>(v9789))
  t645 = (0x16 * extract<7:0>(v9789))
  t646 = (0x17 * extract<7:0>(v9789))
  t647 = (0x18 * extract<7:0>(v9789))
  t648 = (0x19 * extract<7:0>(v9789))
  t649 = (0x1a * extract<7:0>(v9789))
  t650 = (0x1b * extract<7:0>(v9789))
  t651 = (0x1c * extract<7:0>(v9789))
  t652 = (0x1d * extract<7:0>(v9789))
  t653 = (0x1e * extract<7:0>(v9789))
  t654 = (0x1f * extract<7:0>(v9789))
  t655 = (0x20 * extract<7:0>(v9789))
  t656 = (0x21 * extract<7:0>(v9789))
  t657 = (0x22 * extract<7:0>(v9789))
  t658 = (0x23 * extract<7:0>(v9789))
  t659 = (0x24 * extract<7:0>(v9789))
  t660 = (0x25 * extract<7:0>(v9789))
  t661 = (0x26 * extract<7:0>(v9789))
  t662 = (0x27 * extract<7:0>(v9789))
  t663 = (0x28 * extract<7:0>(v9789))
  t664 = (0x29 * extract<7:0>(v9789))
  t665 = (0x2a * extract<7:0>(v9789))
  t666 = (0x2b * extract<7:0>(v9789))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814296e0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181071563: mov rbp, rsp
    rbp = v2783;

    // 0x18107156d: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x18107158b: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x18107159a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1810715a2: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x1810715c8: sub rdx, rax
    rdx = t1;

    // 0x1810715e3: add rax, rdx
    rax = t2;

    // 0x1810715f0: add rdx, rax
    rdx = t3;

    // 0x1810715f3: imul rdx, rsi
    rdx = v2929;

    // 0x1810715fb: mov rax, rcx
    rax = v2844;

    // 0x181071627: add rdx, rdi
    rdx = t4;

    // 0x18107162a: mov rax, rdx
    rax = v2995;

    // 0x18107162d: shr rax, 0x28
    rax = t5;

    // 0x18107163f: mov rax, rcx
    rax = v2844;

    // 0x181071649: mov rax, rcx
    rax = v2844;

    // 0x18107165d: sub rdx, rcx
    rdx = v2995;

    // 0x181071664: mov rsi, rdx
    rsi = v3084;

    // 0x181071667: and rsi, rdi
    rsi = t6;

    // 0x181071673: seta dl
    rdx = t7;

    // 0x181071679: mov r15, qword ptr [r12 + 0x138]
    r15 = v2053;

    // 0x181071681: mov r10, r15
    r10 = v3147;

    // 0x181071684: shr r10, 0x17
    r10 = t8;

    // 0x18107168d: and r10, rdx
    r10 = t9;

    // 0x181071690: mov rsi, rcx
    rsi = v2844;

    // 0x181071693: mov r8, rcx
    r8 = v2844;

    // 0x18107169d: mov r13, rsi
    r13 = v3178;

    // 0x1810716a4: mov rax, r15
    rax = v3147;

    // 0x1810716a7: and rax, rdx
    rax = t10;

    // 0x1810716aa: mov rdi, rsi
    rdi = v3178;

    // 0x1810716b1: mov rcx, rdi
    rcx = v3202;

    // 0x1810716bb: mov r14, r8
    r14 = v3169;

    // 0x1810716c2: shr r15, 0x2e
    r15 = t11;

    // 0x1810716c6: mov rbx, r15
    rbx = v3235;

    // 0x1810716cd: add r13, rbx
    r13 = v3244;

    // 0x1810716d0: add r13, rcx
    r13 = v3208;

    // 0x1810716d7: mov rcx, r14
    rcx = v3264;

    // 0x1810716e2: mov rcx, rdx
    rcx = v3215;

    // 0x1810716ed: mov rax, rcx
    rax = v3294;

    // 0x1810716ff: mov r12, r10
    r12 = v3307;

    // 0x18107170a: mov r8, rsi
    r8 = v3331;

    // 0x181071715: add rdi, rdx
    rdi = v3290;

    // 0x181071722: mov r9, rdi
    r9 = v3351;

    // 0x181071736: add rcx, rdi
    rcx = v3351;

    // 0x181071739: add rax, r8
    rax = v3337;

    // 0x18107173c: add rax, r13
    rax = v3256;

    // 0x18107174c: mov r13, qword ptr [rbp - 0x18]
    r13 = v3273;

    // 0x181071750: add r12, r13
    r12 = v3427;

    // 0x181071761: mov r9, rdi
    r9 = v3418;

    // 0x181071767: mov rcx, rdx
    rcx = v3461;

    // 0x181071776: add r8, rbx
    r8 = v3244;

    // 0x181071795: add rsi, r14
    rsi = v3453;

    // 0x181071798: add rsi, r10
    rsi = v3477;

    // 0x1810717a7: mov rax, rsi
    rax = v3594;

    // 0x1810717ae: or rax, rcx
    rax = v3470;

    // 0x1810717b1: mov rcx, rax
    rcx = v3611;

    // 0x1810717c1: mov rdi, rax
    rdi = v3611;

    // 0x1810717ca: mov r8, qword ptr [rbp - 0x60]
    r8 = v3169;

    // 0x1810717ce: sub r8, rax
    r8 = v3646;

    // 0x1810717d4: mov rdx, r8
    rdx = v3656;

    // 0x1810717e2: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2954;

    // 0x1810717f8: add rdx, rax
    rdx = v3611;

    // 0x181071805: add rdx, r8
    rdx = v3733;

    // 0x181071812: mov rax, rdx
    rax = v3755;

    // 0x181071829: or r15, rax
    r15 = v3764;

    // 0x181071831: mov r12, r15
    r12 = v3803;

    // 0x181071851: sub rcx, r12
    rcx = v3842;

    // 0x18107185b: sub r10, r15
    r10 = v3865;

    // 0x18107185e: mov rsi, r10
    rsi = v3872;

    // 0x181071865: add rsi, rcx
    rsi = v3855;

    // 0x181071868: mov rax, qword ptr [rbp - 0x38]
    rax = v3084;

    // 0x18107186c: lea rbx, [rsi + rax]
    rbx = v3897;

    // 0x181071870: add rax, rsi
    rax = v3897;

    // 0x181071873: dec rax
    rax = t12;

    // 0x181071879: and rbx, r13
    rbx = t13;

    // 0x181071881: mov r11, qword ptr [rbp - 0x20]
    r11 = v3005;

    // 0x181071885: adc r11d, -1
    r11 = t14;

    // 0x181071889: sub r11d, r9d
    r11 = t14;

    // 0x181071890: mov r9, rbx
    r9 = v3923;

    // 0x181071897: adc r11d, dword ptr [rbp - 0x48]
    r11 = t15;

    // 0x18107189b: mov r14, r11
    r14 = v3979;

    // 0x18107189e: and rax, r13
    rax = t16;

    // 0x1810718ca: mov r8, r11
    r8 = v4014;

    // 0x1810718de: lea r9d, [r10 + r14]
    r9 = t15;

    // 0x1810718e2: adc r10d, r14d
    r10 = t17;

    // 0x1810718ec: mov rax, rsi
    rax = v4108;

    // 0x1810718f3: mov r11, r12
    r11 = v3814;

    // 0x1810718fa: sub r11, r12
    r11 = v4123;

    // 0x1810718fd: mov rdi, r11
    rdi = v4130;

    // 0x181071912: add rdi, rdx
    rdi = v4147;

    // 0x181071915: mov rbx, rdi
    rbx = v4162;

    // 0x181071918: add rdi, rax
    rdi = v4114;

    // 0x18107191f: dec r10d
    r10 = t18;

    // 0x181071922: shr r10d, 0x17
    r10 = t19;

    // 0x181071926: and r10d, 1
    r10 = t20;

    // 0x18107192a: mov r14, qword ptr [rbp - 0x98]
    r14 = v2805;

    // 0x181071931: shr r14, 0x3f
    r14 = t21;

    // 0x181071935: mov eax, r14d
    rax = t22;

    // 0x181071938: xor al, r10b
    rax = t23;

    // 0x18107193e: mov rax, qword ptr [rbp - 0xd0]
    rax = v2818;

    // 0x181071945: mov rcx, rax
    rcx = v4238;

    // 0x181071950: mov rcx, rax
    rcx = v4238;

    // 0x181071953: mov rdx, r13
    rdx = v3620;

    // 0x18107195d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3169;

    // 0x181071961: add rax, rcx
    rax = v4238;

    // 0x181071968: mov r13, rax
    r13 = v4284;

    // 0x181071971: add rax, rdi
    rax = v4284;

    // 0x18107198b: mov rcx, r11
    rcx = v4130;

    // 0x1810719d0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4172;

    // 0x1810719d4: mov rax, rcx
    rax = v4491;

    // 0x1810719fc: mov rax, qword ptr [rbp - 0xa8]
    rax = v2954;

    // 0x181071a0a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4284;

    // 0x181071a0e: add rcx, rsi
    rcx = v4562;

    // 0x181071a31: xor r11b, r14b
    r11 = t24;

    // 0x181071a34: mov bl, byte ptr [rbp - 0x70]
    rbx = t25;

    // 0x181071a37: and bl, r11b
    rbx = t26;

    // 0x181071a3a: xor bl, r10b
    rbx = t27;

    // 0x181071a3d: shl r9, 0x28
    r9 = t28;

    // 0x181071a41: add r9, qword ptr [rbp - 0x38]
    r9 = t29;

    // 0x181071a4f: mov rdx, r9
    rdx = v4670;

    // 0x181071a52: xor rdx, rax
    rdx = t30;

    // 0x181071a55: imul rdx, rax
    rdx = t31;

    // 0x181071a59: mov rcx, rdx
    rcx = v4689;

    // 0x181071a5c: shr rcx, 0x3c
    rcx = t32;

    // 0x181071a60: mov rsi, rdx
    rsi = v4689;

    // 0x181071a63: shr rsi, 0x20
    rsi = t33;

    // 0x181071a67: shr rsi, cl
    rsi = t34;

    // 0x181071a6a: xor rsi, rdx
    rsi = t35;

    // 0x181071a77: mov r10, r9
    r10 = v4670;

    // 0x181071a7a: xor r10, r8
    r10 = t36;

    // 0x181071a7d: imul r10, r8
    r10 = t37;

    // 0x181071a81: mov rcx, r10
    rcx = v4736;

    // 0x181071a84: shr rcx, 0x3c
    rcx = t38;

    // 0x181071a88: mov rdx, r10
    rdx = v4736;

    // 0x181071a8b: shr rdx, 0x20
    rdx = t39;

    // 0x181071a8f: shr rdx, cl
    rdx = t40;

    // 0x181071a92: imul rsi, rax
    rsi = t41;

    // 0x181071a96: xor rdx, r10
    rdx = t42;

    // 0x181071a99: imul rdx, r8
    rdx = t43;

    // 0x181071a9d: xor rsi, rdx
    rsi = t44;

    // 0x181071aaa: mov r8, r9
    r8 = v4670;

    // 0x181071aad: xor r8, rax
    r8 = t45;

    // 0x181071ab0: imul r8, rax
    r8 = t46;

    // 0x181071ab4: mov rcx, r8
    rcx = v4798;

    // 0x181071ab7: shr rcx, 0x3c
    rcx = t47;

    // 0x181071abb: mov r10, r8
    r10 = v4798;

    // 0x181071abe: shr r10, 0x20
    r10 = t48;

    // 0x181071ac2: shr r10, cl
    r10 = t49;

    // 0x181071acf: xor rcx, rsi
    rcx = t50;

    // 0x181071ad2: xor r10, r8
    r10 = t51;

    // 0x181071ad5: imul r10, rax
    r10 = t52;

    // 0x181071ad9: xor r10, rdx
    r10 = t53;

    // 0x181071ae6: xor rax, r10
    rax = t54;

    // 0x181071ae9: or rax, rcx
    rax = t55;

    // 0x181071af6: xor r9, rsi
    r9 = t56;

    // 0x181071af9: imul r9, rsi
    r9 = t57;

    // 0x181071afd: mov rcx, r9
    rcx = v4879;

    // 0x181071b00: shr rcx, 0x3c
    rcx = t58;

    // 0x181071b04: mov r8, r9
    r8 = v4879;

    // 0x181071b07: shr r8, 0x20
    r8 = t59;

    // 0x181071b0b: shr r8, cl
    r8 = t60;

    // 0x181071b0e: xor r8, r9
    r8 = t61;

    // 0x181071b11: imul r8, rsi
    r8 = t62;

    // 0x181071b15: xor r8, rdx
    r8 = t63;

    // 0x181071b22: xor rcx, r8
    rcx = t64;

    // 0x181071b25: or rcx, rax
    rcx = t65;

    // 0x181071b28: not bl
    rbx = t66;

    // 0x181071b2a: setne cl
    rcx = t67;

    // 0x181071b2d: and cl, bl
    rcx = t68;

    // 0x181071b2f: xor r14b, cl
    r14 = t69;

    // 0x181071b32: and r14b, r11b
    r14 = t70;

    // 0x181071b35: mov rax, qword ptr [rbp - 0x20]
    rax = v4021;

    // 0x181071b3c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4014;

    // 0x181071b44: mov rax, r15
    rax = v3828;

    // 0x181071b52: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3842;

    // 0x181071b56: or rax, rdi
    rax = v5003;

    // 0x181071b66: xor r14b, cl
    r14 = t71;

    // 0x181071b69: movzx eax, r14b
    rax = t72;

    // 0x181071b6d: mov r13, qword ptr [rbp - 0x90]
    r13 = v2673;

    // 0x181071b74: mov rsi, qword ptr [r13 + 8]
    rsi = v2059;

    // 0x181071b78: mov r14, qword ptr [rbp - 0x60]
    r14 = v3169;

    // 0x181071b7c: sub rsi, r14
    rsi = v5034;

    // 0x181071b7f: imul rsi, rax
    rsi = t73;

    // 0x181071b87: mov rcx, rax
    rcx = v5030;

    // 0x181071b8a: mov rax, qword ptr [rbp - 0xa0]
    rax = v3047;

    // 0x181071b91: sub rax, rsi
    rax = t74;

    // 0x181071b9b: mov rsi, qword ptr [r13 + 0x78]
    rsi = v2048;

    // 0x181071b9f: add rsi, rax
    rsi = t75;

    // 0x181071bac: mov rax, r8
    rax = v4989;

    // 0x181071bb6: or rax, rdx
    rax = v5014;

    // 0x181071bc0: mov rdx, rcx
    rdx = v5061;

    // 0x181071bc3: mov r9, rcx
    r9 = v5061;

    // 0x181071be9: mov rcx, rdx
    rcx = v5152;

    // 0x181071bf0: add rcx, rax
    rcx = v5169;

    // 0x181071bf3: mov r11, rcx
    r11 = v5181;

    // 0x181071c07: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2846;

    // 0x181071c1b: mov rdi, r14
    rdi = v5036;

    // 0x181071c1e: xor rdi, rsi
    rdi = v5213;

    // 0x181071c25: mov rcx, rdi
    rcx = v5224;

    // 0x181071c2c: mov rax, rdi
    rax = v5224;

    // 0x181071c43: mov r10, rcx
    r10 = v5255;

    // 0x181071c57: mov rsi, r14
    rsi = v5036;

    // 0x181071c5a: xor rsi, rdx
    rsi = v5276;

    // 0x181071c61: mov rcx, rsi
    rcx = v5287;

    // 0x181071c68: mov rdi, rsi
    rdi = v5287;

    // 0x181071c93: mov rdi, r14
    rdi = v5036;

    // 0x181071c96: xor rdi, rdx
    rdi = v5343;

    // 0x181071c9d: mov rcx, rdi
    rcx = v5354;

    // 0x181071ca4: mov r8, rdi
    r8 = v5354;

    // 0x181071cc5: xor r10, qword ptr [r13 + 0xb8]
    r10 = t76;

    // 0x181071cd3: mov rdx, qword ptr [r13 + 0x80]
    rdx = v2049;

    // 0x181071cda: add rdx, r11
    rdx = v5428;

    // 0x181071ce4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2880;

    // 0x181071ce8: imul rdx, qword ptr [rbp - 0x50]
    rdx = v5449;

    // 0x181071d02: imul rdx, r9
    rdx = t77;

    // 0x181071d0d: mov r10, r9
    r10 = v5150;

    // 0x181071d29: mov rdi, r14
    rdi = v5036;

    // 0x181071d2c: xor rdi, rsi
    rdi = v5520;

    // 0x181071d33: mov rcx, rdi
    rcx = v5531;

    // 0x181071d3a: mov r8, rdi
    r8 = v5531;

    // 0x181071d61: mov r9, rsi
    r9 = v5595;

    // 0x181071d6e: mov rdi, r14
    rdi = v5036;

    // 0x181071d71: xor rdi, rsi
    rdi = v5599;

    // 0x181071d78: mov rcx, rdi
    rcx = v5610;

    // 0x181071d7f: mov r8, rdi
    r8 = v5610;

    // 0x181071db7: imul rax, r10
    rax = t78;

    // 0x181071dbb: add rcx, rax
    rcx = t79;

    // 0x181071dbe: mov r15, rax
    r15 = v5695;

    // 0x181071dc5: mov rax, rcx
    rax = v5709;

    // 0x181071dfc: mov r11, qword ptr [rbp - 0x98]
    r11 = v2805;

    // 0x181071e03: mov r8, r11
    r8 = v5761;

    // 0x181071e06: xor r8, rdi
    r8 = t80;

    // 0x181071e09: imul r8, rdi
    r8 = t81;

    // 0x181071e0d: mov rcx, r8
    rcx = v5772;

    // 0x181071e10: shr rcx, 0x3c
    rcx = t82;

    // 0x181071e14: mov rsi, r8
    rsi = v5772;

    // 0x181071e17: shr rsi, 0x20
    rsi = t83;

    // 0x181071e1b: shr rsi, cl
    rsi = t84;

    // 0x181071e1e: xor rsi, r8
    rsi = t85;

    // 0x181071e21: imul rsi, rdi
    rsi = t86;

    // 0x181071e2f: mov r9, r11
    r9 = v5761;

    // 0x181071e32: xor r9, r8
    r9 = t87;

    // 0x181071e35: imul r9, r8
    r9 = t88;

    // 0x181071e39: mov rcx, r9
    rcx = v5823;

    // 0x181071e3c: shr rcx, 0x3c
    rcx = t89;

    // 0x181071e40: mov rdi, r9
    rdi = v5823;

    // 0x181071e43: shr rdi, 0x20
    rdi = t90;

    // 0x181071e47: shr rdi, cl
    rdi = t91;

    // 0x181071e4a: xor rdi, r9
    rdi = t92;

    // 0x181071e4d: imul rdi, r8
    rdi = t93;

    // 0x181071e51: xor rsi, rdi
    rsi = t94;

    // 0x181071e5e: mov r9, r11
    r9 = v5761;

    // 0x181071e61: xor r9, r8
    r9 = t95;

    // 0x181071e64: imul r9, r8
    r9 = t96;

    // 0x181071e68: mov rcx, r9
    rcx = v5881;

    // 0x181071e6b: shr rcx, 0x3c
    rcx = t97;

    // 0x181071e6f: mov r10, r9
    r10 = v5881;

    // 0x181071e72: shr r10, 0x20
    r10 = t98;

    // 0x181071e76: shr r10, cl
    r10 = t99;

    // 0x181071e83: xor rcx, rsi
    rcx = t100;

    // 0x181071e8d: xor r10, r9
    r10 = t101;

    // 0x181071e90: imul r10, r8
    r10 = t102;

    // 0x181071e94: xor r10, rdi
    r10 = t103;

    // 0x181071ea1: xor r8, r10
    r8 = t104;

    // 0x181071eb8: sub r15, rax
    r15 = v5707;

    // 0x181071ec5: add rsi, r15
    rsi = t105;

    // 0x181071ec8: imul rsi, r9
    rsi = v5998;

    // 0x181071ecc: or rcx, r8
    rcx = t106;

    // 0x181071ecf: sete bl
    rbx = t107;

    // 0x181071edc: mov r9, r11
    r9 = v5761;

    // 0x181071edf: xor r9, r8
    r9 = t108;

    // 0x181071ee2: imul r9, r8
    r9 = t109;

    // 0x181071ee6: mov rcx, r9
    rcx = v6030;

    // 0x181071ee9: shr rcx, 0x3c
    rcx = t110;

    // 0x181071eed: mov r10, r9
    r10 = v6030;

    // 0x181071ef0: shr r10, 0x20
    r10 = t111;

    // 0x181071ef4: shr r10, cl
    r10 = t112;

    // 0x181071ef7: xor r10, r9
    r10 = t113;

    // 0x181071efa: imul r10, r8
    r10 = t114;

    // 0x181071efe: and dl, bl
    rdx = t115;

    // 0x181071f00: xor r10, rdi
    r10 = t116;

    // 0x181071f0f: xor rax, r10
    rax = t117;

    // 0x181071f19: sete cl
    rcx = t118;

    // 0x181071f1c: mov rax, rcx
    rax = v6111;

    // 0x181071f1f: movzx edx, dl
    rdx = t119;

    // 0x181071f2c: xor r11, r8
    r11 = t120;

    // 0x181071f2f: imul r11, r8
    r11 = t121;

    // 0x181071f33: mov rcx, r11
    rcx = v6128;

    // 0x181071f36: shr rcx, 0x3c
    rcx = t122;

    // 0x181071f3a: mov r10, r11
    r10 = v6128;

    // 0x181071f3d: shr r10, 0x20
    r10 = t123;

    // 0x181071f41: shr r10, cl
    r10 = t124;

    // 0x181071f44: and eax, edx
    rax = t125;

    // 0x181071f4a: xor r10, r11
    r10 = t126;

    // 0x181071f4d: imul r10, r8
    r10 = t127;

    // 0x181071f51: xor r10, rdi
    r10 = t128;

    // 0x181071f54: add r10, r15
    r10 = t129;

    // 0x181071f57: mov r13, r15
    r13 = v5988;

    // 0x181071f5e: sub r10, rsi
    r10 = t130;

    // 0x181071f6b: add rdx, r10
    rdx = t131;

    // 0x181071f78: mov r15, r14
    r15 = v5036;

    // 0x181071f7b: mov r10, r14
    r10 = v5036;

    // 0x181071f7e: xor r10, rdi
    r10 = v6233;

    // 0x181071f85: mov rcx, r10
    rcx = v6246;

    // 0x181071f8c: mov r9, r10
    r9 = v6246;

    // 0x181071fa0: mov rbx, r14
    rbx = v5036;

    // 0x181071fa3: xor rbx, r11
    rbx = v6275;

    // 0x181071faa: mov rcx, rbx
    rcx = v6286;

    // 0x181071fb1: mov r8, rbx
    r8 = v6286;

    // 0x181071fe3: mov r10, r14
    r10 = v5036;

    // 0x181071fe6: xor r10, r9
    r10 = v6353;

    // 0x181071fed: mov rcx, r10
    rcx = v6364;

    // 0x181071ff4: mov r11, r10
    r11 = v6364;

    // 0x181072015: imul rdx, rax
    rdx = t132;

    // 0x18107201c: mov r11, qword ptr [rbp - 0x50]
    r11 = v2865;

    // 0x181072023: lea rax, [rsi + rdx]
    rax = t133;

    // 0x18107202e: mov r10, r13
    r10 = v6202;

    // 0x181072031: sub r10, rax
    r10 = t134;

    // 0x181072045: add r9, r10
    r9 = t135;

    // 0x181072052: imul r9, rax
    r9 = v6471;

    // 0x181072056: mov r12, r9
    r12 = v6492;

    // 0x181072070: mov r9, r14
    r9 = v5036;

    // 0x181072073: xor r9, rdi
    r9 = v6518;

    // 0x18107207a: mov rcx, r9
    rcx = v6529;

    // 0x181072081: mov r10, r9
    r10 = v6529;

    // 0x1810720a5: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x1810720ac: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1810720b3: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x1810720be: mov rax, qword ptr [rcx + 0x50]
    rax = v2234;

    // 0x1810720c9: mov rax, qword ptr [rcx + 0xa0]
    rax = v2055;

    // 0x1810720d7: mov rax, qword ptr [rcx + 0xc8]
    rax = v2051;

    // 0x1810720e5: mov rax, qword ptr [rcx + 0x198]
    rax = v2729;

    // 0x1810720fa: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2937;

    // 0x181072102: mov rax, qword ptr [rbp - 0x28]
    rax = v5451;

    // 0x181072118: mov rax, rdi
    rax = v6689;

    // 0x181072129: mov r9, r15
    r9 = v6235;

    // 0x18107212c: xor r9, rdi
    r9 = v6709;

    // 0x181072133: mov rcx, r9
    rcx = v6720;

    // 0x18107213a: mov r10, r9
    r10 = v6720;

    // 0x18107214e: add r10, qword ptr [rbp - 0x10]
    r10 = t136;

    // 0x181072152: sub r10, rsi
    r10 = t137;

    // 0x181072155: sub r10, rdx
    r10 = t138;

    // 0x181072158: sub r10, r12
    r10 = t139;

    // 0x181072165: add rcx, r10
    rcx = t140;

    // 0x181072173: mov rax, r13
    rax = v6681;

    // 0x18107217e: mov rax, r14
    rax = v6677;

    // 0x1810721a5: mov rbx, r15
    rbx = v6235;

    // 0x1810721cf: mov r9, r14
    r9 = v6677;

    // 0x1810721fc: mov r10, r13
    r10 = v6681;

    // 0x181072216: mov rcx, r14
    rcx = v6677;

    // 0x181072234: mov r15, rcx
    r15 = v7079;

    // 0x18107226b: mov r8, rbx
    r8 = v6888;

    // 0x181072280: mov rax, qword ptr [rbp - 0x30]
    rax = v6681;

    // 0x1810722e1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6942;

    // 0x1810722e5: mov r12, qword ptr [rbp - 0x18]
    r12 = v6826;

    // 0x1810722ef: mov r12, qword ptr [rbp - 0xd8]
    r12 = v6846;

    // 0x181072330: mov r15, r11
    r15 = v7378;

    // 0x18107233d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6866;

    // 0x18107235a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6677;

    // 0x18107235e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6681;

    // 0x181072390: mov r9, qword ptr [rbp - 0x10]
    r9 = v7079;

    // 0x181072406: mov r9, qword ptr [rbp - 0x28]
    r9 = v6942;

    // 0x181072415: or r13, r14
    r13 = v7901;

    // 0x18107242d: or r13, rdx
    r13 = v7917;

    // 0x181072452: mov r11, r13
    r11 = v7933;

    // 0x181072455: xor r11, rdi
    r11 = v7994;

    // 0x18107245c: mov rcx, r11
    rcx = v8005;

    // 0x181072463: mov r10, r11
    r10 = v8005;

    // 0x181072481: mov rdi, r13
    rdi = v7933;

    // 0x181072484: xor rdi, rax
    rdi = v8052;

    // 0x18107248b: mov rcx, rdi
    rcx = v8063;

    // 0x181072492: mov r11, rdi
    r11 = v8063;

    // 0x1810724bd: mov r11, r13
    r11 = v7933;

    // 0x1810724c0: xor r11, rdi
    r11 = v8119;

    // 0x1810724c7: mov rcx, r11
    rcx = v8130;

    // 0x1810724ce: mov r14, r11
    r14 = v8130;

    // 0x1810724f9: xor r13, r11
    r13 = v8186;

    // 0x181072500: mov rcx, r13
    rcx = v8195;

    // 0x181072507: mov r14, r13
    r14 = v8195;

    // 0x18107250e: shr r14, cl
    r14 = v8210;

    // 0x181072546: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6492;

    // 0x18107254d: mov rax, qword ptr [rbp - 0x110]
    rax = v6450;

    // 0x181072554: sub rax, rcx
    rax = t141;

    // 0x181072557: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6809;

    // 0x18107255e: sub rax, rsi
    rax = v8310;

    // 0x18107256b: add rdx, rax
    rdx = t142;

    // 0x18107256e: mov rax, qword ptr [rbp - 0x170]
    rax = v5476;

    // 0x181072575: add rax, qword ptr [rbp - 0x40]
    rax = t143;

    // 0x181072579: add rax, qword ptr [rbp - 0x140]
    rax = v8340;

    // 0x181072580: add rax, qword ptr [rbp - 0x118]
    rax = t144;

    // 0x181072587: add rax, rcx
    rax = t145;

    // 0x18107258a: add rax, rsi
    rax = v8364;

    // 0x18107258d: mov rsi, rax
    rsi = v8372;

    // 0x18107259a: add rax, rsi
    rax = t146;

    // 0x18107259d: imul rdx, r15
    rdx = v8330;

    // 0x1810725a1: add rax, rdx
    rax = t147;

    // 0x1810725a8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2831;

    // 0x1810725af: mov rax, qword ptr [rbp - 0x108]
    rax = v6608;

    // 0x1810725b6: sub rcx, rax
    rcx = t148;

    // 0x1810725b9: imul rcx, r15
    rcx = v8419;

    // 0x1810725bd: add rcx, rax
    rcx = t149;

    // 0x1810725c7: mov rax, qword ptr [rbp - 0x20]
    rax = v6158;

    // 0x1810725cb: or rax, qword ptr [rbp - 0x148]
    rax = t150;

    // 0x1810725e0: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2846;

    // 0x1810725ea: add rdx, qword ptr [rbp - 0xa0]
    rdx = t151;

    // 0x1810725f1: mov r9, qword ptr [rbp - 0x120]
    r9 = v6479;

    // 0x1810725f8: mov r14, r9
    r14 = v8489;

    // 0x1810725fb: or r14, qword ptr [rbp - 0x48]
    r14 = v8491;

    // 0x1810725ff: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6689;

    // 0x181072603: or r14, rdi
    r14 = v8493;

    // 0x181072606: or r14, rax
    r14 = t152;

    // 0x181072609: mov rsi, qword ptr [rbp - 0x198]
    rsi = v5086;

    // 0x181072610: imul rsi, r14
    rsi = t153;

    // 0x181072614: sub rdx, rsi
    rdx = t154;

    // 0x181072617: mov r12, rsi
    r12 = v8518;

    // 0x181072624: add rsi, rdx
    rsi = t155;

    // 0x181072627: mov r10, qword ptr [rbp - 0x70]
    r10 = v5046;

    // 0x18107262b: add r10, qword ptr [rbp - 0x60]
    r10 = v8542;

    // 0x18107262f: add r10, r12
    r10 = t156;

    // 0x181072632: imul rsi, r15
    rsi = v8534;

    // 0x181072636: add r10, rsi
    r10 = t157;

    // 0x18107264e: mov rsi, rdx
    rsi = v8581;

    // 0x181072666: add rdx, rsi
    rdx = v8585;

    // 0x181072669: mov rsi, rdx
    rsi = v8600;

    // 0x18107266c: mov rax, qword ptr [rbp - 0x30]
    rax = v7859;

    // 0x181072674: or r8, rax
    r8 = v7819;

    // 0x18107268b: add r8, rdx
    r8 = v8637;

    // 0x18107268e: add r8, qword ptr [rbp - 0x178]
    r8 = v8644;

    // 0x181072695: mov rdx, qword ptr [rbp - 0x180]
    rdx = v5430;

    // 0x18107269c: imul rdx, r14
    rdx = t158;

    // 0x1810726a0: sub r8, rdx
    r8 = t159;

    // 0x1810726a3: add rdx, rsi
    rdx = v8662;

    // 0x1810726a6: imul r8, r15
    r8 = v8666;

    // 0x1810726aa: add rdx, r8
    rdx = t160;

    // 0x1810726ad: mov r8, rdx
    r8 = v8686;

    // 0x1810726b0: mov rbx, qword ptr [rbp - 0x150]
    rbx = v6093;

    // 0x1810726b7: or rbx, qword ptr [rbp - 0x158]
    rbx = t161;

    // 0x1810726be: mov rax, qword ptr [rbp - 0x128]
    rax = v6660;

    // 0x1810726c5: mov r13, qword ptr [rbp - 0x130]
    r13 = v6634;

    // 0x1810726cc: sub r13, rax
    r13 = t162;

    // 0x1810726cf: mov rdx, rdi
    rdx = v8500;

    // 0x1810726d2: mov rcx, r9
    rcx = v8489;

    // 0x1810726d5: or rdx, r9
    rdx = v8489;

    // 0x1810726e2: mov rsi, r11
    rsi = v8732;

    // 0x1810726e5: or rbx, qword ptr [rbp - 0x160]
    rbx = t163;

    // 0x1810726ec: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x1810726f3: mov r11, qword ptr [rbp - 0x50]
    r11 = v8396;

    // 0x1810726fb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8431;

    // 0x181072714: setne bl
    rbx = t164;

    // 0x181072717: or bl, r9b
    rbx = t164;

    // 0x18107271a: and bl, sil
    rbx = t165;

    // 0x18107271d: movzx esi, bl
    rsi = t166;

    // 0x181072720: or rsi, rdx
    rsi = t167;

    // 0x181072723: or rsi, r15
    rsi = t168;

    // 0x181072726: imul rsi, r13
    rsi = t169;

    // 0x18107272a: add rsi, rax
    rsi = t170;

    // 0x181072735: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5410;

    // 0x18107273c: mov rax, qword ptr [rbp - 0x138]
    rax = v6647;

    // 0x181072743: sub rdx, rax
    rdx = t171;

    // 0x181072746: imul rdx, r15
    rdx = v8859;

    // 0x18107274a: add rdx, rax
    rdx = t172;

    // 0x181072755: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7378;

    // 0x181072760: mov rax, qword ptr [rbp - 0x100]
    rax = v7314;

    // 0x181072767: or rax, rdx
    rax = v8892;

    // 0x18107277f: or rax, rdx
    rax = v8910;

    // 0x181072790: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2805;

    // 0x181072797: sub rdx, rsi
    rdx = t173;

    // 0x18107279a: imul rdx, rcx
    rdx = v8941;

    // 0x18107279e: mov r13, rcx
    r13 = v8719;

    // 0x1810727a1: sub rax, rsi
    rax = t173;

    // 0x1810727a4: add rsi, rdx
    rsi = t174;

    // 0x1810727a7: sub rax, rdx
    rax = t175;

    // 0x1810727aa: mov rdx, r15
    rdx = v8299;

    // 0x1810727ad: or rdx, rdi
    rdx = v8979;

    // 0x1810727b0: imul rdx, rax
    rdx = v8971;

    // 0x1810727b4: add rdx, rsi
    rdx = t176;

    // 0x1810727bf: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4605;

    // 0x1810727cb: mov rdi, rdx
    rdi = v9020;

    // 0x1810727ce: mov rdx, r15
    rdx = v8299;

    // 0x1810727d1: or rdx, r14
    rdx = t177;

    // 0x1810727d4: mov r8, qword ptr [rbp - 0x188]
    r8 = v5150;

    // 0x1810727db: mov ebx, r8d
    rbx = t72;

    // 0x1810727de: xor bl, 1
    rbx = t178;

    // 0x1810727e1: movzx esi, bl
    rsi = t179;

    // 0x1810727e4: or rsi, rdx
    rsi = t180;

    // 0x1810727e7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2818;

    // 0x1810727f1: imul rsi, rdx
    rsi = t181;

    // 0x1810727f5: add rsi, rdi
    rsi = t182;

    // 0x181072800: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4172;

    // 0x181072804: mov rax, qword ptr [rbp - 0x60]
    rax = v3169;

    // 0x181072808: add rdx, rax
    rdx = v9096;

    // 0x18107281f: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v4523;

    // 0x181072831: or r10, rdx
    r10 = v9108;

    // 0x181072846: mov rdi, r8
    rdi = v9039;

    // 0x181072849: mov r11, qword ptr [rbp - 0x48]
    r11 = v5639;

    // 0x18107284d: or r11, r8
    r11 = v9039;

    // 0x181072866: add r9, rsi
    r9 = v9151;

    // 0x181072871: add rdi, r10
    rdi = v9186;

    // 0x181072874: mov rsi, rax
    rsi = v9096;

    // 0x181072877: add rsi, rdi
    rsi = v9194;

    // 0x18107287e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7690;

    // 0x181072886: mov rax, qword ptr [rbp - 0x58]
    rax = v7611;

    // 0x18107288a: or rax, rcx
    rax = v9218;

    // 0x1810728a2: add rax, rdx
    rax = v9245;

    // 0x1810728a5: add rax, rdi
    rax = v9194;

    // 0x1810728a8: sub rax, rsi
    rax = v9260;

    // 0x1810728ab: add rsi, r9
    rsi = v9178;

    // 0x1810728b2: add rsi, rax
    rsi = v9284;

    // 0x1810728d5: imul rsi, r13
    rsi = v9317;

    // 0x1810728e4: mov r8, r11
    r8 = v9159;

    // 0x1810728e7: mov rsi, r11
    rsi = v9159;

    // 0x1810728f4: imul rsi, r9
    rsi = t183;

    // 0x1810728f8: add rsi, qword ptr [rbp - 0x168]
    rsi = t184;

    // 0x181072909: imul r8, rdx
    r8 = t185;

    // 0x181072917: add rdx, r8
    rdx = t186;

    // 0x18107291a: imul rdx, qword ptr [rbp - 0x20]
    rdx = t187;

    // 0x18107291f: sub r8, rdx
    r8 = t188;

    // 0x18107292c: add rdi, r8
    rdi = t189;

    // 0x18107292f: imul rdi, r13
    rdi = v9390;

    // 0x181072933: sub r8, rdi
    r8 = t190;

    // 0x181072936: add r9, r8
    r9 = t191;

    // 0x18107293e: sub r8, r9
    r8 = v9402;

    // 0x181072941: mov r10, r9
    r10 = v9418;

    // 0x181072944: mov r9, r8
    r9 = v9422;

    // 0x181072951: add r8, r9
    r8 = t192;

    // 0x181072954: imul r8, r15
    r8 = v9436;

    // 0x181072958: add rdx, rsi
    rdx = t193;

    // 0x18107295b: add rdx, rdi
    rdx = t194;

    // 0x18107295e: add rdx, r10
    rdx = v9456;

    // 0x181072961: add rdx, r8
    rdx = t195;

    // 0x18107296e: add rcx, rdx
    rcx = t196;

    // 0x181072971: add rcx, qword ptr [rbp - 0x50]
    rcx = t197;

    // 0x18107297c: pop rbp
    rbp = v2057;

    // 0x1803f08a5: mov rsp, r12
    rsp = v8748;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8763;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8564;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8694;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8836;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8871;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8992;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9075;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9288;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180076e87: mov rbx, r9
    rbx = v9552;

    // 0x180076e8a: mov rsi, r8
    rsi = v9530;

    // 0x180076e8d: mov rdi, rdx
    rdi = v9540;

    // 0x180076e90: mov rax, rcx
    rax = v9538;

    // 0x180076e9d: mov r8, r9
    r8 = v9552;

    // 0x180076ea0: imul r8, rdx
    r8 = t198;

    // 0x180076ea4: mov r12, r8
    r12 = v9694;

    // 0x180076ea7: shr r12, 0x20
    r12 = t199;

    // 0x180076eab: mov rcx, r8
    rcx = v9694;

    // 0x180076eae: shr rcx, 0x3c
    rcx = t200;

    // 0x180076eb2: shr r12, cl
    r12 = t201;

    // 0x180076eb5: xor r12, r8
    r12 = t202;

    // 0x180076eb8: imul r12, rdx
    r12 = t203;

    // 0x180076ebc: xor r12, r9
    r12 = t204;

    // 0x180076ebf: shl rax, 0x2b
    rax = t205;

    // 0x180076ec3: or rdi, rax
    rdi = t206;

    // 0x180076eca: sub r14, qword ptr [rsi]
    r14 = v9755;

    // 0x180076ed7: imul rax, r12
    rax = t207;

    // 0x180076ee5: xor rcx, r9
    rcx = t208;

    // 0x180076ee8: xor rcx, rax
    rcx = t209;

    // 0x180076ef5: imul rax, r12
    rax = t210;

    // 0x180076f00: sub r8, rax
    r8 = t211;

    // 0x180076f03: mov rdx, rdi
    rdx = v9748;

    // 0x180076f06: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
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
    *(uint8_t*)0x7fff001fee7f = t219;
    *(uint8_t*)0x7fff001fee7e = t220;
    *(uint8_t*)0x7fff001fee7d = t221;
    *(uint8_t*)0x7fff001fee7c = t222;
    *(uint8_t*)0x7fff001fee7b = t223;
    *(uint8_t*)0x7fff001fee7a = t224;
    *(uint8_t*)0x7fff001fee79 = t225;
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
    *(uint8_t*)0x7fff001fee27 = t226;
    *(uint8_t*)0x7fff001fee26 = t227;
    *(uint8_t*)0x7fff001fee25 = t228;
    *(uint8_t*)0x7fff001fee24 = t229;
    *(uint8_t*)0x7fff001fee23 = t230;
    *(uint8_t*)0x7fff001fee22 = t231;
    *(uint8_t*)0x7fff001fee21 = t232;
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
    *(uint8_t*)0x7fff001feebf = t233;
    *(uint8_t*)0x7fff001feebe = t234;
    *(uint8_t*)0x7fff001feebd = t235;
    *(uint8_t*)0x7fff001feebc = t236;
    *(uint8_t*)0x7fff001feebb = t237;
    *(uint8_t*)0x7fff001feeba = t238;
    *(uint8_t*)0x7fff001feeb9 = t239;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t240;
    *(uint8_t*)0x7fff001feec6 = t241;
    *(uint8_t*)0x7fff001feec5 = t242;
    *(uint8_t*)0x7fff001feec4 = t243;
    *(uint8_t*)0x7fff001feec3 = t244;
    *(uint8_t*)0x7fff001feec2 = t245;
    *(uint8_t*)0x7fff001feec1 = t246;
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
    *(uint8_t*)0x7fff001feee7 = t247;
    *(uint8_t*)0x7fff001feee6 = t248;
    *(uint8_t*)0x7fff001feee5 = t249;
    *(uint8_t*)0x7fff001feee4 = t250;
    *(uint8_t*)0x7fff001feee3 = t251;
    *(uint8_t*)0x7fff001feee2 = t252;
    *(uint8_t*)0x7fff001feee1 = t253;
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
    *(uint8_t*)0x7fff001feeff = t254;
    *(uint8_t*)0x7fff001feefe = t255;
    *(uint8_t*)0x7fff001feefd = t256;
    *(uint8_t*)0x7fff001feefc = t257;
    *(uint8_t*)0x7fff001feefb = t258;
    *(uint8_t*)0x7fff001feefa = t259;
    *(uint8_t*)0x7fff001feef9 = t260;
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
    *(uint8_t*)0x7fff001fef0f = t261;
    *(uint8_t*)0x7fff001fef0e = t262;
    *(uint8_t*)0x7fff001fef0d = t263;
    *(uint8_t*)0x7fff001fef0c = t264;
    *(uint8_t*)0x7fff001fef0b = t265;
    *(uint8_t*)0x7fff001fef0a = t266;
    *(uint8_t*)0x7fff001fef09 = t267;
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
    *(uint8_t*)0x7fff001fef37 = t268;
    *(uint8_t*)0x7fff001fef36 = t269;
    *(uint8_t*)0x7fff001fef35 = t270;
    *(uint8_t*)0x7fff001fef34 = t271;
    *(uint8_t*)0x7fff001fef33 = t272;
    *(uint8_t*)0x7fff001fef32 = t273;
    *(uint8_t*)0x7fff001fef31 = t274;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t275;
    *(uint8_t*)0x7fff001fef66 = t276;
    *(uint8_t*)0x7fff001fef65 = t277;
    *(uint8_t*)0x7fff001fef64 = t278;
    *(uint8_t*)0x7fff001fef63 = t279;
    *(uint8_t*)0x7fff001fef62 = t280;
    *(uint8_t*)0x7fff001fef61 = t281;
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
    *(uint8_t*)0x7fff001fef7f = t282;
    *(uint8_t*)0x7fff001fef7e = t283;
    *(uint8_t*)0x7fff001fef7d = t284;
    *(uint8_t*)0x7fff001fef7c = t285;
    *(uint8_t*)0x7fff001fef7b = t286;
    *(uint8_t*)0x7fff001fef7a = t287;
    *(uint8_t*)0x7fff001fef79 = t288;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t289;
    *(uint8_t*)0x7fff001fefbe = t290;
    *(uint8_t*)0x7fff001fefbd = t291;
    *(uint8_t*)0x7fff001fefbc = t292;
    *(uint8_t*)0x7fff001fefbb = t293;
    *(uint8_t*)0x7fff001fefba = t294;
    *(uint8_t*)0x7fff001fefb9 = t295;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e0959: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814296f1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814296ff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181429714: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181071562: push rbp
    *(uint8_t*)0x7fff001fee37 = t289;
    *(uint8_t*)0x7fff001fee36 = t290;
    *(uint8_t*)0x7fff001fee35 = t291;
    *(uint8_t*)0x7fff001fee34 = t292;
    *(uint8_t*)0x7fff001fee33 = t293;
    *(uint8_t*)0x7fff001fee32 = t294;
    *(uint8_t*)0x7fff001fee31 = t295;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181071575: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t296;
    *(uint8_t*)0x7fff001fed9e = t297;
    *(uint8_t*)0x7fff001fed9d = t298;
    *(uint8_t*)0x7fff001fed9c = t299;
    *(uint8_t*)0x7fff001fed9b = t300;
    *(uint8_t*)0x7fff001fed9a = t301;
    *(uint8_t*)0x7fff001fed99 = t302;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x181071584: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x181071593: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t303;
    *(uint8_t*)0x7fff001fed86 = t304;
    *(uint8_t*)0x7fff001fed85 = t305;
    *(uint8_t*)0x7fff001fed84 = t306;
    *(uint8_t*)0x7fff001fed83 = t307;
    *(uint8_t*)0x7fff001fed82 = t308;
    *(uint8_t*)0x7fff001fed81 = t309;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x1810715b6: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1a35258b94093092;

    // 0x1810715bd: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2865;

    // 0x1810715cb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t310;
    *(uint8_t*)0x7fff001fee0e = t311;
    *(uint8_t*)0x7fff001fee0d = t312;
    *(uint8_t*)0x7fff001fee0c = t313;
    *(uint8_t*)0x7fff001fee0b = t314;
    *(uint8_t*)0x7fff001fee0a = t315;
    *(uint8_t*)0x7fff001fee09 = t316;
    *(uint64_t*)0x7fff001fee08 = v2880;

    // 0x1810715dc: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xa3;
    *(uint8_t*)0x7fff001fed6e = 0x1d;
    *(uint8_t*)0x7fff001fed6d = 0x49;
    *(uint8_t*)0x7fff001fed6c = 0x95;
    *(uint8_t*)0x7fff001fed6b = 0x38;
    *(uint8_t*)0x7fff001fed6a = 0xea;
    *(uint8_t*)0x7fff001fed69 = 0x1c;
    *(uint64_t*)0x7fff001fed68 = v2846;

    // 0x1810715f7: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t317;
    *(uint8_t*)0x7fff001fedde = t318;
    *(uint8_t*)0x7fff001feddd = t319;
    *(uint8_t*)0x7fff001feddc = t320;
    *(uint8_t*)0x7fff001feddb = t321;
    *(uint8_t*)0x7fff001fedda = t322;
    *(uint8_t*)0x7fff001fedd9 = t323;
    *(uint64_t*)0x7fff001fedd8 = v2937;

    // 0x181071602: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2954;

    // 0x181071631: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t324;
    *(uint8_t*)0x7fff001fee16 = t325;
    *(uint8_t*)0x7fff001fee15 = t326;
    *(uint8_t*)0x7fff001fee14 = t327;
    *(uint8_t*)0x7fff001fee13 = t328;
    *(uint8_t*)0x7fff001fee12 = t329;
    *(uint8_t*)0x7fff001fee11 = t330;
    *(uint64_t*)0x7fff001fee10 = v3005;

    // 0x181071645: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3027;

    // 0x18107164f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3047;

    // 0x181071659: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3066;

    // 0x181071660: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t331;
    *(uint8_t*)0x7fff001fedfe = t332;
    *(uint8_t*)0x7fff001fedfd = t333;
    *(uint8_t*)0x7fff001fedfc = t334;
    *(uint8_t*)0x7fff001fedfb = t335;
    *(uint8_t*)0x7fff001fedfa = t336;
    *(uint8_t*)0x7fff001fedf9 = t337;
    *(uint64_t*)0x7fff001fedf8 = v3084;

    // 0x18107166a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t338;
    *(uint8_t*)0x7fff001fedce = t339;
    *(uint8_t*)0x7fff001fedcd = t340;
    *(uint8_t*)0x7fff001fedcc = t341;
    *(uint8_t*)0x7fff001fedcb = t342;
    *(uint8_t*)0x7fff001fedca = t343;
    *(uint8_t*)0x7fff001fedc9 = t344;
    *(uint64_t*)0x7fff001fedc8 = v3105;

    // 0x181071670: cmp rax, rsi
    *(bytes<0>*)<sym> = t345;

    // 0x181071676: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = t346;

    // 0x1810716be: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3169;

    // 0x1810716de: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3273;

    // 0x1810716f8: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x18107172b: cmp rdx, r9
    *(bytes<0>*)<sym> = v3290;

    // 0x181071753: cmp rcx, r9
    *(bytes<0>*)<sym> = v3420;

    // 0x18107177e: cmp rbx, r8
    *(bytes<0>*)<sym> = v3244;

    // 0x18107178e: cmp r8, rax
    *(bytes<0>*)<sym> = v3499;

    // 0x18107179b: cmp r12, r13
    *(bytes<0>*)<sym> = v3523;

    // 0x1810717a1: cmp rdx, r12
    *(bytes<0>*)<sym> = v3461;

    // 0x1810717de: cmp r8, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v3656;

    // 0x1810717f0: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18107181c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3755;

    // 0x18107184d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3842;

    // 0x18107187c: cmp qword ptr [rbp - 0x40], 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181071885: adc r11d, -1
    *(bytes<0>*)<sym> = t347;

    // 0x18107188c: cmp rbx, qword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t348;

    // 0x181071893: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t349;
    *(uint8_t*)0x7fff001fedfe = t350;
    *(uint8_t*)0x7fff001fedfd = t351;
    *(uint8_t*)0x7fff001fedfc = t352;
    *(uint8_t*)0x7fff001fedfb = t353;
    *(uint8_t*)0x7fff001fedfa = t354;
    *(uint8_t*)0x7fff001fedf9 = t355;
    *(uint64_t*)0x7fff001fedf8 = v3923;

    // 0x181071897: adc r11d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t356;

    // 0x1810718a7: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1810718b8: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4021;

    // 0x1810718cd: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4014;

    // 0x1810718d5: cmp rsi, rcx
    *(bytes<0>*)<sym> = v3916;

    // 0x1810718db: cmp rax, r9
    *(bytes<0>*)<sym> = t357;

    // 0x1810718e2: adc r10d, r14d
    *(bytes<0>*)<sym> = t358;

    // 0x18107190b: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4147;

    // 0x18107191b: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4172;

    // 0x18107191f: dec r10d
    *(bytes<0>*)<sym> = t359;

    // 0x181071922: shr r10d, 0x17
    *(bytes<0>*)<sym> = t360;

    // 0x181071926: and r10d, 1
    *(bytes<0>*)<sym> = t361;

    // 0x181071935: mov eax, r14d
    *(bytes<0>*)<sym> = t362;

    // 0x18107194c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4242;

    // 0x181071959: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4264;

    // 0x181071964: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4284;

    // 0x181071979: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107197f: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1810719ae: cmp qword ptr [rbp - 0x88], rbx
    *(bytes<0>*)<sym> = v4147;

    // 0x1810719e4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4497;

    // 0x1810719eb: cmp rax, rbx
    *(bytes<0>*)<sym> = v4497;

    // 0x1810719f1: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4523;

    // 0x1810719f8: cmp r13, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181071a17: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v4579;

    // 0x181071a1b: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x400;

    // 0x181071a22: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4605;

    // 0x181071b69: movzx eax, r14b
    *(bytes<0>*)<sym> = t363;
    *(bytes<0>*)<sym> = t364;

    // 0x181071b83: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t365;
    *(uint8_t*)0x7fff001fedc6 = t366;
    *(uint8_t*)0x7fff001fedc5 = t367;
    *(uint8_t*)0x7fff001fedc4 = t368;
    *(uint8_t*)0x7fff001fedc3 = t369;
    *(uint8_t*)0x7fff001fedc2 = t370;
    *(uint8_t*)0x7fff001fedc1 = t371;
    *(uint64_t*)0x7fff001fedc0 = v5046;

    // 0x181071b94: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t372;
    *(uint8_t*)0x7fff001fed96 = t373;
    *(uint8_t*)0x7fff001fed95 = t374;
    *(uint8_t*)0x7fff001fed94 = t375;
    *(uint8_t*)0x7fff001fed93 = t376;
    *(uint8_t*)0x7fff001fed92 = t377;
    *(uint8_t*)0x7fff001fed91 = t378;
    *(uint64_t*)0x7fff001fed90 = v5065;

    // 0x181071ba2: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t379;
    *(uint8_t*)0x7fff001fec9e = t380;
    *(uint8_t*)0x7fff001fec9d = t381;
    *(uint8_t*)0x7fff001fec9c = t382;
    *(uint8_t*)0x7fff001fec9b = t383;
    *(uint8_t*)0x7fff001fec9a = t384;
    *(uint8_t*)0x7fff001fec99 = t385;
    *(uint64_t*)0x7fff001fec98 = v5086;

    // 0x181071ba9: cmp rdx, rdi
    *(bytes<0>*)<sym> = v5014;

    // 0x181071bb9: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5130;

    // 0x181071bca: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5152;

    // 0x181071bf6: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5181;

    // 0x181071ccc: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t386;
    *(uint8_t*)0x7fff001feca6 = t387;
    *(uint8_t*)0x7fff001feca5 = t388;
    *(uint8_t*)0x7fff001feca4 = t389;
    *(uint8_t*)0x7fff001feca3 = t390;
    *(uint8_t*)0x7fff001feca2 = t391;
    *(uint8_t*)0x7fff001feca1 = t392;
    *(uint64_t*)0x7fff001feca0 = v5410;

    // 0x181071cdd: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t393;
    *(uint8_t*)0x7fff001fecb6 = t394;
    *(uint8_t*)0x7fff001fecb5 = t395;
    *(uint8_t*)0x7fff001fecb4 = t396;
    *(uint8_t*)0x7fff001fecb3 = t397;
    *(uint8_t*)0x7fff001fecb2 = t398;
    *(uint8_t*)0x7fff001fecb1 = t399;
    *(uint64_t*)0x7fff001fecb0 = v5430;

    // 0x181071ced: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t400;
    *(uint8_t*)0x7fff001fee0e = t401;
    *(uint8_t*)0x7fff001fee0d = t402;
    *(uint8_t*)0x7fff001fee0c = t403;
    *(uint8_t*)0x7fff001fee0b = t404;
    *(uint8_t*)0x7fff001fee0a = t405;
    *(uint8_t*)0x7fff001fee09 = t406;
    *(uint64_t*)0x7fff001fee08 = v5451;

    // 0x181071d06: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t407;
    *(uint8_t*)0x7fff001fecc6 = t408;
    *(uint8_t*)0x7fff001fecc5 = t409;
    *(uint8_t*)0x7fff001fecc4 = t410;
    *(uint8_t*)0x7fff001fecc3 = t411;
    *(uint8_t*)0x7fff001fecc2 = t412;
    *(uint8_t*)0x7fff001fecc1 = t413;
    *(uint64_t*)0x7fff001fecc0 = v5476;

    // 0x181071d10: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t414;
    *(uint8_t*)0x7fff001fecae = t415;
    *(uint8_t*)0x7fff001fecad = t416;
    *(uint8_t*)0x7fff001fecac = t417;
    *(uint8_t*)0x7fff001fecab = t418;
    *(uint8_t*)0x7fff001fecaa = t419;
    *(uint8_t*)0x7fff001feca9 = t420;
    *(uint64_t*)0x7fff001feca8 = v5150;

    // 0x181071d5a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7f78440722fa764d;

    // 0x181071d8c: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5639;

    // 0x181071dc8: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5709;

    // 0x181071dd9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x90abc2ede564bfc9;

    // 0x181071ddc: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181071dec: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x90abc2ede564bfca;

    // 0x181071e86: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t421;
    *(uint8_t*)0x7fff001fecde = t422;
    *(uint8_t*)0x7fff001fecdd = t423;
    *(uint8_t*)0x7fff001fecdc = t424;
    *(uint8_t*)0x7fff001fecdb = t425;
    *(uint8_t*)0x7fff001fecda = t426;
    *(uint8_t*)0x7fff001fecd9 = t427;
    *(uint64_t*)0x7fff001fecd8 = v5912;

    // 0x181071ea4: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t428;
    *(uint8_t*)0x7fff001fecd6 = t429;
    *(uint8_t*)0x7fff001fecd5 = t430;
    *(uint8_t*)0x7fff001fecd4 = t431;
    *(uint8_t*)0x7fff001fecd3 = t432;
    *(uint8_t*)0x7fff001fecd2 = t433;
    *(uint8_t*)0x7fff001fecd1 = t434;
    *(uint64_t*)0x7fff001fecd0 = v5950;

    // 0x181071eb1: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5970;

    // 0x181071f12: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t435;
    *(uint8_t*)0x7fff001fece6 = t436;
    *(uint8_t*)0x7fff001fece5 = t437;
    *(uint8_t*)0x7fff001fece4 = t438;
    *(uint8_t*)0x7fff001fece3 = t439;
    *(uint8_t*)0x7fff001fece2 = t440;
    *(uint8_t*)0x7fff001fece1 = t441;
    *(uint64_t*)0x7fff001fece0 = v6093;

    // 0x181071f1f: movzx edx, dl
    *(bytes<0>*)<sym> = t442;
    *(bytes<0>*)<sym> = t443;

    // 0x181071f44: and eax, edx
    *(bytes<0>*)<sym> = t444;

    // 0x181071f46: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t445;
    *(uint8_t*)0x7fff001fee16 = t446;
    *(uint8_t*)0x7fff001fee15 = t447;
    *(uint8_t*)0x7fff001fee14 = t448;
    *(uint8_t*)0x7fff001fee13 = t449;
    *(uint8_t*)0x7fff001fee12 = t450;
    *(uint8_t*)0x7fff001fee11 = t451;
    *(uint64_t*)0x7fff001fee10 = v6158;

    // 0x181071f5a: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t452;
    *(uint8_t*)0x7fff001fee26 = t453;
    *(uint8_t*)0x7fff001fee25 = t454;
    *(uint8_t*)0x7fff001fee24 = t455;
    *(uint8_t*)0x7fff001fee23 = t456;
    *(uint8_t*)0x7fff001fee22 = t457;
    *(uint8_t*)0x7fff001fee21 = t458;
    *(uint64_t*)0x7fff001fee20 = v5988;

    // 0x181072027: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t459;
    *(uint8_t*)0x7fff001fed1e = t460;
    *(uint8_t*)0x7fff001fed1d = t461;
    *(uint8_t*)0x7fff001fed1c = t462;
    *(uint8_t*)0x7fff001fed1b = t463;
    *(uint8_t*)0x7fff001fed1a = t464;
    *(uint8_t*)0x7fff001fed19 = t465;
    *(uint64_t*)0x7fff001fed18 = v6435;

    // 0x181072034: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t466;
    *(uint8_t*)0x7fff001fed26 = t467;
    *(uint8_t*)0x7fff001fed25 = t468;
    *(uint8_t*)0x7fff001fed24 = t469;
    *(uint8_t*)0x7fff001fed23 = t470;
    *(uint8_t*)0x7fff001fed22 = t471;
    *(uint8_t*)0x7fff001fed21 = t472;
    *(uint64_t*)0x7fff001fed20 = v6450;

    // 0x18107204b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6479;

    // 0x181072059: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t473;
    *(uint8_t*)0x7fff001fed3e = t474;
    *(uint8_t*)0x7fff001fed3d = t475;
    *(uint8_t*)0x7fff001fed3c = t476;
    *(uint8_t*)0x7fff001fed3b = t477;
    *(uint8_t*)0x7fff001fed3a = t478;
    *(uint8_t*)0x7fff001fed39 = t479;
    *(uint64_t*)0x7fff001fed38 = v6492;

    // 0x1810720a2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4bb6f28a9e8d7044;

    // 0x1810720af: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x50;
    *(uint8_t*)0x7fff001fedf6 = 0x96;
    *(uint8_t*)0x7fff001fedf5 = 0xfa;
    *(uint8_t*)0x7fff001fedf4 = 0x4b;
    *(uint8_t*)0x7fff001fedf3 = 0x84;
    *(uint8_t*)0x7fff001fedf2 = 0xef;
    *(uint8_t*)0x7fff001fedf1 = 0x5d;
    *(uint64_t*)0x7fff001fedf0 = v6595;

    // 0x1810720b7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t480;
    *(uint8_t*)0x7fff001fed2e = t481;
    *(uint8_t*)0x7fff001fed2d = t482;
    *(uint8_t*)0x7fff001fed2c = t483;
    *(uint8_t*)0x7fff001fed2b = t484;
    *(uint8_t*)0x7fff001fed2a = t485;
    *(uint8_t*)0x7fff001fed29 = t486;
    *(uint64_t*)0x7fff001fed28 = v6608;

    // 0x1810720c2: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v6621;

    // 0x1810720d0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t487;
    *(uint8_t*)0x7fff001fed06 = t488;
    *(uint8_t*)0x7fff001fed05 = t489;
    *(uint8_t*)0x7fff001fed04 = t490;
    *(uint8_t*)0x7fff001fed03 = t491;
    *(uint8_t*)0x7fff001fed02 = t492;
    *(uint8_t*)0x7fff001fed01 = t493;
    *(uint64_t*)0x7fff001fed00 = v6634;

    // 0x1810720de: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t494;
    *(uint8_t*)0x7fff001fecfe = t495;
    *(uint8_t*)0x7fff001fecfd = t496;
    *(uint8_t*)0x7fff001fecfc = t497;
    *(uint8_t*)0x7fff001fecfb = t498;
    *(uint8_t*)0x7fff001fecfa = t499;
    *(uint8_t*)0x7fff001fecf9 = t500;
    *(uint64_t*)0x7fff001fecf8 = v6647;

    // 0x1810720ec: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x1a;
    *(uint8_t*)0x7fff001fed0e = 0x4b;
    *(uint8_t*)0x7fff001fed0d = 0x93;
    *(uint8_t*)0x7fff001fed0c = 0xb4;
    *(uint8_t*)0x7fff001fed0b = 0x7e;
    *(uint8_t*)0x7fff001fed0a = 0x1;
    *(uint8_t*)0x7fff001fed09 = 0x21;
    *(uint64_t*)0x7fff001fed08 = v6660;

    // 0x18107211b: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6689;

    // 0x18107216c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6809;

    // 0x18107217a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6826;

    // 0x181072185: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6846;

    // 0x1810721ae: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810721b5: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6866;

    // 0x1810721c0: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x1810721c6: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810721cb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6942;

    // 0x1810721d7: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1810721e4: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v6681;

    // 0x1810721f7: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181072207: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181072219: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v6677;

    // 0x181072227: mov dword ptr [rbp - 0xb8], r14d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x181072237: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7079;

    // 0x18107223d: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107225a: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181072263: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107229f: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810722b1: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7314;

    // 0x1810722ba: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810722cf: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181072314: cmp edx, 0x12
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107231e: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181072329: cmp r11d, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181072333: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7378;

    // 0x181072368: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7611;

    // 0x18107236f: cmp dword ptr [rbp - 0xbc], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107237b: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181072397: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7690;

    // 0x1810723a7: cmp dword ptr [rbp - 0xb8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810723b0: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810723bf: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810723d9: mov dword ptr [rbp - 0x18], r11d
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1810723f5: cmp r8d, 0x12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810723ff: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7859;

    // 0x18107240d: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7882;

    // 0x1810725a4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t501;
    *(uint8_t*)0x7fff001fede6 = t502;
    *(uint8_t*)0x7fff001fede5 = t503;
    *(uint8_t*)0x7fff001fede4 = t504;
    *(uint8_t*)0x7fff001fede3 = t505;
    *(uint8_t*)0x7fff001fede2 = t506;
    *(uint8_t*)0x7fff001fede1 = t507;
    *(uint64_t*)0x7fff001fede0 = v8396;

    // 0x1810725c0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t508;
    *(uint8_t*)0x7fff001fed86 = t509;
    *(uint8_t*)0x7fff001fed85 = t510;
    *(uint8_t*)0x7fff001fed84 = t511;
    *(uint8_t*)0x7fff001fed83 = t512;
    *(uint8_t*)0x7fff001fed82 = t513;
    *(uint8_t*)0x7fff001fed81 = t514;
    *(uint64_t*)0x7fff001fed80 = v8431;

    // 0x1810725d2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t515;
    *(uint8_t*)0x7fff001fee16 = t516;
    *(uint8_t*)0x7fff001fee15 = t517;
    *(uint8_t*)0x7fff001fee14 = t518;
    *(uint8_t*)0x7fff001fee13 = t519;
    *(uint8_t*)0x7fff001fee12 = t520;
    *(uint8_t*)0x7fff001fee11 = t521;
    *(uint64_t*)0x7fff001fee10 = v8452;

    // 0x1810726f7: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t522;
    *(uint8_t*)0x7fff001fee46 = t523;
    *(uint8_t*)0x7fff001fee45 = t524;
    *(uint8_t*)0x7fff001fee44 = t525;
    *(uint8_t*)0x7fff001fee43 = t526;
    *(uint8_t*)0x7fff001fee42 = t527;
    *(uint8_t*)0x7fff001fee41 = t528;
    *(uint64_t*)0x7fff001fee40 = v8750;

    // 0x181072702: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t529;
    *(uint8_t*)0x7fff001fee7e = t530;
    *(uint8_t*)0x7fff001fee7d = t531;
    *(uint8_t*)0x7fff001fee7c = t532;
    *(uint8_t*)0x7fff001fee7b = t533;
    *(uint8_t*)0x7fff001fee7a = t534;
    *(uint8_t*)0x7fff001fee79 = t535;
    *(uint64_t*)0x7fff001fee78 = v8763;

    // 0x181072707: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t536;
    *(uint8_t*)0x7fff001feebe = t537;
    *(uint8_t*)0x7fff001feebd = t538;
    *(uint8_t*)0x7fff001feebc = t539;
    *(uint8_t*)0x7fff001feebb = t540;
    *(uint8_t*)0x7fff001feeba = t541;
    *(uint8_t*)0x7fff001feeb9 = t542;
    *(uint64_t*)0x7fff001feeb8 = v8564;

    // 0x18107270c: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t543;
    *(uint8_t*)0x7fff001feec6 = t544;
    *(uint8_t*)0x7fff001feec5 = t545;
    *(uint8_t*)0x7fff001feec4 = t546;
    *(uint8_t*)0x7fff001feec3 = t547;
    *(uint8_t*)0x7fff001feec2 = t548;
    *(uint8_t*)0x7fff001feec1 = t549;
    *(uint64_t*)0x7fff001feec0 = v8694;

    // 0x18107271d: movzx esi, bl
    *(bytes<0>*)<sym> = t550;
    *(bytes<0>*)<sym> = t551;

    // 0x18107272d: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t552;
    *(uint8_t*)0x7fff001feee6 = t553;
    *(uint8_t*)0x7fff001feee5 = t554;
    *(uint8_t*)0x7fff001feee4 = t555;
    *(uint8_t*)0x7fff001feee3 = t556;
    *(uint8_t*)0x7fff001feee2 = t557;
    *(uint8_t*)0x7fff001feee1 = t558;
    *(uint64_t*)0x7fff001feee0 = v8836;

    // 0x18107274d: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t559;
    *(uint8_t*)0x7fff001fef0e = t560;
    *(uint8_t*)0x7fff001fef0d = t561;
    *(uint8_t*)0x7fff001fef0c = t562;
    *(uint8_t*)0x7fff001fef0b = t563;
    *(uint8_t*)0x7fff001fef0a = t564;
    *(uint8_t*)0x7fff001fef09 = t565;
    *(uint64_t*)0x7fff001fef08 = v8871;

    // 0x1810727b7: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t566;
    *(uint8_t*)0x7fff001fef36 = t567;
    *(uint8_t*)0x7fff001fef35 = t568;
    *(uint8_t*)0x7fff001fef34 = t569;
    *(uint8_t*)0x7fff001fef33 = t570;
    *(uint8_t*)0x7fff001fef32 = t571;
    *(uint8_t*)0x7fff001fef31 = t572;
    *(uint64_t*)0x7fff001fef30 = v8992;

    // 0x1810727e1: movzx esi, bl
    *(bytes<0>*)<sym> = t573;
    *(bytes<0>*)<sym> = t574;

    // 0x1810727f8: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t575;
    *(uint8_t*)0x7fff001fef3e = t576;
    *(uint8_t*)0x7fff001fef3d = t577;
    *(uint8_t*)0x7fff001fef3c = t578;
    *(uint8_t*)0x7fff001fef3b = t579;
    *(uint8_t*)0x7fff001fef3a = t580;
    *(uint8_t*)0x7fff001fef39 = t581;
    *(uint64_t*)0x7fff001fef38 = v9075;

    // 0x181072818: cmp rdx, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = v9108;

    // 0x1810728b5: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9288;

    // 0x1810728dc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9323;

    // 0x1803f08a8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x8;
    *(uint64_t*)0x7fff001fee38 = 0x1803f08ad;

    // 0x1803f08b5: call 0x180076e7a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x8;
    *(uint64_t*)0x7fff001feff8 = 0x1803f08ba;

    // 0x180076e7a: push r15
    *(uint8_t*)0x7fff001feff7 = t582;
    *(uint8_t*)0x7fff001feff6 = t583;
    *(uint8_t*)0x7fff001feff5 = t584;
    *(uint8_t*)0x7fff001feff4 = t585;
    *(uint8_t*)0x7fff001feff3 = t586;
    *(uint8_t*)0x7fff001feff2 = t587;
    *(uint8_t*)0x7fff001feff1 = t588;
    *(uint64_t*)0x7fff001feff0 = v9546;

    // 0x180076e7c: push r14
    *(uint8_t*)0x7fff001fefef = t589;
    *(uint8_t*)0x7fff001fefee = t590;
    *(uint8_t*)0x7fff001fefed = t591;
    *(uint8_t*)0x7fff001fefec = t592;
    *(uint8_t*)0x7fff001fefeb = t593;
    *(uint8_t*)0x7fff001fefea = t594;
    *(uint8_t*)0x7fff001fefe9 = t595;
    *(uint64_t*)0x7fff001fefe8 = v9550;

    // 0x180076e7e: push r12
    *(uint8_t*)0x7fff001fefe7 = t596;
    *(uint8_t*)0x7fff001fefe6 = t597;
    *(uint8_t*)0x7fff001fefe5 = t598;
    *(uint8_t*)0x7fff001fefe4 = t599;
    *(uint8_t*)0x7fff001fefe3 = t600;
    *(uint8_t*)0x7fff001fefe2 = t601;
    *(uint8_t*)0x7fff001fefe1 = t602;
    *(uint64_t*)0x7fff001fefe0 = v9560;

    // 0x180076e80: push rsi
    *(uint8_t*)0x7fff001fefdf = t603;
    *(uint8_t*)0x7fff001fefde = t604;
    *(uint8_t*)0x7fff001fefdd = t605;
    *(uint8_t*)0x7fff001fefdc = t606;
    *(uint8_t*)0x7fff001fefdb = t607;
    *(uint8_t*)0x7fff001fefda = t608;
    *(uint8_t*)0x7fff001fefd9 = t609;
    *(uint64_t*)0x7fff001fefd8 = v9566;

    // 0x180076e81: push rdi
    *(uint8_t*)0x7fff001fefd7 = t610;
    *(uint8_t*)0x7fff001fefd6 = t611;
    *(uint8_t*)0x7fff001fefd5 = t612;
    *(uint8_t*)0x7fff001fefd4 = t613;
    *(uint8_t*)0x7fff001fefd3 = t614;
    *(uint8_t*)0x7fff001fefd2 = t615;
    *(uint8_t*)0x7fff001fefd1 = t616;
    *(uint64_t*)0x7fff001fefd0 = v9524;

    // 0x180076e82: push rbx
    *(uint8_t*)0x7fff001fefcf = t617;
    *(uint8_t*)0x7fff001fefce = t618;
    *(uint8_t*)0x7fff001fefcd = t619;
    *(uint8_t*)0x7fff001fefcc = t620;
    *(uint8_t*)0x7fff001fefcb = t621;
    *(uint8_t*)0x7fff001fefca = t622;
    *(uint8_t*)0x7fff001fefc9 = t623;
    *(uint64_t*)0x7fff001fefc8 = v9558;

    // 0x180076f06: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x7;
    *(uint8_t*)0x7fff001fef89 = 0x6f;
    *(uint64_t*)0x7fff001fef88 = 0x180076f09;

    // 0xd889a12d7612ec4e: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t624;
    *(uint8_t*)0xe55367472cd1949a = t624;

    // 0xd889a12d7612ec50: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t625;
    *(uint8_t*)0xe55367472cd1949a = t625;

    // 0xd889a12d7612ec52: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t626;
    *(uint8_t*)0xe55367472cd1949a = t626;

    // 0xd889a12d7612ec54: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t627;
    *(uint8_t*)0xe55367472cd1949a = t627;

    // 0xd889a12d7612ec56: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t628;
    *(uint8_t*)0xe55367472cd1949a = t628;

    // 0xd889a12d7612ec58: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t629;
    *(uint8_t*)0xe55367472cd1949a = t629;

    // 0xd889a12d7612ec5a: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t630;
    *(uint8_t*)0xe55367472cd1949a = t630;

    // 0xd889a12d7612ec5c: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t631;
    *(uint8_t*)0xe55367472cd1949a = t631;

    // 0xd889a12d7612ec5e: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t632;
    *(uint8_t*)0xe55367472cd1949a = t632;

    // 0xd889a12d7612ec60: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t633;
    *(uint8_t*)0xe55367472cd1949a = t633;

    // 0xd889a12d7612ec62: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t634;
    *(uint8_t*)0xe55367472cd1949a = t634;

    // 0xd889a12d7612ec64: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t635;
    *(uint8_t*)0xe55367472cd1949a = t635;

    // 0xd889a12d7612ec66: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t636;
    *(uint8_t*)0xe55367472cd1949a = t636;

    // 0xd889a12d7612ec68: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t637;
    *(uint8_t*)0xe55367472cd1949a = t637;

    // 0xd889a12d7612ec6a: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t638;
    *(uint8_t*)0xe55367472cd1949a = t638;

    // 0xd889a12d7612ec6c: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t639;
    *(uint8_t*)0xe55367472cd1949a = t639;

    // 0xd889a12d7612ec6e: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t640;
    *(uint8_t*)0xe55367472cd1949a = t640;

    // 0xd889a12d7612ec70: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t641;
    *(uint8_t*)0xe55367472cd1949a = t641;

    // 0xd889a12d7612ec72: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t642;
    *(uint8_t*)0xe55367472cd1949a = t642;

    // 0xd889a12d7612ec74: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t643;
    *(uint8_t*)0xe55367472cd1949a = t643;

    // 0xd889a12d7612ec76: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t644;
    *(uint8_t*)0xe55367472cd1949a = t644;

    // 0xd889a12d7612ec78: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t645;
    *(uint8_t*)0xe55367472cd1949a = t645;

    // 0xd889a12d7612ec7a: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t646;
    *(uint8_t*)0xe55367472cd1949a = t646;

    // 0xd889a12d7612ec7c: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t647;
    *(uint8_t*)0xe55367472cd1949a = t647;

    // 0xd889a12d7612ec7e: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t648;
    *(uint8_t*)0xe55367472cd1949a = t648;

    // 0xd889a12d7612ec80: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t649;
    *(uint8_t*)0xe55367472cd1949a = t649;

    // 0xd889a12d7612ec82: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t650;
    *(uint8_t*)0xe55367472cd1949a = t650;

    // 0xd889a12d7612ec84: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t651;
    *(uint8_t*)0xe55367472cd1949a = t651;

    // 0xd889a12d7612ec86: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t652;
    *(uint8_t*)0xe55367472cd1949a = t652;

    // 0xd889a12d7612ec88: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t653;
    *(uint8_t*)0xe55367472cd1949a = t653;

    // 0xd889a12d7612ec8a: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t654;
    *(uint8_t*)0xe55367472cd1949a = t654;

    // 0xd889a12d7612ec8c: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t655;
    *(uint8_t*)0xe55367472cd1949a = t655;

    // 0xd889a12d7612ec8e: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t656;
    *(uint8_t*)0xe55367472cd1949a = t656;

    // 0xd889a12d7612ec90: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t657;
    *(uint8_t*)0xe55367472cd1949a = t657;

    // 0xd889a12d7612ec92: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t658;
    *(uint8_t*)0xe55367472cd1949a = t658;

    // 0xd889a12d7612ec94: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t659;
    *(uint8_t*)0xe55367472cd1949a = t659;

    // 0xd889a12d7612ec96: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t660;
    *(uint8_t*)0xe55367472cd1949a = t660;

    // 0xd889a12d7612ec98: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t661;
    *(uint8_t*)0xe55367472cd1949a = t661;

    // 0xd889a12d7612ec9a: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t662;
    *(uint8_t*)0xe55367472cd1949a = t662;

    // 0xd889a12d7612ec9c: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t663;
    *(uint8_t*)0xe55367472cd1949a = t663;

    // 0xd889a12d7612ec9e: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t664;
    *(uint8_t*)0xe55367472cd1949a = t664;

    // 0xd889a12d7612eca0: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t665;
    *(uint8_t*)0xe55367472cd1949a = t665;

    // 0xd889a12d7612eca2: add byte ptr [rax], al
    *(uint8_t*)0xe55367472cd1949a = t666;
    *(uint8_t*)0xe55367472cd1949a = t666;
```

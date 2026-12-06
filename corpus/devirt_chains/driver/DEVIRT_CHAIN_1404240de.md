# Devirtualized pseudocode — chain driver_1404240de

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404240de` |
| seed | `0x18ee424a1eb9de35` |
| insns_emulated | `4000` |
| expected_insns | `1059` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x167e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1002 |
| raw mem_writes | 6934 |
| stmts after lifting | 7936 |
| constant-only writes before fold | 6856 |
| constant-only writes after fold  | 6856 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 6308 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffffffffffffff
   rdx = 0x22
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1680
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2829)
    t2 = (v2874 * v2837)
    t3 = (v2968 - v2882)
    t4 = (v2882 + v2949)
    t5 = (v3211 * v2886)
    t6 = (v3227 - v3213)
    t7 = (v3243 + v3213)
    t8 = (v3251 + v3272)
    t9 = zext<?>(v3286)
   t10 = zext<?>(v3289)
   t11 = zext<?>(v3317)
   t12 = zext<?>(v3320)
   t13 = (v3328 >> 0x17)
   t14 = zext<?>(v3337)
   t15 = zext<?>(v3340)
   t16 = concat(0x0, ((v3364 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3372)
   t18 = (v3375 << 0x17)
   t19 = (v3321 | v3377)
   t20 = (v3391 >> 0x2e)
   t21 = concat(0x0, ((v3412 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3416)
   t23 = zext<?>(v3424)
   t24 = (v3425 << 0x2e)
   t25 = (v3384 & v3440)
   t26 = (v3442 - v3225)
   t27 = (v3449 + v3433)
   t28 = (v3507 - v3465)
   t29 = (v3523 + v3515)
   t30 = zext<?>(v3533)
   t31 = (v3615 * v2837)
   t32 = zext<?>(v3638)
   t33 = zext<?>(v3654)
   t34 = zext<?>(v3663)
   t35 = (v3655 << 0x17)
   t36 = (v3639 | v3671)
   t37 = (v3465 + v3708)
   t38 = zext<?>(v3712)
   t39 = (v3678 & v3732)
   t40 = (v3713 << 0x2e)
   t41 = (v3734 | v3802)
   t42 = (v3986 - v3809)
   t43 = (v4114 - v4122)
   t44 = (v3809 + v4124)
   t45 = (v4148 + v4122)
   t46 = (v4124 + v3117)
   t47 = (v4170 - v4166)
   t48 = (v4156 + v4166)
   t49 = (v4186 + v4196)
   t50 = (v4248 * v4285)
   t51 = (v4287 + v4227)
   t52 = (v4258 - v4291)
   t53 = (v4307 + v4299)
   t54 = (v4335 - v4291)
   t55 = (v4342 - v4329)
   t56 = (v4358 + v4350)
   t57 = (v4291 + v2792)
   t58 = (v4368 + v4329)
   t59 = (v4376 + v4386)
   t60 = (v4663 * v4285)
   t61 = (v4720 + v4667)
   t62 = (v4722 + v4671)
   t63 = (v4665 * v4840)
   t64 = (v5096 + v5088)
   t65 = (v5088 + v5029)
   t66 = (v5110 - v5106)
   t67 = (v5128 ^ v5124)
   t68 = (v5130 * v5124)
   t69 = (v5141 >> 0x3c)
   t70 = (v5150 >> 0x2e)
   t71 = zext<?>(v5161)
   t72 = (v5154 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
   t73 = (v5171 + v5114)
   t74 = (v5164 ^ v5137)
   t75 = (v5183 * v5124)
   t76 = (v5196 ^ v5194)
   t77 = (v5198 * v5194)
   t78 = (v5209 >> 0x3c)
   t79 = (v5218 >> 0x2e)
   t80 = zext<?>(v5231)
   t81 = (v5224 >> (zext<64>(extract<7:0>(v5211)) & 0x3f))
   t82 = (v5234 ^ v5205)
   t83 = (v5241 * v5194)
   t84 = (v5248 ^ v5190)
   t85 = (v5259 ^ v5252)
   t86 = (v5270 ^ v5268)
   t87 = (v5272 * v5268)
   t88 = (v5283 >> 0x3c)
   t89 = (v5292 >> 0x2e)
   t90 = zext<?>(v5303)
   t91 = (v5296 >> (zext<64>(extract<7:0>(v5285)) & 0x3f))
   t92 = (v5306 ^ v5279)
   t93 = (v5313 * v5268)
   t94 = (v5320 ^ v5190)
   t95 = (v5331 ^ v5324)
   t96 = (v5333 | v5261)
   t97 = concat(extract<63:8>(v5261), ((v5369 == 1) ? 0x1 : 0x0))
   t98 = (v5375 ^ v5373)
   t99 = (v5377 * v5373)
  t100 = (v5388 >> 0x3c)
  t101 = (v5397 >> 0x2e)
  t102 = zext<?>(v5408)
  t103 = (v5401 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
  t104 = (v5411 ^ v5384)
  t105 = (v5418 * v5373)
  t106 = concat(0x0, (0x1 & ((v5369 == 1) ? 0x1 : 0x0)))
  t107 = (v5425 ^ v5190)
  t108 = concat(0x0, ((v5453 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v5460)
  t110 = zext<?>(v5463)
  t111 = (v5486 ^ v5484)
  t112 = (v5488 * v5484)
  t113 = (v5499 >> 0x3c)
  t114 = (v5508 >> 0x2e)
  t115 = zext<?>(v5519)
  t116 = (v5512 >> (zext<64>(extract<7:0>(v5501)) & 0x3f))
  t117 = (v5522 ^ v5495)
  t118 = (v5529 * v5484)
  t119 = (v5536 ^ v5190)
  t120 = (v5540 + v5112)
  t121 = (v5569 - v5122)
  t122 = (v5609 + v5601)
  t123 = (v5611 * v5471)
  t124 = (v5636 - v5623)
  t125 = (v5638 - v5619)
  t126 = (v5719 + v5646)
  t127 = (v6075 + v5112)
  t128 = (v6082 - v5122)
  t129 = (v6098 - v5619)
  t130 = (v6106 - v5908)
  t131 = (v6122 + v6114)
  t132 = (v6132 + v3009)
  t133 = (v6142 + v5623)
  t134 = (v6150 + v5619)
  t135 = (v6158 + v5908)
  t136 = (v6176 + v6174)
  t137 = (v6254 * v6256)
  t138 = (v6279 * v6262)
  t139 = -(v6298)
  t140 = (v6294 + v6318)
  t141 = (v6262 - v6322)
  t142 = (v6258 - v6298)
  t143 = (v6338 - v6318)
  t144 = (v6360 * v6368)
  t145 = (v6376 - v6298)
  t146 = (v6385 - v6318)
  t147 = (v6401 - v6370)
  t148 = (v6417 + v6409)
  t149 = (v6318 + v6298)
  t150 = (v6435 + v6370)
  t151 = (v6443 + v6460)
  t152 = (v6474 - v6476)
  t153 = (v6486 * v6478)
  t154 = (v6476 + v6488)
  t155 = (v6494 - v6501)
  t156 = (v6519 + v6509)
  t157 = (v6488 + v6529)
  t158 = (v6478 - v6533)
  t159 = (v6549 - v6517)
  t160 = (v6551 - v6529)
  t161 = (v6529 + v6517)
  t162 = (v6541 * v6575)
  t163 = (v6559 - v6593)
  t164 = (v6567 + v6593)
  t165 = (v6605 + v6624)
  t166 = (v6636 - v6638)
  t167 = (v6648 + v6638)
  t168 = zext<?>(v6675)
  t169 = zext<?>(v6683)
  t170 = zext<?>(v6690)
  t171 = zext<?>(v6710)
  t172 = zext<?>(v6718)
  t173 = (v6744 >> 0x1f)
  t174 = zext<?>(v6755)
  t175 = zext<?>(v6758)
  t176 = concat(0x0, (((~(v6775) & ~(v6779)) == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, (((~(v6792) & ~(v6796)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6800)
  t179 = zext<?>(v6811)
  t180 = zext<?>(v6819)
  t181 = zext<?>(v6828)
  t182 = zext<?>(v6837)
  t183 = (v6829 << 0x1f)
  t184 = (v6719 | v6845)
  t185 = (v6866 >> 0x3e)
  t186 = concat(0x0, extract<7:0>(v6868))
  t187 = zext<?>(v6917)
  t188 = concat(extract<63:8>(v6918), ((v6931 == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, ((((~(v6775) & ~(v6779)) == 1) ? 0x1 : 0x0) & ((v6931 == 1) ? 0x1 : 0x0)))
  t190 = concat(0x0, (((((~(v6775) & ~(v6779)) == 1) ? 0x1 : 0x0) & ((v6931 == 1) ? 0x1 : 0x0)) | (((~(v6890) & ~(v6894)) == 1) ? 0x1 : 0x0)))
  t191 = concat(extract<63:8>(v6959), (((~(v6951) & ~(v6955)) == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v7009)
  t193 = zext<?>(v7018)
  t194 = concat(extract<63:8>(v6996), ((v7032 == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, (extract<7:0>(v6868) + (((((~(v6775) & ~(v6779)) == 1) ? 0x1 : 0x0) & ((v6931 == 1) ? 0x1 : 0x0)) | (((~(v6890) & ~(v6894)) == 1) ? 0x1 : 0x0))))
  t196 = concat(0x0, ((((~(v6792) & ~(v6796)) == 1) ? 0x1 : 0x0) & ((v7032 == 1) ? 0x1 : 0x0)))
  t197 = concat(0x0, (((((~(v6792) & ~(v6796)) == 1) ? 0x1 : 0x0) & ((v7032 == 1) ? 0x1 : 0x0)) | (((~(v6951) & ~(v6955)) == 1) ? 0x1 : 0x0)))
  t198 = concat(0x0, ((((((~(v6792) & ~(v6796)) == 1) ? 0x1 : 0x0) & ((v7032 == 1) ? 0x1 : 0x0)) | (((~(v6951) & ~(v6955)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6868)))
  t199 = concat(0x0, ((extract<7:0>(v6868) + (((((~(v6775) & ~(v6779)) == 1) ? 0x1 : 0x0) & ((v6931 == 1) ? 0x1 : 0x0)) | (((~(v6890) & ~(v6894)) == 1) ? 0x1 : 0x0))) - ((((((~(v6792) & ~(v6796)) == 1) ? 0x1 : 0x0) & ((v7032 == 1) ? 0x1 : 0x0)) | (((~(v6951) & ~(v6955)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6868))))
  t200 = (v7082 & v6852)
  t201 = zext<?>(v7092)
  t202 = (v7093 << 0x3e)
  t203 = (v7084 | v7095)
  t204 = (v7109 | v7111)
  t205 = (v7113 | v6575)
  t206 = (v7127 - v7102)
  t207 = (v7129 * v7120)
  t208 = (v7145 - v7102)
  t209 = (v7152 - v7137)
  t210 = (v7168 + v7160)
  t211 = (v7137 + v7102)
  t212 = (v7188 + v7178)
  t213 = (v7211 + v2805)
  t214 = (v7120 | v5895)
  t215 = (v7213 * v7228)
  t216 = (v7235 + v2949)
  t217 = (v7258 - v7102)
  t218 = (v7260 * v7228)
  t219 = (v7268 + v7102)
  t220 = (v7293 - v7300)
  t221 = (v7358 + v7302)
  t222 = (v7456 + v7452)
  t223 = (v7468 - v7458)
  t224 = (v7480 + v7472)
  t225 = (v7445 - v7458)
  t226 = (v7512 + v7504)
  t227 = (v7514 * v7538)
  t228 = (v7522 + v7540)
  t229 = (v7530 + v7540)
  t230 = -(v7552)
  t231 = (v7568 + v7544)
  t232 = (v7603 * v7595)
  t233 = (v7617 - v7609)
  t234 = (v7605 + v7629)
  t235 = (v7595 - v7633)
  t236 = (v7641 * v6575)
  t237 = (v7657 - v7609)
  t238 = (v7664 - v7629)
  t239 = (v7672 - v7653)
  t240 = (v7688 + v7680)
  t241 = (v7629 + v7627)
  t242 = (v7702 + v7653)
  t243 = (v7710 + v7698)
  t244 = (v7761 + v7753)
  t245 = (v7763 * v7538)
  t246 = (v7781 + v7789)
  t247 = (v7816 * v7824)
  t248 = (v7830 + v7826)
  t249 = (v7852 + v7844)
  t250 = (v7844 - v7862)
  t251 = (v7874 + v7866)
  t252 = (v7824 * v7888)
  t253 = (v7888 + v7894)
  t254 = (v7902 * v7538)
  t255 = (v7894 - v7910)
  t256 = (v7924 + v7914)
  t257 = (v7914 - v7934)
  t258 = (v7948 + v7946)
  t259 = (v7890 + v3087)
  t260 = (v7970 + v7862)
  t261 = (v7986 + v7922)
  t262 = (v7994 + v7934)
  t263 = (v8010 + v6235)
  t264 = (v8026 + v8018)
  t265 = extract<63:56>(v2048)
  t266 = extract<55:48>(v2048)
  t267 = extract<47:40>(v2048)
  t268 = extract<39:32>(v2048)
  t269 = extract<31:24>(v2048)
  t270 = extract<23:16>(v2048)
  t271 = extract<15:8>(v2048)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2058)
  t287 = extract<55:48>(v2058)
  t288 = extract<47:40>(v2058)
  t289 = extract<39:32>(v2058)
  t290 = extract<31:24>(v2058)
  t291 = extract<23:16>(v2058)
  t292 = extract<15:8>(v2058)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2051)
  t301 = extract<55:48>(v2051)
  t302 = extract<47:40>(v2051)
  t303 = extract<39:32>(v2051)
  t304 = extract<31:24>(v2051)
  t305 = extract<23:16>(v2051)
  t306 = extract<15:8>(v2051)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2057)
  t322 = extract<55:48>(v2057)
  t323 = extract<47:40>(v2057)
  t324 = extract<39:32>(v2057)
  t325 = extract<31:24>(v2057)
  t326 = extract<23:16>(v2057)
  t327 = extract<15:8>(v2057)
  t328 = extract<63:56>(v2403)
  t329 = extract<55:48>(v2403)
  t330 = extract<47:40>(v2403)
  t331 = extract<39:32>(v2403)
  t332 = extract<31:24>(v2403)
  t333 = extract<23:16>(v2403)
  t334 = extract<15:8>(v2403)
  t335 = extract<63:56>(v2059)
  t336 = extract<55:48>(v2059)
  t337 = extract<47:40>(v2059)
  t338 = extract<39:32>(v2059)
  t339 = extract<31:24>(v2059)
  t340 = extract<23:16>(v2059)
  t341 = extract<15:8>(v2059)
  t342 = extract<63:56>(v2049)
  t343 = extract<55:48>(v2049)
  t344 = extract<47:40>(v2049)
  t345 = extract<39:32>(v2049)
  t346 = extract<31:24>(v2049)
  t347 = extract<23:16>(v2049)
  t348 = extract<15:8>(v2049)
  t349 = extract<63:56>(v2805)
  t350 = extract<55:48>(v2805)
  t351 = extract<47:40>(v2805)
  t352 = extract<39:32>(v2805)
  t353 = extract<31:24>(v2805)
  t354 = extract<23:16>(v2805)
  t355 = extract<15:8>(v2805)
  t356 = (extract<31:0>(v2805) >> 0x1f)
  t357 = extract<63:56>(v2837)
  t358 = extract<55:48>(v2837)
  t359 = extract<47:40>(v2837)
  t360 = extract<39:32>(v2837)
  t361 = extract<31:24>(v2829)
  t362 = extract<23:16>(v2829)
  t363 = extract<15:8>(v2829)
  t364 = extract<63:56>(v3022)
  t365 = extract<55:48>(v3022)
  t366 = extract<47:40>(v3022)
  t367 = extract<39:32>(v3022)
  t368 = extract<31:24>(v3022)
  t369 = extract<23:16>(v3022)
  t370 = extract<15:8>(v3022)
  t371 = extract<63:56>(v3035)
  t372 = extract<55:48>(v3035)
  t373 = extract<47:40>(v3035)
  t374 = extract<39:32>(v3035)
  t375 = extract<31:24>(v3035)
  t376 = extract<23:16>(v3035)
  t377 = extract<15:8>(v3035)
  t378 = extract<63:56>(v3061)
  t379 = extract<55:48>(v3061)
  t380 = extract<47:40>(v3061)
  t381 = extract<39:32>(v3061)
  t382 = extract<31:24>(v3061)
  t383 = extract<23:16>(v3061)
  t384 = extract<15:8>(v3061)
  t385 = extract<63:56>(v3074)
  t386 = extract<55:48>(v3074)
  t387 = extract<47:40>(v3074)
  t388 = extract<39:32>(v3074)
  t389 = extract<31:24>(v3074)
  t390 = extract<23:16>(v3074)
  t391 = extract<15:8>(v3074)
  t392 = extract<63:56>(v3089)
  t393 = extract<55:48>(v3089)
  t394 = extract<47:40>(v3089)
  t395 = extract<39:32>(v3089)
  t396 = extract<31:24>(v3089)
  t397 = extract<23:16>(v3089)
  t398 = extract<15:8>(v3089)
  t399 = extract<63:56>(v3104)
  t400 = extract<55:48>(v3104)
  t401 = extract<47:40>(v3104)
  t402 = extract<39:32>(v3104)
  t403 = extract<31:24>(v3104)
  t404 = extract<23:16>(v3104)
  t405 = extract<15:8>(v3104)
  t406 = extract<63:56>(v3117)
  t407 = extract<55:48>(v3117)
  t408 = extract<47:40>(v3117)
  t409 = extract<39:32>(v3117)
  t410 = extract<31:24>(v3117)
  t411 = extract<23:16>(v3117)
  t412 = extract<15:8>(v3117)
  t413 = extract<63:56>(v3130)
  t414 = extract<55:48>(v3130)
  t415 = extract<47:40>(v3130)
  t416 = extract<39:32>(v3130)
  t417 = extract<31:24>(v3130)
  t418 = extract<23:16>(v3130)
  t419 = extract<15:8>(v3130)
  t420 = extract<63:56>(v3145)
  t421 = extract<55:48>(v3145)
  t422 = extract<47:40>(v3145)
  t423 = extract<39:32>(v3145)
  t424 = extract<31:24>(v3145)
  t425 = extract<23:16>(v3145)
  t426 = extract<15:8>(v3145)
  t427 = extract<31:0>(v3143)
  t428 = (v3286 & 0x7fffff)
  t429 = extract<31:24>(v3289)
  t430 = extract<23:16>(v3289)
  t431 = extract<15:8>(v3289)
  t432 = extract<31:0>((v3143 + v3304))
  t433 = (v3317 & 0x7fffff)
  t434 = extract<31:0>(v3330)
  t435 = (v3337 & 0x7fffff)
  t436 = extract<31:24>(v3340)
  t437 = extract<23:16>(v3340)
  t438 = extract<15:8>(v3340)
  t439 = extract<7:0>(v3340)
  t440 = (v3320 - 0x118)
  t441 = extract<31:0>((v3370 + v3330))
  t442 = (v3372 & 0x7fffff)
  t443 = (extract<31:0>(v3414) & extract<31:0>(v3370))
  t444 = (v3416 + extract<31:0>(v3393))
  t445 = (extract<31:0>(v3143) + 0x418)
  t446 = extract<63:56>(v3623)
  t447 = extract<55:48>(v3623)
  t448 = extract<47:40>(v3623)
  t449 = extract<39:32>(v3623)
  t450 = extract<31:24>(v3623)
  t451 = extract<23:16>(v3623)
  t452 = extract<15:8>(v3623)
  t453 = (v3533 & 0x7fffff)
  t454 = (v3638 - v3289)
  t455 = (extract<31:0>(v3330) + zext<?>(v3648))
  t456 = (0x7fffff & v3654)
  t457 = (v3663 - v3340)
  t458 = (extract<31:0>(v3393) + zext<?>(v3687))
  t459 = extract<63:56>(v3573)
  t460 = extract<55:48>(v3573)
  t461 = extract<47:40>(v3573)
  t462 = extract<39:32>(v3573)
  t463 = extract<31:24>(v3573)
  t464 = extract<23:16>(v3573)
  t465 = extract<15:8>(v3573)
  t466 = extract<63:56>(v4390)
  t467 = extract<55:48>(v4390)
  t468 = extract<47:40>(v4390)
  t469 = extract<39:32>(v4390)
  t470 = extract<31:24>(v4390)
  t471 = extract<23:16>(v4390)
  t472 = extract<15:8>(v4390)
  t473 = extract<63:56>(v4842)
  t474 = extract<55:48>(v4842)
  t475 = extract<47:40>(v4842)
  t476 = extract<39:32>(v4842)
  t477 = extract<31:24>(v4842)
  t478 = extract<23:16>(v4842)
  t479 = extract<15:8>(v4842)
  t480 = extract<31:0>(v5143)
  t481 = extract<31:0>(v5211)
  t482 = extract<31:0>(v5285)
  t483 = extract<31:0>(v5390)
  t484 = (v5438 - v5445)
  t485 = (0x1 & ((v5369 == 1) ? 0x1 : 0x0))
  t486 = zext<?>(v5459)
  t487 = (extract<31:0>(v5457) & v5460)
  t488 = extract<63:56>(v5464)
  t489 = extract<55:48>(v5464)
  t490 = extract<47:40>(v5464)
  t491 = extract<39:32>(v5464)
  t492 = extract<31:24>(v5463)
  t493 = extract<23:16>(v5463)
  t494 = extract<15:8>(v5463)
  t495 = extract<31:0>(v5501)
  t496 = extract<63:56>(v5540)
  t497 = extract<55:48>(v5540)
  t498 = extract<47:40>(v5540)
  t499 = extract<39:32>(v5540)
  t500 = extract<31:24>(v5540)
  t501 = extract<23:16>(v5540)
  t502 = extract<15:8>(v5540)
  t503 = extract<63:56>(v5112)
  t504 = extract<55:48>(v5112)
  t505 = extract<47:40>(v5112)
  t506 = extract<39:32>(v5112)
  t507 = extract<31:24>(v5112)
  t508 = extract<23:16>(v5112)
  t509 = extract<15:8>(v5112)
  t510 = extract<63:56>(v5122)
  t511 = extract<55:48>(v5122)
  t512 = extract<47:40>(v5122)
  t513 = extract<39:32>(v5122)
  t514 = extract<31:24>(v5122)
  t515 = extract<23:16>(v5122)
  t516 = extract<15:8>(v5122)
  t517 = extract<63:56>(v5623)
  t518 = extract<55:48>(v5623)
  t519 = extract<47:40>(v5623)
  t520 = extract<39:32>(v5623)
  t521 = extract<31:24>(v5623)
  t522 = extract<23:16>(v5623)
  t523 = extract<15:8>(v5623)
  t524 = extract<63:56>(v6235)
  t525 = extract<55:48>(v6235)
  t526 = extract<47:40>(v6235)
  t527 = extract<39:32>(v6235)
  t528 = extract<31:24>(v6235)
  t529 = extract<23:16>(v6235)
  t530 = extract<15:8>(v6235)
  t531 = extract<63:56>(v6272)
  t532 = extract<55:48>(v6272)
  t533 = extract<47:40>(v6272)
  t534 = extract<39:32>(v6272)
  t535 = extract<63:56>(v6575)
  t536 = extract<55:48>(v6575)
  t537 = extract<47:40>(v6575)
  t538 = extract<39:32>(v6575)
  t539 = extract<63:56>(v6652)
  t540 = extract<55:48>(v6652)
  t541 = extract<47:40>(v6652)
  t542 = extract<39:32>(v6652)
  t543 = extract<31:24>(v6652)
  t544 = extract<23:16>(v6652)
  t545 = extract<15:8>(v6652)
  t546 = (0xcd | extract<31:0>(v6673))
  t547 = extract<31:0>((v6224 + v6673))
  t548 = (v6683 - v6675)
  t549 = (v6683 & 0x7fffffff)
  t550 = (v6690 & 0x7fffffff)
  t551 = extract<31:0>(v6748)
  t552 = (0xcd - v6710)
  t553 = (v6718 - v6710)
  t554 = (v6755 + extract<31:0>(v6781))
  t555 = (v6800 & 0x7fffffff)
  t556 = (v6800 - v6758)
  t557 = (v6819 - extract<31:0>(v6798))
  t558 = (0x7fffffff & v6828)
  t559 = -(v6811)
  t560 = (extract<31:0>(v6748) + extract<31:0>(v6781))
  t561 = (v6917 & 0x7fffffff)
  t562 = (v6837 - v6811)
  t563 = extract<63:56>(v6959)
  t564 = extract<55:48>(v6959)
  t565 = extract<47:40>(v6959)
  t566 = extract<39:32>(v6959)
  t567 = extract<31:24>(v6959)
  t568 = extract<23:16>(v6959)
  t569 = extract<15:8>(v6959)
  t570 = extract<63:56>(v6466)
  t571 = extract<55:48>(v6466)
  t572 = extract<47:40>(v6466)
  t573 = extract<39:32>(v6466)
  t574 = extract<31:24>(v6466)
  t575 = extract<23:16>(v6466)
  t576 = extract<15:8>(v6466)
  t577 = extract<63:56>(v6628)
  t578 = extract<55:48>(v6628)
  t579 = extract<47:40>(v6628)
  t580 = extract<39:32>(v6628)
  t581 = extract<31:24>(v6628)
  t582 = extract<23:16>(v6628)
  t583 = extract<15:8>(v6628)
  t584 = extract<63:56>(v6996)
  t585 = extract<55:48>(v6996)
  t586 = extract<47:40>(v6996)
  t587 = extract<39:32>(v6996)
  t588 = extract<31:24>(v6996)
  t589 = extract<23:16>(v6996)
  t590 = extract<15:8>(v6996)
  t591 = (v6758 + extract<31:0>(v6798))
  t592 = -(v7009)
  t593 = (v7018 & 0x7fffffff)
  t594 = ((extract<7:0>(v6868) + (((((~(v6775) & ~(v6779)) == 1) ? 0x1 : 0x0) & ((v6931 == 1) ? 0x1 : 0x0)) | (((~(v6890) & ~(v6894)) == 1) ? 0x1 : 0x0))) - ((((((~(v6792) & ~(v6796)) == 1) ? 0x1 : 0x0) & ((v7032 == 1) ? 0x1 : 0x0)) | (((~(v6951) & ~(v6955)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6868)))
  t595 = zext<?>(v7091)
  t596 = extract<63:56>(v7192)
  t597 = extract<55:48>(v7192)
  t598 = extract<47:40>(v7192)
  t599 = extract<39:32>(v7192)
  t600 = extract<31:24>(v7192)
  t601 = extract<23:16>(v7192)
  t602 = extract<15:8>(v7192)
  t603 = extract<63:56>(v7239)
  t604 = extract<55:48>(v7239)
  t605 = extract<47:40>(v7239)
  t606 = extract<39:32>(v7239)
  t607 = extract<31:24>(v7239)
  t608 = extract<23:16>(v7239)
  t609 = extract<15:8>(v7239)
  t610 = extract<63:56>(v7272)
  t611 = extract<55:48>(v7272)
  t612 = extract<47:40>(v7272)
  t613 = extract<39:32>(v7272)
  t614 = extract<31:24>(v7272)
  t615 = extract<23:16>(v7272)
  t616 = extract<15:8>(v7272)
  t617 = extract<63:56>(v7572)
  t618 = extract<55:48>(v7572)
  t619 = extract<47:40>(v7572)
  t620 = extract<39:32>(v7572)
  t621 = extract<31:24>(v7572)
  t622 = extract<23:16>(v7572)
  t623 = extract<15:8>(v7572)
  t624 = extract<63:56>(v7718)
  t625 = extract<55:48>(v7718)
  t626 = extract<47:40>(v7718)
  t627 = extract<39:32>(v7718)
  t628 = extract<31:24>(v7718)
  t629 = extract<23:16>(v7718)
  t630 = extract<15:8>(v7718)
  t631 = extract<63:56>(v7793)
  t632 = extract<55:48>(v7793)
  t633 = extract<47:40>(v7793)
  t634 = extract<39:32>(v7793)
  t635 = extract<31:24>(v7793)
  t636 = extract<23:16>(v7793)
  t637 = extract<15:8>(v7793)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14225235e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ba55c4: mov rbp, rsp
    rbp = v2770;

    // 0x142ba55ce: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142ba55da: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x142ba55e9: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x142ba55fe: shr eax, 0x1f
    rax = t1;

    // 0x142ba5601: mov rdx, rax
    rdx = v2830;

    // 0x142ba560b: mov rax, rsi
    rax = v2839;

    // 0x142ba560e: mov r14, rsi
    r14 = v2839;

    // 0x142ba5628: imul rax, rdx
    rax = t2;

    // 0x142ba562c: mov r8, rdx
    r8 = v2837;

    // 0x142ba5672: sub rcx, rax
    rcx = t3;

    // 0x142ba5675: imul rcx, rdi
    rcx = v2970;

    // 0x142ba5679: mov r11, rdi
    r11 = v2916;

    // 0x142ba567c: add rax, rdx
    rax = t4;

    // 0x142ba5687: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x142ba5692: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x142ba569b: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142ba56ad: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142ba56b9: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x142ba56c5: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x142ba56cd: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x142ba56dc: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142ba56e4: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142ba56f3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x142ba5702: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142ba570e: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142ba5716: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x142ba5754: imul rcx, r8
    rcx = t5;

    // 0x142ba575b: mov rsi, r13
    rsi = v2937;

    // 0x142ba5761: sub rax, rcx
    rax = t6;

    // 0x142ba5767: add rdi, rcx
    rdi = t7;

    // 0x142ba576a: mov rdx, r11
    rdx = v2982;

    // 0x142ba5771: imul rax, r11
    rax = v3235;

    // 0x142ba5775: add rdi, rax
    rdi = t8;

    // 0x142ba577e: mov eax, r10d
    rax = t9;

    // 0x142ba5781: and eax, r15d
    rax = t10;

    // 0x142ba5793: lea r12d, [r10 + rax]
    r12 = t11;

    // 0x142ba5797: and r12d, r15d
    r12 = t12;

    // 0x142ba579a: mov r13, r10
    r13 = v3143;

    // 0x142ba579d: shr r13, 0x17
    r13 = t13;

    // 0x142ba57a1: mov ecx, r13d
    rcx = t14;

    // 0x142ba57a4: and ecx, r15d
    rcx = t15;

    // 0x142ba57af: setb cl
    rcx = t16;

    // 0x142ba57b2: lea eax, [rcx + r13]
    rax = t17;

    // 0x142ba57b6: mov r11, rax
    r11 = v3373;

    // 0x142ba57b9: shl r11, 0x17
    r11 = t18;

    // 0x142ba57bd: or r12, r11
    r12 = t19;

    // 0x142ba57c0: mov r14, r10
    r14 = v3143;

    // 0x142ba57c3: shr r14, 0x2e
    r14 = t20;

    // 0x142ba57cf: sete r11b
    r11 = t21;

    // 0x142ba57d3: and r11d, ecx
    r11 = t22;

    // 0x142ba57d6: add r11d, r14d
    r11 = t23;

    // 0x142ba57d9: shl r11, 0x2e
    r11 = t24;

    // 0x142ba57e7: and r12, rax
    r12 = t25;

    // 0x142ba57ea: sub r12, rsi
    r12 = t26;

    // 0x142ba57ed: add r12, r11
    r12 = t27;

    // 0x142ba57f0: imul r12, rdx
    r12 = v3457;

    // 0x142ba5813: mov r11, qword ptr [rbp - 0x30]
    r11 = v2792;

    // 0x142ba581d: sub r11, r12
    r11 = t28;

    // 0x142ba582a: add rcx, r11
    rcx = t29;

    // 0x142ba582d: add r10d, 0x418
    r10 = t30;

    // 0x142ba5838: imul rcx, rdx
    rcx = v3525;

    // 0x142ba583c: mov rax, qword ptr [rbp - 0x50]
    rax = v3074;

    // 0x142ba5840: mov r8, r9
    r8 = v3102;

    // 0x142ba5843: sub rax, r9
    rax = v3557;

    // 0x142ba5846: imul rax, rdx
    rax = v3561;

    // 0x142ba584a: add rax, r9
    rax = v3569;

    // 0x142ba585a: mov r9, rbx
    r9 = v2818;

    // 0x142ba586e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3182;

    // 0x142ba5875: imul rdx, qword ptr [rbp - 0x58]
    rdx = t31;

    // 0x142ba587e: and r10d, r15d
    r10 = t32;

    // 0x142ba5885: adc r13d, 0
    r13 = t33;

    // 0x142ba5889: and r15d, r13d
    r15 = t34;

    // 0x142ba588c: shl r13, 0x17
    r13 = t35;

    // 0x142ba5890: or r10, r13
    r10 = t36;

    // 0x142ba58b3: lea rdx, [r12 + rdx]
    rdx = t37;

    // 0x142ba58b7: adc r14d, 0
    r14 = t38;

    // 0x142ba58c9: and r10, rax
    r10 = t39;

    // 0x142ba58d6: mov rsi, r8
    rsi = v3559;

    // 0x142ba58d9: xor rsi, rax
    rsi = v3741;

    // 0x142ba58e0: mov rdx, rsi
    rdx = v3752;

    // 0x142ba58f0: mov r13, rsi
    r13 = v3752;

    // 0x142ba58fe: shl r14, 0x2e
    r14 = t40;

    // 0x142ba5902: or r10, r14
    r10 = t41;

    // 0x142ba5916: mov rsi, r8
    rsi = v3559;

    // 0x142ba5919: xor rsi, rax
    rsi = v3827;

    // 0x142ba5920: mov rdx, rsi
    rdx = v3838;

    // 0x142ba5927: mov rdi, rsi
    rdi = v3838;

    // 0x142ba5956: mov rdi, r8
    rdi = v3559;

    // 0x142ba5959: mov r9, r8
    r9 = v3559;

    // 0x142ba5963: xor rdi, rax
    rdi = v3898;

    // 0x142ba596a: mov rdx, rdi
    rdx = v3922;

    // 0x142ba5971: mov r14, rdi
    r14 = v3922;

    // 0x142ba59a1: sub r8, r10
    r8 = t42;

    // 0x142ba59b6: mov rdi, r9
    rdi = v3902;

    // 0x142ba59b9: xor rdi, rsi
    rdi = v4012;

    // 0x142ba59c0: mov rdx, rdi
    rdx = v4023;

    // 0x142ba59c7: mov r14, rdi
    r14 = v4023;

    // 0x142ba59f9: mov rdx, r8
    rdx = v3988;

    // 0x142ba5a04: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3087;

    // 0x142ba5a0e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3623;

    // 0x142ba5a12: sub rbx, rcx
    rbx = t43;

    // 0x142ba5a15: add r10, rbx
    r10 = t44;

    // 0x142ba5a18: add r10, rdx
    r10 = v4132;

    // 0x142ba5a1e: add r11, rcx
    r11 = t45;

    // 0x142ba5a21: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2982;

    // 0x142ba5a25: imul r10, rsi
    r10 = v4140;

    // 0x142ba5a29: add rbx, qword ptr [rbp - 0xb0]
    rbx = t46;

    // 0x142ba5a30: sub rbx, r10
    rbx = t47;

    // 0x142ba5a33: add r11, r10
    r11 = t48;

    // 0x142ba5a36: mov r8, qword ptr [rbp - 0x28]
    r8 = v3486;

    // 0x142ba5a3a: imul rbx, r8
    rbx = v4178;

    // 0x142ba5a3e: add r11, rbx
    r11 = t49;

    // 0x142ba5a60: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2818;

    // 0x142ba5a67: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2845;

    // 0x142ba5a6b: mov rcx, rdx
    rcx = v4234;

    // 0x142ba5a8e: mov r9, rdx
    r9 = v4265;

    // 0x142ba5a9e: mov r12, qword ptr [rbp - 0x58]
    r12 = v2837;

    // 0x142ba5aa2: imul rdi, r12
    rdi = t50;

    // 0x142ba5aa6: add rdi, rax
    rdi = t51;

    // 0x142ba5aa9: sub rcx, rdi
    rcx = t52;

    // 0x142ba5ab6: add rax, rcx
    rax = t53;

    // 0x142ba5abd: add rax, rdx
    rax = v4309;

    // 0x142ba5ac0: imul rax, rsi
    rax = v4321;

    // 0x142ba5ad1: sub rcx, rdi
    rcx = t54;

    // 0x142ba5ad4: sub rcx, rax
    rcx = t55;

    // 0x142ba5ae1: add rdx, rcx
    rdx = t56;

    // 0x142ba5ae4: add rdi, qword ptr [rbp - 0x30]
    rdi = t57;

    // 0x142ba5ae8: add rdi, rax
    rdi = t58;

    // 0x142ba5aeb: mov r9, r8
    r9 = v4194;

    // 0x142ba5aee: imul rdx, r8
    rdx = v4360;

    // 0x142ba5af2: add rdi, rdx
    rdi = t59;

    // 0x142ba5b06: mov r8, rbx
    r8 = v4225;

    // 0x142ba5b29: imul rdx, rsi
    rdx = v4439;

    // 0x142ba5b30: mov rcx, r11
    rcx = v4210;

    // 0x142ba5b56: imul rsi, r9
    rsi = v4479;

    // 0x142ba5b6e: mov r11, qword ptr [rbp - 0x98]
    r11 = v3559;

    // 0x142ba5b75: mov rax, r11
    rax = v4530;

    // 0x142ba5b78: xor rax, rdi
    rax = v4528;

    // 0x142ba5b7f: mov rsi, rax
    rsi = v4541;

    // 0x142ba5b8f: mov r10, rax
    r10 = v4541;

    // 0x142ba5b94: shr r10, cl
    r10 = v4571;

    // 0x142ba5ba9: mov r9, r11
    r9 = v4530;

    // 0x142ba5bac: mov rbx, r11
    rbx = v4530;

    // 0x142ba5baf: xor r9, r8
    r9 = v4598;

    // 0x142ba5bb6: mov rsi, r9
    rsi = v4611;

    // 0x142ba5bbd: mov rax, r9
    rax = v4611;

    // 0x142ba5bc2: shr rax, cl
    rax = v4624;

    // 0x142ba5be8: mov rdi, r12
    rdi = v4285;

    // 0x142ba5beb: imul r15, r12
    r15 = t60;

    // 0x142ba5bfc: xor r11, r9
    r11 = v4678;

    // 0x142ba5c03: mov rsi, r11
    rsi = v4687;

    // 0x142ba5c0a: mov r8, r11
    r8 = v4687;

    // 0x142ba5c0f: shr r8, cl
    r8 = v4700;

    // 0x142ba5c21: add rcx, r15
    rcx = t61;

    // 0x142ba5c24: add rcx, rax
    rcx = t62;

    // 0x142ba5c27: mov r12, rcx
    r12 = v4730;

    // 0x142ba5c3e: mov r9, rbx
    r9 = v4602;

    // 0x142ba5c41: mov r14, rbx
    r14 = v4602;

    // 0x142ba5c44: xor r9, rax
    r9 = v4758;

    // 0x142ba5c4b: mov rsi, r9
    rsi = v4771;

    // 0x142ba5c52: mov r11, r9
    r11 = v4771;

    // 0x142ba5c57: shr r11, cl
    r11 = v4784;

    // 0x142ba5c5c: shr r11, cl
    r11 = v4788;

    // 0x142ba5c73: xor r11, r10
    r11 = v4644;

    // 0x142ba5c8d: imul rdi, rsi
    rdi = t63;

    // 0x142ba5ca7: mov r8, r14
    r8 = v4762;

    // 0x142ba5caa: xor r8, rax
    r8 = v4873;

    // 0x142ba5cb1: mov rsi, r8
    rsi = v4884;

    // 0x142ba5cb8: mov r11, r8
    r11 = v4884;

    // 0x142ba5cbd: shr r11, cl
    r11 = v4897;

    // 0x142ba5cec: mov rsi, r14
    rsi = v4762;

    // 0x142ba5cef: xor rsi, rax
    rsi = v4954;

    // 0x142ba5cf6: mov rdx, rsi
    rdx = v4965;

    // 0x142ba5cfd: mov r8, rsi
    r8 = v4965;

    // 0x142ba5d26: mov rcx, r12
    rcx = v4738;

    // 0x142ba5d34: mov r9, qword ptr [rbp - 0x70]
    r9 = v2818;

    // 0x142ba5d3b: mov r10, qword ptr [rbp - 0x20]
    r10 = v2982;

    // 0x142ba5d46: sub r15, rcx
    r15 = v4667;

    // 0x142ba5d53: add rcx, r15
    rcx = t64;

    // 0x142ba5d56: imul rcx, rax
    rcx = v5098;

    // 0x142ba5d5a: lea rax, [r15 + r8]
    rax = t65;

    // 0x142ba5d5e: mov r13, r15
    r13 = v5088;

    // 0x142ba5d61: sub rax, rcx
    rax = t66;

    // 0x142ba5d64: mov r11, rcx
    r11 = v5106;

    // 0x142ba5d71: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3061;

    // 0x142ba5d78: mov rbx, rdi
    rbx = v5126;

    // 0x142ba5d7b: xor rbx, r8
    rbx = t67;

    // 0x142ba5d7e: imul rbx, r8
    rbx = t68;

    // 0x142ba5d82: mov rdx, rbx
    rdx = v5137;

    // 0x142ba5d85: shr rdx, 0x3c
    rdx = t69;

    // 0x142ba5d89: mov rsi, rbx
    rsi = v5137;

    // 0x142ba5d8f: shr rsi, cl
    rsi = t70;

    // 0x142ba5d92: mov ecx, edx
    rcx = t71;

    // 0x142ba5d94: shr rsi, cl
    rsi = t72;

    // 0x142ba5da1: add rcx, rax
    rcx = t73;

    // 0x142ba5da4: mov r15, rcx
    r15 = v5173;

    // 0x142ba5da7: xor rsi, rbx
    rsi = t74;

    // 0x142ba5daa: imul rsi, r8
    rsi = t75;

    // 0x142ba5db8: mov r8, rdi
    r8 = v5126;

    // 0x142ba5dbb: xor r8, rax
    r8 = t76;

    // 0x142ba5dbe: imul r8, rax
    r8 = t77;

    // 0x142ba5dc2: mov rdx, r8
    rdx = v5205;

    // 0x142ba5dc5: shr rdx, 0x3c
    rdx = t78;

    // 0x142ba5dc9: mov rbx, r8
    rbx = v5205;

    // 0x142ba5dd2: shr rbx, cl
    rbx = t79;

    // 0x142ba5dd5: mov ecx, edx
    rcx = t80;

    // 0x142ba5dd7: shr rbx, cl
    rbx = t81;

    // 0x142ba5dda: xor rbx, r8
    rbx = t82;

    // 0x142ba5ddd: imul rbx, rax
    rbx = t83;

    // 0x142ba5de1: xor rbx, rsi
    rbx = t84;

    // 0x142ba5dee: xor rax, rbx
    rax = t85;

    // 0x142ba5dfb: mov rbx, rdi
    rbx = v5126;

    // 0x142ba5dfe: xor rbx, r8
    rbx = t86;

    // 0x142ba5e01: imul rbx, r8
    rbx = t87;

    // 0x142ba5e05: mov rdx, rbx
    rdx = v5279;

    // 0x142ba5e08: shr rdx, 0x3c
    rdx = t88;

    // 0x142ba5e0c: mov r14, rbx
    r14 = v5279;

    // 0x142ba5e12: shr r14, cl
    r14 = t89;

    // 0x142ba5e15: mov ecx, edx
    rcx = t90;

    // 0x142ba5e17: shr r14, cl
    r14 = t91;

    // 0x142ba5e1a: xor r14, rbx
    r14 = t92;

    // 0x142ba5e1d: imul r14, r8
    r14 = t93;

    // 0x142ba5e21: xor r14, rsi
    r14 = t94;

    // 0x142ba5e2e: xor rcx, r14
    rcx = t95;

    // 0x142ba5e31: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4088;

    // 0x142ba5e40: or rcx, rax
    rcx = t96;

    // 0x142ba5e43: sete al
    rax = t97;

    // 0x142ba5e50: mov rbx, rdi
    rbx = v5126;

    // 0x142ba5e53: xor rbx, r8
    rbx = t98;

    // 0x142ba5e56: imul rbx, r8
    rbx = t99;

    // 0x142ba5e5a: mov rdx, rbx
    rdx = v5384;

    // 0x142ba5e5d: shr rdx, 0x3c
    rdx = t100;

    // 0x142ba5e61: mov r14, rbx
    r14 = v5384;

    // 0x142ba5e67: shr r14, cl
    r14 = t101;

    // 0x142ba5e6a: mov ecx, edx
    rcx = t102;

    // 0x142ba5e6c: shr r14, cl
    r14 = t103;

    // 0x142ba5e6f: xor r14, rbx
    r14 = t104;

    // 0x142ba5e72: imul r14, r8
    r14 = t105;

    // 0x142ba5e76: mov rcx, r10
    rcx = v5068;

    // 0x142ba5e79: and cl, al
    rcx = t106;

    // 0x142ba5e7b: xor r14, rsi
    r14 = t107;

    // 0x142ba5e90: sete dl
    rdx = t108;

    // 0x142ba5e93: movzx eax, cl
    rax = t109;

    // 0x142ba5e96: and edx, eax
    rdx = t110;

    // 0x142ba5e98: mov r10, rdx
    r10 = v5464;

    // 0x142ba5ea9: mov r8, rdi
    r8 = v5126;

    // 0x142ba5eac: xor r8, rax
    r8 = t111;

    // 0x142ba5eaf: imul r8, rax
    r8 = t112;

    // 0x142ba5eb3: mov rdx, r8
    rdx = v5495;

    // 0x142ba5eb6: shr rdx, 0x3c
    rdx = t113;

    // 0x142ba5eba: mov rdi, r8
    rdi = v5495;

    // 0x142ba5ec0: shr rdi, cl
    rdi = t114;

    // 0x142ba5ec3: mov ecx, edx
    rcx = t115;

    // 0x142ba5ec5: shr rdi, cl
    rdi = t116;

    // 0x142ba5ec8: xor rdi, r8
    rdi = t117;

    // 0x142ba5ecb: imul rdi, rax
    rdi = t118;

    // 0x142ba5ecf: xor rdi, rsi
    rdi = t119;

    // 0x142ba5ee0: lea rax, [rdi + r13]
    rax = t120;

    // 0x142ba5eeb: sub rax, r11
    rax = t121;

    // 0x142ba5ef5: sub rax, r15
    rax = v5582;

    // 0x142ba5f02: add rbx, rax
    rbx = t122;

    // 0x142ba5f05: imul rbx, r10
    rbx = t123;

    // 0x142ba5f09: lea rax, [r11 + r15]
    rax = v5122;

    // 0x142ba5f14: mov r15, r13
    r15 = v5112;

    // 0x142ba5f17: sub r15, rax
    r15 = t124;

    // 0x142ba5f1a: sub r15, rbx
    r15 = t125;

    // 0x142ba5f27: mov rax, qword ptr [rbp - 0x88]
    rax = v4210;

    // 0x142ba5f2e: mov r8, rax
    r8 = v5656;

    // 0x142ba5f31: xor r8, rdi
    r8 = v5654;

    // 0x142ba5f38: mov rsi, r8
    rsi = v5667;

    // 0x142ba5f42: mov r11, r9
    r11 = v5064;

    // 0x142ba5f4b: mov r13, r8
    r13 = v5667;

    // 0x142ba5f62: add r14, r15
    r14 = t126;

    // 0x142ba5f6f: mov rsi, rax
    rsi = v5656;

    // 0x142ba5f72: mov r9, rax
    r9 = v5656;

    // 0x142ba5f75: xor rsi, r12
    rsi = v5729;

    // 0x142ba5f7c: mov rax, rsi
    rax = v5742;

    // 0x142ba5f83: mov r15, rsi
    r15 = v5742;

    // 0x142ba5fab: mov rdi, r9
    rdi = v5733;

    // 0x142ba5fae: xor rdi, rax
    rdi = v5804;

    // 0x142ba5fb5: mov rsi, rdi
    rsi = v5815;

    // 0x142ba5fbc: mov r8, rdi
    r8 = v5815;

    // 0x142ba5fed: mov r10, qword ptr [rbp - 0x28]
    r10 = v3486;

    // 0x142ba5fff: imul r14, rsi
    r14 = v5721;

    // 0x142ba6014: mov r13, r9
    r13 = v5733;

    // 0x142ba6017: mov rdi, r9
    rdi = v5733;

    // 0x142ba601a: xor rdi, rax
    rdi = v5921;

    // 0x142ba6021: mov rsi, rdi
    rsi = v5934;

    // 0x142ba6028: mov r8, rdi
    r8 = v5934;

    // 0x142ba6060: mov rdi, r9
    rdi = v5733;

    // 0x142ba6063: xor rdi, rax
    rdi = v6011;

    // 0x142ba606a: mov rsi, rdi
    rsi = v6022;

    // 0x142ba6071: mov r8, rdi
    r8 = v6022;

    // 0x142ba608f: add r8, qword ptr [rbp - 0xc8]
    r8 = t127;

    // 0x142ba6096: sub r8, qword ptr [rbp - 0xd0]
    r8 = t128;

    // 0x142ba609d: sub r8, qword ptr [rbp - 0xd8]
    r8 = v6090;

    // 0x142ba60a4: sub r8, rbx
    r8 = t129;

    // 0x142ba60a7: sub r8, r14
    r8 = t130;

    // 0x142ba60b4: add rax, r8
    rax = t131;

    // 0x142ba60b7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4842;

    // 0x142ba60bb: add rcx, qword ptr [rbp - 0xc0]
    rcx = t132;

    // 0x142ba60c2: add rcx, qword ptr [rbp - 0xe8]
    rcx = v6134;

    // 0x142ba60c9: add rcx, qword ptr [rbp - 0xe0]
    rcx = t133;

    // 0x142ba60d0: add rcx, rbx
    rcx = t134;

    // 0x142ba60d3: add rcx, r14
    rcx = t135;

    // 0x142ba60d6: mov rdx, rcx
    rdx = v6166;

    // 0x142ba60e3: add rcx, rdx
    rcx = t136;

    // 0x142ba60e6: mov r8, rcx
    r8 = v6178;

    // 0x142ba60ed: mov r12, r10
    r12 = v6057;

    // 0x142ba60f4: mov rdi, r11
    rdi = v5682;

    // 0x142ba60ff: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3695;

    // 0x142ba6106: mov rdx, rsi
    rdx = v6224;

    // 0x142ba610c: add r8, rax
    r8 = v6186;

    // 0x142ba611d: mov r10, qword ptr [rbp - 0x38]
    r10 = v3022;

    // 0x142ba6121: imul r9, r10
    r9 = t137;

    // 0x142ba6125: sub r10, rdx
    r10 = v6256;

    // 0x142ba6128: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5000;

    // 0x142ba612c: or rcx, qword ptr [rbp - 0x58]
    rcx = v2837;

    // 0x142ba6130: mov rax, rcx
    rax = v6272;

    // 0x142ba6133: mov r8, rcx
    r8 = v6272;

    // 0x142ba613a: imul rax, r10
    rax = t138;

    // 0x142ba613e: add rdx, rax
    rdx = v6294;

    // 0x142ba6141: mov r11, r13
    r11 = v5923;

    // 0x142ba6144: sub r11, rdx
    r11 = t139;

    // 0x142ba6147: mov r14, qword ptr [rbp - 0x48]
    r14 = v5070;

    // 0x142ba614b: imul r11, r14
    r11 = v6308;

    // 0x142ba614f: add rax, r11
    rax = t140;

    // 0x142ba6152: sub r10, rax
    r10 = t141;

    // 0x142ba6155: sub r9, rdx
    r9 = t142;

    // 0x142ba6158: sub r9, r11
    r9 = t143;

    // 0x142ba615b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5342;

    // 0x142ba6163: sub r10, r9
    r10 = v6330;

    // 0x142ba6166: mov r15, qword ptr [rbp - 0x80]
    r15 = v5464;

    // 0x142ba616a: imul r10, r15
    r10 = t144;

    // 0x142ba617b: mov r13, rdi
    r13 = v6205;

    // 0x142ba617e: sub rax, rdx
    rax = t145;

    // 0x142ba6181: sub rax, r11
    rax = t146;

    // 0x142ba6184: sub rax, r9
    rax = v6393;

    // 0x142ba6187: sub rax, r10
    rax = t147;

    // 0x142ba6194: add rcx, rax
    rcx = t148;

    // 0x142ba6197: add r11, rdx
    r11 = t149;

    // 0x142ba619a: add r11, r9
    r11 = v6427;

    // 0x142ba619d: add r11, r10
    r11 = t150;

    // 0x142ba61a0: mov rax, r12
    rax = v6192;

    // 0x142ba61a3: or rax, qword ptr [rbp - 0x10]
    rax = v5895;

    // 0x142ba61a7: imul rcx, rax
    rcx = v6419;

    // 0x142ba61ab: mov r9, rax
    r9 = v6453;

    // 0x142ba61ae: add r11, rcx
    r11 = t151;

    // 0x142ba61b1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3035;

    // 0x142ba61b5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3048;

    // 0x142ba61b9: sub rdi, rdx
    rdi = t152;

    // 0x142ba61bc: mov rax, r8
    rax = v6281;

    // 0x142ba61bf: imul rax, rdi
    rax = t153;

    // 0x142ba61d0: add rdx, rax
    rdx = t154;

    // 0x142ba61d3: sub rcx, rdx
    rcx = t155;

    // 0x142ba61d6: mov r8, rdx
    r8 = v6501;

    // 0x142ba61e3: add rdx, rcx
    rdx = t156;

    // 0x142ba61e6: imul rdx, r14
    rdx = v6521;

    // 0x142ba61ea: add rax, rdx
    rax = t157;

    // 0x142ba61ed: sub rdi, rax
    rdi = t158;

    // 0x142ba61f0: mov rax, qword ptr [rbp - 0xb8]
    rax = v2805;

    // 0x142ba61f7: sub rax, r8
    rax = t159;

    // 0x142ba61fa: sub rax, rdx
    rax = t160;

    // 0x142ba61fd: add rdx, r8
    rdx = t161;

    // 0x142ba6200: or r15, rbx
    r15 = v6368;

    // 0x142ba6207: imul rdi, r15
    rdi = t162;

    // 0x142ba620b: sub rax, rdi
    rax = t163;

    // 0x142ba620e: add rdx, rdi
    rdx = t164;

    // 0x142ba6215: imul rax, r9
    rax = v6597;

    // 0x142ba6219: add rdx, rax
    rdx = t165;

    // 0x142ba621c: mov rax, qword ptr [rbp - 0x78]
    rax = v3130;

    // 0x142ba6220: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3074;

    // 0x142ba6224: sub rax, rcx
    rax = t166;

    // 0x142ba6227: imul rax, r9
    rax = v6640;

    // 0x142ba622b: add rax, rcx
    rax = t167;

    // 0x142ba6234: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3104;

    // 0x142ba623b: or eax, ecx
    rax = t168;

    // 0x142ba623d: lea r9d, [rsi + rcx]
    r9 = t169;

    // 0x142ba6241: mov r14, rcx
    r14 = v6673;

    // 0x142ba6244: mov ecx, r9d
    rcx = t169;

    // 0x142ba6247: sub r9d, eax
    r9 = t170;

    // 0x142ba6255: and ecx, r12d
    rcx = t171;

    // 0x142ba6258: and r9d, r12d
    r9 = t172;

    // 0x142ba625b: mov rbx, rsi
    rbx = v6224;

    // 0x142ba6268: mov rax, r14
    rax = v6686;

    // 0x142ba626b: mov r13, r14
    r13 = v6686;

    // 0x142ba626e: shr rax, 0x1f
    rax = t173;

    // 0x142ba6272: lea r8d, [rbx + rax]
    r8 = t174;

    // 0x142ba6276: or ebx, eax
    rbx = t175;

    // 0x142ba627d: seta r14b
    r14 = t176;

    // 0x142ba6287: seta r15b
    r15 = t177;

    // 0x142ba628b: add r8d, r14d
    r8 = t178;

    // 0x142ba628e: mov ecx, r8d
    rcx = t178;

    // 0x142ba6291: and ecx, r12d
    rcx = t179;

    // 0x142ba6294: sub r8d, ebx
    r8 = t180;

    // 0x142ba6297: sub r8d, r15d
    r8 = t181;

    // 0x142ba629a: and r12d, r8d
    r12 = t182;

    // 0x142ba629d: shl r8, 0x1f
    r8 = t183;

    // 0x142ba62a1: or r9, r8
    r9 = t184;

    // 0x142ba62a8: mov rdi, r13
    rdi = v6746;

    // 0x142ba62ab: shr rdi, 0x3e
    rdi = t185;

    // 0x142ba62b2: or r8b, dil
    r8 = t186;

    // 0x142ba62ca: mov r13, qword ptr [rbp - 0x108]
    r13 = v4390;

    // 0x142ba62d1: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4509;

    // 0x142ba62dc: add eax, r14d
    rax = t187;

    // 0x142ba62e4: sete al
    rax = t188;

    // 0x142ba62e7: and r14b, al
    r14 = t189;

    // 0x142ba62ea: or r14b, byte ptr [rbp - 0x68]
    r14 = t190;

    // 0x142ba62f1: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x142ba62f8: mov rax, qword ptr [rbp - 0x28]
    rax = v6235;

    // 0x142ba630a: seta al
    rax = t191;

    // 0x142ba630d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6652;

    // 0x142ba6319: add ebx, r15d
    rbx = t192;

    // 0x142ba631c: neg ebx
    rbx = t193;

    // 0x142ba6324: sete cl
    rcx = t194;

    // 0x142ba6327: add sil, dil
    rsi = t186;

    // 0x142ba632a: add sil, r14b
    rsi = t195;

    // 0x142ba632d: and r15b, cl
    r15 = t196;

    // 0x142ba6330: or r15b, al
    r15 = t197;

    // 0x142ba6333: add r15b, byte ptr [rbp - 0x50]
    r15 = t198;

    // 0x142ba6337: sub sil, r15b
    rsi = t199;

    // 0x142ba6344: and rcx, r9
    rcx = t200;

    // 0x142ba6347: movzx eax, sil
    rax = t201;

    // 0x142ba634b: shl rax, 0x3e
    rax = t202;

    // 0x142ba634f: or rcx, rax
    rcx = t203;

    // 0x142ba6352: mov rax, qword ptr [rbp - 0x38]
    rax = v6272;

    // 0x142ba6356: mov r15, qword ptr [rbp - 0x48]
    r15 = v5070;

    // 0x142ba635a: or rax, r15
    rax = t204;

    // 0x142ba635d: or rax, qword ptr [rbp - 0x40]
    rax = t205;

    // 0x142ba6361: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3089;

    // 0x142ba6368: sub rdi, rcx
    rdi = t206;

    // 0x142ba636b: imul rdi, rax
    rdi = t207;

    // 0x142ba6379: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2818;

    // 0x142ba6380: sub rdx, rcx
    rdx = t208;

    // 0x142ba6383: sub rdx, rdi
    rdx = t209;

    // 0x142ba6390: add rsi, rdx
    rsi = t210;

    // 0x142ba6393: add rdi, rcx
    rdi = t211;

    // 0x142ba6396: mov r13, qword ptr [rbp - 0x60]
    r13 = v6464;

    // 0x142ba639a: imul rsi, r13
    rsi = v7170;

    // 0x142ba639e: add rsi, rdi
    rsi = t212;

    // 0x142ba63a9: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2918;

    // 0x142ba63b0: add rdx, qword ptr [rbp - 0xb8]
    rdx = t213;

    // 0x142ba63b7: or rax, qword ptr [rbp - 0x10]
    rax = t214;

    // 0x142ba63bb: or rax, qword ptr [rbp - 0x20]
    rax = v7221;

    // 0x142ba63bf: imul rdx, rax
    rdx = t215;

    // 0x142ba63c3: add rdx, qword ptr [rbp - 0x130]
    rdx = t216;

    // 0x142ba63d2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3104;

    // 0x142ba63d9: sub rdx, rcx
    rdx = t217;

    // 0x142ba63dc: imul rdx, rax
    rdx = t218;

    // 0x142ba63e0: add rdx, rcx
    rdx = t219;

    // 0x142ba63f8: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3117;

    // 0x142ba63ff: sub rdi, r9
    rdi = t220;

    // 0x142ba640c: mov r10, qword ptr [rbp - 0x98]
    r10 = v3559;

    // 0x142ba6413: mov r8, r10
    r8 = v7312;

    // 0x142ba6416: xor r8, rax
    r8 = v7310;

    // 0x142ba641d: mov rdx, r8
    rdx = v7323;

    // 0x142ba6424: mov rsi, r8
    rsi = v7323;

    // 0x142ba6440: add r11, rdi
    r11 = t221;

    // 0x142ba6450: mov rcx, r10
    rcx = v7312;

    // 0x142ba6453: xor rcx, rdi
    rcx = v7375;

    // 0x142ba645a: mov rdx, rcx
    rdx = v7386;

    // 0x142ba6461: mov r8, rcx
    r8 = v7386;

    // 0x142ba6464: mov r10, rcx
    r10 = v7386;

    // 0x142ba648d: imul r11, r15
    r11 = v7360;

    // 0x142ba6491: mov rsi, r9
    rsi = v7300;

    // 0x142ba6494: add rsi, r11
    rsi = t222;

    // 0x142ba64a5: sub rdx, rsi
    rdx = t223;

    // 0x142ba64b2: add rax, rdx
    rax = t224;

    // 0x142ba64b5: mov r14, qword ptr [rbp - 0x18]
    r14 = v5342;

    // 0x142ba64bd: sub rcx, rsi
    rcx = t225;

    // 0x142ba64c0: sub rcx, rax
    rcx = v7496;

    // 0x142ba64cd: add rdx, rcx
    rdx = t226;

    // 0x142ba64d0: add rsi, rax
    rsi = v7458;

    // 0x142ba64d3: add rax, r11
    rax = v7452;

    // 0x142ba64d6: mov r10, qword ptr [rbp - 0x80]
    r10 = v5464;

    // 0x142ba64da: imul rdx, r10
    rdx = t227;

    // 0x142ba64de: add rsi, rdx
    rsi = t228;

    // 0x142ba64e1: add rax, rdx
    rax = t229;

    // 0x142ba64e4: neg rax
    rax = t230;

    // 0x142ba64e7: imul rax, r13
    rax = v7560;

    // 0x142ba64eb: add rax, rsi
    rax = t231;

    // 0x142ba64f6: mov rax, qword ptr [rbp - 0x138]
    rax = v3145;

    // 0x142ba64fd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4210;

    // 0x142ba6504: sub rax, rcx
    rax = v7591;

    // 0x142ba6507: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6272;

    // 0x142ba650b: imul rsi, rax
    rsi = t232;

    // 0x142ba650f: add rcx, rsi
    rcx = v7605;

    // 0x142ba6512: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3061;

    // 0x142ba6519: sub rdx, rcx
    rdx = t233;

    // 0x142ba651c: mov rdi, rcx
    rdi = v7609;

    // 0x142ba651f: imul rdx, r15
    rdx = v7619;

    // 0x142ba6523: add rsi, rdx
    rsi = t234;

    // 0x142ba6526: sub rax, rsi
    rax = t235;

    // 0x142ba6529: imul rax, qword ptr [rbp - 0x40]
    rax = t236;

    // 0x142ba652e: mov rsi, rax
    rsi = v7649;

    // 0x142ba653e: sub rax, rcx
    rax = t237;

    // 0x142ba6541: sub rax, rdx
    rax = t238;

    // 0x142ba6544: sub rax, rsi
    rax = t239;

    // 0x142ba6551: add rcx, rax
    rcx = t240;

    // 0x142ba6554: imul rcx, r13
    rcx = v7690;

    // 0x142ba6558: add rdx, rdi
    rdx = t241;

    // 0x142ba655b: add rdx, rsi
    rdx = t242;

    // 0x142ba655e: add rdx, rcx
    rdx = t243;

    // 0x142ba657e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5540;

    // 0x142ba6585: sub rdx, rax
    rdx = v7751;

    // 0x142ba6592: add rcx, rdx
    rcx = t244;

    // 0x142ba6595: add rax, qword ptr [rbp - 0xc0]
    rax = v3009;

    // 0x142ba65a9: imul rcx, r10
    rcx = t245;

    // 0x142ba65ad: add rdx, rcx
    rdx = t246;

    // 0x142ba65ca: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2837;

    // 0x142ba65ce: imul r8, rcx
    r8 = t247;

    // 0x142ba65dc: add rax, r8
    rax = t248;

    // 0x142ba65e4: sub r8, rax
    r8 = v7826;

    // 0x142ba65f1: add rdx, r8
    rdx = t249;

    // 0x142ba65f4: imul rdx, r15
    rdx = v7854;

    // 0x142ba65f8: sub r8, rdx
    r8 = t250;

    // 0x142ba6605: add rsi, r8
    rsi = t251;

    // 0x142ba6616: imul rcx, rdi
    rcx = t252;

    // 0x142ba661a: sub r8, rsi
    r8 = v7866;

    // 0x142ba661d: add rdi, r8
    rdi = t253;

    // 0x142ba6620: imul rdi, r10
    rdi = t254;

    // 0x142ba6624: sub r8, rdi
    r8 = t255;

    // 0x142ba6627: mov r9, rdi
    r9 = v7910;

    // 0x142ba6634: add rdi, r8
    rdi = t256;

    // 0x142ba6637: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7926;

    // 0x142ba663c: sub r8, rdi
    r8 = t257;

    // 0x142ba663f: mov r10, r8
    r10 = v7938;

    // 0x142ba664c: add r8, r10
    r8 = t258;

    // 0x142ba6654: add rcx, qword ptr [rbp - 0xa0]
    rcx = t259;

    // 0x142ba665b: add rcx, rax
    rcx = v7962;

    // 0x142ba665e: add rcx, rdx
    rcx = t260;

    // 0x142ba6661: add rcx, rsi
    rcx = v7978;

    // 0x142ba6664: add rcx, r9
    rcx = t261;

    // 0x142ba6667: add rcx, rdi
    rcx = t262;

    // 0x142ba666a: add rcx, r8
    rcx = v8002;

    // 0x142ba666d: add rcx, qword ptr [rbp - 0x28]
    rcx = t263;

    // 0x142ba667b: add rax, rcx
    rax = t264;

    // 0x142ba6685: pop rbp
    rbp = v2057;

    // 0x1403e49f7: mov rsp, r12
    rsp = v6957;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6466;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6628;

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
    rsi = v6996;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7192;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7239;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7272;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7572;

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
    rdx = v7718;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e4a07: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee77 = t272;
    *(uint8_t*)0x7fff001fee76 = t273;
    *(uint8_t*)0x7fff001fee75 = t274;
    *(uint8_t*)0x7fff001fee74 = t275;
    *(uint8_t*)0x7fff001fee73 = t276;
    *(uint8_t*)0x7fff001fee72 = t277;
    *(uint8_t*)0x7fff001fee71 = t278;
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
    *(uint8_t*)0x7fff001fee97 = t279;
    *(uint8_t*)0x7fff001fee96 = t280;
    *(uint8_t*)0x7fff001fee95 = t281;
    *(uint8_t*)0x7fff001fee94 = t282;
    *(uint8_t*)0x7fff001fee93 = t283;
    *(uint8_t*)0x7fff001fee92 = t284;
    *(uint8_t*)0x7fff001fee91 = t285;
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
    *(uint8_t*)0x7fff001feecf = t286;
    *(uint8_t*)0x7fff001feece = t287;
    *(uint8_t*)0x7fff001feecd = t288;
    *(uint8_t*)0x7fff001feecc = t289;
    *(uint8_t*)0x7fff001feecb = t290;
    *(uint8_t*)0x7fff001feeca = t291;
    *(uint8_t*)0x7fff001feec9 = t292;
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
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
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
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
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
    *(uint8_t*)0x7fff001fef3f = t307;
    *(uint8_t*)0x7fff001fef3e = t308;
    *(uint8_t*)0x7fff001fef3d = t309;
    *(uint8_t*)0x7fff001fef3c = t310;
    *(uint8_t*)0x7fff001fef3b = t311;
    *(uint8_t*)0x7fff001fef3a = t312;
    *(uint8_t*)0x7fff001fef39 = t313;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t314;
    *(uint8_t*)0x7fff001fef46 = t315;
    *(uint8_t*)0x7fff001fef45 = t316;
    *(uint8_t*)0x7fff001fef44 = t317;
    *(uint8_t*)0x7fff001fef43 = t318;
    *(uint8_t*)0x7fff001fef42 = t319;
    *(uint8_t*)0x7fff001fef41 = t320;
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
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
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
    *(uint8_t*)0x7fff001fef97 = t328;
    *(uint8_t*)0x7fff001fef96 = t329;
    *(uint8_t*)0x7fff001fef95 = t330;
    *(uint8_t*)0x7fff001fef94 = t331;
    *(uint8_t*)0x7fff001fef93 = t332;
    *(uint8_t*)0x7fff001fef92 = t333;
    *(uint8_t*)0x7fff001fef91 = t334;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t335;
    *(uint8_t*)0x7fff001fef9e = t336;
    *(uint8_t*)0x7fff001fef9d = t337;
    *(uint8_t*)0x7fff001fef9c = t338;
    *(uint8_t*)0x7fff001fef9b = t339;
    *(uint8_t*)0x7fff001fef9a = t340;
    *(uint8_t*)0x7fff001fef99 = t341;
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
    *(uint8_t*)0x7fff001fefb7 = t342;
    *(uint8_t*)0x7fff001fefb6 = t343;
    *(uint8_t*)0x7fff001fefb5 = t344;
    *(uint8_t*)0x7fff001fefb4 = t345;
    *(uint8_t*)0x7fff001fefb3 = t346;
    *(uint8_t*)0x7fff001fefb2 = t347;
    *(uint8_t*)0x7fff001fefb1 = t348;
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

    // 0x1404240f5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14225236f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142252380: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ba55c3: push rbp
    *(uint8_t*)0x7fff001fee37 = t321;
    *(uint8_t*)0x7fff001fee36 = t322;
    *(uint8_t*)0x7fff001fee35 = t323;
    *(uint8_t*)0x7fff001fee34 = t324;
    *(uint8_t*)0x7fff001fee33 = t325;
    *(uint8_t*)0x7fff001fee32 = t326;
    *(uint8_t*)0x7fff001fee31 = t327;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ba55d6: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x142ba55e2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t349;
    *(uint8_t*)0x7fff001fed7e = t350;
    *(uint8_t*)0x7fff001fed7d = t351;
    *(uint8_t*)0x7fff001fed7c = t352;
    *(uint8_t*)0x7fff001fed7b = t353;
    *(uint8_t*)0x7fff001fed7a = t354;
    *(uint8_t*)0x7fff001fed79 = t355;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x142ba55fe: shr eax, 0x1f
    *(bytes<0>*)<sym> = t356;

    // 0x142ba5614: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2845;

    // 0x142ba562f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t357;
    *(uint8_t*)0x7fff001fedde = t358;
    *(uint8_t*)0x7fff001feddd = t359;
    *(uint8_t*)0x7fff001feddc = t360;
    *(uint8_t*)0x7fff001feddb = t361;
    *(uint8_t*)0x7fff001fedda = t362;
    *(uint8_t*)0x7fff001fedd9 = t363;
    *(uint64_t*)0x7fff001fedd8 = v2837;

    // 0x142ba563f: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x357b05676f539562;

    // 0x142ba5649: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xc2;
    *(uint8_t*)0x7fff001fed0e = 0x5f;
    *(uint8_t*)0x7fff001fed0d = 0x64;
    *(uint8_t*)0x7fff001fed0c = 0xe2;
    *(uint8_t*)0x7fff001fed0b = 0x61;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x23;
    *(uint64_t*)0x7fff001fed08 = v2918;

    // 0x142ba5667: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x3d;
    *(uint8_t*)0x7fff001fed06 = 0xa0;
    *(uint8_t*)0x7fff001fed05 = 0x9b;
    *(uint8_t*)0x7fff001fed04 = 0x1d;
    *(uint8_t*)0x7fff001fed03 = 0x9e;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xdc;
    *(uint64_t*)0x7fff001fed00 = v2949;

    // 0x142ba568b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xdd;
    *(uint8_t*)0x7fff001fed76 = 0x26;
    *(uint8_t*)0x7fff001fed75 = 0x7e;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x85;
    *(uint8_t*)0x7fff001fed72 = 0xee;
    *(uint8_t*)0x7fff001fed71 = 0xe5;
    *(uint64_t*)0x7fff001fed70 = v3009;

    // 0x142ba5697: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t364;
    *(uint8_t*)0x7fff001fedfe = t365;
    *(uint8_t*)0x7fff001fedfd = t366;
    *(uint8_t*)0x7fff001fedfc = t367;
    *(uint8_t*)0x7fff001fedfb = t368;
    *(uint8_t*)0x7fff001fedfa = t369;
    *(uint8_t*)0x7fff001fedf9 = t370;
    *(uint64_t*)0x7fff001fedf8 = v3022;

    // 0x142ba56a0: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t371;
    *(uint8_t*)0x7fff001fedf6 = t372;
    *(uint8_t*)0x7fff001fedf5 = t373;
    *(uint8_t*)0x7fff001fedf4 = t374;
    *(uint8_t*)0x7fff001fedf3 = t375;
    *(uint8_t*)0x7fff001fedf2 = t376;
    *(uint8_t*)0x7fff001fedf1 = t377;
    *(uint64_t*)0x7fff001fedf0 = v3035;

    // 0x142ba56a9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v3048;

    // 0x142ba56b2: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t378;
    *(uint8_t*)0x7fff001feda6 = t379;
    *(uint8_t*)0x7fff001feda5 = t380;
    *(uint8_t*)0x7fff001feda4 = t381;
    *(uint8_t*)0x7fff001feda3 = t382;
    *(uint8_t*)0x7fff001feda2 = t383;
    *(uint8_t*)0x7fff001feda1 = t384;
    *(uint64_t*)0x7fff001feda0 = v3061;

    // 0x142ba56c1: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t385;
    *(uint8_t*)0x7fff001fede6 = t386;
    *(uint8_t*)0x7fff001fede5 = t387;
    *(uint8_t*)0x7fff001fede4 = t388;
    *(uint8_t*)0x7fff001fede3 = t389;
    *(uint8_t*)0x7fff001fede2 = t390;
    *(uint8_t*)0x7fff001fede1 = t391;
    *(uint64_t*)0x7fff001fede0 = v3074;

    // 0x142ba56d5: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t392;
    *(uint8_t*)0x7fff001fed16 = t393;
    *(uint8_t*)0x7fff001fed15 = t394;
    *(uint8_t*)0x7fff001fed14 = t395;
    *(uint8_t*)0x7fff001fed13 = t396;
    *(uint8_t*)0x7fff001fed12 = t397;
    *(uint8_t*)0x7fff001fed11 = t398;
    *(uint64_t*)0x7fff001fed10 = v3089;

    // 0x142ba56ec: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t399;
    *(uint8_t*)0x7fff001fed8e = t400;
    *(uint8_t*)0x7fff001fed8d = t401;
    *(uint8_t*)0x7fff001fed8c = t402;
    *(uint8_t*)0x7fff001fed8b = t403;
    *(uint8_t*)0x7fff001fed8a = t404;
    *(uint8_t*)0x7fff001fed89 = t405;
    *(uint64_t*)0x7fff001fed88 = v3104;

    // 0x142ba56fb: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t406;
    *(uint8_t*)0x7fff001fed86 = t407;
    *(uint8_t*)0x7fff001fed85 = t408;
    *(uint8_t*)0x7fff001fed84 = t409;
    *(uint8_t*)0x7fff001fed83 = t410;
    *(uint8_t*)0x7fff001fed82 = t411;
    *(uint8_t*)0x7fff001fed81 = t412;
    *(uint64_t*)0x7fff001fed80 = v3117;

    // 0x142ba570a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t413;
    *(uint8_t*)0x7fff001fedbe = t414;
    *(uint8_t*)0x7fff001fedbd = t415;
    *(uint8_t*)0x7fff001fedbc = t416;
    *(uint8_t*)0x7fff001fedbb = t417;
    *(uint8_t*)0x7fff001fedba = t418;
    *(uint8_t*)0x7fff001fedb9 = t419;
    *(uint64_t*)0x7fff001fedb8 = v3130;

    // 0x142ba571e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t420;
    *(uint8_t*)0x7fff001fecfe = t421;
    *(uint8_t*)0x7fff001fecfd = t422;
    *(uint8_t*)0x7fff001fecfc = t423;
    *(uint8_t*)0x7fff001fecfb = t424;
    *(uint8_t*)0x7fff001fecfa = t425;
    *(uint8_t*)0x7fff001fecf9 = t426;
    *(uint64_t*)0x7fff001fecf8 = v3145;

    // 0x142ba5725: mov byte ptr [rcx + rax], dl
    *(uint8_t*)0x7fff001fece8 = 0xcd;

    // 0x142ba5735: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3087;

    // 0x142ba573f: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3182;

    // 0x142ba576d: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2982;

    // 0x142ba577e: mov eax, r10d
    *(bytes<0>*)<sym> = t427;

    // 0x142ba5781: and eax, r15d
    *(bytes<0>*)<sym> = t428;

    // 0x142ba5784: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t429;
    *(uint8_t*)0x7fff001fee1a = t430;
    *(uint8_t*)0x7fff001fee19 = t431;
    *(uint32_t*)0x7fff001fee18 = v3289;

    // 0x142ba578c: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x142ba5793: lea r12d, [r10 + rax]
    *(bytes<0>*)<sym> = t432;

    // 0x142ba5797: and r12d, r15d
    *(bytes<0>*)<sym> = t433;

    // 0x142ba57a1: mov ecx, r13d
    *(bytes<0>*)<sym> = t434;

    // 0x142ba57a4: and ecx, r15d
    *(bytes<0>*)<sym> = t435;

    // 0x142ba57a7: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = t436;
    *(uint8_t*)0x7fff001fee2e = t437;
    *(uint8_t*)0x7fff001fee2d = t438;
    *(uint8_t*)0x7fff001fee2c = t439;
    *(uint32_t*)0x7fff001fee2c = v3340;

    // 0x142ba57ac: cmp r12d, eax
    *(bytes<0>*)<sym> = t440;

    // 0x142ba57b2: lea eax, [rcx + r13]
    *(bytes<0>*)<sym> = t441;

    // 0x142ba57ca: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t442;

    // 0x142ba57d3: and r11d, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x142ba57d6: add r11d, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x142ba5800: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3d9c1e9132c2562;

    // 0x142ba582d: add r10d, 0x418
    *(bytes<0>*)<sym> = t445;

    // 0x142ba5834: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3486;

    // 0x142ba585d: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0xea;
    *(uint8_t*)0x7fff001fedc6 = 0xc8;
    *(uint8_t*)0x7fff001fedc5 = 0xe;
    *(uint8_t*)0x7fff001fedc4 = 0xab;
    *(uint8_t*)0x7fff001fedc3 = 0x8c;
    *(uint8_t*)0x7fff001fedc2 = 0x85;
    *(uint8_t*)0x7fff001fedc1 = 0xf5;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x142ba587a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t446;
    *(uint8_t*)0x7fff001fee26 = t447;
    *(uint8_t*)0x7fff001fee25 = t448;
    *(uint8_t*)0x7fff001fee24 = t449;
    *(uint8_t*)0x7fff001fee23 = t450;
    *(uint8_t*)0x7fff001fee22 = t451;
    *(uint8_t*)0x7fff001fee21 = t452;
    *(uint64_t*)0x7fff001fee20 = v3623;

    // 0x142ba587e: and r10d, r15d
    *(bytes<0>*)<sym> = t453;

    // 0x142ba5881: cmp r10d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t454;

    // 0x142ba5885: adc r13d, 0
    *(bytes<0>*)<sym> = t455;

    // 0x142ba5889: and r15d, r13d
    *(bytes<0>*)<sym> = t456;

    // 0x142ba5893: cmp r15d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t457;

    // 0x142ba58a5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3695;

    // 0x142ba58b7: adc r14d, 0
    *(bytes<0>*)<sym> = t458;

    // 0x142ba58bb: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff027 = t459;
    *(uint8_t*)0x7fff001ff026 = t460;
    *(uint8_t*)0x7fff001ff025 = t461;
    *(uint8_t*)0x7fff001ff024 = t462;
    *(uint8_t*)0x7fff001ff023 = t463;
    *(uint8_t*)0x7fff001ff022 = t464;
    *(uint8_t*)0x7fff001ff021 = t465;
    *(uint64_t*)0x7fff001ff020 = v3573;

    // 0x142ba595c: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3559;

    // 0x142ba5977: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = 0xee;

    // 0x142ba59e9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb7b6c9b0aff66f81;

    // 0x142ba5a00: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4088;

    // 0x142ba5a4f: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4210;

    // 0x142ba5af5: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t466;
    *(uint8_t*)0x7fff001fed2e = t467;
    *(uint8_t*)0x7fff001fed2d = t468;
    *(uint8_t*)0x7fff001fed2c = t469;
    *(uint8_t*)0x7fff001fed2b = t470;
    *(uint8_t*)0x7fff001fed2a = t471;
    *(uint8_t*)0x7fff001fed29 = t472;
    *(uint64_t*)0x7fff001fed28 = v4390;

    // 0x142ba5b5d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4509;

    // 0x142ba5c91: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t473;
    *(uint8_t*)0x7fff001fedd6 = t474;
    *(uint8_t*)0x7fff001fedd5 = t475;
    *(uint8_t*)0x7fff001fedd4 = t476;
    *(uint8_t*)0x7fff001fedd3 = t477;
    *(uint8_t*)0x7fff001fedd2 = t478;
    *(uint8_t*)0x7fff001fedd1 = t479;
    *(uint64_t*)0x7fff001fedd0 = v4842;

    // 0x142ba5cdb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x51ba4aebdf996459;

    // 0x142ba5d11: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5000;

    // 0x142ba5d1f: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x84;
    *(uint8_t*)0x7fff001fed36 = 0x96;
    *(uint8_t*)0x7fff001fed35 = 0xdb;
    *(uint8_t*)0x7fff001fed34 = 0xd5;
    *(uint8_t*)0x7fff001fed33 = 0x76;
    *(uint8_t*)0x7fff001fed32 = 0xbe;
    *(uint8_t*)0x7fff001fed31 = 0xbb;
    *(uint64_t*)0x7fff001fed30 = v5029;

    // 0x142ba5d2d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5049;

    // 0x142ba5d42: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5070;

    // 0x142ba5d92: mov ecx, edx
    *(bytes<0>*)<sym> = t480;

    // 0x142ba5dd5: mov ecx, edx
    *(bytes<0>*)<sym> = t481;

    // 0x142ba5e15: mov ecx, edx
    *(bytes<0>*)<sym> = t482;

    // 0x142ba5e38: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5342;

    // 0x142ba5e6a: mov ecx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x142ba5e88: cmp r14, rax
    *(bytes<0>*)<sym> = t484;

    // 0x142ba5e93: movzx eax, cl
    *(bytes<0>*)<sym> = t485;
    *(bytes<0>*)<sym> = t486;

    // 0x142ba5e96: and edx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x142ba5e9b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t488;
    *(uint8_t*)0x7fff001fedb6 = t489;
    *(uint8_t*)0x7fff001fedb5 = t490;
    *(uint8_t*)0x7fff001fedb4 = t491;
    *(uint8_t*)0x7fff001fedb3 = t492;
    *(uint8_t*)0x7fff001fedb2 = t493;
    *(uint8_t*)0x7fff001fedb1 = t494;
    *(uint64_t*)0x7fff001fedb0 = v5464;

    // 0x142ba5ec3: mov ecx, edx
    *(bytes<0>*)<sym> = t495;

    // 0x142ba5ed2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t496;
    *(uint8_t*)0x7fff001fed46 = t497;
    *(uint8_t*)0x7fff001fed45 = t498;
    *(uint8_t*)0x7fff001fed44 = t499;
    *(uint8_t*)0x7fff001fed43 = t500;
    *(uint8_t*)0x7fff001fed42 = t501;
    *(uint8_t*)0x7fff001fed41 = t502;
    *(uint64_t*)0x7fff001fed40 = v5540;

    // 0x142ba5ed9: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t503;
    *(uint8_t*)0x7fff001fed6e = t504;
    *(uint8_t*)0x7fff001fed6d = t505;
    *(uint8_t*)0x7fff001fed6c = t506;
    *(uint8_t*)0x7fff001fed6b = t507;
    *(uint8_t*)0x7fff001fed6a = t508;
    *(uint8_t*)0x7fff001fed69 = t509;
    *(uint64_t*)0x7fff001fed68 = v5112;

    // 0x142ba5ee4: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t510;
    *(uint8_t*)0x7fff001fed66 = t511;
    *(uint8_t*)0x7fff001fed65 = t512;
    *(uint8_t*)0x7fff001fed64 = t513;
    *(uint8_t*)0x7fff001fed63 = t514;
    *(uint8_t*)0x7fff001fed62 = t515;
    *(uint8_t*)0x7fff001fed61 = t516;
    *(uint64_t*)0x7fff001fed60 = v5122;

    // 0x142ba5eee: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5360;

    // 0x142ba5f0d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t517;
    *(uint8_t*)0x7fff001fed56 = t518;
    *(uint8_t*)0x7fff001fed55 = t519;
    *(uint8_t*)0x7fff001fed54 = t520;
    *(uint8_t*)0x7fff001fed53 = t521;
    *(uint8_t*)0x7fff001fed52 = t522;
    *(uint8_t*)0x7fff001fed51 = t523;
    *(uint64_t*)0x7fff001fed50 = v5623;

    // 0x142ba5ffb: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5895;

    // 0x142ba604f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x538196336e6c5b90;

    // 0x142ba60f0: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6057;

    // 0x142ba610f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t524;
    *(uint8_t*)0x7fff001fee0e = t525;
    *(uint8_t*)0x7fff001fee0d = t526;
    *(uint8_t*)0x7fff001fee0c = t527;
    *(uint8_t*)0x7fff001fee0b = t528;
    *(uint8_t*)0x7fff001fee0a = t529;
    *(uint8_t*)0x7fff001fee09 = t530;
    *(uint64_t*)0x7fff001fee08 = v6235;

    // 0x142ba6136: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t531;
    *(uint8_t*)0x7fff001fedfe = t532;
    *(uint8_t*)0x7fff001fedfd = t533;
    *(uint8_t*)0x7fff001fedfc = t534;
    *(uint8_t*)0x7fff001fedfb = t361;
    *(uint8_t*)0x7fff001fedfa = t362;
    *(uint8_t*)0x7fff001fedf9 = t363;
    *(uint64_t*)0x7fff001fedf8 = v6272;

    // 0x142ba6203: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t535;
    *(uint8_t*)0x7fff001fedf6 = t536;
    *(uint8_t*)0x7fff001fedf5 = t537;
    *(uint8_t*)0x7fff001fedf4 = t538;
    *(uint8_t*)0x7fff001fedf3 = t492;
    *(uint8_t*)0x7fff001fedf2 = t493;
    *(uint8_t*)0x7fff001fedf1 = t494;
    *(uint64_t*)0x7fff001fedf0 = v6575;

    // 0x142ba6211: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6464;

    // 0x142ba622e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t539;
    *(uint8_t*)0x7fff001fedbe = t540;
    *(uint8_t*)0x7fff001fedbd = t541;
    *(uint8_t*)0x7fff001fedbc = t542;
    *(uint8_t*)0x7fff001fedbb = t543;
    *(uint8_t*)0x7fff001fedba = t544;
    *(uint8_t*)0x7fff001fedb9 = t545;
    *(uint64_t*)0x7fff001fedb8 = v6652;

    // 0x142ba623b: or eax, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x142ba623d: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t547;

    // 0x142ba6247: sub r9d, eax
    *(bytes<0>*)<sym> = t548;

    // 0x142ba6255: and ecx, r12d
    *(bytes<0>*)<sym> = t549;

    // 0x142ba6258: and r9d, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x142ba6272: lea r8d, [rbx + rax]
    *(bytes<0>*)<sym> = t551;

    // 0x142ba6276: or ebx, eax
    *(bytes<0>*)<sym> = t551;

    // 0x142ba627b: cmp edi, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x142ba6284: cmp r9d, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x142ba628b: add r8d, r14d
    *(bytes<0>*)<sym> = t554;

    // 0x142ba6291: and ecx, r12d
    *(bytes<0>*)<sym> = t555;

    // 0x142ba6294: sub r8d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x142ba6297: sub r8d, r15d
    *(bytes<0>*)<sym> = t557;

    // 0x142ba629a: and r12d, r8d
    *(bytes<0>*)<sym> = t558;

    // 0x142ba62b9: cmp r10d, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x142ba62d8: mov qword ptr [r10 + r13], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6904;

    // 0x142ba62dc: add eax, r14d
    *(bytes<0>*)<sym> = t560;

    // 0x142ba62df: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t561;

    // 0x142ba62ee: cmp r12d, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x142ba62fc: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t563;
    *(uint8_t*)0x7fff001fee46 = t564;
    *(uint8_t*)0x7fff001fee45 = t565;
    *(uint8_t*)0x7fff001fee44 = t566;
    *(uint8_t*)0x7fff001fee43 = t567;
    *(uint8_t*)0x7fff001fee42 = t568;
    *(uint8_t*)0x7fff001fee41 = t569;
    *(uint64_t*)0x7fff001fee40 = v6959;

    // 0x142ba6300: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t570;
    *(uint8_t*)0x7fff001fee4e = t571;
    *(uint8_t*)0x7fff001fee4d = t572;
    *(uint8_t*)0x7fff001fee4c = t573;
    *(uint8_t*)0x7fff001fee4b = t574;
    *(uint8_t*)0x7fff001fee4a = t575;
    *(uint8_t*)0x7fff001fee49 = t576;
    *(uint64_t*)0x7fff001fee48 = v6466;

    // 0x142ba6305: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t577;
    *(uint8_t*)0x7fff001fee76 = t578;
    *(uint8_t*)0x7fff001fee75 = t579;
    *(uint8_t*)0x7fff001fee74 = t580;
    *(uint8_t*)0x7fff001fee73 = t581;
    *(uint8_t*)0x7fff001fee72 = t582;
    *(uint8_t*)0x7fff001fee71 = t583;
    *(uint64_t*)0x7fff001fee70 = v6628;

    // 0x142ba6311: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t584;
    *(uint8_t*)0x7fff001feece = t585;
    *(uint8_t*)0x7fff001feecd = t586;
    *(uint8_t*)0x7fff001feecc = t587;
    *(uint8_t*)0x7fff001feecb = t588;
    *(uint8_t*)0x7fff001feeca = t589;
    *(uint8_t*)0x7fff001feec9 = t590;
    *(uint64_t*)0x7fff001feec8 = v6996;

    // 0x142ba6319: add ebx, r15d
    *(bytes<0>*)<sym> = t591;

    // 0x142ba631c: neg ebx
    *(bytes<0>*)<sym> = t592;

    // 0x142ba631e: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = t593;

    // 0x142ba6347: movzx eax, sil
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x142ba63a1: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t596;
    *(uint8_t*)0x7fff001fef2e = t597;
    *(uint8_t*)0x7fff001fef2d = t598;
    *(uint8_t*)0x7fff001fef2c = t599;
    *(uint8_t*)0x7fff001fef2b = t600;
    *(uint8_t*)0x7fff001fef2a = t601;
    *(uint8_t*)0x7fff001fef29 = t602;
    *(uint64_t*)0x7fff001fef28 = v7192;

    // 0x142ba63ca: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t603;
    *(uint8_t*)0x7fff001fef3e = t604;
    *(uint8_t*)0x7fff001fef3d = t605;
    *(uint8_t*)0x7fff001fef3c = t606;
    *(uint8_t*)0x7fff001fef3b = t607;
    *(uint8_t*)0x7fff001fef3a = t608;
    *(uint8_t*)0x7fff001fef39 = t609;
    *(uint64_t*)0x7fff001fef38 = v7239;

    // 0x142ba63e3: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t610;
    *(uint8_t*)0x7fff001fef46 = t611;
    *(uint8_t*)0x7fff001fef45 = t612;
    *(uint8_t*)0x7fff001fef44 = t613;
    *(uint8_t*)0x7fff001fef43 = t614;
    *(uint8_t*)0x7fff001fef42 = t615;
    *(uint8_t*)0x7fff001fef41 = t616;
    *(uint64_t*)0x7fff001fef40 = v7272;

    // 0x142ba64ee: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t617;
    *(uint8_t*)0x7fff001fef66 = t618;
    *(uint8_t*)0x7fff001fef65 = t619;
    *(uint8_t*)0x7fff001fef64 = t620;
    *(uint8_t*)0x7fff001fef63 = t621;
    *(uint8_t*)0x7fff001fef62 = t622;
    *(uint8_t*)0x7fff001fef61 = t623;
    *(uint64_t*)0x7fff001fef60 = v7572;

    // 0x142ba6561: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t624;
    *(uint8_t*)0x7fff001fefb6 = t625;
    *(uint8_t*)0x7fff001fefb5 = t626;
    *(uint8_t*)0x7fff001fefb4 = t627;
    *(uint8_t*)0x7fff001fefb3 = t628;
    *(uint8_t*)0x7fff001fefb2 = t629;
    *(uint8_t*)0x7fff001fefb1 = t630;
    *(uint64_t*)0x7fff001fefb0 = v7718;

    // 0x142ba65b0: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t631;
    *(uint8_t*)0x7fff001fefde = t632;
    *(uint8_t*)0x7fff001fefdd = t633;
    *(uint8_t*)0x7fff001fefdc = t634;
    *(uint8_t*)0x7fff001fefdb = t635;
    *(uint8_t*)0x7fff001fefda = t636;
    *(uint8_t*)0x7fff001fefd9 = t637;
    *(uint64_t*)0x7fff001fefd8 = v7793;

    // 0x1403e49fa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x1403e49ff;

    // 0x1403e4a07: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x4a;
    *(uint64_t*)0x7fff001feff8 = 0x1403e4a0b;

    // 0x167e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

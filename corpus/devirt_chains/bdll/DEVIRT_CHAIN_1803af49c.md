# Devirtualized pseudocode — chain bdll_1803af49c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803af49c` |
| seed | `0xd4eb1c3fa8d43d39` |
| insns_emulated | `7110` |
| expected_insns | `4659` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db6818f7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 4383 |
| raw mem_writes | 7356 |
| stmts after lifting | 7183 |
| constant-only writes before fold | 4858 |
| constant-only writes after fold  | 4858 |
| byte-stores coalesced | 256 |
| stmts killed by DCE | 3610 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.26 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db6818f9
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3452)
    t2 = zext<?>(v3455)
    t3 = zext<?>(v3463)
    t4 = zext<?>(v3466)
    t5 = (v3474 >> 0x19)
    t6 = zext<?>(v3494)
    t7 = zext<?>(v3497)
    t8 = zext<?>(v3513)
    t9 = zext<?>(v3522)
   t10 = (v3514 << 0x19)
   t11 = (v3467 | v3530)
   t12 = (v3544 >> 0x32)
   t13 = concat(extract<63:16>(v3546), (extract<15:0>(v3546) + zext<?>(v3555)))
   t14 = (v3569 & v3537)
   t15 = zext<?>(v3579)
   t16 = (v3580 << 0x32)
   t17 = (v3571 | v3582)
   t18 = (v3611 - v3589)
   t19 = concat(extract<63:8>(v3561), 0x0)
   t20 = (v11867 + v3589)
   t21 = (v11890 - v11871)
   t22 = (v11892 + v11883)
   t23 = (v11910 - v11871)
   t24 = (v11900 - v11920)
   t25 = (v11932 + v11924)
   t26 = (v11920 + v11871)
   t27 = zext<?>(v13294)
   t28 = zext<?>(v13297)
   t29 = zext<?>(v13312)
   t30 = zext<?>(v13319)
   t31 = zext<?>(v13334)
   t32 = zext<?>(v13337)
   t33 = zext<?>(v13360)
   t34 = zext<?>(v13375)
   t35 = zext<?>(v13384)
   t36 = zext<?>(v13387)
   t37 = zext<?>(v13402)
   t38 = zext<?>(v13405)
   t39 = concat(0x0, ((v13426 == 0) ? 0x1 : 0x0))
   t40 = zext<?>(v13432)
   t41 = concat(0x0, ((v13460 == 0) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v13460 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v13466)
   t44 = zext<?>(v13474)
   t45 = zext<?>(v13484)
   t46 = zext<?>(v13508)
   t47 = zext<?>(v13519)
   t48 = zext<?>(v13529)
   t49 = zext<?>(v13583)
   t50 = concat(0x0, ((v13614 == 0) ? 0x1 : 0x0))
   t51 = zext<?>(v13618)
   t52 = zext<?>(v13623)
   t53 = zext<?>(v13634)
   t54 = zext<?>(v13644)
   t55 = zext<?>(v13661)
   t56 = zext<?>(v13693)
   t57 = zext<?>(v13704)
   t58 = concat(0x0, (((~(v13721) & ~(v13725)) == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v13729)
   t60 = concat(0x0, ((v13750 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v13754)
   t62 = zext<?>(v13763)
   t63 = zext<?>(v13788)
   t64 = zext<?>(v13796)
   t65 = zext<?>(v13809)
   t66 = concat(0x0, (((~(v13826) & ~(v13830)) == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v13834)
   t68 = concat(0x0, ((v13861 == 0) ? 0x1 : 0x0))
   t69 = concat(0x0, ((v13861 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v13867)
   t71 = zext<?>(v13875)
   t72 = zext<?>(v13885)
   t73 = zext<?>(v13894)
   t74 = zext<?>(v13903)
   t75 = zext<?>(v13914)
   t76 = zext<?>(v13931)
   t77 = zext<?>(v13940)
   t78 = zext<?>(v13951)
   t79 = concat(0x0, (((~(v13968) & ~(v13972)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v13976)
   t81 = zext<?>(v13979)
   t82 = zext<?>(v13987)
   t83 = concat(extract<63:8>(v13810), (((~(v13997) & ~(v14001)) == 1) ? 0x1 : 0x0))
   t84 = concat(0x0, ((((~(v13968) & ~(v13972)) == 1) ? 0x1 : 0x0) | (((~(v13997) & ~(v14001)) == 1) ? 0x1 : 0x0)))
   t85 = zext<?>(v14013)
   t86 = zext<?>(v14016)
   t87 = zext<?>(v14019)
   t88 = zext<?>(v14027)
   t89 = zext<?>(v14035)
   t90 = zext<?>(v14056)
   t91 = zext<?>(v14059)
   t92 = concat(0x0, (((~(v14076) & ~(v14080)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v14086)
   t94 = zext<?>(v14097)
   t95 = zext<?>(v14112)
   t96 = concat(0x0, (((~(v14131) & ~(v14135)) == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, ((v14151 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v14155)
   t99 = zext<?>(v14163)
  t100 = zext<?>(v14171)
  t101 = zext<?>(v14174)
  t102 = zext<?>(v14183)
  t103 = concat(0x0, ((v14207 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v14215)
  t105 = concat(0x0, ((v14240 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v14246)
  t107 = zext<?>(v14254)
  t108 = zext<?>(v14263)
  t109 = zext<?>(v14281)
  t110 = zext<?>(v14289)
  t111 = concat(0x0, extract<7:0>(v14035))
  t112 = concat(0x0, (extract<7:0>(v14035) & extract<7:0>(v14289)))
  t113 = concat(0x0, ((extract<7:0>(v14035) & extract<7:0>(v14289)) ^ extract<7:0>(v14035)))
  t114 = zext<?>(v14327)
  t115 = zext<?>(v14335)
  t116 = zext<?>(v14343)
  t117 = zext<?>(v14353)
  t118 = zext<?>(v14361)
  t119 = (v14371 ^ v14369)
  t120 = (v14373 * v14369)
  t121 = (v14384 >> 0x3c)
  t122 = (v14393 >> 0x20)
  t123 = (v14395 >> (zext<64>(extract<7:0>(v14386)) & 0x3f))
  t124 = (v14402 ^ v14380)
  t125 = (v14418 ^ v14416)
  t126 = (v14420 * v14416)
  t127 = (v14431 >> 0x3c)
  t128 = (v14440 >> 0x20)
  t129 = (v14442 >> (zext<64>(extract<7:0>(v14433)) & 0x3f))
  t130 = (v14409 * v14369)
  t131 = (v14449 ^ v14427)
  t132 = (v14460 * v14416)
  t133 = (v14467 ^ v14456)
  t134 = (v14480 ^ v14478)
  t135 = (v14482 * v14478)
  t136 = (v14493 >> 0x3c)
  t137 = (v14502 >> 0x20)
  t138 = (v14504 >> (zext<64>(extract<7:0>(v14495)) & 0x3f))
  t139 = (v14518 ^ v14471)
  t140 = (v14511 ^ v14489)
  t141 = (v14527 * v14478)
  t142 = (v14534 ^ v14456)
  t143 = (v14545 ^ v14538)
  t144 = (v14547 | v14520)
  t145 = (v14362 ^ v14561)
  t146 = (v14563 * v14561)
  t147 = (v14574 >> 0x3c)
  t148 = (v14583 >> 0x20)
  t149 = (v14585 >> (zext<64>(extract<7:0>(v14576)) & 0x3f))
  t150 = (v14592 ^ v14570)
  t151 = (v14599 * v14561)
  t152 = (v14606 ^ v14456)
  t153 = (v14617 ^ v14610)
  t154 = (v14619 | v14554)
  t155 = concat(0x0, ~(((extract<7:0>(v14035) & extract<7:0>(v14289)) ^ extract<7:0>(v14035))))
  t156 = concat(extract<63:8>(v14626), ((v14631 == 0) ? 0x1 : 0x0))
  t157 = concat(extract<63:8>(v14626), (((v14631 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14035) & extract<7:0>(v14289)) ^ extract<7:0>(v14035)))))
  t158 = concat(0x0, (((v14631 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14035) & extract<7:0>(v14289)) ^ extract<7:0>(v14035)))))
  t159 = concat(0x0, ((((v14631 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14035) & extract<7:0>(v14289)) ^ extract<7:0>(v14035)))) & extract<7:0>(v14289)))
  t160 = concat(0x0, (((((v14631 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14035) & extract<7:0>(v14289)) ^ extract<7:0>(v14035)))) & extract<7:0>(v14289)) ^ (((v14631 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14035) & extract<7:0>(v14289)) ^ extract<7:0>(v14035))))))
  t161 = zext<?>(v14668)
  t162 = zext<?>(v14709)
  t163 = (v14701 * v14710)
  t164 = (v14697 + v14728)
  t165 = (v14782 - v14732)
  t166 = (v15145 - v14728)
  t167 = (v15153 - v14965)
  t168 = (v15169 + v15161)
  t169 = (v15187 + v14728)
  t170 = (v15195 + v14965)
  t171 = (v15211 + v15203)
  t172 = concat(v1055, v1053, v1051, v1049, v1047, v1045, v1043, v1041)
  t173 = zext<?>(v17028)
  t174 = (v17095 * v17029)
  t175 = (v17087 * v17029)
  t176 = extract<127:64>((0xcc752d10facc19e7 * zext<?>(v17029)))
  t177 = (v17119 + v17114)
  t178 = (v17118 + v16871)
  t179 = ((v17123 + v16879) + zext<?>(v17133))
  t180 = (v17182 | v17173)
  t181 = (v17184 * v17202)
  t182 = (v17208 * v17204)
  t183 = (v17210 + v17202)
  t184 = (v17224 - v17202)
  t185 = (v17234 * v17204)
  t186 = (v17226 + v17236)
  t187 = (v17214 + v17250)
  t188 = (v17236 - v17250)
  t189 = (v17301 - v17303)
  t190 = (v17305 * v17180)
  t191 = (v17317 - v17303)
  t192 = (v17319 - v17313)
  t193 = (v17335 + v17313)
  t194 = (v17303 + v17339)
  t195 = -(v17339)
  t196 = (v17392 * v17388)
  t197 = (v17398 * v17388)
  t198 = (v17394 + v17386)
  t199 = (v17412 * v17386)
  t200 = (v17414 + v17400)
  t201 = (v17418 * v17180)
  t202 = (v17400 - v17426)
  t203 = (v17440 - v17386)
  t204 = (v17471 + v17442)
  t205 = (v17438 + v17404)
  t206 = (v17430 - v17495)
  t207 = (v17487 + v17495)
  t208 = (v17688 - v12366)
  t209 = (v17698 + v17690)
  t210 = (v17748 - v17750)
  t211 = zext<?>(v17768)
  t212 = zext<?>(v17776)
  t213 = zext<?>(v17787)
  t214 = zext<?>(v17797)
  t215 = zext<?>(v17805)
  t216 = (v17813 * v17806)
  t217 = (v17819 * v17806)
  t218 = (v17821 + v3040)
  t219 = concat(extract<63:8>(v17833), (v14667 ^ 0x1))
  t220 = zext<?>(v17843)
  t221 = (v17848 | v17844)
  t222 = (v17855 * v17825)
  t223 = (v17862 + v17815)
  t224 = concat(extract<63:8>(v17913), 0x1)
  t225 = concat(extract<63:8>(v17844), v17842)
  t226 = zext<?>(v17966)
  t227 = (v18044 & 0xffffffffffffff00)
  t228 = (v18053 | v18046)
  t229 = (v18062 * v18055)
  t230 = (v18068 * v18055)
  t231 = (v18070 + v18042)
  t232 = (v18132 | v17180)
  t233 = (v18181 * v18074)
  t234 = (v18188 + v18064)
  t235 = (v18211 * v17932)
  t236 = (v18232 * v18226)
  t237 = (v18234 + v18213)
  t238 = (v18246 * v18226)
  t239 = (v18252 * v17932)
  t240 = (v18258 * v18230)
  t241 = (v18254 + v18248)
  t242 = (v18260 + v18248)
  t243 = (v18264 * v17184)
  t244 = (v18238 + v18280)
  t245 = (v18272 - v18280)
  t246 = (v18300 + v18284)
  t247 = (v23925 - v23929)
  t248 = (v23939 + v23929)
  t249 = -(v23943)
  t250 = (v23981 * v17184)
  t251 = (v23993 - v23989)
  t252 = (v24013 + v23989)
  t253 = (v24021 + v24009)
  t254 = (v26375 * v26383)
  t255 = (v26367 * v26383)
  t256 = extract<127:64>((0x7dfb725f8ce7a4d3 * zext<?>(v26383)))
  t257 = (v26390 + v26385)
  t258 = (v26389 + v26261)
  t259 = ((v26394 + v26269) + zext<?>(v26404))
  t260 = (v26528 * v26562)
  t261 = (v26554 + v26564)
  t262 = (v26704 * v26562)
  t263 = (v26694 - v26712)
  t264 = (v26724 + v26716)
  t265 = (v26716 - v26734)
  t266 = (v26746 + v26738)
  t267 = (v26776 + v26712)
  t268 = (v26784 + v26734)
  t269 = (v26808 + v26800)
  t270 = (v26810 + v25923)
  t271 = zext<?>(v26854)
  t272 = zext<?>(v26911)
  t273 = (v27046 * v27044)
  t274 = (v27052 >> 0x20)
  t275 = (v27061 >> 0x3c)
  t276 = (v27054 >> (zext<64>(extract<7:0>(v27063)) & 0x3f))
  t277 = concat(v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
  t278 = (v27089 - v27085)
  t279 = (v27048 ^ v27070)
  t280 = (v27108 * v27044)
  t281 = (v27115 ^ v26881)
  t282 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t283 = (v27139 - v27137)
  t284 = (v27141 + v27042)
  t285 = (v27087 - v27137)
  t286 = (v27170 * v27119)
  t287 = (v27176 ^ v27172)
  t288 = zext<?>(v27198)
  t289 = (v27196 >> (zext<64>(extract<7:0>(v27178)) & 0x3f))
  t290 = (v27208 * v27119)
  t291 = (v27214 ^ v27210)
  t292 = (v27223 ^ v27201)
  t293 = (v27201 + v27162)
  t294 = (((v27242 | v27246) == 1) ? v27160 : v27232)
  t295 = (((~(v27263) & ~(v27267)) == 1) ? v27216 : v27259)
  t296 = (v27271 * v27119)
  t297 = (v27277 ^ v26881)
  t298 = (v27290 ^ v27273)
  t299 = (v27304 * v27119)
  t300 = (v27310 - v27306)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2050)
  t309 = extract<55:48>(v2050)
  t310 = extract<47:40>(v2050)
  t311 = extract<39:32>(v2050)
  t312 = extract<31:24>(v2050)
  t313 = extract<23:16>(v2050)
  t314 = extract<15:8>(v2050)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2054)
  t344 = extract<55:48>(v2054)
  t345 = extract<47:40>(v2054)
  t346 = extract<39:32>(v2054)
  t347 = extract<31:24>(v2054)
  t348 = extract<23:16>(v2054)
  t349 = extract<15:8>(v2054)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2247)
  t358 = extract<55:48>(v2247)
  t359 = extract<47:40>(v2247)
  t360 = extract<39:32>(v2247)
  t361 = extract<31:24>(v2247)
  t362 = extract<23:16>(v2247)
  t363 = extract<15:8>(v2247)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2053)
  t372 = extract<55:48>(v2053)
  t373 = extract<47:40>(v2053)
  t374 = extract<39:32>(v2053)
  t375 = extract<31:24>(v2053)
  t376 = extract<23:16>(v2053)
  t377 = extract<15:8>(v2053)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v2925)
  t386 = extract<55:48>(v2925)
  t387 = extract<47:40>(v2925)
  t388 = extract<39:32>(v2925)
  t389 = extract<31:24>(v2925)
  t390 = extract<23:16>(v2925)
  t391 = extract<15:8>(v2925)
  t392 = extract<63:56>(v2975)
  t393 = extract<55:48>(v2975)
  t394 = extract<47:40>(v2975)
  t395 = extract<39:32>(v2975)
  t396 = extract<31:24>(v2975)
  t397 = extract<23:16>(v2975)
  t398 = extract<15:8>(v2975)
  t399 = extract<63:56>(v2988)
  t400 = extract<55:48>(v2988)
  t401 = extract<47:40>(v2988)
  t402 = extract<39:32>(v2988)
  t403 = extract<31:24>(v2988)
  t404 = extract<23:16>(v2988)
  t405 = extract<15:8>(v2988)
  t406 = extract<63:56>(v3014)
  t407 = extract<55:48>(v3014)
  t408 = extract<47:40>(v3014)
  t409 = extract<39:32>(v3014)
  t410 = extract<31:24>(v3014)
  t411 = extract<23:16>(v3014)
  t412 = extract<15:8>(v3014)
  t413 = extract<63:56>(v3027)
  t414 = extract<55:48>(v3027)
  t415 = extract<47:40>(v3027)
  t416 = extract<39:32>(v3027)
  t417 = extract<31:24>(v3027)
  t418 = extract<23:16>(v3027)
  t419 = extract<15:8>(v3027)
  t420 = extract<63:56>(v3040)
  t421 = extract<55:48>(v3040)
  t422 = extract<47:40>(v3040)
  t423 = extract<39:32>(v3040)
  t424 = extract<31:24>(v3040)
  t425 = extract<23:16>(v3040)
  t426 = extract<15:8>(v3040)
  t427 = extract<63:56>(v3068)
  t428 = extract<55:48>(v3068)
  t429 = extract<47:40>(v3068)
  t430 = extract<39:32>(v3068)
  t431 = extract<31:24>(v3068)
  t432 = extract<23:16>(v3068)
  t433 = extract<15:8>(v3068)
  t434 = extract<31:0>(v3450)
  t435 = (v3452 & 0x1ffffff)
  t436 = extract<31:0>((0x10 + v3066))
  t437 = (v3463 & 0x1ffffff)
  t438 = extract<63:56>(v3066)
  t439 = extract<55:48>(v3066)
  t440 = extract<47:40>(v3066)
  t441 = extract<39:32>(v3066)
  t442 = extract<31:24>(v3066)
  t443 = extract<23:16>(v3066)
  t444 = extract<15:8>(v3066)
  t445 = extract<31:0>(v3487)
  t446 = (v3494 & 0x1ffffff)
  t447 = (v3466 - v3455)
  t448 = (extract<31:0>(v3487) + zext<?>(v3507))
  t449 = (0x1ffffff & v3513)
  t450 = (v3522 - v3497)
  t451 = (extract<15:0>(v3546) + zext<?>(v3555))
  t452 = zext<?>(v3578)
  t453 = extract<63:56>(v3589)
  t454 = extract<55:48>(v3589)
  t455 = extract<47:40>(v3589)
  t456 = extract<39:32>(v3589)
  t457 = extract<31:24>(v3589)
  t458 = extract<23:16>(v3589)
  t459 = extract<15:8>(v3589)
  t460 = extract<63:56>(v3613)
  t461 = extract<55:48>(v3613)
  t462 = extract<47:40>(v3613)
  t463 = extract<39:32>(v3613)
  t464 = extract<31:24>(v3613)
  t465 = extract<23:16>(v3613)
  t466 = extract<15:8>(v3613)
  t467 = extract<63:56>(v11942)
  t468 = extract<55:48>(v11942)
  t469 = extract<47:40>(v11942)
  t470 = extract<39:32>(v11942)
  t471 = extract<31:24>(v11942)
  t472 = extract<23:16>(v11942)
  t473 = extract<15:8>(v11942)
  t474 = extract<63:56>(v12334)
  t475 = extract<55:48>(v12334)
  t476 = extract<47:40>(v12334)
  t477 = extract<39:32>(v12334)
  t478 = extract<31:24>(v12334)
  t479 = extract<23:16>(v12334)
  t480 = extract<15:8>(v12334)
  t481 = extract<31:0>(v13292)
  t482 = (v13294 >> 0x16)
  t483 = extract<31:24>(v13297)
  t484 = extract<23:16>(v13297)
  t485 = extract<15:8>(v13297)
  t486 = extract<7:0>(v13297)
  t487 = (extract<31:0>(v3068) * 0x6ce7896d)
  t488 = (v13312 >> 0x16)
  t489 = extract<31:24>(v13319)
  t490 = extract<23:16>(v13319)
  t491 = extract<15:8>(v13319)
  t492 = (v13334 >> 0xb)
  t493 = extract<63:56>(v13338)
  t494 = extract<55:48>(v13338)
  t495 = extract<47:40>(v13338)
  t496 = extract<39:32>(v13338)
  t497 = extract<31:24>(v13337)
  t498 = extract<23:16>(v13337)
  t499 = extract<15:8>(v13337)
  t500 = (v13337 & 0x7ff)
  t501 = extract<31:24>(v13360)
  t502 = extract<23:16>(v13360)
  t503 = extract<15:8>(v13360)
  t504 = extract<7:0>(v13360)
  t505 = -(v13337)
  t506 = (v13384 & 0x7ff)
  t507 = extract<31:24>(v13387)
  t508 = extract<23:16>(v13387)
  t509 = extract<15:8>(v13387)
  t510 = extract<7:0>(v13387)
  t511 = -(v13402)
  t512 = (v13405 & 0x7ff)
  t513 = (v13375 - extract<31:0>(v13428))
  t514 = (v13432 & 0x7ff)
  t515 = (extract<31:0>(v13464) & extract<31:0>(v13428))
  t516 = (v13466 | extract<31:0>(v13462))
  t517 = -(v13312)
  t518 = extract<63:56>(v13313)
  t519 = extract<55:48>(v13313)
  t520 = extract<47:40>(v13313)
  t521 = extract<39:32>(v13313)
  t522 = extract<31:24>(v13312)
  t523 = extract<23:16>(v13312)
  t524 = extract<15:8>(v13312)
  t525 = (v13508 & 0x7ff)
  t526 = (v13484 & 0x7ff)
  t527 = (v13312 >> 0xb)
  t528 = extract<63:56>(v13584)
  t529 = extract<55:48>(v13584)
  t530 = extract<47:40>(v13584)
  t531 = extract<39:32>(v13584)
  t532 = extract<31:24>(v13583)
  t533 = extract<23:16>(v13583)
  t534 = extract<15:8>(v13583)
  t535 = extract<31:0>((v13584 + v13616))
  t536 = -(v13618)
  t537 = (v13623 & 0x7ff)
  t538 = (v13644 & 0x7ff)
  t539 = (v13484 - extract<31:0>(v3040))
  t540 = (v13693 & 0x7ff)
  t541 = (extract<15:0>(v13529) - extract<15:0>(v13704))
  t542 = (v13432 + extract<31:0>(v13727))
  t543 = (v13729 & 0x7ff)
  t544 = (v13375 - v13618)
  t545 = (v13754 - extract<31:0>(v13428))
  t546 = (extract<31:0>(v13752) & extract<31:0>(v13727))
  t547 = (v13763 + extract<31:0>(v13727))
  t548 = (v13796 & 0x7ff)
  t549 = (extract<15:0>(v13661) - extract<15:0>(v13809))
  t550 = (extract<31:0>(v13832) | v13788)
  t551 = (extract<31:0>(v13865) & extract<31:0>(v13616))
  t552 = (v13867 | extract<31:0>(v13863))
  t553 = (v13319 + v13297)
  t554 = (v13474 + v13885)
  t555 = (v13894 + v13875)
  t556 = -(v13903)
  t557 = (v13914 + v13834)
  t558 = (v13693 + 0x7f8)
  t559 = (v13940 & 0x7ff)
  t560 = (extract<15:0>(v13704) - extract<15:0>(v13951))
  t561 = extract<31:0>((v13974 + v13797))
  t562 = (v13976 - 0x1)
  t563 = (v13979 & 0x7ff)
  t564 = (extract<15:0>(v13809) - extract<15:0>(v13987))
  t565 = ((((~(v13968) & ~(v13972)) == 1) ? 0x1 : 0x0) | (((~(v13997) & ~(v14001)) == 1) ? 0x1 : 0x0))
  t566 = zext<?>(v14012)
  t567 = extract<31:0>((v14014 + v13932))
  t568 = (v14016 - 0x1)
  t569 = (v14019 >> 0x9)
  t570 = (v14027 & 0x1)
  t571 = extract<31:0>((v14054 + v14052))
  t572 = (v14056 & 0x7ff)
  t573 = (extract<15:0>(v13387) - extract<15:0>(v14059))
  t574 = (v13583 + extract<31:0>(v14082))
  t575 = (v13337 + v14086)
  t576 = (v14097 & 0x7ff)
  t577 = (extract<15:0>(v13360) - extract<15:0>(v14112))
  t578 = (v14086 & 0x7ff)
  t579 = (extract<31:0>(v14153) & extract<31:0>(v14082))
  t580 = (v14155 | extract<31:0>(v14137))
  t581 = (v14171 + 0x8)
  t582 = (v14174 & 0x7ff)
  t583 = extract<31:24>(v14183)
  t584 = extract<23:16>(v14183)
  t585 = extract<15:8>(v14183)
  t586 = extract<7:0>(v14183)
  t587 = (extract<15:0>(v14183) - 0x8)
  t588 = (v14097 + extract<31:0>(v14213))
  t589 = extract<63:56>(v14216)
  t590 = extract<55:48>(v14216)
  t591 = extract<47:40>(v14216)
  t592 = extract<39:32>(v14216)
  t593 = extract<31:24>(v14215)
  t594 = extract<23:16>(v14215)
  t595 = extract<15:8>(v14215)
  t596 = (v14215 & 0x7ff)
  t597 = (extract<31:0>(v14244) & extract<31:0>(v14213))
  t598 = (v14246 + v13885)
  t599 = (v14254 + v14163)
  t600 = extract<31:24>(v14263)
  t601 = extract<23:16>(v14263)
  t602 = extract<15:8>(v14263)
  t603 = extract<7:0>(v14263)
  t604 = (v14263 >> 0x9)
  t605 = (v14281 & 0x1)
  t606 = (v13796 << 0xb)
  t607 = (v14327 | v13704)
  t608 = (v13931 << 0x16)
  t609 = (v14335 & 0x3fffff)
  t610 = (v14353 | v14343)
  t611 = (((((v14631 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14035) & extract<7:0>(v14289)) ^ extract<7:0>(v14035)))) & extract<7:0>(v14289)) ^ (((v14631 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14035) & extract<7:0>(v14289)) ^ extract<7:0>(v14035)))))
  t612 = zext<?>(v14667)
  t613 = extract<31:24>(v14668)
  t614 = extract<23:16>(v14668)
  t615 = extract<15:8>(v14668)
  t616 = (v14668 & 0x1)
  t617 = extract<63:56>(v14710)
  t618 = extract<55:48>(v14710)
  t619 = extract<47:40>(v14710)
  t620 = extract<39:32>(v14710)
  t621 = extract<31:24>(v14709)
  t622 = extract<23:16>(v14709)
  t623 = extract<15:8>(v14709)
  t624 = extract<63:56>(v15311)
  t625 = extract<55:48>(v15311)
  t626 = extract<47:40>(v15311)
  t627 = extract<39:32>(v15311)
  t628 = extract<31:24>(v15311)
  t629 = extract<23:16>(v15311)
  t630 = extract<15:8>(v15311)
  t631 = (0x1 | v14709)
  t632 = extract<63:56>(v17029)
  t633 = extract<55:48>(v17029)
  t634 = extract<47:40>(v17029)
  t635 = extract<39:32>(v17029)
  t636 = extract<31:24>(v17028)
  t637 = extract<23:16>(v17028)
  t638 = extract<15:8>(v17028)
  t639 = extract<63:56>(v17131)
  t640 = extract<55:48>(v17131)
  t641 = extract<47:40>(v17131)
  t642 = extract<39:32>(v17131)
  t643 = extract<31:24>(v17131)
  t644 = extract<23:16>(v17131)
  t645 = extract<15:8>(v17131)
  t646 = extract<63:56>(v17150)
  t647 = extract<55:48>(v17150)
  t648 = extract<47:40>(v17150)
  t649 = extract<39:32>(v17150)
  t650 = extract<31:24>(v17150)
  t651 = extract<23:16>(v17150)
  t652 = extract<15:8>(v17150)
  t653 = extract<63:56>(v17184)
  t654 = extract<55:48>(v17184)
  t655 = extract<47:40>(v17184)
  t656 = extract<39:32>(v17184)
  t657 = extract<31:24>(v17184)
  t658 = extract<23:16>(v17184)
  t659 = extract<15:8>(v17184)
  t660 = extract<63:56>(v17276)
  t661 = extract<55:48>(v17276)
  t662 = extract<47:40>(v17276)
  t663 = extract<39:32>(v17276)
  t664 = extract<31:24>(v17276)
  t665 = extract<23:16>(v17276)
  t666 = extract<15:8>(v17276)
  t667 = extract<63:56>(v17367)
  t668 = extract<55:48>(v17367)
  t669 = extract<47:40>(v17367)
  t670 = extract<39:32>(v17367)
  t671 = extract<31:24>(v17367)
  t672 = extract<23:16>(v17367)
  t673 = extract<15:8>(v17367)
  t674 = extract<63:56>(v17519)
  t675 = extract<55:48>(v17519)
  t676 = extract<47:40>(v17519)
  t677 = extract<39:32>(v17519)
  t678 = extract<31:24>(v17519)
  t679 = extract<23:16>(v17519)
  t680 = extract<15:8>(v17519)
  t681 = (v14215 << 0xb)
  t682 = (v17768 + v14183)
  t683 = (v14263 << 0x16)
  t684 = (v17776 & 0x3fffff)
  t685 = (v17797 | v17787)
  t686 = (v14667 ^ 0x1)
  t687 = zext<?>(v17842)
  t688 = extract<63:56>(v17866)
  t689 = extract<55:48>(v17866)
  t690 = extract<47:40>(v17866)
  t691 = extract<39:32>(v17866)
  t692 = extract<31:24>(v17866)
  t693 = extract<23:16>(v17866)
  t694 = extract<15:8>(v17866)
  t695 = extract<63:56>(v17913)
  t696 = extract<55:48>(v17913)
  t697 = extract<47:40>(v17913)
  t698 = extract<39:32>(v17913)
  t699 = extract<31:24>(v17913)
  t700 = extract<23:16>(v17913)
  t701 = extract<15:8>(v17913)
  t702 = extract<63:56>(v18192)
  t703 = extract<55:48>(v18192)
  t704 = extract<47:40>(v18192)
  t705 = extract<39:32>(v18192)
  t706 = extract<31:24>(v18192)
  t707 = extract<23:16>(v18192)
  t708 = extract<15:8>(v18192)
  t709 = extract<63:56>(v18304)
  t710 = extract<55:48>(v18304)
  t711 = extract<47:40>(v18304)
  t712 = extract<39:32>(v18304)
  t713 = extract<31:24>(v18304)
  t714 = extract<23:16>(v18304)
  t715 = extract<15:8>(v18304)
  t716 = extract<63:56>(v25923)
  t717 = extract<55:48>(v25923)
  t718 = extract<47:40>(v25923)
  t719 = extract<39:32>(v25923)
  t720 = extract<31:24>(v25923)
  t721 = extract<23:16>(v25923)
  t722 = extract<15:8>(v25923)
  t723 = extract<63:56>(v25936)
  t724 = extract<55:48>(v25936)
  t725 = extract<47:40>(v25936)
  t726 = extract<39:32>(v25936)
  t727 = extract<31:24>(v25936)
  t728 = extract<23:16>(v25936)
  t729 = extract<15:8>(v25936)
  t730 = extract<63:56>(v25949)
  t731 = extract<55:48>(v25949)
  t732 = extract<47:40>(v25949)
  t733 = extract<39:32>(v25949)
  t734 = extract<31:24>(v25949)
  t735 = extract<23:16>(v25949)
  t736 = extract<15:8>(v25949)
  t737 = extract<63:56>(v25962)
  t738 = extract<55:48>(v25962)
  t739 = extract<47:40>(v25962)
  t740 = extract<39:32>(v25962)
  t741 = extract<31:24>(v25962)
  t742 = extract<23:16>(v25962)
  t743 = extract<15:8>(v25962)
  t744 = extract<63:56>(v25975)
  t745 = extract<55:48>(v25975)
  t746 = extract<47:40>(v25975)
  t747 = extract<39:32>(v25975)
  t748 = extract<31:24>(v25975)
  t749 = extract<23:16>(v25975)
  t750 = extract<15:8>(v25975)
  t751 = extract<63:56>(v25988)
  t752 = extract<55:48>(v25988)
  t753 = extract<47:40>(v25988)
  t754 = extract<39:32>(v25988)
  t755 = extract<31:24>(v25988)
  t756 = extract<23:16>(v25988)
  t757 = extract<15:8>(v25988)
  t758 = extract<63:56>(v26027)
  t759 = extract<55:48>(v26027)
  t760 = extract<47:40>(v26027)
  t761 = extract<39:32>(v26027)
  t762 = extract<31:24>(v26027)
  t763 = extract<23:16>(v26027)
  t764 = extract<15:8>(v26027)
  t765 = extract<63:56>(v26040)
  t766 = extract<55:48>(v26040)
  t767 = extract<47:40>(v26040)
  t768 = extract<39:32>(v26040)
  t769 = extract<31:24>(v26040)
  t770 = extract<23:16>(v26040)
  t771 = extract<15:8>(v26040)
  t772 = extract<63:56>(v26066)
  t773 = extract<55:48>(v26066)
  t774 = extract<47:40>(v26066)
  t775 = extract<39:32>(v26066)
  t776 = extract<31:24>(v26066)
  t777 = extract<23:16>(v26066)
  t778 = extract<15:8>(v26066)
  t779 = extract<63:56>(v26079)
  t780 = extract<55:48>(v26079)
  t781 = extract<47:40>(v26079)
  t782 = extract<39:32>(v26079)
  t783 = extract<31:24>(v26079)
  t784 = extract<23:16>(v26079)
  t785 = extract<15:8>(v26079)
  t786 = extract<63:56>(v24029)
  t787 = extract<55:48>(v24029)
  t788 = extract<47:40>(v24029)
  t789 = extract<39:32>(v24029)
  t790 = extract<31:24>(v24029)
  t791 = extract<23:16>(v24029)
  t792 = extract<15:8>(v24029)
  t793 = extract<63:56>(v26410)
  t794 = extract<55:48>(v26410)
  t795 = extract<47:40>(v26410)
  t796 = extract<39:32>(v26410)
  t797 = extract<31:24>(v26410)
  t798 = extract<23:16>(v26410)
  t799 = extract<15:8>(v26410)
  t800 = extract<63:56>(v26402)
  t801 = extract<55:48>(v26402)
  t802 = extract<47:40>(v26402)
  t803 = extract<39:32>(v26402)
  t804 = extract<31:24>(v26402)
  t805 = extract<23:16>(v26402)
  t806 = extract<15:8>(v26402)
  t807 = extract<63:56>(v26568)
  t808 = extract<55:48>(v26568)
  t809 = extract<47:40>(v26568)
  t810 = extract<39:32>(v26568)
  t811 = extract<31:24>(v26568)
  t812 = extract<23:16>(v26568)
  t813 = extract<15:8>(v26568)
  t814 = concat(v25939, v25940, v25941, v25942, v25943, v25944, v25945, v25946, v25952, v25953, v25954, v25955, v25956, v25957, v25958, v25959)
  t815 = concat(v26419, v26420, v26421, v26422, v26423, v26424, v26425, v26426, v26430, v26431, v26432, v26433, v26434, v26435, v26436, v26437)
  t816 = extract<63:56>(v26879)
  t817 = extract<55:48>(v26879)
  t818 = extract<47:40>(v26879)
  t819 = extract<39:32>(v26879)
  t820 = extract<31:24>(v26879)
  t821 = extract<23:16>(v26879)
  t822 = extract<15:8>(v26879)
  t823 = extract<63:56>(v26899)
  t824 = extract<55:48>(v26899)
  t825 = extract<47:40>(v26899)
  t826 = extract<39:32>(v26899)
  t827 = extract<31:24>(v26899)
  t828 = extract<23:16>(v26899)
  t829 = extract<15:8>(v26899)
  t830 = extract<63:56>(v26895)
  t831 = extract<55:48>(v26895)
  t832 = extract<47:40>(v26895)
  t833 = extract<39:32>(v26895)
  t834 = extract<31:24>(v26895)
  t835 = extract<23:16>(v26895)
  t836 = extract<15:8>(v26895)
  t837 = extract<63:56>(v26852)
  t838 = extract<55:48>(v26852)
  t839 = extract<47:40>(v26852)
  t840 = extract<39:32>(v26852)
  t841 = extract<31:24>(v26852)
  t842 = extract<23:16>(v26852)
  t843 = extract<15:8>(v26852)
  t844 = extract<63:56>(v26909)
  t845 = extract<55:48>(v26909)
  t846 = extract<47:40>(v26909)
  t847 = extract<39:32>(v26909)
  t848 = extract<31:24>(v26909)
  t849 = extract<23:16>(v26909)
  t850 = extract<15:8>(v26909)
  t851 = extract<63:56>(v26887)
  t852 = extract<55:48>(v26887)
  t853 = extract<47:40>(v26887)
  t854 = extract<39:32>(v26887)
  t855 = extract<31:24>(v26887)
  t856 = extract<23:16>(v26887)
  t857 = extract<15:8>(v26887)
  t858 = (v27042 - v27091)
  t859 = extract<63:56>(v27036)
  t860 = extract<55:48>(v27036)
  t861 = extract<47:40>(v27036)
  t862 = extract<39:32>(v27036)
  t863 = extract<31:24>(v27036)
  t864 = extract<23:16>(v27036)
  t865 = extract<15:8>(v27036)
  t866 = extract<63:56>(v27141)
  t867 = extract<55:48>(v27141)
  t868 = extract<47:40>(v27141)
  t869 = extract<39:32>(v27141)
  t870 = extract<31:24>(v27141)
  t871 = extract<23:16>(v27141)
  t872 = extract<15:8>(v27141)
  t873 = extract<63:56>(v27038)
  t874 = extract<55:48>(v27038)
  t875 = extract<47:40>(v27038)
  t876 = extract<39:32>(v27038)
  t877 = extract<31:24>(v27038)
  t878 = extract<23:16>(v27038)
  t879 = extract<15:8>(v27038)
  t880 = extract<31:0>(v27178)
  t881 = (v27232 - v27160)
  t882 = extract<63:56>(v27160)
  t883 = extract<55:48>(v27160)
  t884 = extract<47:40>(v27160)
  t885 = extract<39:32>(v27160)
  t886 = extract<31:24>(v27160)
  t887 = extract<23:16>(v27160)
  t888 = extract<15:8>(v27160)
  t889 = (v27162 - v27225)
  t890 = extract<63:56>(v26881)
  t891 = extract<55:48>(v26881)
  t892 = extract<47:40>(v26881)
  t893 = extract<39:32>(v26881)
  t894 = extract<31:24>(v26881)
  t895 = extract<23:16>(v26881)
  t896 = extract<15:8>(v26881)
  t897 = extract<7:0>(v27306)
  t898 = (0x2 * extract<7:0>(v27306))
  t899 = (0x3 * extract<7:0>(v27306))
  t900 = (0x4 * extract<7:0>(v27306))
  t901 = (0x5 * extract<7:0>(v27306))
  t902 = (0x6 * extract<7:0>(v27306))
  t903 = (0x7 * extract<7:0>(v27306))
  t904 = (0x8 * extract<7:0>(v27306))
  t905 = (0x9 * extract<7:0>(v27306))
  t906 = (0xa * extract<7:0>(v27306))
  t907 = (0xb * extract<7:0>(v27306))
  t908 = (0xc * extract<7:0>(v27306))
  t909 = (0xd * extract<7:0>(v27306))
  t910 = (0xe * extract<7:0>(v27306))
  t911 = (0xf * extract<7:0>(v27306))
  t912 = (0x10 * extract<7:0>(v27306))
  t913 = (0x11 * extract<7:0>(v27306))
  t914 = (0x12 * extract<7:0>(v27306))
  t915 = (0x13 * extract<7:0>(v27306))
  t916 = (0x14 * extract<7:0>(v27306))
  t917 = (0x15 * extract<7:0>(v27306))
  t918 = (0x16 * extract<7:0>(v27306))
  t919 = (0x17 * extract<7:0>(v27306))
  t920 = (0x18 * extract<7:0>(v27306))
  t921 = (0x19 * extract<7:0>(v27306))
  t922 = (0x1a * extract<7:0>(v27306))
  t923 = (0x1b * extract<7:0>(v27306))
  t924 = (0x1c * extract<7:0>(v27306))
  t925 = (0x1d * extract<7:0>(v27306))
  t926 = (0x1e * extract<7:0>(v27306))
  t927 = (0x1f * extract<7:0>(v27306))
  t928 = (0x20 * extract<7:0>(v27306))
  t929 = (0x21 * extract<7:0>(v27306))
  t930 = (0x22 * extract<7:0>(v27306))
  t931 = (0x23 * extract<7:0>(v27306))
  t932 = (0x24 * extract<7:0>(v27306))
  t933 = (0x25 * extract<7:0>(v27306))
  t934 = (0x26 * extract<7:0>(v27306))
  t935 = (0x27 * extract<7:0>(v27306))
  t936 = (0x28 * extract<7:0>(v27306))
  t937 = (0x29 * extract<7:0>(v27306))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813cb3e6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181247a0f: mov rbp, rsp
    rbp = v2770;

    // 0x181247a25: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181247a3c: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x181247a44: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x181247a86: mov r9, rsi
    r9 = v2891;

    // 0x181247a93: mov rdx, rax
    rdx = v2897;

    // 0x181247aa6: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x181247ab2: imul rsi, r9
    rsi = v2917;

    // 0x181247ab6: mov r10, r9
    r10 = v2893;

    // 0x181247abc: mov r9, r8
    r9 = v2831;

    // 0x181247ac2: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x181247ace: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x181247ada: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x181247af8: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x181247b07: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x181247b16: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x181247b31: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x181247b39: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x181247b66: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x181247bbe: mov rdx, rax
    rdx = v2897;

    // 0x181247bd1: mov r11, r10
    r11 = v2942;

    // 0x181247bd4: imul rsi, r10
    rsi = v3184;

    // 0x181247c1d: imul rsi, r11
    rsi = v3257;

    // 0x181247c45: mov r15, rdi
    r15 = v2833;

    // 0x181247c59: mov rdx, rax
    rdx = v2897;

    // 0x181247c75: imul rdi, rbx
    rdi = v3357;

    // 0x181247ca7: imul rdx, r11
    rdx = v3416;

    // 0x181247cc5: mov rdi, r8
    rdi = v3066;

    // 0x181247cc8: mov edx, edi
    rdx = t1;

    // 0x181247cca: and edx, ecx
    rdx = t2;

    // 0x181247ccc: lea eax, [r8 + 0x10]
    rax = t3;

    // 0x181247cd0: and eax, ecx
    rax = t4;

    // 0x181247cd2: mov rsi, r8
    rsi = v3066;

    // 0x181247cdc: shr rsi, 0x19
    rsi = t5;

    // 0x181247ce0: mov edi, esi
    rdi = t6;

    // 0x181247ce2: and edi, ecx
    rdi = t7;

    // 0x181247ce6: adc esi, 0
    rsi = t8;

    // 0x181247ce9: and ecx, esi
    rcx = t9;

    // 0x181247ceb: shl rsi, 0x19
    rsi = t10;

    // 0x181247cef: or rax, rsi
    rax = t11;

    // 0x181247cf2: mov rdx, r8
    rdx = v3066;

    // 0x181247cf5: shr rdx, 0x32
    rdx = t12;

    // 0x181247cfb: adc dx, 0
    rdx = t13;

    // 0x181247d09: and rcx, rax
    rcx = t14;

    // 0x181247d0c: movzx eax, dx
    rax = t15;

    // 0x181247d0f: shl rax, 0x32
    rax = t16;

    // 0x181247d13: or rcx, rax
    rcx = t17;

    // 0x181247d2e: sub rax, rcx
    rax = t18;

    // 0x181247d55: mov rcx, r15
    rcx = v3632;

    // 0x181247d5c: mov rax, r13
    rax = v3643;

    // 0x181247d66: setne dl
    rdx = t19;

    // 0x181247ec8: mov rdi, rcx
    rdi = v4294;

    // 0x181247ee7: mov rdx, r10
    rdx = v4264;

    // 0x181247eee: mov rax, r9
    rax = v4275;

    // 0x181247f34: mov rdi, r10
    rdi = v4264;

    // 0x181247f3b: mov r8, r9
    r8 = v4275;

    // 0x181247f8c: mov rdi, rcx
    rdi = v4629;

    // 0x181247fbb: mov r11, r9
    r11 = v4275;

    // 0x18124807d: mov rsi, r12
    rsi = v4841;

    // 0x18124808e: mov rdx, rsi
    rdx = v5022;

    // 0x181248091: mov r8, rsi
    r8 = v5022;

    // 0x181248094: xor rdx, rax
    rdx = v5029;

    // 0x18124809b: mov rcx, rdx
    rcx = v5042;

    // 0x1812480a2: mov rsi, rdx
    rsi = v5042;

    // 0x1812480b3: mov rdi, rsi
    rdi = v5078;

    // 0x1812480c0: mov rdx, r8
    rdx = v5033;

    // 0x1812480c3: xor rdx, rax
    rdx = v5084;

    // 0x1812480ca: mov rcx, rdx
    rcx = v5095;

    // 0x1812480d1: mov rsi, rdx
    rsi = v5095;

    // 0x18124810e: mov rdx, r8
    rdx = v5033;

    // 0x181248111: mov r9, r8
    r9 = v5033;

    // 0x18124811b: xor rdx, rax
    rdx = v5178;

    // 0x181248122: mov rcx, rdx
    rcx = v5202;

    // 0x181248129: mov rsi, rdx
    rsi = v5202;

    // 0x18124813d: mov r8, rdi
    r8 = v5082;

    // 0x18124816f: mov rdx, r9
    rdx = v5182;

    // 0x181248172: xor rdx, rax
    rdx = v5298;

    // 0x181248179: mov rcx, rdx
    rcx = v5309;

    // 0x181248180: mov rsi, rdx
    rsi = v5309;

    // 0x1812481bd: mov rdx, r15
    rdx = v3632;

    // 0x1812481c4: mov r11, r13
    r11 = v3643;

    // 0x1812481c7: mov rsi, r13
    rsi = v3643;

    // 0x1812481d8: mov rcx, r15
    rcx = v3632;

    // 0x1812481db: mov r12, r15
    r12 = v3632;

    // 0x1812481e2: mov rax, r13
    rax = v3643;

    // 0x181248215: mov rdx, r15
    rdx = v3632;

    // 0x18124821c: mov r14, r13
    r14 = v3643;

    // 0x181248256: mov r15, qword ptr [rbp - 0x20]
    r15 = v3395;

    // 0x181248265: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3227;

    // 0x181248331: mov r8, qword ptr [rbp - 0x38]
    r8 = v4275;

    // 0x181248335: mov rax, r8
    rax = v6030;

    // 0x18124833c: mov rdi, r10
    rdi = v4264;

    // 0x181248359: mov rax, r10
    rax = v4264;

    // 0x18124835c: mov r14, r10
    r14 = v4264;

    // 0x18124836e: mov rdx, r11
    rdx = v5419;

    // 0x1812483b0: mov rdi, r11
    rdi = v5419;

    // 0x1812483b3: mov r15, r11
    r15 = v5419;

    // 0x1812483bb: mov r10, r8
    r10 = v6030;

    // 0x1812483be: mov r8, r14
    r8 = v6089;

    // 0x181248407: mov r8, r14
    r8 = v6089;

    // 0x18124842b: mov r11, r12
    r11 = v5455;

    // 0x18124846b: mov r12, r10
    r12 = v6247;

    // 0x18124851d: mov rax, rdx
    rax = v6859;

    // 0x181248524: or rsi, rax
    rsi = v6863;

    // 0x181248570: or rsi, r8
    rsi = v6974;

    // 0x1812485cf: or rsi, rax
    rsi = v7128;

    // 0x1812485d8: mov r10, qword ptr [rbp - 0x28]
    r10 = v6089;

    // 0x1812485eb: mov rax, rdx
    rax = v7181;

    // 0x1812485ee: mov r9, rdx
    r9 = v7181;

    // 0x181248609: or rsi, rax
    rsi = v7198;

    // 0x18124862d: mov r13, r15
    r13 = v6238;

    // 0x18124864e: mov r15, r11
    r15 = v6454;

    // 0x18124869d: or rsi, rbx
    rsi = v7413;

    // 0x181248711: or rsi, rax
    rsi = v7596;

    // 0x181248714: mov rcx, r12
    rcx = v6555;

    // 0x18124871b: mov rbx, r10
    rbx = v7160;

    // 0x18124871e: mov rax, r10
    rax = v7160;

    // 0x18124872d: mov rcx, r9
    rcx = v7649;

    // 0x181248741: or rsi, rcx
    rsi = v7653;

    // 0x181248744: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6238;

    // 0x181248748: mov rdi, rcx
    rdi = v7676;

    // 0x181248759: mov r11, r15
    r11 = v7317;

    // 0x181248769: mov r11, rcx
    r11 = v7676;

    // 0x18124876c: mov r14, rcx
    r14 = v7676;

    // 0x18124877a: mov r11, r12
    r11 = v6555;

    // 0x181248788: mov r10, r15
    r10 = v7317;

    // 0x181248796: mov r13, rbx
    r13 = v7628;

    // 0x181248799: mov r15, rbx
    r15 = v7628;

    // 0x1812487df: or rsi, rdi
    rsi = v7880;

    // 0x1812487e9: mov rax, rcx
    rax = v7676;

    // 0x1812487fb: mov rax, r10
    rax = v7773;

    // 0x181248809: mov rcx, r15
    rcx = v7795;

    // 0x181248853: or rsi, rax
    rsi = v8069;

    // 0x181248868: mov rax, rdx
    rax = v8104;

    // 0x18124887c: or rsi, rax
    rsi = v8108;

    // 0x1812488ca: or rsi, rdi
    rsi = v8230;

    // 0x181248920: or rsi, rax
    rsi = v8380;

    // 0x18124892d: mov rdx, rsi
    rdx = v8396;

    // 0x181248930: xor rdx, rax
    rdx = v8403;

    // 0x181248937: mov rcx, rdx
    rcx = v8414;

    // 0x18124893e: mov rdi, rdx
    rdi = v8414;

    // 0x18124894f: mov r8, rdi
    r8 = v8450;

    // 0x18124895c: mov rdx, rsi
    rdx = v8396;

    // 0x18124895f: xor rdx, rax
    rdx = v8456;

    // 0x181248966: mov rcx, rdx
    rcx = v8467;

    // 0x18124896d: mov rdi, rdx
    rdi = v8467;

    // 0x181248974: shr rdi, cl
    rdi = v8482;

    // 0x1812489b5: mov rdx, rsi
    rdx = v8396;

    // 0x1812489b8: xor rdx, rax
    rdx = v8573;

    // 0x1812489bf: mov rcx, rdx
    rcx = v8584;

    // 0x1812489c6: mov rdi, rdx
    rdi = v8584;

    // 0x1812489fe: mov r9, r14
    r9 = v7735;

    // 0x181248a05: mov rdi, r10
    rdi = v7773;

    // 0x181248a08: mov rcx, r10
    rcx = v7773;

    // 0x181248a17: mov rdx, r14
    rdx = v7735;

    // 0x181248a1a: mov r10, r14
    r10 = v7735;

    // 0x181248a21: mov rax, rdi
    rax = v8695;

    // 0x181248a24: mov r14, rdi
    r14 = v8695;

    // 0x181248a53: mov r9, r10
    r9 = v8731;

    // 0x181248a5a: mov r10, r14
    r10 = v8742;

    // 0x181248a9b: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3227;

    // 0x181248aac: mov r15, qword ptr [rbp - 0x20]
    r15 = v3395;

    // 0x181248ac7: mov r10, rax
    r10 = v9021;

    // 0x181248ae2: mov r12, r15
    r12 = v8990;

    // 0x181248b4e: mov r15, r10
    r15 = v9209;

    // 0x181248c76: mov r10, qword ptr [rbp - 0x70]
    r10 = v6238;

    // 0x181248c7a: mov rax, r10
    rax = v9687;

    // 0x181248c81: mov r9, r14
    r9 = v8742;

    // 0x181248ca8: mov rcx, r10
    rcx = v9687;

    // 0x181248cab: mov r15, r10
    r15 = v9687;

    // 0x181248cb6: mov r11, r14
    r11 = v8742;

    // 0x181248d48: mov rdi, qword ptr [rbp - 0x128]
    rdi = v7707;

    // 0x181248d4f: mov rax, qword ptr [rbp - 0x1b0]
    rax = v7680;

    // 0x181248d5c: mov rax, rcx
    rax = v10036;

    // 0x181248d63: or rdx, rax
    rdx = v10040;

    // 0x181248d66: mov rax, rdi
    rax = v10024;

    // 0x181248d6f: mov rdi, rax
    rdi = v10064;

    // 0x181248d92: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v7737;

    // 0x181248d9f: mov r9, r8
    r9 = v10121;

    // 0x181248da2: mov r10, qword ptr [rbp - 0x120]
    r10 = v7775;

    // 0x181248dbe: or rdx, r8
    rdx = v10164;

    // 0x181248dc5: mov r8, r10
    r8 = v10133;

    // 0x181248dd5: mov r10, r8
    r10 = v10203;

    // 0x181248e27: or rdx, rax
    rdx = v10307;

    // 0x181248e3b: mov rax, rdi
    rax = v10342;

    // 0x181248e4f: or rdx, rax
    rdx = v10346;

    // 0x181248ea3: or rdx, r8
    rdx = v10477;

    // 0x181248f0b: or rdx, rax
    rdx = v10620;

    // 0x181248f0e: mov r13, qword ptr [rbp - 0x28]
    r13 = v6089;

    // 0x181248f12: mov rax, r13
    rax = v10643;

    // 0x181248f19: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4275;

    // 0x181248f1d: mov r9, rbx
    r9 = v10654;

    // 0x181248f2d: mov rax, r10
    rax = v10675;

    // 0x181248f41: or rdx, rax
    rdx = v10679;

    // 0x181248f4b: mov rcx, r13
    rcx = v10643;

    // 0x181248f56: mov r8, rbx
    r8 = v10654;

    // 0x181248f9f: or rdx, r10
    rdx = v10829;

    // 0x181248fa8: mov r10, r13
    r10 = v10643;

    // 0x181248faf: mov r14, rbx
    r14 = v10654;

    // 0x181248ffe: or rdx, rax
    rdx = v10971;

    // 0x181249001: mov rax, rbx
    rax = v10654;

    // 0x181249008: mov r9, r13
    r9 = v10643;

    // 0x181249018: mov rax, r10
    rax = v11022;

    // 0x18124902c: or rdx, rax
    rdx = v11026;

    // 0x181249036: mov rcx, rbx
    rcx = v10654;

    // 0x181249041: mov r8, r13
    r8 = v10643;

    // 0x181249044: mov r14, r13
    r14 = v10643;

    // 0x18124908d: or rdx, r11
    rdx = v11178;

    // 0x1812490e4: or rdx, rax
    rdx = v11325;

    // 0x1812490f1: mov rdi, rdx
    rdi = v11332;

    // 0x1812490f4: xor rdi, rax
    rdi = v11339;

    // 0x1812490fb: mov rcx, rdi
    rcx = v11350;

    // 0x181249102: mov r9, rdi
    r9 = v11350;

    // 0x18124911d: mov rdi, rdx
    rdi = v11332;

    // 0x181249120: xor rdi, rax
    rdi = v11390;

    // 0x181249127: mov rcx, rdi
    rcx = v11401;

    // 0x18124912e: mov r8, rdi
    r8 = v11401;

    // 0x181249173: mov rdi, rdx
    rdi = v11332;

    // 0x181249176: xor rdi, rax
    rdi = v11496;

    // 0x18124917d: mov rcx, rdi
    rcx = v11507;

    // 0x181249184: mov r8, rdi
    r8 = v11507;

    // 0x1812491b7: mov r10, rdi
    r10 = v11591;

    // 0x1812491c8: mov rdi, rdx
    rdi = v11332;

    // 0x1812491cb: xor rdi, rax
    rdi = v11606;

    // 0x1812491d2: mov rcx, rdi
    rcx = v11617;

    // 0x1812491d9: mov r8, rdi
    r8 = v11617;

    // 0x18124921f: mov rdi, rsi
    rdi = v8396;

    // 0x181249222: xor rdi, rax
    rdi = v11712;

    // 0x181249229: mov rcx, rdi
    rcx = v11723;

    // 0x181249230: mov r8, rdi
    r8 = v11723;

    // 0x181249241: mov r13, qword ptr [rbp - 0x80]
    r13 = v8454;

    // 0x181249288: mov r10, qword ptr [rbp - 0x18]
    r10 = v3613;

    // 0x18124928c: imul r10, rax
    r10 = v11865;

    // 0x181249290: add r10, qword ptr [rbp - 0x98]
    r10 = t20;

    // 0x1812492a1: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2833;

    // 0x1812492ab: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3053;

    // 0x1812492b2: sub rcx, r10
    rcx = t21;

    // 0x1812492b5: add rcx, rax
    rcx = t22;

    // 0x1812492bf: mov rax, rdi
    rax = v11908;

    // 0x1812492c2: sub rax, r10
    rax = t23;

    // 0x1812492c5: imul rax, qword ptr [rbp - 0x10]
    rax = v11912;

    // 0x1812492ca: sub rcx, rax
    rcx = t24;

    // 0x1812492d7: add rbx, rcx
    rbx = t25;

    // 0x1812492da: add rax, r10
    rax = t26;

    // 0x1812492f1: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2952;

    // 0x181249305: xor rsi, rdi
    rsi = v11980;

    // 0x18124930c: mov rcx, rsi
    rcx = v11989;

    // 0x181249313: mov r8, rsi
    r8 = v11989;

    // 0x18124932a: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v5033;

    // 0x181249331: xor r15, rax
    r15 = v12026;

    // 0x181249338: mov rcx, r15
    rcx = v12037;

    // 0x18124933f: mov r11, r15
    r11 = v12037;

    // 0x181249342: mov r12, r15
    r12 = v12037;

    // 0x181249359: mov r15, rcx
    r15 = v12070;

    // 0x181249384: xor rdx, rsi
    rdx = v12128;

    // 0x18124938b: mov rcx, rdx
    rcx = v12137;

    // 0x181249392: mov r10, rdx
    r10 = v12137;

    // 0x1812493c9: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3146;

    // 0x1812493d0: mov rsi, r9
    rsi = v12230;

    // 0x1812493d3: xor rsi, rax
    rsi = v12228;

    // 0x1812493da: mov rcx, rsi
    rcx = v12241;

    // 0x1812493e1: mov rdx, rsi
    rdx = v12241;

    // 0x1812493f8: mov rdi, r9
    rdi = v12230;

    // 0x1812493fb: xor rdi, rsi
    rdi = v12277;

    // 0x181249402: mov rcx, rdi
    rcx = v12288;

    // 0x181249409: mov r8, rdi
    r8 = v12288;

    // 0x18124941e: mov rax, qword ptr [rbp - 0xa8]
    rax = v3324;

    // 0x181249425: imul rbx, rax
    rbx = v11934;

    // 0x181249430: imul r15, rax
    r15 = v12078;

    // 0x18124946d: imul rax, qword ptr [rbp - 0x28]
    rax = v12407;

    // 0x181249494: mov rdi, r9
    rdi = v12230;

    // 0x181249497: xor rdi, rsi
    rdi = v12442;

    // 0x18124949e: mov rcx, rdi
    rcx = v12453;

    // 0x1812494a5: mov r8, rdi
    r8 = v12453;

    // 0x1812494cc: mov r11, rsi
    r11 = v12517;

    // 0x1812494dd: mov rdi, r9
    rdi = v12230;

    // 0x1812494e0: xor rdi, rsi
    rdi = v12532;

    // 0x1812494e7: mov rcx, rdi
    rcx = v12543;

    // 0x1812494ee: mov r8, rdi
    r8 = v12543;

    // 0x18124952e: mov r8, r9
    r8 = v12230;

    // 0x181249531: xor r8, rsi
    r8 = v12627;

    // 0x181249538: mov rcx, r8
    rcx = v12638;

    // 0x18124953f: mov rdi, r8
    rdi = v12638;

    // 0x181249546: shr rdi, cl
    rdi = v12653;

    // 0x181249574: mov r9, rdx
    r9 = v12723;

    // 0x181249581: mov r8, qword ptr [rbp - 0x20]
    r8 = v3395;

    // 0x181249585: mov rdi, r8
    rdi = v12731;

    // 0x181249588: xor rdi, rsi
    rdi = v12729;

    // 0x18124958f: mov rcx, rdi
    rcx = v12742;

    // 0x181249596: mov rdx, rdi
    rdx = v12742;

    // 0x1812495a0: add r9, rax
    r9 = v12415;

    // 0x1812495b4: mov rdi, r8
    rdi = v12731;

    // 0x1812495b7: mov r15, r8
    r15 = v12731;

    // 0x1812495ba: xor rdi, rsi
    rdi = v12790;

    // 0x1812495c1: mov rcx, rdi
    rcx = v12803;

    // 0x1812495c8: mov rax, rdi
    rax = v12803;

    // 0x1812495cf: shr rax, cl
    rax = v12818;

    // 0x1812495d9: mov r8, qword ptr [rbp - 0x10]
    r8 = v3192;

    // 0x1812495f0: mov r11, r9
    r11 = v12771;

    // 0x181249604: imul rsi, rcx
    rsi = v12856;

    // 0x181249608: mov r10, rsi
    r10 = v12890;

    // 0x181249641: mov rsi, r15
    rsi = v12794;

    // 0x181249644: xor rsi, rdx
    rsi = v12952;

    // 0x18124964b: mov rcx, rsi
    rcx = v12963;

    // 0x181249652: mov rdi, rsi
    rdi = v12963;

    // 0x181249692: mov rsi, r15
    rsi = v12794;

    // 0x181249695: xor rsi, rdx
    rsi = v13048;

    // 0x18124969c: mov rcx, rsi
    rcx = v13059;

    // 0x1812496a3: mov rdi, rsi
    rdi = v13059;

    // 0x1812496eb: mov rdi, r15
    rdi = v12794;

    // 0x1812496ee: xor rdi, rsi
    rdi = v13160;

    // 0x1812496f5: mov rcx, rdi
    rcx = v13171;

    // 0x1812496fc: mov r8, rdi
    r8 = v13171;

    // 0x181249714: mov rax, r8
    rax = v13211;

    // 0x18124973e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3040;

    // 0x181249742: mov eax, ecx
    rax = t27;

    // 0x181249744: shr eax, 0x16
    rax = t28;

    // 0x18124974a: imul edi, dword ptr [rbp - 0xe8], 0x6ce7896d
    rdi = t29;

    // 0x181249754: mov eax, edi
    rax = t29;

    // 0x181249756: shr eax, 0x16
    rax = t30;

    // 0x18124975f: mov r10d, ecx
    r10 = t31;

    // 0x181249762: shr r10d, 0xb
    r10 = t32;

    // 0x18124976a: mov esi, r10d
    rsi = t32;

    // 0x181249772: and esi, eax
    rsi = t33;

    // 0x181249777: neg r10d
    r10 = t34;

    // 0x18124977a: mov edx, ecx
    rdx = t35;

    // 0x18124977c: and edx, eax
    rdx = t36;

    // 0x181249781: mov eax, ecx
    rax = t37;

    // 0x181249783: neg eax
    rax = t38;

    // 0x18124978d: setne r13b
    r13 = t39;

    // 0x181249791: mov r8d, r10d
    r8 = t34;

    // 0x181249794: sub r8d, r13d
    r8 = t40;

    // 0x1812497a2: setne al
    rax = t41;

    // 0x1812497a5: sete sil
    rsi = t42;

    // 0x1812497a9: and esi, r13d
    rsi = t43;

    // 0x1812497ac: or esi, eax
    rsi = t44;

    // 0x1812497b1: sub r12d, edi
    r12 = t45;

    // 0x1812497b4: mov eax, edi
    rax = t29;

    // 0x1812497b6: mov r9, rdi
    r9 = v13313;

    // 0x1812497c0: neg eax
    rax = t46;

    // 0x1812497c7: and eax, ecx
    rax = t47;

    // 0x1812497c9: mov edx, r12d
    rdx = t45;

    // 0x1812497cc: and edx, ecx
    rdx = t48;

    // 0x1812497d7: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5764;

    // 0x1812497f1: mov ecx, r9d
    rcx = t29;

    // 0x1812497f4: shr ecx, 0xb
    rcx = t49;

    // 0x181249803: setne r14b
    r14 = t50;

    // 0x181249807: lea r11d, [rcx + r14]
    r11 = t51;

    // 0x18124980b: mov r9d, r11d
    r9 = t51;

    // 0x18124980e: neg r9d
    r9 = t52;

    // 0x181249816: and r9d, ecx
    r9 = t53;

    // 0x18124981b: sub eax, r11d
    rax = t54;

    // 0x18124981e: add eax, edi
    rax = t54;

    // 0x181249820: and eax, ecx
    rax = t55;

    // 0x18124982e: sub r12d, dword ptr [rbp - 0x78]
    r12 = t56;

    // 0x181249832: mov r15d, r12d
    r15 = t56;

    // 0x181249835: and r15d, ecx
    r15 = t57;

    // 0x18124983e: seta cl
    rcx = t58;

    // 0x181249841: add r8d, ecx
    r8 = t59;

    // 0x18124984d: sete dl
    rdx = t60;

    // 0x181249850: sub r10d, r11d
    r10 = t61;

    // 0x181249853: sub r10d, r13d
    r10 = t62;

    // 0x181249856: add r10d, dword ptr [rbp - 0x90]
    r10 = t62;

    // 0x18124985d: add r10d, edi
    r10 = t62;

    // 0x181249860: and edx, ecx
    rdx = t63;

    // 0x181249862: add r10d, ecx
    r10 = t64;

    // 0x181249865: mov ecx, r10d
    rcx = t64;

    // 0x18124986d: and ecx, edi
    rcx = t65;

    // 0x181249874: seta dil
    rdi = t66;

    // 0x181249878: or edi, edx
    rdi = t67;

    // 0x181249881: setne al
    rax = t68;

    // 0x181249884: sete dl
    rdx = t69;

    // 0x181249887: and edx, r14d
    rdx = t70;

    // 0x18124988a: or edx, eax
    rdx = t71;

    // 0x18124988c: mov r14d, dword ptr [rbp - 0x100]
    r14 = t30;

    // 0x181249893: add r14d, dword ptr [rbp - 0x3c]
    r14 = t72;

    // 0x181249897: add esi, r14d
    rsi = t73;

    // 0x18124989a: add esi, edx
    rsi = t74;

    // 0x18124989c: mov r8, qword ptr [rbp - 0x130]
    r8 = v9209;

    // 0x1812498a3: sub r8d, esi
    r8 = t75;

    // 0x1812498a6: add r8d, ebx
    r8 = t75;

    // 0x1812498a9: add r8d, edi
    r8 = t76;

    // 0x1812498ac: add r12d, 0x7f8
    r12 = t77;

    // 0x1812498b8: and r12d, esi
    r12 = t78;

    // 0x1812498c1: seta al
    rax = t79;

    // 0x1812498c4: lea edx, [rax + r10]
    rdx = t80;

    // 0x1812498c8: dec edx
    rdx = t81;

    // 0x1812498ca: and edx, esi
    rdx = t82;

    // 0x1812498cf: seta cl
    rcx = t83;

    // 0x1812498d2: or al, cl
    rax = t84;

    // 0x1812498d4: movzx eax, al
    rax = t85;

    // 0x1812498d7: lea ecx, [rax + r8]
    rcx = t86;

    // 0x1812498db: dec ecx
    rcx = t87;

    // 0x1812498dd: shr ecx, 9
    rcx = t88;

    // 0x1812498e0: and ecx, 1
    rcx = t89;

    // 0x1812498e3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3395;

    // 0x1812498ea: mov r9, qword ptr [rbp - 0x78]
    r9 = v3040;

    // 0x1812498ee: mov r12, qword ptr [rbp - 0x280]
    r12 = v13313;

    // 0x1812498f5: lea eax, [r12 + r9]
    rax = t90;

    // 0x1812498f9: and eax, esi
    rax = t91;

    // 0x181249901: seta dl
    rdx = t92;

    // 0x181249904: mov rax, qword ptr [rbp - 0x288]
    rax = v13584;

    // 0x18124990b: add eax, edx
    rax = t93;

    // 0x18124990d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13338;

    // 0x181249911: add edi, eax
    rdi = t94;

    // 0x181249913: mov r13, rax
    r13 = v14087;

    // 0x181249916: mov eax, edi
    rax = t94;

    // 0x181249918: mov r11, rdi
    r11 = v14098;

    // 0x18124991b: and eax, esi
    rax = t95;

    // 0x181249928: seta sil
    rsi = t96;

    // 0x181249935: sete al
    rax = t97;

    // 0x181249938: and eax, edx
    rax = t98;

    // 0x18124993a: or eax, esi
    rax = t99;

    // 0x18124993c: lea esi, [r12 + r9]
    rsi = t100;

    // 0x181249940: add esi, 8
    rsi = t101;

    // 0x181249943: and esi, edi
    rsi = t102;

    // 0x18124994e: setb dl
    rdx = t103;

    // 0x181249951: add r11d, edx
    r11 = t104;

    // 0x181249964: sete sil
    rsi = t105;

    // 0x181249968: and esi, edx
    rsi = t106;

    // 0x18124996a: add esi, r14d
    rsi = t107;

    // 0x18124996d: add esi, eax
    rsi = t108;

    // 0x181249972: mov eax, esi
    rax = t108;

    // 0x181249974: shr eax, 9
    rax = t109;

    // 0x181249977: and eax, 1
    rax = t110;

    // 0x18124997a: xor eax, ebx
    rax = t110;

    // 0x18124997e: xor dl, cl
    rdx = t111;

    // 0x181249980: and dl, al
    rdx = t112;

    // 0x181249982: xor dl, cl
    rdx = t113;

    // 0x181249984: shl r10d, 0xb
    r10 = t114;

    // 0x181249988: or r10d, r15d
    r10 = t115;

    // 0x18124998b: shl r8d, 0x16
    r8 = t116;

    // 0x181249994: and r10d, ecx
    r10 = t117;

    // 0x181249997: or r10d, r8d
    r10 = t118;

    // 0x1812499a4: mov r8, r10
    r8 = v14362;

    // 0x1812499a7: xor r8, rdi
    r8 = t119;

    // 0x1812499aa: imul r8, rdi
    r8 = t120;

    // 0x1812499ae: mov rcx, r8
    rcx = v14380;

    // 0x1812499b1: shr rcx, 0x3c
    rcx = t121;

    // 0x1812499b5: mov rsi, r8
    rsi = v14380;

    // 0x1812499b8: shr rsi, 0x20
    rsi = t122;

    // 0x1812499bc: shr rsi, cl
    rsi = t123;

    // 0x1812499bf: xor rsi, r8
    rsi = t124;

    // 0x1812499cc: mov r11, r10
    r11 = v14362;

    // 0x1812499cf: xor r11, r9
    r11 = t125;

    // 0x1812499d2: imul r11, r9
    r11 = t126;

    // 0x1812499d6: mov rcx, r11
    rcx = v14427;

    // 0x1812499d9: shr rcx, 0x3c
    rcx = t127;

    // 0x1812499dd: mov r8, r11
    r8 = v14427;

    // 0x1812499e0: shr r8, 0x20
    r8 = t128;

    // 0x1812499e4: shr r8, cl
    r8 = t129;

    // 0x1812499e7: imul rsi, rdi
    rsi = t130;

    // 0x1812499eb: xor r8, r11
    r8 = t131;

    // 0x1812499ee: imul r8, r9
    r8 = t132;

    // 0x1812499f2: xor r8, rsi
    r8 = t133;

    // 0x1812499ff: mov r9, r10
    r9 = v14362;

    // 0x181249a02: xor r9, rdi
    r9 = t134;

    // 0x181249a05: imul r9, rdi
    r9 = t135;

    // 0x181249a09: mov rcx, r9
    rcx = v14489;

    // 0x181249a0c: shr rcx, 0x3c
    rcx = t136;

    // 0x181249a10: mov r11, r9
    r11 = v14489;

    // 0x181249a13: shr r11, 0x20
    r11 = t137;

    // 0x181249a17: shr r11, cl
    r11 = t138;

    // 0x181249a24: xor rcx, r8
    rcx = t139;

    // 0x181249a27: xor r11, r9
    r11 = t140;

    // 0x181249a2a: imul r11, rdi
    r11 = t141;

    // 0x181249a2e: xor r11, rsi
    r11 = t142;

    // 0x181249a3b: xor rdi, r11
    rdi = t143;

    // 0x181249a3e: or rdi, rcx
    rdi = t144;

    // 0x181249a4b: xor r10, r8
    r10 = t145;

    // 0x181249a4e: imul r10, r8
    r10 = t146;

    // 0x181249a52: mov rcx, r10
    rcx = v14570;

    // 0x181249a55: shr rcx, 0x3c
    rcx = t147;

    // 0x181249a59: mov r9, r10
    r9 = v14570;

    // 0x181249a5c: shr r9, 0x20
    r9 = t148;

    // 0x181249a60: shr r9, cl
    r9 = t149;

    // 0x181249a63: xor r9, r10
    r9 = t150;

    // 0x181249a66: imul r9, r8
    r9 = t151;

    // 0x181249a6a: xor r9, rsi
    r9 = t152;

    // 0x181249a77: xor rcx, r9
    rcx = t153;

    // 0x181249a7a: or rcx, rdi
    rcx = t154;

    // 0x181249a7d: not dl
    rdx = t155;

    // 0x181249a7f: setne cl
    rcx = t156;

    // 0x181249a82: and cl, dl
    rcx = t157;

    // 0x181249a84: mov rdx, rbx
    rdx = v14045;

    // 0x181249a87: xor dl, cl
    rdx = t158;

    // 0x181249a89: and dl, al
    rdx = t159;

    // 0x181249a8b: xor dl, cl
    rdx = t160;

    // 0x181249a8d: movzx eax, dl
    rax = t161;

    // 0x181249a93: mov rbx, qword ptr [rbp - 0x298]
    rbx = v12890;

    // 0x181249a9a: mov r13, qword ptr [rbp - 0x290]
    r13 = v13277;

    // 0x181249aa1: lea rcx, [rbx + r13]
    rcx = v14678;

    // 0x181249aac: mov r10, qword ptr [rbp - 0x108]
    r10 = v12771;

    // 0x181249ac4: and eax, dword ptr [rbp - 0x10]
    rax = t162;

    // 0x181249ace: imul r14, rax
    r14 = t163;

    // 0x181249ad2: add rsi, r14
    rsi = t164;

    // 0x181249adf: mov r12, qword ptr [rbp - 0x270]
    r12 = v3107;

    // 0x181249ae6: mov r8, r12
    r8 = v14742;

    // 0x181249ae9: xor r8, rdi
    r8 = v14740;

    // 0x181249af0: mov rcx, r8
    rcx = v14753;

    // 0x181249af7: mov rax, r8
    rax = v14753;

    // 0x181249b0b: sub rdx, rsi
    rdx = t165;

    // 0x181249b1f: mov r8, r12
    r8 = v14742;

    // 0x181249b22: xor r8, rdi
    r8 = v14803;

    // 0x181249b29: mov rcx, r8
    rcx = v14814;

    // 0x181249b30: mov rsi, r8
    rsi = v14814;

    // 0x181249b4e: mov r8, r12
    r8 = v14742;

    // 0x181249b51: mov r11, r12
    r11 = v14742;

    // 0x181249b54: xor r8, rdi
    r8 = v14861;

    // 0x181249b5b: mov rcx, r8
    rcx = v14874;

    // 0x181249b62: mov r9, r8
    r9 = v14874;

    // 0x181249b90: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3324;

    // 0x181249b9a: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2833;

    // 0x181249bac: imul rdx, rdi
    rdx = v14784;

    // 0x181249bc1: mov r8, r11
    r8 = v14865;

    // 0x181249bc4: xor r8, rdi
    r8 = v14978;

    // 0x181249bcb: mov rcx, r8
    rcx = v14989;

    // 0x181249bd2: mov r9, r8
    r9 = v14989;

    // 0x181249c07: mov r8, r11
    r8 = v14865;

    // 0x181249c0a: xor r8, rdi
    r8 = v15062;

    // 0x181249c11: mov rcx, r8
    rcx = v15073;

    // 0x181249c18: mov r9, r8
    r9 = v15073;

    // 0x181249c39: sub r9, r13
    r9 = v15137;

    // 0x181249c3c: sub r9, r14
    r9 = t166;

    // 0x181249c3f: sub r9, rdx
    r9 = t167;

    // 0x181249c4c: add rsi, r9
    rsi = t168;

    // 0x181249c5d: add r10, r14
    r10 = t169;

    // 0x181249c60: add r10, rdx
    r10 = t170;

    // 0x181249c6d: add rax, r10
    rax = t171;

    // 0x181249c70: mov r8, rax
    r8 = v15213;

    // 0x181249c9c: mov rdi, rax
    rdi = v15263;

    // 0x181249c9f: mov r9, rax
    r9 = v15263;

    // 0x181249ca2: xor rdi, rdx
    rdi = v15265;

    // 0x181249ca9: mov rcx, rdi
    rcx = v15278;

    // 0x181249cb0: mov rax, rdi
    rax = v15278;

    // 0x181249cbe: add r8, rsi
    r8 = v15221;

    // 0x181249cd9: mov rdi, r9
    rdi = v15269;

    // 0x181249cdc: xor rdi, rsi
    rdi = v15341;

    // 0x181249ce3: mov rcx, rdi
    rcx = v15352;

    // 0x181249cea: mov rdx, rdi
    rdx = v15352;

    // 0x181249d08: mov rdi, r9
    rdi = v15269;

    // 0x181249d12: xor rdi, rsi
    rdi = v15399;

    // 0x181249d19: mov rcx, rdi
    rcx = v15421;

    // 0x181249d20: mov r8, rdi
    r8 = v15421;

    // 0x181249d4e: or rdx, rcx
    rdx = v15452;

    // 0x181249d5b: mov rdi, r9
    rdi = v15269;

    // 0x181249d5e: xor rdi, rsi
    rdi = v15493;

    // 0x181249d65: mov rcx, rdi
    rcx = v15504;

    // 0x181249d6c: mov r8, rdi
    r8 = v15504;

    // 0x181249d8d: or rax, rdx
    rax = v15486;

    // 0x181249dbd: mov rsi, rcx
    rsi = v15609;

    // 0x181249dc0: mov r9, rcx
    r9 = v15609;

    // 0x181249dc3: xor rsi, rdx
    rsi = v15611;

    // 0x181249dca: mov rcx, rsi
    rcx = v15624;

    // 0x181249dd1: mov rdi, rsi
    rdi = v15624;

    // 0x181249dec: mov r8, r9
    r8 = v15615;

    // 0x181249def: mov r10, r9
    r10 = v15615;

    // 0x181249df2: xor r8, rsi
    r8 = v15664;

    // 0x181249df9: mov rcx, r8
    rcx = v15677;

    // 0x181249e00: mov rdx, r8
    rdx = v15677;

    // 0x181249e32: xor r9, r8
    r9 = v15733;

    // 0x181249e39: mov rcx, r9
    rcx = v15753;

    // 0x181249e40: mov rdi, r9
    rdi = v15753;

    // 0x181249e5e: mov r9, r10
    r9 = v15668;

    // 0x181249e61: xor r9, r8
    r9 = v15800;

    // 0x181249e68: mov rcx, r9
    rcx = v15811;

    // 0x181249e6f: mov r10, r9
    r10 = v15811;

    // 0x181249e76: shr r10, cl
    r10 = v15826;

    // 0x181249e86: or rcx, rsi
    rcx = v15726;

    // 0x181249ea4: or rdx, rcx
    rdx = v15849;

    // 0x181249ede: mov r8, rax
    r8 = v15964;

    // 0x181249ee1: xor r8, rdi
    r8 = v15966;

    // 0x181249ee8: mov rcx, r8
    rcx = v15977;

    // 0x181249eef: mov rsi, r8
    rsi = v15977;

    // 0x181249f03: mov r10, rax
    r10 = v15964;

    // 0x181249f06: xor r10, r9
    r10 = v16006;

    // 0x181249f0d: mov rcx, r10
    rcx = v16017;

    // 0x181249f14: mov rdx, r10
    rdx = v16017;

    // 0x181249f46: mov r8, rax
    r8 = v15964;

    // 0x181249f49: xor r8, rsi
    r8 = v16084;

    // 0x181249f50: mov rcx, r8
    rcx = v16095;

    // 0x181249f57: mov r9, r8
    r9 = v16095;

    // 0x181249f78: or rsi, rdi
    rsi = v16077;

    // 0x181249f85: xor rax, rdi
    rax = v16158;

    // 0x181249f8c: mov rcx, rax
    rcx = v16167;

    // 0x181249f93: mov r8, rax
    r8 = v16167;

    // 0x181249fb6: or rax, rsi
    rax = v16151;

    // 0x181249ff2: mov rdi, rax
    rdi = v16297;

    // 0x181249ff5: mov r8, rax
    r8 = v16297;

    // 0x181249ff8: xor rdi, rsi
    rdi = v16299;

    // 0x181249fff: mov rcx, rdi
    rcx = v16312;

    // 0x18124a006: mov rax, rdi
    rax = v16312;

    // 0x18124a024: mov rsi, r8
    rsi = v16303;

    // 0x18124a027: mov r9, r8
    r9 = v16303;

    // 0x18124a02a: xor rsi, rdx
    rsi = v16360;

    // 0x18124a031: mov rcx, rsi
    rcx = v16373;

    // 0x18124a038: mov rdi, rsi
    rdi = v16373;

    // 0x18124a06a: xor r8, rdi
    r8 = v16429;

    // 0x18124a071: mov rcx, r8
    rcx = v16449;

    // 0x18124a078: mov rsi, r8
    rsi = v16449;

    // 0x18124a096: mov r8, r9
    r8 = v16364;

    // 0x18124a099: xor r8, rdi
    r8 = v16496;

    // 0x18124a0a0: mov rcx, r8
    rcx = v16507;

    // 0x18124a0a7: mov r9, r8
    r9 = v16507;

    // 0x18124a0be: or rcx, rdx
    rcx = v16422;

    // 0x18124a0da: or rax, rcx
    rax = v16545;

    // 0x18124a12c: mov rax, rcx
    rax = v16678;

    // 0x18124a132: mov r9, rax
    r9 = v16689;

    // 0x18124a135: mov rax, qword ptr [rbp - 0x2a8]
    rax = v11942;

    // 0x18124a13c: mov rsi, qword ptr [rbp - 0x2a0]
    rsi = v12334;

    // 0x18124a143: mov rax, qword ptr [rsi + rax]
    rax = t172;

    // 0x18124a197: mov rax, qword ptr [rbp - 0x38]
    rax = v11591;

    // 0x18124a19d: mov r8, rax
    r8 = v16804;

    // 0x18124a1a0: mov rdi, rax
    rdi = v16804;

    // 0x18124a1a7: imul r8, rcx
    r8 = v16678;

    // 0x18124a1b5: mov rax, r8
    rax = v16826;

    // 0x18124a1bb: mov rbx, rax
    rbx = v16834;

    // 0x18124a1cf: imul rdi, r14
    rdi = v16664;

    // 0x18124a1e3: mov r13, r12
    r13 = v14943;

    // 0x18124a1e9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3324;

    // 0x18124a1f2: mov r11, qword ptr [rbp - 0x10]
    r11 = v3192;

    // 0x18124a207: mov r10, qword ptr [rbp - 0x30]
    r10 = v12517;

    // 0x18124a24a: mov rax, rcx
    rax = v16678;

    // 0x18124a250: mov rcx, rax
    rcx = v17003;

    // 0x18124a259: mov r12, qword ptr [rbp - 0x90]
    r12 = v14710;

    // 0x18124a260: or r10d, r12d
    r10 = t173;

    // 0x18124a263: add rcx, qword ptr [rbp - 0x348]
    rcx = v17008;

    // 0x18124a26a: adc r14, qword ptr [rbp - 0x180]
    r14 = v17018;

    // 0x18124a289: mov rax, r8
    rax = v16826;

    // 0x18124a2a3: imul rdi, r10
    rdi = t174;

    // 0x18124a2a7: mul r10
    rax = t175;
    rdx = t176;

    // 0x18124a2aa: add rdx, rdi
    rdx = t177;

    // 0x18124a2ad: add rax, rbx
    rax = t178;

    // 0x18124a2b7: adc rdx, rsi
    rdx = t179;

    // 0x18124a2be: mov r10, qword ptr [rbp - 0x70]
    r10 = v13259;

    // 0x18124a2c2: mov rcx, r10
    rcx = v17169;

    // 0x18124a2c5: or rcx, qword ptr [rbp - 0xb8]
    rcx = v12877;

    // 0x18124a2cc: mov r14, r12
    r14 = v17026;

    // 0x18124a2cf: mov rax, r12
    rax = v17026;

    // 0x18124a2d2: or rax, rcx
    rax = t180;

    // 0x18124a2d9: mov r8, qword ptr [rbp - 0x358]
    r8 = v2925;

    // 0x18124a2e0: imul rax, r8
    rax = t181;

    // 0x18124a2ee: imul rdx, rax
    rdx = t182;

    // 0x18124a2f2: add rdx, r8
    rdx = t183;

    // 0x18124a2f5: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3053;

    // 0x18124a2fc: mov rsi, rdi
    rsi = v17222;

    // 0x18124a2ff: sub rsi, r8
    rsi = t184;

    // 0x18124a30c: imul r8, rax
    r8 = t185;

    // 0x18124a310: add rsi, r8
    rsi = t186;

    // 0x18124a313: mov r12, qword ptr [rbp - 0x20]
    r12 = v14952;

    // 0x18124a317: imul rsi, r12
    rsi = v17240;

    // 0x18124a31b: add rdx, rsi
    rdx = t187;

    // 0x18124a31e: sub r8, rsi
    r8 = t188;

    // 0x18124a321: mov rbx, r15
    rbx = v15104;

    // 0x18124a328: add r8, rdx
    r8 = v17254;

    // 0x18124a340: mov rdx, r15
    rdx = v17297;

    // 0x18124a343: mov rax, qword ptr [rbp - 0x188]
    rax = v2975;

    // 0x18124a34a: sub rdx, rax
    rdx = t189;

    // 0x18124a34d: imul rdx, r14
    rdx = t190;

    // 0x18124a351: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v16700;

    // 0x18124a358: sub rsi, rax
    rsi = t191;

    // 0x18124a35b: sub rsi, rdx
    rsi = t192;

    // 0x18124a35e: imul rsi, r12
    rsi = v17327;

    // 0x18124a362: add rsi, rdx
    rsi = t193;

    // 0x18124a365: add rax, rsi
    rax = t194;

    // 0x18124a368: neg rsi
    rsi = t195;

    // 0x18124a36f: add rsi, rax
    rsi = v17347;

    // 0x18124a379: mov rax, qword ptr [rbp - 0x190]
    rax = v2988;

    // 0x18124a380: imul rcx, rax
    rcx = v17386;

    // 0x18124a38e: imul rdx, rcx
    rdx = t196;

    // 0x18124a39c: imul rsi, rcx
    rsi = t197;

    // 0x18124a3a0: add rdx, rax
    rdx = t198;

    // 0x18124a3ad: imul rcx, rax
    rcx = t199;

    // 0x18124a3b1: add rcx, rsi
    rcx = t200;

    // 0x18124a3b4: imul rcx, r14
    rcx = t201;

    // 0x18124a3b8: sub rsi, rcx
    rsi = t202;

    // 0x18124a3bb: mov r9, rcx
    r9 = v17426;

    // 0x18124a3be: mov rcx, rsi
    rcx = v17430;

    // 0x18124a3c1: sub rcx, rax
    rcx = t203;

    // 0x18124a3ce: mov r11, r13
    r11 = v16889;

    // 0x18124a3e8: add r8, rcx
    r8 = t204;

    // 0x18124a3eb: add r9, rdx
    r9 = t205;

    // 0x18124a3ee: imul r8, r12
    r8 = v17479;

    // 0x18124a3f2: sub rsi, r8
    rsi = t206;

    // 0x18124a3f5: add r9, r8
    r9 = t207;

    // 0x18124a3fc: add r9, rsi
    r9 = v17507;

    // 0x18124a414: mov rax, qword ptr [rbp - 0x208]
    rax = v3001;

    // 0x18124a427: mov r11, qword ptr [rbp - 0x368]
    r11 = v2861;

    // 0x18124a43b: or r8, r10
    r8 = v17169;

    // 0x18124a44c: mov rsi, r8
    rsi = v17586;

    // 0x18124a453: add rsi, r9
    rsi = v17544;

    // 0x18124a46c: add rdi, r8
    rdi = v17606;

    // 0x18124a46f: add rax, r8
    rax = v17606;

    // 0x18124a476: add rsi, rdi
    rsi = v17636;

    // 0x18124a479: sub rax, rdi
    rax = v17628;

    // 0x18124a47c: mov r10, rbx
    r10 = v17270;

    // 0x18124a47f: or r10, r12
    r10 = v17248;

    // 0x18124a486: add rax, rsi
    rax = v17640;

    // 0x18124a490: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3014;

    // 0x18124a497: sub rsi, qword ptr [rbp - 0x2c8]
    rsi = t208;

    // 0x18124a4a8: add rax, rsi
    rax = t209;

    // 0x18124a4b4: or rdx, rbx
    rdx = v17270;

    // 0x18124a4b7: mov r13, rbx
    r13 = v17270;

    // 0x18124a4c5: mov rsi, qword ptr [rbp - 0x210]
    rsi = v3027;

    // 0x18124a4cc: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3068;

    // 0x18124a4d3: sub rsi, r8
    rsi = t210;

    // 0x18124a4da: mov rbx, rsi
    rbx = v17760;

    // 0x18124a4dd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v14216;

    // 0x18124a4e1: shl edx, 0xb
    rdx = t211;

    // 0x18124a4e4: add edx, dword ptr [rbp - 0x44]
    rdx = t212;

    // 0x18124a4e7: mov esi, dword ptr [rbp - 0x40]
    rsi = t108;

    // 0x18124a4ea: shl esi, 0x16
    rsi = t213;

    // 0x18124a4f2: and edx, edi
    rdx = t214;

    // 0x18124a4f4: or edx, esi
    rdx = t215;

    // 0x18124a500: imul rsi, rdx
    rsi = t216;

    // 0x18124a50e: imul rdi, rdx
    rdi = t217;

    // 0x18124a512: add rdi, qword ptr [rbp - 0x78]
    rdi = t218;

    // 0x18124a516: mov edx, dword ptr [rbp - 0x3c]
    rdx = t161;

    // 0x18124a519: xor dl, 1
    rdx = t219;

    // 0x18124a51c: movzx edx, dl
    rdx = t220;

    // 0x18124a51f: mov r9, r10
    r9 = v17658;

    // 0x18124a522: or r9, r11
    r9 = v17846;

    // 0x18124a525: or r9, rdx
    r9 = t221;

    // 0x18124a528: imul r9, rdi
    r9 = t222;

    // 0x18124a52c: add r9, rsi
    r9 = t223;

    // 0x18124a533: mov rsi, qword ptr [rbp - 0x2b0]
    rsi = v13131;

    // 0x18124a541: add rax, qword ptr [rbp - 0x68]
    rax = v12386;

    // 0x18124a549: add rbx, r8
    rbx = v17750;

    // 0x18124a553: mov rdi, r8
    rdi = v17750;

    // 0x18124a55d: setne bl
    rbx = t224;

    // 0x18124a560: or bl, r11b
    rbx = t224;

    // 0x18124a563: or dl, r11b
    rdx = t225;

    // 0x18124a56b: movzx edx, dl
    rdx = t226;

    // 0x18124a589: or rdx, r10
    rdx = v17658;

    // 0x18124a58c: imul rax, rdx
    rax = v17978;

    // 0x18124a59a: mov rax, qword ptr [rbp - 0xa0]
    rax = v2833;

    // 0x18124a5a5: mov rcx, rax
    rcx = v18032;

    // 0x18124a5a8: mov rsi, qword ptr [rbp - 0x360]
    rsi = v3066;

    // 0x18124a5af: mov rax, rsi
    rax = v18042;

    // 0x18124a5b2: and rax, 0xffffffffffffff00
    rax = t227;

    // 0x18124a5bb: or rdx, rax
    rdx = t228;

    // 0x18124a5c8: imul rax, rdx
    rax = t229;

    // 0x18124a5d6: imul rcx, rdx
    rcx = t230;

    // 0x18124a5da: add rcx, rsi
    rcx = t231;

    // 0x18124a5dd: mov rdx, qword ptr [rbp - 0x318]
    rdx = v5380;

    // 0x18124a5e4: or rdx, qword ptr [rbp - 0x320]
    rdx = v5159;

    // 0x18124a5eb: mov r8, qword ptr [rbp - 0x300]
    r8 = v8549;

    // 0x18124a5f2: or r8, qword ptr [rbp - 0x2d0]
    r8 = v11789;

    // 0x18124a5f9: mov r9, qword ptr [rbp - 0x2e0]
    r9 = v11578;

    // 0x18124a600: or r9, qword ptr [rbp - 0x2d8]
    r9 = v11688;

    // 0x18124a60e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v12705;

    // 0x18124a615: or r12, rsi
    r12 = v18109;

    // 0x18124a618: or r12, r13
    r12 = v18118;

    // 0x18124a61b: or r12, qword ptr [rbp - 0x70]
    r12 = v18125;

    // 0x18124a61f: or r12, r14
    r12 = t232;

    // 0x18124a622: or r12, qword ptr [rbp - 0x328]
    r12 = v18139;

    // 0x18124a629: or r12, rdx
    r12 = v18146;

    // 0x18124a62c: or r12, qword ptr [rbp - 0x2f8]
    r12 = v18153;

    // 0x18124a633: or r12, r8
    r12 = v18160;

    // 0x18124a636: or r12, r9
    r12 = v18167;

    // 0x18124a639: or r12, qword ptr [rbp - 0x2e8]
    r12 = v18174;

    // 0x18124a640: imul r12, rcx
    r12 = t233;

    // 0x18124a644: add r12, rax
    r12 = t234;

    // 0x18124a658: imul rcx, rdi
    rcx = t235;

    // 0x18124a65c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11847;

    // 0x18124a660: or rdx, rsi
    rdx = v18217;

    // 0x18124a663: imul rdx, rdi
    rdx = v17932;

    // 0x18124a667: mov rsi, rdi
    rsi = v17932;

    // 0x18124a674: imul rax, rdx
    rax = t236;

    // 0x18124a678: add rax, rcx
    rax = t237;

    // 0x18124a685: imul rcx, rdx
    rcx = t238;

    // 0x18124a693: imul rdx, rdi
    rdx = t239;

    // 0x18124a6a1: imul rdi, rsi
    rdi = t240;

    // 0x18124a6a5: add rdx, rcx
    rdx = t241;

    // 0x18124a6a8: add rdi, rcx
    rdi = t242;

    // 0x18124a6ab: imul rdx, qword ptr [rbp - 0x10]
    rdx = t243;

    // 0x18124a6b0: add rax, rdx
    rax = t244;

    // 0x18124a6b3: sub rdi, rdx
    rdi = t245;

    // 0x18124a6b6: imul rdi, r10
    rdi = v18292;

    // 0x18124a6ba: add rdi, rax
    rdi = t246;

    // 0x18124a6ce: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3227;

    // 0x18124a6d5: mov rax, rdi
    rax = v18325;

    // 0x18124a6db: mov rbx, rax
    rbx = v18329;

    // 0x18124a6de: mov r14, rdx
    r14 = v18330;

    // 0x18124a6ef: add r14, rax
    r14 = v18340;

    // 0x18124a6f2: mov r11, qword ptr [rbp - 0x38]
    r11 = v16804;

    // 0x18124a712: mov rax, r11
    rax = v18354;

    // 0x18124a718: mov r10, rax
    r10 = v18368;

    // 0x18124a71b: mov rcx, rdx
    rcx = v18369;

    // 0x18124a71e: add rcx, rsi
    rcx = v18360;

    // 0x18124a721: add r10, rbx
    r10 = v18334;

    // 0x18124a73f: mov rax, rdi
    rax = v18325;

    // 0x18124a745: mov rdi, rax
    rdi = v18411;

    // 0x18124a748: mov rbx, rdx
    rbx = v18412;

    // 0x18124a74b: add rbx, rsi
    rbx = v18403;

    // 0x18124a74e: add rdi, qword ptr [rbp - 0x1d8]
    rdi = v3094;

    // 0x18124a774: mov rax, r11
    rax = v18354;

    // 0x18124a77a: mov r11, rdx
    r11 = v18455;

    // 0x18124a77d: add r11, rsi
    r11 = v18446;

    // 0x18124a780: add rax, rdi
    rax = v18428;

    // 0x18124a786: mov rdx, qword ptr [rbp - 0x30]
    rdx = v17029;

    // 0x18124a791: add rdx, r11
    rdx = v18487;

    // 0x18124a794: add rax, r10
    rax = v18385;

    // 0x18124a7a8: mov r11, qword ptr [rbp - 0x350]
    r11 = v4629;

    // 0x18124a7f6: mov rsi, r11
    rsi = v18611;

    // 0x18124a7f9: xor rsi, rax
    rsi = v18618;

    // 0x18124a800: mov rcx, rsi
    rcx = v18629;

    // 0x18124a807: mov rdx, rsi
    rdx = v18629;

    // 0x18124a822: mov rdi, r11
    rdi = v18611;

    // 0x18124a825: xor rdi, rsi
    rdi = v18669;

    // 0x18124a82c: mov rcx, rdi
    rcx = v18680;

    // 0x18124a833: mov rax, rdi
    rax = v18680;

    // 0x18124a851: mov r8, r11
    r8 = v18611;

    // 0x18124a854: xor r8, rdi
    r8 = v18727;

    // 0x18124a85b: mov rcx, r8
    rcx = v18738;

    // 0x18124a862: mov rsi, r8
    rsi = v18738;

    // 0x18124a88d: xor r11, rdx
    r11 = v18794;

    // 0x18124a894: mov rcx, r11
    rcx = v18803;

    // 0x18124a89b: mov rdi, r11
    rdi = v18803;

    // 0x18124a8b2: or rcx, r9
    rcx = v18769;

    // 0x18124a8cc: or rax, rcx
    rax = v18841;

    // 0x18124a8d2: mov rdx, qword ptr [rbp - 0x310]
    rdx = v7181;

    // 0x18124a8e2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7400;

    // 0x18124a8f7: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7583;

    // 0x18124a91e: mov rdi, rdx
    rdi = v18951;

    // 0x18124a921: mov r10, rdx
    r10 = v18951;

    // 0x18124a924: xor rdi, rsi
    rdi = v18960;

    // 0x18124a92b: mov rcx, rdi
    rcx = v18973;

    // 0x18124a932: mov rdx, rdi
    rdx = v18973;

    // 0x18124a94d: mov rdi, r10
    rdi = v18964;

    // 0x18124a950: xor rdi, rsi
    rdi = v19013;

    // 0x18124a957: mov rcx, rdi
    rcx = v19024;

    // 0x18124a95e: mov r8, rdi
    r8 = v19024;

    // 0x18124a989: mov r8, r10
    r8 = v18964;

    // 0x18124a98c: xor r8, rdi
    r8 = v19080;

    // 0x18124a993: mov rcx, r8
    rcx = v19091;

    // 0x18124a99a: mov r9, r8
    r9 = v19091;

    // 0x18124a9c5: xor r10, r8
    r10 = v19147;

    // 0x18124a9cc: mov rcx, r10
    rcx = v19156;

    // 0x18124a9d3: mov r9, r10
    r9 = v19156;

    // 0x18124a9dd: or rdi, rsi
    rdi = v19073;

    // 0x18124a9f7: or rcx, rdi
    rcx = v19185;

    // 0x18124aa20: mov rbx, qword ptr [rbp - 0x308]
    rbx = v9021;

    // 0x18124aa4f: mov r8, rbx
    r8 = v19311;

    // 0x18124aa52: xor r8, rdi
    r8 = v19318;

    // 0x18124aa59: mov rcx, r8
    rcx = v19329;

    // 0x18124aa60: mov rsi, r8
    rsi = v19329;

    // 0x18124aa74: mov r10, rbx
    r10 = v19311;

    // 0x18124aa77: xor r10, r9
    r10 = v19358;

    // 0x18124aa7e: mov rcx, r10
    rcx = v19369;

    // 0x18124aa85: mov r11, r10
    r11 = v19369;

    // 0x18124aab7: mov r9, rbx
    r9 = v19311;

    // 0x18124aaba: xor r9, rdi
    r9 = v19436;

    // 0x18124aac1: mov rcx, r9
    rcx = v19447;

    // 0x18124aac8: mov r10, r9
    r10 = v19447;

    // 0x18124aae9: or rdi, r8
    rdi = v19429;

    // 0x18124aaf6: xor rbx, r8
    rbx = v19510;

    // 0x18124aafd: mov rcx, rbx
    rcx = v19519;

    // 0x18124ab04: mov r9, rbx
    r9 = v19519;

    // 0x18124ab29: or rcx, rdi
    rcx = v19503;

    // 0x18124ab2f: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v4294;

    // 0x18124ab6c: mov r8, r11
    r8 = v19662;

    // 0x18124ab6f: xor r8, rax
    r8 = v19669;

    // 0x18124ab76: mov rcx, r8
    rcx = v19680;

    // 0x18124ab7d: mov rdi, r8
    rdi = v19680;

    // 0x18124ab91: mov r10, r11
    r10 = v19662;

    // 0x18124ab94: xor r10, r9
    r10 = v19709;

    // 0x18124ab9b: mov rcx, r10
    rcx = v19720;

    // 0x18124aba2: mov rsi, r10
    rsi = v19720;

    // 0x18124abd4: mov r9, r11
    r9 = v19662;

    // 0x18124abd7: xor r9, rdi
    r9 = v19787;

    // 0x18124abde: mov rcx, r9
    rcx = v19798;

    // 0x18124abe5: mov r10, r9
    r10 = v19798;

    // 0x18124ac06: or rdi, r8
    rdi = v19780;

    // 0x18124ac13: xor r11, r8
    r11 = v19861;

    // 0x18124ac1a: mov rcx, r11
    rcx = v19870;

    // 0x18124ac21: mov r9, r11
    r9 = v19870;

    // 0x18124ac47: or rcx, rdi
    rcx = v19854;

    // 0x18124ac4d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v11165;

    // 0x18124ac5d: mov rsi, qword ptr [rbp - 0x2f0]
    rsi = v11312;

    // 0x18124ac7b: mov rdi, rsi
    rdi = v19989;

    // 0x18124ac7e: xor rdi, r9
    rdi = v19991;

    // 0x18124ac85: mov rcx, rdi
    rcx = v20002;

    // 0x18124ac8c: mov r8, rdi
    r8 = v20002;

    // 0x18124aca3: mov r11, rsi
    r11 = v19989;

    // 0x18124aca6: xor r11, r10
    r11 = v20038;

    // 0x18124acad: mov rcx, r11
    rcx = v20049;

    // 0x18124acb4: mov rdi, r11
    rdi = v20049;

    // 0x18124acd6: mov r10, rsi
    r10 = v19989;

    // 0x18124acd9: xor r10, r9
    r10 = v20100;

    // 0x18124ace0: mov rcx, r10
    rcx = v20111;

    // 0x18124ace7: mov r11, r10
    r11 = v20111;

    // 0x18124ad15: or r8, rcx
    r8 = v20142;

    // 0x18124ad22: xor rsi, r9
    rsi = v20183;

    // 0x18124ad29: mov rcx, rsi
    rcx = v20192;

    // 0x18124ad30: mov r10, rsi
    r10 = v20192;

    // 0x18124ad58: or rcx, r8
    rcx = v20176;

    // 0x18124ad5f: mov rbx, rsi
    rbx = v20276;

    // 0x18124ad69: mov rcx, qword ptr [rbp - 0x140]
    rcx = v10816;

    // 0x18124ad79: mov rsi, qword ptr [rbp - 0x138]
    rsi = v10958;

    // 0x18124ad97: mov r9, rsi
    r9 = v20331;

    // 0x18124ad9a: xor r9, r8
    r9 = v20333;

    // 0x18124ada1: mov rcx, r9
    rcx = v20344;

    // 0x18124ada8: mov rdi, r9
    rdi = v20344;

    // 0x18124adbf: mov r11, rsi
    r11 = v20331;

    // 0x18124adc2: xor r11, r10
    r11 = v20380;

    // 0x18124adc9: mov rcx, r11
    rcx = v20391;

    // 0x18124add0: mov r9, r11
    r9 = v20391;

    // 0x18124adf2: mov r10, rsi
    r10 = v20331;

    // 0x18124adf5: xor r10, r8
    r10 = v20442;

    // 0x18124adfc: mov rcx, r10
    rcx = v20453;

    // 0x18124ae03: mov r11, r10
    r11 = v20453;

    // 0x18124ae0a: shr r11, cl
    r11 = v20468;

    // 0x18124ae31: or r8, rcx
    r8 = v20484;

    // 0x18124ae3e: xor rsi, r9
    rsi = v20525;

    // 0x18124ae45: mov rcx, rsi
    rcx = v20534;

    // 0x18124ae4c: mov r10, rsi
    r10 = v20534;

    // 0x18124ae74: or rcx, r8
    rcx = v20518;

    // 0x18124ae7a: mov r14, rdx
    r14 = v20618;

    // 0x18124ae84: mov rcx, qword ptr [rbp - 0x338]
    rcx = v7867;

    // 0x18124ae94: mov rdx, qword ptr [rbp - 0x330]
    rdx = v8056;

    // 0x18124aeb0: mov r8, rdx
    r8 = v20673;

    // 0x18124aeb3: xor r8, rdi
    r8 = v20675;

    // 0x18124aeba: mov rcx, r8
    rcx = v20686;

    // 0x18124aec1: mov rsi, r8
    rsi = v20686;

    // 0x18124aed5: mov r10, rdx
    r10 = v20673;

    // 0x18124aed8: xor r10, r9
    r10 = v20715;

    // 0x18124aedf: mov rcx, r10
    rcx = v20726;

    // 0x18124aee6: mov r11, r10
    r11 = v20726;

    // 0x18124af18: mov r9, rdx
    r9 = v20673;

    // 0x18124af1b: xor r9, rdi
    r9 = v20793;

    // 0x18124af22: mov rcx, r9
    rcx = v20804;

    // 0x18124af29: mov r10, r9
    r10 = v20804;

    // 0x18124af4a: or rdi, r8
    rdi = v20786;

    // 0x18124af4d: xor rdx, rax
    rdx = v19669;

    // 0x18124af54: mov rcx, rdx
    rcx = v20874;

    // 0x18124af5b: mov r8, rdx
    r8 = v20874;

    // 0x18124af86: or rcx, rdi
    rcx = v20860;

    // 0x18124af8c: mov rbx, rdx
    rbx = v20960;

    // 0x18124afb7: mov r8, rdx
    r8 = v21015;

    // 0x18124afba: xor r8, rdi
    r8 = v21017;

    // 0x18124afc1: mov rcx, r8
    rcx = v21028;

    // 0x18124afc8: mov rsi, r8
    rsi = v21028;

    // 0x18124afdc: mov r10, rdx
    r10 = v21015;

    // 0x18124afdf: xor r10, r9
    r10 = v21057;

    // 0x18124afe6: mov rcx, r10
    rcx = v21068;

    // 0x18124afed: mov r11, r10
    r11 = v21068;

    // 0x18124b01f: mov r9, rdx
    r9 = v21015;

    // 0x18124b022: xor r9, rdi
    r9 = v21135;

    // 0x18124b029: mov rcx, r9
    rcx = v21146;

    // 0x18124b030: mov r10, r9
    r10 = v21146;

    // 0x18124b051: or rdi, r8
    rdi = v21128;

    // 0x18124b05e: xor rdx, r8
    rdx = v21209;

    // 0x18124b065: mov rcx, rdx
    rcx = v21218;

    // 0x18124b06c: mov r9, rdx
    r9 = v21218;

    // 0x18124b094: or rcx, rdi
    rcx = v21202;

    // 0x18124b0a1: mov rcx, qword ptr [rbp - 0x378]
    rcx = v6961;

    // 0x18124b0b1: mov rsi, qword ptr [rbp - 0x370]
    rsi = v7115;

    // 0x18124b0cf: mov r10, rsi
    r10 = v21348;

    // 0x18124b0d2: xor r10, r9
    r10 = v21350;

    // 0x18124b0d9: mov rcx, r10
    rcx = v21361;

    // 0x18124b0e0: mov r8, r10
    r8 = v21361;

    // 0x18124b0f4: mov rbx, rsi
    rbx = v21348;

    // 0x18124b0f7: xor rbx, r11
    rbx = v21390;

    // 0x18124b0fe: mov rcx, rbx
    rcx = v21401;

    // 0x18124b105: mov rdi, rbx
    rdi = v21401;

    // 0x18124b137: mov r10, rsi
    r10 = v21348;

    // 0x18124b13a: xor r10, r8
    r10 = v21468;

    // 0x18124b141: mov rcx, r10
    rcx = v21479;

    // 0x18124b148: mov r11, r10
    r11 = v21479;

    // 0x18124b169: or r8, r9
    r8 = v21461;

    // 0x18124b176: xor rsi, r9
    rsi = v21542;

    // 0x18124b17d: mov rcx, rsi
    rcx = v21551;

    // 0x18124b184: mov r10, rsi
    r10 = v21551;

    // 0x18124b1b1: or rcx, r8
    rcx = v21535;

    // 0x18124b1bc: mov rax, qword ptr [rbp - 0x168]
    rax = v10464;

    // 0x18124b1cc: mov rcx, qword ptr [rbp - 0x160]
    rcx = v10607;

    // 0x18124b1ea: mov r8, rax
    r8 = v21702;

    // 0x18124b1ed: xor r8, rdi
    r8 = v21704;

    // 0x18124b1f4: mov rcx, r8
    rcx = v21715;

    // 0x18124b1fb: mov rdx, r8
    rdx = v21715;

    // 0x18124b21d: mov r8, rax
    r8 = v21702;

    // 0x18124b220: xor r8, rsi
    r8 = v21764;

    // 0x18124b227: mov rcx, r8
    rcx = v21775;

    // 0x18124b22e: mov rdi, r8
    rdi = v21775;

    // 0x18124b24c: mov r9, rax
    r9 = v21702;

    // 0x18124b24f: xor r9, r8
    r9 = v21822;

    // 0x18124b256: mov rcx, r9
    rcx = v21833;

    // 0x18124b25d: mov rsi, r9
    rsi = v21833;

    // 0x18124b288: xor rax, rdi
    rax = v21889;

    // 0x18124b28f: mov rcx, rax
    rcx = v21898;

    // 0x18124b296: mov r8, rax
    r8 = v21898;

    // 0x18124b2ad: or rcx, r10
    rcx = v21864;

    // 0x18124b2c9: or rax, rcx
    rax = v21936;

    // 0x18124b2d4: mov rax, qword ptr [rbp - 0x1c0]
    rax = v8217;

    // 0x18124b2e4: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v8367;

    // 0x18124b2ff: mov rdi, rax
    rdi = v22035;

    // 0x18124b302: xor rdi, rsi
    rdi = v22037;

    // 0x18124b309: mov rcx, rdi
    rcx = v22048;

    // 0x18124b310: mov rdx, rdi
    rdx = v22048;

    // 0x18124b321: mov r8, qword ptr [rbp - 0x158]
    r8 = v12349;

    // 0x18124b328: mov r9, qword ptr [rbp - 0x68]
    r9 = v12386;

    // 0x18124b341: mov r8, rax
    r8 = v22035;

    // 0x18124b344: xor r8, rsi
    r8 = v22105;

    // 0x18124b34b: mov rcx, r8
    rcx = v22116;

    // 0x18124b352: mov rdi, r8
    rdi = v22116;

    // 0x18124b370: mov r9, rax
    r9 = v22035;

    // 0x18124b373: xor r9, r8
    r9 = v22163;

    // 0x18124b37a: mov rcx, r9
    rcx = v22174;

    // 0x18124b381: mov rsi, r9
    rsi = v22174;

    // 0x18124b3ac: xor rax, rdi
    rax = v22230;

    // 0x18124b3b3: mov rcx, rax
    rcx = v22239;

    // 0x18124b3ba: mov r8, rax
    r8 = v22239;

    // 0x18124b3c1: shr r8, cl
    r8 = v22254;

    // 0x18124b3d1: or rcx, r10
    rcx = v22205;

    // 0x18124b3f0: or rax, rcx
    rax = v22277;

    // 0x18124b40d: mov r10, qword ptr [rbp - 0x200]
    r10 = v3957;

    // 0x18124b414: mov rdi, r10
    rdi = v22354;

    // 0x18124b417: xor rdi, rsi
    rdi = v22352;

    // 0x18124b41e: mov rcx, rdi
    rcx = v22365;

    // 0x18124b425: mov rax, rdi
    rax = v22365;

    // 0x18124b43c: mov r9, r10
    r9 = v22354;

    // 0x18124b43f: xor r9, r8
    r9 = v22401;

    // 0x18124b446: mov rcx, r9
    rcx = v22412;

    // 0x18124b44d: mov rdi, r9
    rdi = v22412;

    // 0x18124b46f: mov r8, r10
    r8 = v22354;

    // 0x18124b472: xor r8, rsi
    r8 = v22463;

    // 0x18124b479: mov rcx, r8
    rcx = v22474;

    // 0x18124b480: mov r9, r8
    r9 = v22474;

    // 0x18124b4ae: or rsi, rcx
    rsi = v22505;

    // 0x18124b4bb: mov r9, r10
    r9 = v22354;

    // 0x18124b4be: xor r9, rdi
    r9 = v22546;

    // 0x18124b4c5: mov rcx, r9
    rcx = v22557;

    // 0x18124b4cc: mov r8, r9
    r8 = v22557;

    // 0x18124b4ed: or rax, rsi
    rax = v22539;

    // 0x18124b52b: mov r9, rdx
    r9 = v22689;

    // 0x18124b52e: xor r9, r8
    r9 = v22691;

    // 0x18124b535: mov rcx, r9
    rcx = v22702;

    // 0x18124b53c: mov rdi, r9
    rdi = v22702;

    // 0x18124b550: mov r11, rdx
    r11 = v22689;

    // 0x18124b553: xor r11, r10
    r11 = v22731;

    // 0x18124b55a: mov rcx, r11
    rcx = v22742;

    // 0x18124b561: mov rsi, r11
    rsi = v22742;

    // 0x18124b593: mov r9, rdx
    r9 = v22689;

    // 0x18124b596: xor r9, rdi
    r9 = v22809;

    // 0x18124b59d: mov rcx, r9
    rcx = v22820;

    // 0x18124b5a4: mov r10, r9
    r10 = v22820;

    // 0x18124b5c5: or rdi, r8
    rdi = v22802;

    // 0x18124b5d2: xor rdx, r8
    rdx = v22883;

    // 0x18124b5d9: mov rcx, rdx
    rcx = v22892;

    // 0x18124b5e0: mov r9, rdx
    r9 = v22892;

    // 0x18124b601: or rcx, rdi
    rcx = v22876;

    // 0x18124b624: mov r10, qword ptr [rbp - 0x88]
    r10 = v9167;

    // 0x18124b62b: mov rdi, r10
    rdi = v22988;

    // 0x18124b62e: xor rdi, rsi
    rdi = v22986;

    // 0x18124b635: mov rcx, rdi
    rcx = v22999;

    // 0x18124b63c: mov rax, rdi
    rax = v22999;

    // 0x18124b653: mov r9, r10
    r9 = v22988;

    // 0x18124b656: xor r9, r8
    r9 = v23035;

    // 0x18124b65d: mov rcx, r9
    rcx = v23046;

    // 0x18124b664: mov rdi, r9
    rdi = v23046;

    // 0x18124b686: mov r8, r10
    r8 = v22988;

    // 0x18124b689: xor r8, rsi
    r8 = v23097;

    // 0x18124b690: mov rcx, r8
    rcx = v23108;

    // 0x18124b697: mov r9, r8
    r9 = v23108;

    // 0x18124b6c5: or rsi, rcx
    rsi = v23139;

    // 0x18124b6d2: mov r9, r10
    r9 = v22988;

    // 0x18124b6d5: xor r9, rdi
    r9 = v23180;

    // 0x18124b6dc: mov rcx, r9
    rcx = v23191;

    // 0x18124b6e3: mov r8, r9
    r8 = v23191;

    // 0x18124b704: or rax, rsi
    rax = v23173;

    // 0x18124b71b: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v10151;

    // 0x18124b72b: mov rdx, qword ptr [rbp - 0x198]
    rdx = v10294;

    // 0x18124b747: mov r8, rdx
    r8 = v23323;

    // 0x18124b74a: xor r8, rdi
    r8 = v23325;

    // 0x18124b751: mov rcx, r8
    rcx = v23336;

    // 0x18124b758: mov rsi, r8
    rsi = v23336;

    // 0x18124b76c: mov r10, rdx
    r10 = v23323;

    // 0x18124b76f: xor r10, r9
    r10 = v23365;

    // 0x18124b776: mov rcx, r10
    rcx = v23376;

    // 0x18124b77d: mov rbx, r10
    rbx = v23376;

    // 0x18124b7af: mov r9, rdx
    r9 = v23323;

    // 0x18124b7b2: xor r9, rdi
    r9 = v23443;

    // 0x18124b7b9: mov rcx, r9
    rcx = v23454;

    // 0x18124b7c0: mov r10, r9
    r10 = v23454;

    // 0x18124b7e1: or rdi, r8
    rdi = v23436;

    // 0x18124b7ee: xor rdx, r8
    rdx = v23517;

    // 0x18124b7f5: mov rcx, rdx
    rcx = v23526;

    // 0x18124b7fc: mov r9, rdx
    r9 = v23526;

    // 0x18124b820: or rcx, rdi
    rcx = v23510;

    // 0x18124b839: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v5742;

    // 0x18124b840: mov rsi, r9
    rsi = v23616;

    // 0x18124b843: xor rsi, rdx
    rsi = v23614;

    // 0x18124b84a: mov rcx, rsi
    rcx = v23627;

    // 0x18124b851: mov rax, rsi
    rax = v23627;

    // 0x18124b868: mov r8, r9
    r8 = v23616;

    // 0x18124b86b: xor r8, rdi
    r8 = v23663;

    // 0x18124b872: mov rcx, r8
    rcx = v23674;

    // 0x18124b879: mov rsi, r8
    rsi = v23674;

    // 0x18124b89b: mov rdi, r9
    rdi = v23616;

    // 0x18124b89e: xor rdi, rdx
    rdi = v23725;

    // 0x18124b8a5: mov rcx, rdi
    rcx = v23736;

    // 0x18124b8ac: mov r8, rdi
    r8 = v23736;

    // 0x18124b8da: or rdx, rcx
    rdx = v23767;

    // 0x18124b8e7: mov r8, r9
    r8 = v23616;

    // 0x18124b8ea: xor r8, rsi
    r8 = v23808;

    // 0x18124b8f1: mov rcx, r8
    rcx = v23819;

    // 0x18124b8f8: mov rdi, r8
    rdi = v23819;

    // 0x18124b919: or rax, rdx
    rax = v23801;

    // 0x18124b945: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v16700;

    // 0x18124b94c: sub rax, rdx
    rax = t247;

    // 0x18124b94f: imul rax, qword ptr [rbp - 0x28]
    rax = v23931;

    // 0x18124b954: add rax, rdx
    rax = t248;

    // 0x18124b961: mov rdx, qword ptr [rbp - 0x270]
    rdx = v3107;

    // 0x18124b96c: sub rdx, rax
    rdx = t249;

    // 0x18124b96f: mov r14, qword ptr [rbp - 0x98]
    r14 = v12705;

    // 0x18124b97a: sub rcx, rax
    rcx = t249;

    // 0x18124b97d: sub rcx, r14
    rcx = v23973;

    // 0x18124b980: imul rcx, qword ptr [rbp - 0x10]
    rcx = t250;

    // 0x18124b985: sub rdx, r14
    rdx = v23959;

    // 0x18124b988: sub rdx, rcx
    rdx = t251;

    // 0x18124b98b: imul rdx, qword ptr [rbp - 0x190]
    rdx = v24001;

    // 0x18124b993: add r14, rax
    r14 = v23943;

    // 0x18124b996: add r14, rcx
    r14 = t252;

    // 0x18124b999: add r14, rdx
    r14 = t253;

    // 0x18124b9d4: mov rdi, r8
    rdi = v24086;

    // 0x18124b9d7: xor rdi, r9
    rdi = v24088;

    // 0x18124b9de: mov rcx, rdi
    rcx = v24099;

    // 0x18124b9e5: mov rbx, rdi
    rbx = v24099;

    // 0x18124b9f9: mov rdx, r8
    rdx = v24086;

    // 0x18124b9fc: xor rdx, rsi
    rdx = v24128;

    // 0x18124ba03: mov rcx, rdx
    rcx = v24139;

    // 0x18124ba0a: mov rax, rdx
    rax = v24139;

    // 0x18124ba3c: mov rdi, r8
    rdi = v24086;

    // 0x18124ba3f: xor rdi, rsi
    rdi = v24206;

    // 0x18124ba46: mov rcx, rdi
    rcx = v24217;

    // 0x18124ba4d: mov r9, rdi
    r9 = v24217;

    // 0x18124ba6e: or rsi, rdx
    rsi = v24199;

    // 0x18124ba7b: xor r8, rdx
    r8 = v24280;

    // 0x18124ba82: mov rcx, r8
    rcx = v24289;

    // 0x18124ba89: mov rdi, r8
    rdi = v24289;

    // 0x18124bab4: mov rcx, r12
    rcx = v24039;

    // 0x18124babe: or rax, rsi
    rax = v24273;

    // 0x18124bac4: mov rax, qword ptr [rbp - 0xf8]
    rax = v7400;

    // 0x18124bad1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7583;

    // 0x18124baed: mov rsi, r8
    rsi = v24416;

    // 0x18124baf0: xor rsi, r10
    rsi = v24418;

    // 0x18124baf7: mov rcx, rsi
    rcx = v24429;

    // 0x18124bafe: mov rax, rsi
    rax = v24429;

    // 0x18124bb12: mov rdx, r8
    rdx = v24416;

    // 0x18124bb15: xor rdx, r9
    rdx = v24458;

    // 0x18124bb1c: mov rcx, rdx
    rcx = v24469;

    // 0x18124bb23: mov rdi, rdx
    rdi = v24469;

    // 0x18124bb55: mov rsi, r8
    rsi = v24416;

    // 0x18124bb58: xor rsi, rax
    rsi = v24536;

    // 0x18124bb5f: mov rcx, rsi
    rcx = v24547;

    // 0x18124bb66: mov r9, rsi
    r9 = v24547;

    // 0x18124bb87: or rax, rdx
    rax = v24529;

    // 0x18124bb94: xor r8, rdx
    r8 = v24610;

    // 0x18124bb9b: mov rcx, r8
    rcx = v24619;

    // 0x18124bba2: mov rsi, r8
    rsi = v24619;

    // 0x18124bbc7: or rcx, rax
    rcx = v24603;

    // 0x18124bbdf: mov r8, r13
    r8 = v19268;

    // 0x18124bbe2: xor r8, rdi
    r8 = v24716;

    // 0x18124bbe9: mov rcx, r8
    rcx = v24727;

    // 0x18124bbf0: mov rsi, r8
    rsi = v24727;

    // 0x18124bc04: mov r10, r13
    r10 = v19268;

    // 0x18124bc07: xor r10, r9
    r10 = v24756;

    // 0x18124bc0e: mov rcx, r10
    rcx = v24767;

    // 0x18124bc15: mov rdx, r10
    rdx = v24767;

    // 0x18124bc47: mov r8, r13
    r8 = v19268;

    // 0x18124bc4a: xor r8, rsi
    r8 = v24834;

    // 0x18124bc51: mov rcx, r8
    rcx = v24845;

    // 0x18124bc58: mov r9, r8
    r9 = v24845;

    // 0x18124bc5f: shr r9, cl
    r9 = v24860;

    // 0x18124bc79: or rsi, rdi
    rsi = v24827;

    // 0x18124bc86: xor r13, rdi
    r13 = v24908;

    // 0x18124bc8d: mov rcx, r13
    rcx = v24917;

    // 0x18124bc94: mov r8, r13
    r8 = v24917;

    // 0x18124bcb7: or rcx, rsi
    rcx = v24901;

    // 0x18124bcea: mov r8, rdx
    r8 = v25043;

    // 0x18124bced: xor r8, rdi
    r8 = v25045;

    // 0x18124bcf4: mov rcx, r8
    rcx = v25056;

    // 0x18124bcfb: mov rsi, r8
    rsi = v25056;

    // 0x18124bd18: mov r8, rdx
    r8 = v25043;

    // 0x18124bd1b: xor r8, rdi
    r8 = v25104;

    // 0x18124bd22: mov rcx, r8
    rcx = v25115;

    // 0x18124bd29: mov rbx, r8
    rbx = v25115;

    // 0x18124bd54: mov rdi, rdx
    rdi = v25043;

    // 0x18124bd57: xor rdi, rsi
    rdi = v25171;

    // 0x18124bd5e: mov rcx, rdi
    rcx = v25182;

    // 0x18124bd65: mov r8, rdi
    r8 = v25182;

    // 0x18124bd90: xor rdx, rdi
    rdx = v25238;

    // 0x18124bd97: mov rcx, rdx
    rcx = v25247;

    // 0x18124bd9e: mov r8, rdx
    r8 = v25247;

    // 0x18124bda8: or rsi, r15
    rsi = v25164;

    // 0x18124bdc4: or rcx, rsi
    rcx = v25276;

    // 0x18124bdd6: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v20276;

    // 0x18124bdf0: and rax, rcx
    rax = v25374;

    // 0x18124bdf3: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v20618;

    // 0x18124be0d: and rax, rcx
    rax = v25407;

    // 0x18124be10: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v20960;

    // 0x18124be2a: and rax, rcx
    rax = v25440;

    // 0x18124be42: mov rcx, r15
    rcx = v25475;

    // 0x18124be7f: mov rdx, qword ptr [rbp - 0x200]
    rdx = v22622;

    // 0x18124be9c: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v22957;

    // 0x18124beb6: and rax, rdx
    rax = v25648;

    // 0x18124beb9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v23256;

    // 0x18124bed3: and rax, rdx
    rax = v25681;

    // 0x18124befc: and r15, r12
    r15 = v25486;

    // 0x18124bf0b: mov rcx, r8
    rcx = v25772;

    // 0x18124bf11: mov r9, rcx
    r9 = v25776;

    // 0x18124bf14: mov rsi, rcx
    rsi = v25776;

    // 0x18124bf32: and r9, r12
    r9 = v25714;

    // 0x18124bf40: and r10, r12
    r10 = v25714;

    // 0x18124bf5f: mov r12, qword ptr [rbp - 0x380]
    r12 = v2673;

    // 0x18124bf66: mov r13, qword ptr [rbp - 0x178]
    r13 = v15311;

    // 0x18124bf71: mov rdi, qword ptr [rbp - 0x60]
    rdi = v17150;

    // 0x18124bf7a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v17131;

    // 0x18124bf86: mov rdi, qword ptr [rbp - 0x180]
    rdi = v17276;

    // 0x18124bf92: mov rdi, qword ptr [rbp - 0x188]
    rdi = v17367;

    // 0x18124bf9e: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v17519;

    // 0x18124bfad: mov rdi, qword ptr [rbp - 0x208]
    rdi = v17669;

    // 0x18124bfbc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v17894;

    // 0x18124bfc8: mov rdi, qword ptr [rbp - 0x210]
    rdi = v17913;

    // 0x18124bfd7: mov rdi, qword ptr [rbp - 0x78]
    rdi = v17866;

    // 0x18124bfe3: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v18004;

    // 0x18124bff2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v18192;

    // 0x18124c001: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v18304;

    // 0x18124c010: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v18523;

    // 0x18124c01f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v18504;

    // 0x18124c06c: mov rax, rcx
    rax = v25795;

    // 0x18124c072: mov r9, rax
    r9 = v26181;

    // 0x18124c07f: mov r15, qword ptr [rbp - 0x38]
    r15 = v16804;

    // 0x18124c083: mov r11, r15
    r11 = v26208;

    // 0x18124c086: imul r11, r10
    r11 = v26164;

    // 0x18124c08a: imul r15, rcx
    r15 = v25795;

    // 0x18124c098: mov rbx, r11
    rbx = v26212;

    // 0x18124c0ad: mov rax, r15
    rax = v26216;

    // 0x18124c0b3: mov r8, rax
    r8 = v26236;

    // 0x18124c0b6: mov rdi, rdx
    rdi = v26237;

    // 0x18124c0dd: mov rax, rcx
    rax = v25795;

    // 0x18124c0e3: mov rcx, rax
    rcx = v26287;

    // 0x18124c0f0: add rcx, qword ptr [rbp - 0x388]
    rcx = v26292;

    // 0x18124c0f7: adc r10, qword ptr [rbp - 0x390]
    r10 = v26306;

    // 0x18124c11a: mov rax, r15
    rax = v26216;

    // 0x18124c120: mov rsi, rdx
    rsi = v26345;

    // 0x18124c12f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17029;

    // 0x18124c133: imul rsi, rcx
    rsi = t254;

    // 0x18124c137: mul rcx
    rax = t255;
    rdx = t256;

    // 0x18124c13a: add rdx, rsi
    rdx = t257;

    // 0x18124c13d: add rax, r8
    rax = t258;

    // 0x18124c140: adc rdx, rdi
    rdx = t259;

    // 0x18124c164: mov r8, qword ptr [rbp - 0x28]
    r8 = v11847;

    // 0x18124c168: imul rcx, r8
    rcx = v26442;

    // 0x18124c179: mov r9, qword ptr [rbp - 0xb8]
    r9 = v12877;

    // 0x18124c180: imul rax, r9
    rax = v26458;

    // 0x18124c187: mov rcx, rax
    rcx = v26472;

    // 0x18124c18d: mov rdx, rcx
    rdx = v26482;

    // 0x18124c190: mov rdi, qword ptr [rbp - 0x278]
    rdi = v2805;

    // 0x18124c1a7: mov r10, qword ptr [rbp - 0x70]
    r10 = v13259;

    // 0x18124c1af: sub rcx, rsi
    rcx = v26482;

    // 0x18124c1c2: add rax, rsi
    rax = v26536;

    // 0x18124c1d2: mov r11, qword ptr [rbp - 0x90]
    r11 = v14710;

    // 0x18124c1d9: imul rdx, r11
    rdx = t260;

    // 0x18124c1dd: add rcx, rdx
    rcx = t261;

    // 0x18124c20b: imul rcx, r8
    rcx = v26616;

    // 0x18124c220: imul rdx, r8
    rdx = v26630;

    // 0x18124c239: sub rdx, rax
    rdx = v26632;

    // 0x18124c249: imul rsi, r9
    rsi = v26660;

    // 0x18124c261: sub rdx, rdi
    rdx = v26672;

    // 0x18124c271: imul r8, r11
    r8 = t262;

    // 0x18124c275: sub rdx, r8
    rdx = t263;

    // 0x18124c282: add r9, rdx
    r9 = t264;

    // 0x18124c285: imul r9, qword ptr [rbp - 0x20]
    r9 = v26726;

    // 0x18124c28a: sub rdx, r9
    rdx = t265;

    // 0x18124c297: add r10, rdx
    r10 = t266;

    // 0x18124c2a2: add rax, rcx
    rax = v26622;

    // 0x18124c2a8: add rax, rdi
    rax = v26768;

    // 0x18124c2ab: add rax, r8
    rax = t267;

    // 0x18124c2ae: add rax, r9
    rax = t268;

    // 0x18124c2b1: add rax, r10
    rax = v26792;

    // 0x18124c2be: add rcx, rax
    rcx = t269;

    // 0x18124c2c1: add rcx, r13
    rcx = t270;

    // 0x18124c2cb: pop rbp
    rbp = v2057;

    // 0x1803f15e8: mov rsp, r12
    rsp = v25921;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = t271;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v25962;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v25975;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v25988;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v26001;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v26014;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v26027;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v26040;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v26053;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v26066;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v26079;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v24029;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t272;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v26859;

    // 0x180019c53: mov rbp, rdx
    rbp = v26869;

    // 0x180019c56: mov rsi, rcx
    rsi = v26867;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v22081;

    // 0x180019c6b: mov rdi, r9
    rdi = v26881;

    // 0x180019c6e: imul rdi, rdx
    rdi = t273;

    // 0x180019c72: mov r8, rdi
    r8 = v27048;

    // 0x180019c75: shr r8, 0x20
    r8 = t274;

    // 0x180019c79: mov rcx, rdi
    rcx = v27048;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t275;

    // 0x180019c80: shr r8, cl
    r8 = t276;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = t172;

    // 0x180019c90: mov rax, qword ptr [r15 + 0x10]
    rax = t277;

    // 0x180019c94: mov rcx, rax
    rcx = v27087;

    // 0x180019c97: sub rcx, r12
    rcx = t278;

    // 0x180019ca3: xor rdi, r8
    rdi = t279;

    // 0x180019ca6: imul rdi, rdx
    rdi = t280;

    // 0x180019caa: xor rdi, r9
    rdi = t281;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = t282;

    // 0x180019cb5: mov rcx, r12
    rcx = v27085;

    // 0x180019cb8: sub rcx, r13
    rcx = t283;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = t284;

    // 0x180019cc4: sub rax, r13
    rax = t285;

    // 0x180019cd1: imul rcx, rdi
    rcx = t286;

    // 0x180019cdf: xor r15, rcx
    r15 = t287;

    // 0x180019ce7: mov rbp, rax
    rbp = v27162;

    // 0x180019cea: mov ecx, r15d
    rcx = t288;

    // 0x180019ced: shr rbp, cl
    rbp = t289;

    // 0x180019cfa: imul rcx, rdi
    rcx = t290;

    // 0x180019d08: xor rdx, rcx
    rdx = t291;

    // 0x180019d0b: mov rcx, rdx
    rcx = v27216;

    // 0x180019d0e: xor rcx, rbp
    rcx = t292;

    // 0x180019d11: add rbp, rax
    rbp = t293;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t294;

    // 0x180019d23: cmova rbp, rdx
    rbp = t295;

    // 0x180019d31: imul rax, rdi
    rax = t296;

    // 0x180019d44: xor rcx, r9
    rcx = t297;

    // 0x180019d47: xor rcx, rax
    rcx = t298;

    // 0x180019d54: imul rax, rdi
    rax = t299;

    // 0x180019d5f: sub r8, rax
    r8 = t300;

    // 0x180019d62: mov rdx, rbp
    rdx = v27269;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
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
    *(uint8_t*)0x7fff001fee7f = t308;
    *(uint8_t*)0x7fff001fee7e = t309;
    *(uint8_t*)0x7fff001fee7d = t310;
    *(uint8_t*)0x7fff001fee7c = t311;
    *(uint8_t*)0x7fff001fee7b = t312;
    *(uint8_t*)0x7fff001fee7a = t313;
    *(uint8_t*)0x7fff001fee79 = t314;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001feebf = t322;
    *(uint8_t*)0x7fff001feebe = t323;
    *(uint8_t*)0x7fff001feebd = t324;
    *(uint8_t*)0x7fff001feebc = t325;
    *(uint8_t*)0x7fff001feebb = t326;
    *(uint8_t*)0x7fff001feeba = t327;
    *(uint8_t*)0x7fff001feeb9 = t328;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t329;
    *(uint8_t*)0x7fff001feec6 = t330;
    *(uint8_t*)0x7fff001feec5 = t331;
    *(uint8_t*)0x7fff001feec4 = t332;
    *(uint8_t*)0x7fff001feec3 = t333;
    *(uint8_t*)0x7fff001feec2 = t334;
    *(uint8_t*)0x7fff001feec1 = t335;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t336;
    *(uint8_t*)0x7fff001feee6 = t337;
    *(uint8_t*)0x7fff001feee5 = t338;
    *(uint8_t*)0x7fff001feee4 = t339;
    *(uint8_t*)0x7fff001feee3 = t340;
    *(uint8_t*)0x7fff001feee2 = t341;
    *(uint8_t*)0x7fff001feee1 = t342;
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
    *(uint8_t*)0x7fff001feeff = t343;
    *(uint8_t*)0x7fff001feefe = t344;
    *(uint8_t*)0x7fff001feefd = t345;
    *(uint8_t*)0x7fff001feefc = t346;
    *(uint8_t*)0x7fff001feefb = t347;
    *(uint8_t*)0x7fff001feefa = t348;
    *(uint8_t*)0x7fff001feef9 = t349;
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
    *(uint8_t*)0x7fff001fef0f = t350;
    *(uint8_t*)0x7fff001fef0e = t351;
    *(uint8_t*)0x7fff001fef0d = t352;
    *(uint8_t*)0x7fff001fef0c = t353;
    *(uint8_t*)0x7fff001fef0b = t354;
    *(uint8_t*)0x7fff001fef0a = t355;
    *(uint8_t*)0x7fff001fef09 = t356;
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
    *(uint8_t*)0x7fff001fef37 = t357;
    *(uint8_t*)0x7fff001fef36 = t358;
    *(uint8_t*)0x7fff001fef35 = t359;
    *(uint8_t*)0x7fff001fef34 = t360;
    *(uint8_t*)0x7fff001fef33 = t361;
    *(uint8_t*)0x7fff001fef32 = t362;
    *(uint8_t*)0x7fff001fef31 = t363;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef7f = t371;
    *(uint8_t*)0x7fff001fef7e = t372;
    *(uint8_t*)0x7fff001fef7d = t373;
    *(uint8_t*)0x7fff001fef7c = t374;
    *(uint8_t*)0x7fff001fef7b = t375;
    *(uint8_t*)0x7fff001fef7a = t376;
    *(uint8_t*)0x7fff001fef79 = t377;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t378;
    *(uint8_t*)0x7fff001fefbe = t379;
    *(uint8_t*)0x7fff001fefbd = t380;
    *(uint8_t*)0x7fff001fefbc = t381;
    *(uint8_t*)0x7fff001fefbb = t382;
    *(uint8_t*)0x7fff001fefba = t383;
    *(uint8_t*)0x7fff001fefb9 = t384;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803af4b3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813cb3f7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813cb408: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181247a0e: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181247a1e: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v2792;

    // 0x181247a29: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x4c;
    *(uint8_t*)0x7fff001febbe = 0x99;
    *(uint8_t*)0x7fff001febbd = 0x79;
    *(uint8_t*)0x7fff001febbc = 0x3a;
    *(uint8_t*)0x7fff001febbb = 0x90;
    *(uint8_t*)0x7fff001febba = 0x4;
    *(uint8_t*)0x7fff001febb9 = 0xe9;
    *(uint64_t*)0x7fff001febb8 = v2805;

    // 0x181247a35: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v2818;

    // 0x181247a65: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xad6cfe2b32c9f325;

    // 0x181247a6c: mov qword ptr [rbp - 0x368], rsi
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v2861;

    // 0x181247a7f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xad6cfe2b32c9f326;

    // 0x181247aab: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = t385;
    *(uint8_t*)0x7fff001feade = t386;
    *(uint8_t*)0x7fff001feadd = t387;
    *(uint8_t*)0x7fff001feadc = t388;
    *(uint8_t*)0x7fff001feadb = t389;
    *(uint8_t*)0x7fff001feada = t390;
    *(uint8_t*)0x7fff001fead9 = t391;
    *(uint64_t*)0x7fff001fead8 = v2925;

    // 0x181247ac7: mov qword ptr [rbp - 0x398], rdx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x1;
    *(uint8_t*)0x7fff001fea9b = 0x7f;
    *(uint8_t*)0x7fff001fea9a = 0xff;
    *(uint8_t*)0x7fff001fea99 = 0xb6;
    *(uint64_t*)0x7fff001fea98 = v2962;

    // 0x181247ad3: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t392;
    *(uint8_t*)0x7fff001fecae = t393;
    *(uint8_t*)0x7fff001fecad = t394;
    *(uint8_t*)0x7fff001fecac = t395;
    *(uint8_t*)0x7fff001fecab = t396;
    *(uint8_t*)0x7fff001fecaa = t397;
    *(uint8_t*)0x7fff001feca9 = t398;
    *(uint64_t*)0x7fff001feca8 = v2975;

    // 0x181247ae2: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t399;
    *(uint8_t*)0x7fff001feca6 = t400;
    *(uint8_t*)0x7fff001feca5 = t401;
    *(uint8_t*)0x7fff001feca4 = t402;
    *(uint8_t*)0x7fff001feca3 = t403;
    *(uint8_t*)0x7fff001feca2 = t404;
    *(uint8_t*)0x7fff001feca1 = t405;
    *(uint64_t*)0x7fff001feca0 = v2988;

    // 0x181247af1: mov qword ptr [rbp - 0x208], rdx
    *(uint64_t*)0x7fff001fec28 = v3001;

    // 0x181247b00: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t406;
    *(uint8_t*)0x7fff001fec96 = t407;
    *(uint8_t*)0x7fff001fec95 = t408;
    *(uint8_t*)0x7fff001fec94 = t409;
    *(uint8_t*)0x7fff001fec93 = t410;
    *(uint8_t*)0x7fff001fec92 = t411;
    *(uint8_t*)0x7fff001fec91 = t412;
    *(uint64_t*)0x7fff001fec90 = v3014;

    // 0x181247b0f: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t413;
    *(uint8_t*)0x7fff001fec26 = t414;
    *(uint8_t*)0x7fff001fec25 = t415;
    *(uint8_t*)0x7fff001fec24 = t416;
    *(uint8_t*)0x7fff001fec23 = t417;
    *(uint8_t*)0x7fff001fec22 = t418;
    *(uint8_t*)0x7fff001fec21 = t419;
    *(uint64_t*)0x7fff001fec20 = v3027;

    // 0x181247b1e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t420;
    *(uint8_t*)0x7fff001fedbe = t421;
    *(uint8_t*)0x7fff001fedbd = t422;
    *(uint8_t*)0x7fff001fedbc = t423;
    *(uint8_t*)0x7fff001fedbb = t424;
    *(uint8_t*)0x7fff001fedba = t425;
    *(uint8_t*)0x7fff001fedb9 = t426;
    *(uint64_t*)0x7fff001fedb8 = v3040;

    // 0x181247b2a: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3053;

    // 0x181247b41: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t427;
    *(uint8_t*)0x7fff001fed4e = t428;
    *(uint8_t*)0x7fff001fed4d = t429;
    *(uint8_t*)0x7fff001fed4c = t430;
    *(uint8_t*)0x7fff001fed4b = t431;
    *(uint8_t*)0x7fff001fed4a = t432;
    *(uint8_t*)0x7fff001fed49 = t433;
    *(uint64_t*)0x7fff001fed48 = v3068;

    // 0x181247b50: mov qword ptr [rbp - 0x1e0], rdx
    *(uint64_t*)0x7fff001fec50 = v3081;

    // 0x181247b5f: mov qword ptr [rbp - 0x1d8], rdx
    *(uint64_t*)0x7fff001fec58 = v3094;

    // 0x181247b6e: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v3107;

    // 0x181247b7d: mov qword ptr [rbp - 0x390], rdx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v3120;

    // 0x181247b8c: mov qword ptr [rbp - 0x388], rdx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v3133;

    // 0x181247b9b: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3146;

    // 0x181247bdb: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v2952;

    // 0x181247c21: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3192;

    // 0x181247c2f: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x2dc25a54f9eb5b3;

    // 0x181247c32: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x181247c42: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x2dc25a54f9eb5b4;

    // 0x181247c48: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v2833;

    // 0x181247c52: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v3324;

    // 0x181247cc8: mov edx, edi
    *(bytes<0>*)<sym> = t434;

    // 0x181247cca: and edx, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x181247ccc: lea eax, [r8 + 0x10]
    *(bytes<0>*)<sym> = t436;

    // 0x181247cd0: and eax, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x181247cd5: mov qword ptr [rbp - 0x360], r8
    *(uint8_t*)0x7fff001fead7 = t438;
    *(uint8_t*)0x7fff001fead6 = t439;
    *(uint8_t*)0x7fff001fead5 = t440;
    *(uint8_t*)0x7fff001fead4 = t441;
    *(uint8_t*)0x7fff001fead3 = t442;
    *(uint8_t*)0x7fff001fead2 = t443;
    *(uint8_t*)0x7fff001fead1 = t444;
    *(uint64_t*)0x7fff001fead0 = v3066;

    // 0x181247ce0: mov edi, esi
    *(bytes<0>*)<sym> = t445;

    // 0x181247ce2: and edi, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x181247ce4: cmp eax, edx
    *(bytes<0>*)<sym> = t447;

    // 0x181247ce6: adc esi, 0
    *(bytes<0>*)<sym> = t448;

    // 0x181247ce9: and ecx, esi
    *(bytes<0>*)<sym> = t449;

    // 0x181247cf9: cmp ecx, edi
    *(bytes<0>*)<sym> = t450;

    // 0x181247d0c: movzx eax, dx
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x181247d16: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t453;
    *(uint8_t*)0x7fff001fed9e = t454;
    *(uint8_t*)0x7fff001fed9d = t455;
    *(uint8_t*)0x7fff001fed9c = t456;
    *(uint8_t*)0x7fff001fed9b = t457;
    *(uint8_t*)0x7fff001fed9a = t458;
    *(uint8_t*)0x7fff001fed99 = t459;
    *(uint64_t*)0x7fff001fed98 = v3589;

    // 0x181247d31: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t460;
    *(uint8_t*)0x7fff001fee1e = t461;
    *(uint8_t*)0x7fff001fee1d = t462;
    *(uint8_t*)0x7fff001fee1c = t463;
    *(uint8_t*)0x7fff001fee1b = t464;
    *(uint8_t*)0x7fff001fee1a = t465;
    *(uint8_t*)0x7fff001fee19 = t466;
    *(uint64_t*)0x7fff001fee18 = v3613;

    // 0x181247d63: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247d6d: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247d9c: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247da5: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247daf: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247de2: mov qword ptr [rbp - 0x380], r12
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x7f;
    *(uint8_t*)0x7fff001feab4 = 0xff;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x1f;
    *(uint8_t*)0x7fff001feab1 = 0xee;
    *(uint64_t*)0x7fff001feab0 = v2673;

    // 0x181247df3: mov qword ptr [rbp - 0x200], rax
    *(uint64_t*)0x7fff001fec30 = v3957;

    // 0x181247e00: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3395;

    // 0x181247e0f: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3227;

    // 0x181247e19: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247e23: mov dword ptr [rbp - 0xd8], edi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x181247e29: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247e3e: mov dword ptr [rbp - 0x178], r8d
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x181247e68: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247e7a: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247e7f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247e96: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x181247ecb: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v4294;

    // 0x181247ef5: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247f00: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x181247f03: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247f17: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x181247f42: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247f4b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247f56: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247f6d: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x181247f8f: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v4629;

    // 0x181247fb5: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x181247fbe: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4275;

    // 0x181247fda: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247fe4: mov byte ptr [rbp - 6], dil
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x181247fe8: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181247ffc: mov dword ptr [rbp - 0xc8], r9d
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x18124801f: mov dword ptr [rbp - 0xf8], r8d
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x181248034: mov dword ptr [rbp - 0xf0], r8d
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x181248042: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248048: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248056: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124806f: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1812480f1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812480f7: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v5159;

    // 0x181248101: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x181248114: mov qword ptr [rbp - 0x1f0], r8
    *(uint64_t*)0x7fff001fec40 = v5033;

    // 0x181248140: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5082;

    // 0x181248150: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248156: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v5279;

    // 0x181248161: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1812481a3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812481a9: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v5380;

    // 0x1812481b3: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1812481ec: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812481f3: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248223: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124822c: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248236: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248285: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint64_t*)0x7fff001fec38 = v5742;

    // 0x181248296: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5764;

    // 0x1812482aa: mov dword ptr [rbp - 0x118], r8d
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1812482b1: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812482b8: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812482cf: mov dword ptr [rbp - 0x110], r14d
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1812482f5: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248302: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248308: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124831f: mov dword ptr [rbp - 0x24c], eax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x18124837a: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248386: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812483cc: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812483d3: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812483de: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248434: mov dword ptr [rbp - 0x1b8], ecx
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x181248440: mov dword ptr [rbp - 0x1c8], ecx
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x181248454: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v6089;

    // 0x181248462: mov dword ptr [rbp - 0x1c0], eax
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x181248471: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124847a: mov dword ptr [rbp - 0x260], edi
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x181248480: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248495: mov dword ptr [rbp - 0x25c], ebx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x1812484b5: mov dword ptr [rbp - 0x88], edi
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1812484c7: mov dword ptr [rbp - 0x80], edi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1812484d4: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812484df: cmp al, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812484e8: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248502: mov dword ptr [rbp - 0x258], eax
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x18124852f: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248537: mov qword ptr [rbp - 0x1d0], rdx
    *(uint64_t*)0x7fff001fec60 = v6903;

    // 0x18124853e: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248558: mov qword ptr [rbp - 0x378], r8
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v6961;

    // 0x181248580: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124858e: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248599: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812485b7: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v7115;

    // 0x1812485f1: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v7181;

    // 0x181248612: mov dword ptr [rbp - 0x170], eax
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x181248621: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x181248630: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v6238;

    // 0x181248637: mov dword ptr [rbp - 0x168], eax
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x181248654: mov dword ptr [rbp - 0x158], eax
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x181248666: mov byte ptr [rbp - 0x58], al
    *(uint8_t*)0x7fff001fedd8 = 0x0;

    // 0x181248669: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124866e: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248685: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7400;

    // 0x1812486ad: mov dword ptr [rbp - 0x160], eax
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1812486bf: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1812486cc: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812486dd: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812486e4: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812486f9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7583;

    // 0x18124874f: mov qword ptr [rbp - 0x1b0], rdi
    *(uint64_t*)0x7fff001fec80 = v7680;

    // 0x181248760: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v7707;

    // 0x181248773: mov qword ptr [rbp - 0x1a8], r11
    *(uint64_t*)0x7fff001fec88 = v7737;

    // 0x18124878f: mov qword ptr [rbp - 0x120], r15
    *(uint64_t*)0x7fff001fed10 = v7775;

    // 0x1812487a4: mov qword ptr [rbp - 0x340], r9
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v7804;

    // 0x1812487ab: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812487b2: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812487c7: mov qword ptr [rbp - 0x338], rdi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v7867;

    // 0x1812487f0: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v7920;

    // 0x181248802: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v7947;

    // 0x181248810: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248820: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248826: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124883b: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v8056;

    // 0x181248888: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v8148;

    // 0x18124888f: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248894: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812488b2: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8217;

    // 0x1812488dd: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812488e3: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812488ed: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248908: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8367;

    // 0x181248981: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v8454;

    // 0x181248993: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248999: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v8549;

    // 0x1812489a5: mov dword ptr [rbp - 0x248], edx
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x1;
    *(uint32_t*)0x7fff001febe8 = 0x1;

    // 0x1812489eb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812489f1: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v8664;

    // 0x1812489fb: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x181248a2f: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248a36: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248a68: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248a6f: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248a7b: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248aca: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v9021;

    // 0x181248ae8: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248af3: mov dword ptr [rbp - 0x240], r9d
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x181248afa: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248b14: mov dword ptr [rbp - 0x238], r15d
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x181248b23: mov dword ptr [rbp - 0x254], r15d
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x181248b2d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v9167;

    // 0x181248b51: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v9209;

    // 0x181248b58: cmp r13b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248b5f: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248b6d: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248b8c: mov dword ptr [rbp - 0x230], eax
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x181248b95: mov dword ptr [rbp - 0x250], eax
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x181248be6: mov dword ptr [rbp - 0x244], r9d
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x181248bed: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248bf4: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248c15: mov dword ptr [rbp - 0x23c], r9d
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x181248c36: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248c3c: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248c4a: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248c64: mov dword ptr [rbp - 0x234], eax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x181248cc1: mov dword ptr [rbp - 0x48], r8d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x181248cc5: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248ccc: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248ceb: mov dword ptr [rbp - 0x268], r9d
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x181248d07: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248d19: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248d1e: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248d36: mov dword ptr [rbp - 0x264], eax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x181248d6d: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248d78: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v10082;

    // 0x181248d7f: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248db3: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10151;

    // 0x181248dd2: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248ddc: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248dea: test r10b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248e0f: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10294;

    // 0x181248e58: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248e63: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10397;

    // 0x181248e6a: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248e98: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10464;

    // 0x181248eb7: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248ec1: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248ece: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248ef3: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v10607;

    // 0x181248f61: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10744;

    // 0x181248f68: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248f6f: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248f94: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10816;

    // 0x181248fb6: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248fc8: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248fcd: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181248fe6: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10958;

    // 0x18124904f: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11093;

    // 0x181249056: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124905d: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181249082: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11165;

    // 0x18124909e: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812490b0: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812490b5: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812490d9: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v11312;

    // 0x181249150: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181249156: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v11472;

    // 0x181249163: mov dword ptr [rbp - 0x22c], edi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint32_t*)0x7fff001fec04 = 0x1;

    // 0x1812491a6: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812491ac: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v11578;

    // 0x1812491ba: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v11591;

    // 0x1812491fb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181249201: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v11688;

    // 0x18124920f: mov dword ptr [rbp - 0x224], edi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint32_t*)0x7fff001fec0c = 0x1;

    // 0x181249254: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124925a: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v11789;

    // 0x181249269: mov dword ptr [rbp - 0x228], ecx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x1;
    *(uint32_t*)0x7fff001fec08 = 0x1;

    // 0x181249284: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11847;

    // 0x1812492dd: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = t467;
    *(uint8_t*)0x7fff001feb8e = t468;
    *(uint8_t*)0x7fff001feb8d = t469;
    *(uint8_t*)0x7fff001feb8c = t470;
    *(uint8_t*)0x7fff001feb8b = t471;
    *(uint8_t*)0x7fff001feb8a = t472;
    *(uint8_t*)0x7fff001feb89 = t473;
    *(uint64_t*)0x7fff001feb88 = v11942;

    // 0x1812493b8: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = 0x92;
    *(uint8_t*)0x7fff001fec46 = 0xff;
    *(uint8_t*)0x7fff001fec45 = 0xdc;
    *(uint8_t*)0x7fff001fec44 = 0x73;
    *(uint8_t*)0x7fff001fec43 = 0x63;
    *(uint8_t*)0x7fff001fec42 = 0xed;
    *(uint8_t*)0x7fff001fec41 = 0x7;
    *(uint64_t*)0x7fff001fec40 = v12209;

    // 0x181249429: mov qword ptr [rbp - 0x2a0], rbx
    *(uint8_t*)0x7fff001feb97 = t474;
    *(uint8_t*)0x7fff001feb96 = t475;
    *(uint8_t*)0x7fff001feb95 = t476;
    *(uint8_t*)0x7fff001feb94 = t477;
    *(uint8_t*)0x7fff001feb93 = t478;
    *(uint8_t*)0x7fff001feb92 = t479;
    *(uint8_t*)0x7fff001feb91 = t480;
    *(uint64_t*)0x7fff001feb90 = v12334;

    // 0x181249434: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x5;
    *(uint64_t*)0x7fff001fecd8 = v12349;

    // 0x181249448: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x50;
    *(uint8_t*)0x7fff001feb6e = 0x17;
    *(uint8_t*)0x7fff001feb6d = 0x6f;
    *(uint8_t*)0x7fff001feb6c = 0xf0;
    *(uint8_t*)0x7fff001feb6b = 0xf5;
    *(uint8_t*)0x7fff001feb6a = 0xe9;
    *(uint8_t*)0x7fff001feb69 = 0xb;
    *(uint64_t*)0x7fff001feb68 = v12366;

    // 0x18124945c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12386;

    // 0x18124947f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x25b46a592e17905;

    // 0x181249486: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1812494c5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x91c830ea6141525f;

    // 0x1812494cf: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v12517;

    // 0x181249514: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd99885212d063ba0;

    // 0x18124951e: mov dword ptr [rbp - 0x220], esi
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x181249569: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12705;

    // 0x1812495f3: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v12771;

    // 0x1812495fd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12877;

    // 0x18124960b: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0xa1;
    *(uint8_t*)0x7fff001feb9e = 0x66;
    *(uint8_t*)0x7fff001feb9d = 0x26;
    *(uint8_t*)0x7fff001feb9c = 0xaf;
    *(uint8_t*)0x7fff001feb9b = 0xf7;
    *(uint8_t*)0x7fff001feb9a = 0xf7;
    *(uint8_t*)0x7fff001feb99 = 0xd0;
    *(uint64_t*)0x7fff001feb98 = v12890;

    // 0x181249624: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0xe1;
    *(uint8_t*)0x7fff001feb76 = 0x28;
    *(uint8_t*)0x7fff001feb75 = 0x4b;
    *(uint8_t*)0x7fff001feb74 = 0xb3;
    *(uint8_t*)0x7fff001feb73 = 0x8a;
    *(uint8_t*)0x7fff001feb72 = 0xb1;
    *(uint8_t*)0x7fff001feb71 = 0x8b;
    *(uint64_t*)0x7fff001feb70 = v12923;

    // 0x181249631: mov dword ptr [rbp - 0x218], esi
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x181249675: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0xb8;
    *(uint8_t*)0x7fff001feb7e = 0xa8;
    *(uint8_t*)0x7fff001feb7d = 0x33;
    *(uint8_t*)0x7fff001feb7c = 0x50;
    *(uint8_t*)0x7fff001feb7b = 0x6f;
    *(uint8_t*)0x7fff001feb7a = 0x45;
    *(uint8_t*)0x7fff001feb79 = 0xcf;
    *(uint64_t*)0x7fff001feb78 = v13019;

    // 0x181249682: mov dword ptr [rbp - 0x21c], edx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x1812496ce: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x8e;
    *(uint8_t*)0x7fff001feb86 = 0x79;
    *(uint8_t*)0x7fff001feb85 = 0x61;
    *(uint8_t*)0x7fff001feb84 = 0x4e;
    *(uint8_t*)0x7fff001feb83 = 0xc2;
    *(uint8_t*)0x7fff001feb82 = 0x12;
    *(uint8_t*)0x7fff001feb81 = 0x3d;
    *(uint64_t*)0x7fff001feb80 = v13131;

    // 0x1812496db: mov dword ptr [rbp - 0x214], esi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x181249710: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x92;
    *(uint8_t*)0x7fff001fedb6 = 0xc7;
    *(uint8_t*)0x7fff001fedb5 = 0x78;
    *(uint8_t*)0x7fff001fedb4 = 0x30;
    *(uint8_t*)0x7fff001fedb3 = 0xd2;
    *(uint8_t*)0x7fff001fedb2 = 0x3a;
    *(uint8_t*)0x7fff001fedb1 = 0xe3;
    *(uint64_t*)0x7fff001fedb0 = v13211;

    // 0x18124972f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13259;

    // 0x181249737: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v13277;

    // 0x181249742: mov eax, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x181249744: shr eax, 0x16
    *(bytes<0>*)<sym> = t482;

    // 0x181249747: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = t483;
    *(uint8_t*)0x7fff001fedf6 = t484;
    *(uint8_t*)0x7fff001fedf5 = t485;
    *(uint8_t*)0x7fff001fedf4 = t486;
    *(uint32_t*)0x7fff001fedf4 = v13297;

    // 0x18124974a: imul edi, dword ptr [rbp - 0xe8], 0x6ce7896d
    *(bytes<0>*)<sym> = t487;

    // 0x181249756: shr eax, 0x16
    *(bytes<0>*)<sym> = t488;

    // 0x181249759: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = t489;
    *(uint8_t*)0x7fff001fed32 = t490;
    *(uint8_t*)0x7fff001fed31 = t491;
    *(uint32_t*)0x7fff001fed30 = v13319;

    // 0x18124975f: mov r10d, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x181249762: shr r10d, 0xb
    *(bytes<0>*)<sym> = t492;

    // 0x181249766: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t493;
    *(uint8_t*)0x7fff001fee1e = t494;
    *(uint8_t*)0x7fff001fee1d = t495;
    *(uint8_t*)0x7fff001fee1c = t496;
    *(uint8_t*)0x7fff001fee1b = t497;
    *(uint8_t*)0x7fff001fee1a = t498;
    *(uint8_t*)0x7fff001fee19 = t499;
    *(uint64_t*)0x7fff001fee18 = v13338;

    // 0x181249772: and esi, eax
    *(bytes<0>*)<sym> = t500;

    // 0x181249774: mov dword ptr [rbp - 0x44], esi
    *(uint8_t*)0x7fff001fedef = t501;
    *(uint8_t*)0x7fff001fedee = t502;
    *(uint8_t*)0x7fff001feded = t503;
    *(uint8_t*)0x7fff001fedec = t504;
    *(uint32_t*)0x7fff001fedec = v13360;

    // 0x181249777: neg r10d
    *(bytes<0>*)<sym> = t505;

    // 0x18124977a: mov edx, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x18124977c: and edx, eax
    *(bytes<0>*)<sym> = t506;

    // 0x18124977e: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = t507;
    *(uint8_t*)0x7fff001fedf2 = t508;
    *(uint8_t*)0x7fff001fedf1 = t509;
    *(uint8_t*)0x7fff001fedf0 = t510;
    *(uint32_t*)0x7fff001fedf0 = v13387;

    // 0x181249781: mov eax, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x181249783: neg eax
    *(bytes<0>*)<sym> = t511;

    // 0x181249788: test eax, 0x7ff
    *(bytes<0>*)<sym> = t512;

    // 0x181249794: sub r8d, r13d
    *(bytes<0>*)<sym> = t513;

    // 0x18124979b: test r8d, 0x7ff
    *(bytes<0>*)<sym> = t514;

    // 0x1812497a9: and esi, r13d
    *(bytes<0>*)<sym> = t515;

    // 0x1812497ac: or esi, eax
    *(bytes<0>*)<sym> = t516;

    // 0x1812497b1: sub r12d, edi
    *(bytes<0>*)<sym> = t517;

    // 0x1812497b9: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = t518;
    *(uint8_t*)0x7fff001febb6 = t519;
    *(uint8_t*)0x7fff001febb5 = t520;
    *(uint8_t*)0x7fff001febb4 = t521;
    *(uint8_t*)0x7fff001febb3 = t522;
    *(uint8_t*)0x7fff001febb2 = t523;
    *(uint8_t*)0x7fff001febb1 = t524;
    *(uint64_t*)0x7fff001febb0 = v13313;

    // 0x1812497c0: neg eax
    *(bytes<0>*)<sym> = t517;

    // 0x1812497c7: and eax, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x1812497cc: and edx, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x1812497d0: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812497e4: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812497f4: shr ecx, 0xb
    *(bytes<0>*)<sym> = t527;

    // 0x1812497f7: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = t528;
    *(uint8_t*)0x7fff001febae = t529;
    *(uint8_t*)0x7fff001febad = t530;
    *(uint8_t*)0x7fff001febac = t531;
    *(uint8_t*)0x7fff001febab = t532;
    *(uint8_t*)0x7fff001febaa = t533;
    *(uint8_t*)0x7fff001feba9 = t534;
    *(uint64_t*)0x7fff001feba8 = v13584;

    // 0x181249801: test eax, eax
    *(bytes<0>*)<sym> = v13519;

    // 0x181249807: lea r11d, [rcx + r14]
    *(bytes<0>*)<sym> = t535;

    // 0x18124980e: neg r9d
    *(bytes<0>*)<sym> = t536;

    // 0x181249816: and r9d, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x18124981b: sub eax, r11d
    *(bytes<0>*)<sym> = t536;

    // 0x181249820: and eax, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x181249824: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124982e: sub r12d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t539;

    // 0x181249835: and r15d, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x18124983a: cmp dx, r15w
    *(bytes<0>*)<sym> = t541;

    // 0x181249841: add r8d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x181249846: test r8d, 0x7ff
    *(bytes<0>*)<sym> = t543;

    // 0x181249850: sub r10d, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x181249853: sub r10d, r13d
    *(bytes<0>*)<sym> = t545;

    // 0x181249860: and edx, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x181249862: add r10d, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x18124986d: and ecx, edi
    *(bytes<0>*)<sym> = t548;

    // 0x181249871: cmp ax, cx
    *(bytes<0>*)<sym> = t549;

    // 0x181249878: or edi, edx
    *(bytes<0>*)<sym> = t550;

    // 0x18124987e: test r9d, r9d
    *(bytes<0>*)<sym> = v13634;

    // 0x181249887: and edx, r14d
    *(bytes<0>*)<sym> = t551;

    // 0x18124988a: or edx, eax
    *(bytes<0>*)<sym> = t552;

    // 0x181249893: add r14d, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t553;

    // 0x181249897: add esi, r14d
    *(bytes<0>*)<sym> = t554;

    // 0x18124989a: add esi, edx
    *(bytes<0>*)<sym> = t555;

    // 0x1812498a3: sub r8d, esi
    *(bytes<0>*)<sym> = t556;

    // 0x1812498a9: add r8d, edi
    *(bytes<0>*)<sym> = t557;

    // 0x1812498ac: add r12d, 0x7f8
    *(bytes<0>*)<sym> = t558;

    // 0x1812498b8: and r12d, esi
    *(bytes<0>*)<sym> = t559;

    // 0x1812498bd: cmp r15w, r12w
    *(bytes<0>*)<sym> = t560;

    // 0x1812498c4: lea edx, [rax + r10]
    *(bytes<0>*)<sym> = t561;

    // 0x1812498c8: dec edx
    *(bytes<0>*)<sym> = t562;

    // 0x1812498ca: and edx, esi
    *(bytes<0>*)<sym> = t563;

    // 0x1812498cc: cmp cx, dx
    *(bytes<0>*)<sym> = t564;

    // 0x1812498d4: movzx eax, al
    *(bytes<0>*)<sym> = t565;
    *(bytes<0>*)<sym> = t566;

    // 0x1812498d7: lea ecx, [rax + r8]
    *(bytes<0>*)<sym> = t567;

    // 0x1812498db: dec ecx
    *(bytes<0>*)<sym> = t568;

    // 0x1812498dd: shr ecx, 9
    *(bytes<0>*)<sym> = t569;

    // 0x1812498e0: and ecx, 1
    *(bytes<0>*)<sym> = t570;

    // 0x1812498f5: lea eax, [r12 + r9]
    *(bytes<0>*)<sym> = t571;

    // 0x1812498f9: and eax, esi
    *(bytes<0>*)<sym> = t572;

    // 0x1812498fd: cmp word ptr [rbp - 0x40], ax
    *(bytes<0>*)<sym> = t573;

    // 0x18124990b: add eax, edx
    *(bytes<0>*)<sym> = t574;

    // 0x181249911: add edi, eax
    *(bytes<0>*)<sym> = t575;

    // 0x18124991b: and eax, esi
    *(bytes<0>*)<sym> = t576;

    // 0x181249924: cmp word ptr [rbp - 0x44], ax
    *(bytes<0>*)<sym> = t577;

    // 0x18124992e: test r13d, 0x7ff
    *(bytes<0>*)<sym> = t578;

    // 0x181249938: and eax, edx
    *(bytes<0>*)<sym> = t579;

    // 0x18124993a: or eax, esi
    *(bytes<0>*)<sym> = t580;

    // 0x18124993c: lea esi, [r12 + r9]
    *(bytes<0>*)<sym> = t571;

    // 0x181249940: add esi, 8
    *(bytes<0>*)<sym> = t581;

    // 0x181249943: and esi, edi
    *(bytes<0>*)<sym> = t582;

    // 0x181249945: mov dword ptr [rbp - 0x44], esi
    *(uint8_t*)0x7fff001fedef = t583;
    *(uint8_t*)0x7fff001fedee = t584;
    *(uint8_t*)0x7fff001feded = t585;
    *(uint8_t*)0x7fff001fedec = t586;
    *(uint32_t*)0x7fff001fedec = v14183;

    // 0x18124994a: cmp si, 8
    *(bytes<0>*)<sym> = t587;

    // 0x181249951: add r11d, edx
    *(bytes<0>*)<sym> = t588;

    // 0x181249954: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t589;
    *(uint8_t*)0x7fff001fee1e = t590;
    *(uint8_t*)0x7fff001fee1d = t591;
    *(uint8_t*)0x7fff001fee1c = t592;
    *(uint8_t*)0x7fff001fee1b = t593;
    *(uint8_t*)0x7fff001fee1a = t594;
    *(uint8_t*)0x7fff001fee19 = t595;
    *(uint64_t*)0x7fff001fee18 = v14216;

    // 0x181249958: test r11d, 0x7ff
    *(bytes<0>*)<sym> = t596;

    // 0x181249968: and esi, edx
    *(bytes<0>*)<sym> = t597;

    // 0x18124996a: add esi, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x18124996d: add esi, eax
    *(bytes<0>*)<sym> = t599;

    // 0x18124996f: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = t600;
    *(uint8_t*)0x7fff001fedf2 = t601;
    *(uint8_t*)0x7fff001fedf1 = t602;
    *(uint8_t*)0x7fff001fedf0 = t603;
    *(uint32_t*)0x7fff001fedf0 = v14263;

    // 0x181249974: shr eax, 9
    *(bytes<0>*)<sym> = t604;

    // 0x181249977: and eax, 1
    *(bytes<0>*)<sym> = t605;

    // 0x181249984: shl r10d, 0xb
    *(bytes<0>*)<sym> = t606;

    // 0x181249988: or r10d, r15d
    *(bytes<0>*)<sym> = t607;

    // 0x18124998b: shl r8d, 0x16
    *(bytes<0>*)<sym> = t608;

    // 0x181249994: and r10d, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x181249997: or r10d, r8d
    *(bytes<0>*)<sym> = t610;

    // 0x181249a8d: movzx eax, dl
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x181249a90: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = t613;
    *(uint8_t*)0x7fff001fedf6 = t614;
    *(uint8_t*)0x7fff001fedf5 = t615;
    *(uint8_t*)0x7fff001fedf4 = v14667;
    *(uint32_t*)0x7fff001fedf4 = v14668;

    // 0x181249aa5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xa1;
    *(uint8_t*)0x7fff001fed36 = 0x66;
    *(uint8_t*)0x7fff001fed35 = 0x26;
    *(uint8_t*)0x7fff001fed34 = 0xaf;
    *(uint8_t*)0x7fff001fed33 = 0xf7;
    *(uint8_t*)0x7fff001fed32 = 0xf7;
    *(uint8_t*)0x7fff001fed31 = 0xd0;
    *(uint64_t*)0x7fff001fed30 = v14682;

    // 0x181249ac4: and eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t616;

    // 0x181249ac7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t617;
    *(uint8_t*)0x7fff001feda6 = t618;
    *(uint8_t*)0x7fff001feda5 = t619;
    *(uint8_t*)0x7fff001feda4 = t620;
    *(uint8_t*)0x7fff001feda3 = t621;
    *(uint8_t*)0x7fff001feda2 = t622;
    *(uint8_t*)0x7fff001feda1 = t623;
    *(uint64_t*)0x7fff001feda0 = v14710;

    // 0x181249ba8: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14952;

    // 0x181249bf6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xba5daaeb6c6f3761;

    // 0x181249cc1: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t624;
    *(uint8_t*)0x7fff001fecbe = t625;
    *(uint8_t*)0x7fff001fecbd = t626;
    *(uint8_t*)0x7fff001fecbc = t627;
    *(uint8_t*)0x7fff001fecbb = t628;
    *(uint8_t*)0x7fff001fecba = t629;
    *(uint8_t*)0x7fff001fecb9 = t630;
    *(uint64_t*)0x7fff001fecb8 = v15311;

    // 0x181249d0b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v15269;

    // 0x181249e2b: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v15615;

    // 0x18124a063: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v16303;

    // 0x18124a0ee: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v16611;

    // 0x18124a147: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = v1055;
    *(uint8_t*)0x7fff001fed5e = v1053;
    *(uint8_t*)0x7fff001fed5d = v1051;
    *(uint8_t*)0x7fff001fed5c = v1049;
    *(uint8_t*)0x7fff001fed5b = v1047;
    *(uint8_t*)0x7fff001fed5a = v1045;
    *(uint8_t*)0x7fff001fed59 = v1043;
    *(uint64_t*)0x7fff001fed58 = v16700;

    // 0x18124a1a3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v16804;

    // 0x18124a260: or r10d, r12d
    *(bytes<0>*)<sym> = t631;

    // 0x18124a29f: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t632;
    *(uint8_t*)0x7fff001fee06 = t633;
    *(uint8_t*)0x7fff001fee05 = t634;
    *(uint8_t*)0x7fff001fee04 = t635;
    *(uint8_t*)0x7fff001fee03 = t636;
    *(uint8_t*)0x7fff001fee02 = t637;
    *(uint8_t*)0x7fff001fee01 = t638;
    *(uint64_t*)0x7fff001fee00 = v17029;

    // 0x18124a2b0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t639;
    *(uint8_t*)0x7fff001fed8e = t640;
    *(uint8_t*)0x7fff001fed8d = t641;
    *(uint8_t*)0x7fff001fed8c = t642;
    *(uint8_t*)0x7fff001fed8b = t643;
    *(uint8_t*)0x7fff001fed8a = t644;
    *(uint8_t*)0x7fff001fed89 = t645;
    *(uint64_t*)0x7fff001fed88 = v17131;

    // 0x18124a2ba: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t646;
    *(uint8_t*)0x7fff001fedd6 = t647;
    *(uint8_t*)0x7fff001fedd5 = t648;
    *(uint8_t*)0x7fff001fedd4 = t649;
    *(uint8_t*)0x7fff001fedd3 = t650;
    *(uint8_t*)0x7fff001fedd2 = t651;
    *(uint8_t*)0x7fff001fedd1 = t652;
    *(uint64_t*)0x7fff001fedd0 = v17150;

    // 0x18124a2d5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t653;
    *(uint8_t*)0x7fff001fee26 = t654;
    *(uint8_t*)0x7fff001fee25 = t655;
    *(uint8_t*)0x7fff001fee24 = t656;
    *(uint8_t*)0x7fff001fee23 = t657;
    *(uint8_t*)0x7fff001fee22 = t658;
    *(uint8_t*)0x7fff001fee21 = t659;
    *(uint64_t*)0x7fff001fee20 = v17184;

    // 0x18124a32b: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t660;
    *(uint8_t*)0x7fff001fecb6 = t661;
    *(uint8_t*)0x7fff001fecb5 = t662;
    *(uint8_t*)0x7fff001fecb4 = t663;
    *(uint8_t*)0x7fff001fecb3 = t664;
    *(uint8_t*)0x7fff001fecb2 = t665;
    *(uint8_t*)0x7fff001fecb1 = t666;
    *(uint64_t*)0x7fff001fecb0 = v17276;

    // 0x18124a372: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t667;
    *(uint8_t*)0x7fff001fecae = t668;
    *(uint8_t*)0x7fff001fecad = t669;
    *(uint8_t*)0x7fff001fecac = t670;
    *(uint8_t*)0x7fff001fecab = t671;
    *(uint8_t*)0x7fff001fecaa = t672;
    *(uint8_t*)0x7fff001feca9 = t673;
    *(uint64_t*)0x7fff001feca8 = v17367;

    // 0x18124a3ff: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t674;
    *(uint8_t*)0x7fff001fed56 = t675;
    *(uint8_t*)0x7fff001fed55 = t676;
    *(uint8_t*)0x7fff001fed54 = t677;
    *(uint8_t*)0x7fff001fed53 = t678;
    *(uint8_t*)0x7fff001fed52 = t679;
    *(uint8_t*)0x7fff001fed51 = t680;
    *(uint64_t*)0x7fff001fed50 = v17519;

    // 0x18124a489: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v17669;

    // 0x18124a4ba: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17270;

    // 0x18124a4e1: shl edx, 0xb
    *(bytes<0>*)<sym> = t681;

    // 0x18124a4e4: add edx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t682;

    // 0x18124a4ea: shl esi, 0x16
    *(bytes<0>*)<sym> = t683;

    // 0x18124a4f2: and edx, edi
    *(bytes<0>*)<sym> = t684;

    // 0x18124a4f4: or edx, esi
    *(bytes<0>*)<sym> = t685;

    // 0x18124a51c: movzx edx, dl
    *(bytes<0>*)<sym> = t686;
    *(bytes<0>*)<sym> = t687;

    // 0x18124a52f: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t688;
    *(uint8_t*)0x7fff001fedbe = t689;
    *(uint8_t*)0x7fff001fedbd = t690;
    *(uint8_t*)0x7fff001fedbc = t691;
    *(uint8_t*)0x7fff001fedbb = t692;
    *(uint8_t*)0x7fff001fedba = t693;
    *(uint8_t*)0x7fff001fedb9 = t694;
    *(uint64_t*)0x7fff001fedb8 = v17866;

    // 0x18124a545: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17894;

    // 0x18124a54c: mov qword ptr [rbp - 0x210], rbx
    *(uint8_t*)0x7fff001fec27 = t695;
    *(uint8_t*)0x7fff001fec26 = t696;
    *(uint8_t*)0x7fff001fec25 = t697;
    *(uint8_t*)0x7fff001fec24 = t698;
    *(uint8_t*)0x7fff001fec23 = t699;
    *(uint8_t*)0x7fff001fec22 = t700;
    *(uint8_t*)0x7fff001fec21 = t701;
    *(uint64_t*)0x7fff001fec20 = v17913;

    // 0x18124a56b: movzx edx, dl
    *(bytes<0>*)<sym> = t687;

    // 0x18124a582: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v17658;

    // 0x18124a593: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v18004;

    // 0x18124a647: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t702;
    *(uint8_t*)0x7fff001fed96 = t703;
    *(uint8_t*)0x7fff001fed95 = t704;
    *(uint8_t*)0x7fff001fed94 = t705;
    *(uint8_t*)0x7fff001fed93 = t706;
    *(uint8_t*)0x7fff001fed92 = t707;
    *(uint8_t*)0x7fff001fed91 = t708;
    *(uint64_t*)0x7fff001fed90 = v18192;

    // 0x18124a6bd: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t709;
    *(uint8_t*)0x7fff001fed4e = t710;
    *(uint8_t*)0x7fff001fed4d = t711;
    *(uint8_t*)0x7fff001fed4c = t712;
    *(uint8_t*)0x7fff001fed4b = t713;
    *(uint8_t*)0x7fff001fed4a = t714;
    *(uint8_t*)0x7fff001fed49 = t715;
    *(uint64_t*)0x7fff001fed48 = v18304;

    // 0x18124a797: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18504;

    // 0x18124a7a1: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v18523;

    // 0x18124ad62: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v20276;

    // 0x18124ae7d: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v20618;

    // 0x18124af8f: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v20960;

    // 0x18124b09e: mov dword ptr [rbp - 0x54], esi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x18124b1b9: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x1;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x18124b2d1: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x18124b32c: mov qword ptr [r8 + rcx], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v22081;

    // 0x18124b3fb: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x18124b4f8: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v22622;

    // 0x18124b60c: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v22957;

    // 0x18124b70f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v23256;

    // 0x18124b924: mov dword ptr [rbp - 0x1f8], eax
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x1;

    // 0x18124baba: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x3;
    *(uint8_t*)0x7fff001fee26 = 0xff;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xff;
    *(uint64_t*)0x7fff001fee20 = v24349;

    // 0x18124bef4: cmp qword ptr [rbp - 0x10], rcx
    *(bytes<0>*)<sym> = 0x1;

    // 0x18124bf01: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1;

    // 0x18124bf46: cmp r10, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124bf4f: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124bf5c: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124bf6d: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t716;
    *(uint8_t*)0x7fff001fee46 = t717;
    *(uint8_t*)0x7fff001fee45 = t718;
    *(uint8_t*)0x7fff001fee44 = t719;
    *(uint8_t*)0x7fff001fee43 = t720;
    *(uint8_t*)0x7fff001fee42 = t721;
    *(uint8_t*)0x7fff001fee41 = t722;
    *(uint64_t*)0x7fff001fee40 = v25923;

    // 0x18124bf75: mov qword ptr [r12 + 0x20], rdi
    *(uint8_t*)0x7fff001fee67 = t723;
    *(uint8_t*)0x7fff001fee66 = t724;
    *(uint8_t*)0x7fff001fee65 = t725;
    *(uint8_t*)0x7fff001fee64 = t726;
    *(uint8_t*)0x7fff001fee63 = t727;
    *(uint8_t*)0x7fff001fee62 = t728;
    *(uint8_t*)0x7fff001fee61 = t729;
    *(uint64_t*)0x7fff001fee60 = v25936;

    // 0x18124bf81: mov qword ptr [r12 + 0x18], rdi
    *(uint8_t*)0x7fff001fee5f = t730;
    *(uint8_t*)0x7fff001fee5e = t731;
    *(uint8_t*)0x7fff001fee5d = t732;
    *(uint8_t*)0x7fff001fee5c = t733;
    *(uint8_t*)0x7fff001fee5b = t734;
    *(uint8_t*)0x7fff001fee5a = t735;
    *(uint8_t*)0x7fff001fee59 = t736;
    *(uint64_t*)0x7fff001fee58 = v25949;

    // 0x18124bf8d: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t737;
    *(uint8_t*)0x7fff001fee7e = t738;
    *(uint8_t*)0x7fff001fee7d = t739;
    *(uint8_t*)0x7fff001fee7c = t740;
    *(uint8_t*)0x7fff001fee7b = t741;
    *(uint8_t*)0x7fff001fee7a = t742;
    *(uint8_t*)0x7fff001fee79 = t743;
    *(uint64_t*)0x7fff001fee78 = v25962;

    // 0x18124bf99: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t744;
    *(uint8_t*)0x7fff001feebe = t745;
    *(uint8_t*)0x7fff001feebd = t746;
    *(uint8_t*)0x7fff001feebc = t747;
    *(uint8_t*)0x7fff001feebb = t748;
    *(uint8_t*)0x7fff001feeba = t749;
    *(uint8_t*)0x7fff001feeb9 = t750;
    *(uint64_t*)0x7fff001feeb8 = v25975;

    // 0x18124bfa5: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t751;
    *(uint8_t*)0x7fff001feec6 = t752;
    *(uint8_t*)0x7fff001feec5 = t753;
    *(uint8_t*)0x7fff001feec4 = t754;
    *(uint8_t*)0x7fff001feec3 = t755;
    *(uint8_t*)0x7fff001feec2 = t756;
    *(uint8_t*)0x7fff001feec1 = t757;
    *(uint64_t*)0x7fff001feec0 = v25988;

    // 0x18124bfb4: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v26001;

    // 0x18124bfc0: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v26014;

    // 0x18124bfcf: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t758;
    *(uint8_t*)0x7fff001fef0e = t759;
    *(uint8_t*)0x7fff001fef0d = t760;
    *(uint8_t*)0x7fff001fef0c = t761;
    *(uint8_t*)0x7fff001fef0b = t762;
    *(uint8_t*)0x7fff001fef0a = t763;
    *(uint8_t*)0x7fff001fef09 = t764;
    *(uint64_t*)0x7fff001fef08 = v26027;

    // 0x18124bfdb: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t765;
    *(uint8_t*)0x7fff001fef36 = t766;
    *(uint8_t*)0x7fff001fef35 = t767;
    *(uint8_t*)0x7fff001fef34 = t768;
    *(uint8_t*)0x7fff001fef33 = t769;
    *(uint8_t*)0x7fff001fef32 = t770;
    *(uint8_t*)0x7fff001fef31 = t771;
    *(uint64_t*)0x7fff001fef30 = v26040;

    // 0x18124bfea: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v26053;

    // 0x18124bff9: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t772;
    *(uint8_t*)0x7fff001fef66 = t773;
    *(uint8_t*)0x7fff001fef65 = t774;
    *(uint8_t*)0x7fff001fef64 = t775;
    *(uint8_t*)0x7fff001fef63 = t776;
    *(uint8_t*)0x7fff001fef62 = t777;
    *(uint8_t*)0x7fff001fef61 = t778;
    *(uint64_t*)0x7fff001fef60 = v26066;

    // 0x18124c008: mov qword ptr [r12 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t779;
    *(uint8_t*)0x7fff001fef7e = t780;
    *(uint8_t*)0x7fff001fef7d = t781;
    *(uint8_t*)0x7fff001fef7c = t782;
    *(uint8_t*)0x7fff001fef7b = t783;
    *(uint8_t*)0x7fff001fef7a = t784;
    *(uint8_t*)0x7fff001fef79 = t785;
    *(uint64_t*)0x7fff001fef78 = v26079;

    // 0x18124c017: mov qword ptr [r12 + 0x148], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v26092;

    // 0x18124c026: mov qword ptr [r12 + 0x140], rdi
    *(uint64_t*)0x7fff001fef80 = v26105;

    // 0x18124c02e: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t786;
    *(uint8_t*)0x7fff001fefb6 = t787;
    *(uint8_t*)0x7fff001fefb5 = t788;
    *(uint8_t*)0x7fff001fefb4 = t789;
    *(uint8_t*)0x7fff001fefb3 = t790;
    *(uint8_t*)0x7fff001fefb2 = t791;
    *(uint8_t*)0x7fff001fefb1 = t792;
    *(uint64_t*)0x7fff001fefb0 = v24029;

    // 0x18124c143: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t793;
    *(uint8_t*)0x7fff001fefce = t794;
    *(uint8_t*)0x7fff001fefcd = t795;
    *(uint8_t*)0x7fff001fefcc = t796;
    *(uint8_t*)0x7fff001fefcb = t797;
    *(uint8_t*)0x7fff001fefca = t798;
    *(uint8_t*)0x7fff001fefc9 = t799;
    *(uint64_t*)0x7fff001fefc8 = v26410;

    // 0x18124c14b: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t800;
    *(uint8_t*)0x7fff001fefc6 = t801;
    *(uint8_t*)0x7fff001fefc5 = t802;
    *(uint8_t*)0x7fff001fefc4 = t803;
    *(uint8_t*)0x7fff001fefc3 = t804;
    *(uint8_t*)0x7fff001fefc2 = t805;
    *(uint8_t*)0x7fff001fefc1 = t806;
    *(uint64_t*)0x7fff001fefc0 = v26402;

    // 0x18124c1e0: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t807;
    *(uint8_t*)0x7fff001fefde = t808;
    *(uint8_t*)0x7fff001fefdd = t809;
    *(uint8_t*)0x7fff001fefdc = t810;
    *(uint8_t*)0x7fff001fefdb = t811;
    *(uint8_t*)0x7fff001fefda = t812;
    *(uint8_t*)0x7fff001fefd9 = t813;
    *(uint64_t*)0x7fff001fefd8 = v26568;

    // 0x18124c1f9: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v26597;

    // 0x1803f15eb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1803f15f0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    *(bytes<0>*)<sym> = t814;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t815;

    // 0x1803f15f8: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1803f15fd;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v26875;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t816;
    *(uint8_t*)0x7fff001fefee = t817;
    *(uint8_t*)0x7fff001fefed = t818;
    *(uint8_t*)0x7fff001fefec = t819;
    *(uint8_t*)0x7fff001fefeb = t820;
    *(uint8_t*)0x7fff001fefea = t821;
    *(uint8_t*)0x7fff001fefe9 = t822;
    *(uint64_t*)0x7fff001fefe8 = v26879;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t823;
    *(uint8_t*)0x7fff001fefe6 = t824;
    *(uint8_t*)0x7fff001fefe5 = t825;
    *(uint8_t*)0x7fff001fefe4 = t826;
    *(uint8_t*)0x7fff001fefe3 = t827;
    *(uint8_t*)0x7fff001fefe2 = t828;
    *(uint8_t*)0x7fff001fefe1 = t829;
    *(uint64_t*)0x7fff001fefe0 = v26899;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v26889;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t830;
    *(uint8_t*)0x7fff001fefd6 = t831;
    *(uint8_t*)0x7fff001fefd5 = t832;
    *(uint8_t*)0x7fff001fefd4 = t833;
    *(uint8_t*)0x7fff001fefd3 = t834;
    *(uint8_t*)0x7fff001fefd2 = t835;
    *(uint8_t*)0x7fff001fefd1 = t836;
    *(uint64_t*)0x7fff001fefd0 = v26895;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t837;
    *(uint8_t*)0x7fff001fefce = t838;
    *(uint8_t*)0x7fff001fefcd = t839;
    *(uint8_t*)0x7fff001fefcc = t840;
    *(uint8_t*)0x7fff001fefcb = t841;
    *(uint8_t*)0x7fff001fefca = t842;
    *(uint8_t*)0x7fff001fefc9 = t843;
    *(uint64_t*)0x7fff001fefc8 = v26852;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t844;
    *(uint8_t*)0x7fff001fefc6 = t845;
    *(uint8_t*)0x7fff001fefc5 = t846;
    *(uint8_t*)0x7fff001fefc4 = t847;
    *(uint8_t*)0x7fff001fefc3 = t848;
    *(uint8_t*)0x7fff001fefc2 = t849;
    *(uint8_t*)0x7fff001fefc1 = t850;
    *(uint64_t*)0x7fff001fefc0 = v26909;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t851;
    *(uint8_t*)0x7fff001fefbe = t852;
    *(uint8_t*)0x7fff001fefbd = t853;
    *(uint8_t*)0x7fff001fefbc = t854;
    *(uint8_t*)0x7fff001fefbb = t855;
    *(uint8_t*)0x7fff001fefba = t856;
    *(uint8_t*)0x7fff001fefb9 = t857;
    *(uint64_t*)0x7fff001fefb8 = v26887;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v27042;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = t858;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t859;
    *(uint8_t*)0x7fff001fefb6 = t860;
    *(uint8_t*)0x7fff001fefb5 = t861;
    *(uint8_t*)0x7fff001fefb4 = t862;
    *(uint8_t*)0x7fff001fefb3 = t863;
    *(uint8_t*)0x7fff001fefb2 = t864;
    *(uint8_t*)0x7fff001fefb1 = t865;
    *(uint64_t*)0x7fff001fefb0 = v27036;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = t866;
    *(uint8_t*)0x7fff001fef9e = t867;
    *(uint8_t*)0x7fff001fef9d = t868;
    *(uint8_t*)0x7fff001fef9c = t869;
    *(uint8_t*)0x7fff001fef9b = t870;
    *(uint8_t*)0x7fff001fef9a = t871;
    *(uint8_t*)0x7fff001fef99 = t872;
    *(uint64_t*)0x7fff001fef98 = v27141;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t873;
    *(uint8_t*)0x7fff001fef86 = t874;
    *(uint8_t*)0x7fff001fef85 = t875;
    *(uint8_t*)0x7fff001fef84 = t876;
    *(uint8_t*)0x7fff001fef83 = t877;
    *(uint8_t*)0x7fff001fef82 = t878;
    *(uint8_t*)0x7fff001fef81 = t879;
    *(uint64_t*)0x7fff001fef80 = v27038;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t880;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t881;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t882;
    *(uint8_t*)0x7fff001fefae = t883;
    *(uint8_t*)0x7fff001fefad = t884;
    *(uint8_t*)0x7fff001fefac = t885;
    *(uint8_t*)0x7fff001fefab = t886;
    *(uint8_t*)0x7fff001fefaa = t887;
    *(uint8_t*)0x7fff001fefa9 = t888;
    *(uint64_t*)0x7fff001fefa8 = v27160;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t889;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t890;
    *(uint8_t*)0x7fff001fefa6 = t891;
    *(uint8_t*)0x7fff001fefa5 = t892;
    *(uint8_t*)0x7fff001fefa4 = t893;
    *(uint8_t*)0x7fff001fefa3 = t894;
    *(uint8_t*)0x7fff001fefa2 = t895;
    *(uint8_t*)0x7fff001fefa1 = t896;
    *(uint64_t*)0x7fff001fefa0 = v26881;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;
```

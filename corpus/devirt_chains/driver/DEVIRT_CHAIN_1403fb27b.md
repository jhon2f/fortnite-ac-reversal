# Devirtualized pseudocode — chain driver_1403fb27b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fb27b` |
| seed | `0x50a33ee336259573` |
| insns_emulated | `4000` |
| expected_insns | `10633` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14086cb2b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3604 |
| raw mem_writes | 2693 |
| stmts after lifting | 6297 |
| constant-only writes before fold | 3838 |
| constant-only writes after fold  | 3838 |
| byte-stores coalesced | 280 |
| stmts killed by DCE | 3015 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x1fffff
   rcx = 0x0
   rdx = 0x1
   r12 = 0x9da7539df14d5000
   r13 = 0x2769d4
   rsp = 0x7fff001feb28
   rip = 0x14086cb2d
```

## CSE common sub-expressions

```
    t1 = (v2929 - v2844)
    t2 = (v2933 - v3105)
    t3 = (v3120 + v3112)
    t4 = (v3105 + v2844)
    t5 = (v3134 + v3130)
    t6 = (v3312 - v3310)
    t7 = (v3314 + v3303)
    t8 = (v3330 + v3322)
    t9 = (v7962 - v7946)
   t10 = (v7946 + v7952)
   t11 = (v8340 ^ v8336)
   t12 = (v8342 * v8336)
   t13 = (v8353 >> 0x3c)
   t14 = (v8362 >> 0x20)
   t15 = (v8364 >> (zext<64>(extract<7:0>(v8355)) & 0x3f))
   t16 = (v8371 ^ v8349)
   t17 = (v8382 * v8336)
   t18 = (v8395 ^ v8393)
   t19 = (v8397 * v8393)
   t20 = (v8408 >> 0x3c)
   t21 = (v8417 >> 0x20)
   t22 = (v8419 >> (zext<64>(extract<7:0>(v8410)) & 0x3f))
   t23 = (v8426 ^ v8404)
   t24 = (v8433 * v8393)
   t25 = (v8440 ^ v8389)
   t26 = (v8451 + v8444)
   t27 = (v8463 ^ v8461)
   t28 = (v8465 * v8461)
   t29 = (v8476 >> 0x3c)
   t30 = (v8485 >> 0x20)
   t31 = (v8487 >> (zext<64>(extract<7:0>(v8478)) & 0x3f))
   t32 = (v8494 ^ v8472)
   t33 = (v8501 * v8461)
   t34 = (v8508 ^ v8389)
   t35 = (v8521 ^ v8519)
   t36 = (v8523 * v8519)
   t37 = (v8534 >> 0x3c)
   t38 = (v8543 >> 0x20)
   t39 = (v8545 >> (zext<64>(extract<7:0>(v8536)) & 0x3f))
   t40 = (v8559 ^ v8512)
   t41 = (v8552 ^ v8530)
   t42 = (v8568 * v8519)
   t43 = (v8575 ^ v8389)
   t44 = (v8586 ^ v8579)
   t45 = (v8588 | v8561)
   t46 = concat(0x0, ((v8607 == 1) ? 0x1 : 0x0))
   t47 = (v8338 ^ v8611)
   t48 = (v8613 * v8611)
   t49 = (v8624 >> 0x3c)
   t50 = (v8633 >> 0x20)
   t51 = (v8635 >> (zext<64>(extract<7:0>(v8626)) & 0x3f))
   t52 = (v8642 ^ v8620)
   t53 = (v8649 * v8611)
   t54 = (v8656 ^ v8389)
   t55 = concat(0x0, ((v8682 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v8699)
   t57 = (v8700 * v8453)
   t58 = (v8711 - v8707)
   t59 = (v8823 + v8707)
   t60 = (v8990 - v8827)
   t61 = (v9013 + v9005)
   t62 = (v9927 - v9929)
   t63 = (v9931 + v9894)
   t64 = (v9939 - v9947)
   t65 = (v9957 + v9949)
   t66 = (v9971 ^ v9967)
   t67 = (v9973 * v9967)
   t68 = (v9984 >> 0x3c)
   t69 = (v9993 >> 0x20)
   t70 = (v9995 >> (zext<64>(extract<7:0>(v9986)) & 0x3f))
   t71 = (v10002 ^ v9980)
   t72 = (v10018 ^ v10016)
   t73 = (v10022 * v10016)
   t74 = (v10033 >> 0x3c)
   t75 = (v10042 >> 0x20)
   t76 = (v10044 >> (zext<64>(extract<7:0>(v10035)) & 0x3f))
   t77 = (v10009 * v9967)
   t78 = (v10051 ^ v10029)
   t79 = (v10062 * v10016)
   t80 = (v9947 + v10073)
   t81 = (v10090 + v9929)
   t82 = (v10100 - v10092)
   t83 = (v10069 ^ v10058)
   t84 = concat(0xc00ec6599de550, ((v10142 == 1) ? 0x1 : 0x0))
   t85 = (v10152 ^ v10150)
   t86 = (v10154 * v10150)
   t87 = (v10165 >> 0x3c)
   t88 = (v10174 >> 0x20)
   t89 = (v10176 >> (zext<64>(extract<7:0>(v10167)) & 0x3f))
   t90 = (v10183 ^ v10161)
   t91 = (v10190 * v10150)
   t92 = (v10197 ^ v10058)
   t93 = concat(extract<63:8>(v10201), ((v10216 == 1) ? 0x1 : 0x0))
   t94 = (v10226 ^ v10224)
   t95 = (v10228 * v10224)
   t96 = (v10239 >> 0x3c)
   t97 = (v10248 >> 0x20)
   t98 = (v10250 >> (zext<64>(extract<7:0>(v10241)) & 0x3f))
   t99 = (v10257 ^ v10235)
  t100 = (v10264 * v10224)
  t101 = (v10271 ^ v10058)
  t102 = concat(extract<63:8>(v10275), ((v10290 == 1) ? 0x1 : 0x0))
  t103 = (v10300 ^ v10298)
  t104 = (v10302 * v10298)
  t105 = (v10313 >> 0x3c)
  t106 = (v10322 >> 0x20)
  t107 = (v10324 >> (zext<64>(extract<7:0>(v10315)) & 0x3f))
  t108 = (v10331 ^ v10309)
  t109 = (v10338 * v10298)
  t110 = (v10345 ^ v10058)
  t111 = (v10367 - v8827)
  t112 = (v10369 - v9546)
  t113 = (v10377 - v10073)
  t114 = (v10385 - v10123)
  t115 = (v10401 + v10393)
  t116 = (v10092 + v2818)
  t117 = (v10411 + v10123)
  t118 = (v10427 + v10419)
  t119 = zext<?>(v10458)
  t120 = concat(extract<63:8>(v10459), (((v10216 == 1) ? 0x1 : 0x0) & ((v10142 == 1) ? 0x1 : 0x0)))
  t121 = concat(extract<63:8>(v10459), ((((v10216 == 1) ? 0x1 : 0x0) & ((v10142 == 1) ? 0x1 : 0x0)) & ((v10290 == 1) ? 0x1 : 0x0)))
  t122 = zext<?>(v10476)
  t123 = zext<?>(v10479)
  t124 = (v10403 * v10480)
  t125 = (v10437 + v10498)
  t126 = concat(0xac27ce1704f005, ((v10216 == 1) ? 0x1 : 0x0))
  t127 = concat(0xac27ce1704f005, (((v10216 == 1) ? 0x1 : 0x0) & ((v10290 == 1) ? 0x1 : 0x0)))
  t128 = concat(0xac27ce1704f005, ((((v10216 == 1) ? 0x1 : 0x0) & ((v10290 == 1) ? 0x1 : 0x0)) & ((v10142 == 1) ? 0x1 : 0x0)))
  t129 = zext<?>(v12199)
  t130 = zext<?>(v12204)
  t131 = zext<?>(v12212)
  t132 = (v12239 * v12213)
  t133 = (v12231 * v12213)
  t134 = (v12251 + v12166)
  t135 = ((v12247 + v12174) + zext<?>(v12257))
  t136 = (v12304 | v12306)
  t137 = concat(extract<63:8>(v12308), 0x0)
  t138 = (v12471 * v12464)
  t139 = (v12477 + v12473)
  t140 = (v12479 * v2969)
  t141 = (v12502 * v12464)
  t142 = (v12508 + v12504)
  t143 = (v12510 * v2984)
  t144 = (v12581 | v12302)
  t145 = (v12653 | v12660)
  t146 = (v12675 - v12677)
  t147 = (v12698 | v12700)
  t148 = (v12702 | v12446)
  t149 = (v12709 | v12660)
  t150 = (v12716 * v12679)
  t151 = (v12723 + v12677)
  t152 = (v12748 - v12755)
  t153 = (v12765 + v12757)
  t154 = (v12923 - v12755)
  t155 = (v12929 - v12822)
  t156 = (v12945 + v12937)
  t157 = (v12955 + v12822)
  t158 = (v12927 + v12959)
  t159 = -(v12959)
  t160 = (v12975 * v12315)
  t161 = (v12983 + v12967)
  t162 = concat(extract<63:8>(v18304), 0x0)
  t163 = (v18648 * v18656)
  t164 = (v18640 * v18656)
  t165 = (v18662 + v18624)
  t166 = ((v18658 + v18632) + zext<?>(v18668))
  t167 = (v19101 * v19135)
  t168 = (v19127 + v19137)
  t169 = (v19160 + v10349)
  t170 = (v19162 * v10480)
  t171 = (v19186 + v19170)
  t172 = (v19281 * v19135)
  t173 = (v19309 + v19289)
  t174 = (v19325 + v19317)
  t175 = (v19327 + v10544)
  t176 = (v18864 + v19355)
  t177 = (v19361 + v19355)
  t178 = zext<?>(v19388)
  t179 = zext<?>(v19427)
  t180 = zext<?>(v19504)
  t181 = zext<?>(v19581)
  t182 = zext<?>(v19696)
  t183 = zext<?>(v19773)
  t184 = zext<?>(v19926)
  t185 = zext<?>(v19965)
  t186 = zext<?>(v20004)
  t187 = zext<?>(v20081)
  t188 = zext<?>(v20196)
  t189 = zext<?>(v20235)
  t190 = zext<?>(v20274)
  t191 = zext<?>(v20351)
  t192 = (v19373 & 0xfffffffffffffff0)
  t193 = (v20392 - 0x8)
  t194 = (v20411 + v20409)
  t195 = (v20432 + v20409)
  t196 = (v20413 + 0x140003dc3)
  t197 = (v20461 + v20453)
  t198 = (v20399 - 0x8)
  t199 = (v20473 - 0x1d8)
  t200 = concat(0x0, (((~(v20575) & ~(v20579)) == 1) ? 0x1 : 0x0))
  t201 = (0xffffffffffffff60 + v20485)
  t202 = (v20585 - v20583)
  t203 = (v20595 ^ v20562)
  t204 = (v20597 + v20587)
  t205 = (v20612 + v20604)
  t206 = (v20614 * v20581)
  t207 = (v20795 ^ v20562)
  t208 = (v20797 + v20587)
  t209 = (v20812 + v20804)
  t210 = (v20814 * v20581)
  t211 = (v20837 ^ v20562)
  t212 = (v20839 + v20587)
  t213 = (v20854 + v20846)
  t214 = (v20856 * v20581)
  t215 = (v20879 ^ v20562)
  t216 = (v20881 + v20587)
  t217 = (v20896 + v20888)
  t218 = (v20898 * v20581)
  t219 = (v20921 ^ v20562)
  t220 = (v20923 + v20587)
  t221 = (v20938 + v20930)
  t222 = (v20940 * v20581)
  t223 = (v20963 ^ v20562)
  t224 = (v20965 + v20587)
  t225 = (v20980 + v20972)
  t226 = (v20982 * v20581)
  t227 = (v21005 ^ v20562)
  t228 = (v21007 + v20560)
  t229 = (v21037 - v20583)
  t230 = (v21047 + v21039)
  t231 = (v21057 ^ v20562)
  t232 = (v21066 + v21059)
  t233 = (v21049 * v20581)
  t234 = (v21080 * v21016)
  t235 = zext<?>(v21088)
  t236 = zext<?>(v21091)
  t237 = zext<?>(v21101)
  t238 = zext<?>(v21104)
  t239 = (v21112 >> 0x15)
  t240 = zext<?>(v21132)
  t241 = zext<?>(v21135)
  t242 = zext<?>(v21162)
  t243 = zext<?>(v21165)
  t244 = (v21166 << 0x15)
  t245 = (v21105 | v21176)
  t246 = zext<?>(v21190)
  t247 = (v21198 >> 0x2a)
  t248 = zext<?>(v21207)
  t249 = zext<?>(v21210)
  t250 = zext<?>(v21226)
  t251 = zext<?>(v21231)
  t252 = (v21232 << 0x2a)
  t253 = (v21183 & v21262)
  t254 = (v21264 | v21255)
  t255 = zext<?>(v21278)
  t256 = (v21286 >> 0x3f)
  t257 = concat(0x3ffffffff, (((~(v21308) & ~(v21312)) == 1) ? 0x1 : 0x0))
  t258 = concat(0x3ffffffff, ((((~(v21308) & ~(v21312)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v21288)))
  t259 = zext<?>(v21326)
  t260 = (v21327 << 0x3f)
  t261 = ((extract<0:0>((v21271 >> 0x3f)) == 0) ? v21271 : (v21271 & (v21271 - 0x8000000000000000)))
  t262 = (v21337 | v21329)
  t263 = (v21346 ^ v21014)
  t264 = (v21359 + v20639)
  t265 = (v21366 - v21339)
  t266 = (v21382 + v21374)
  t267 = (v21392 ^ v21014)
  t268 = (v21029 - v21394)
  t269 = (v21409 + v21401)
  t270 = (v21419 + v21394)
  t271 = (v21411 * v20581)
  t272 = (v21421 + v21429)
  t273 = (v21384 * v20581)
  t274 = zext<?>(v21467)
  t275 = zext<?>(v21472)
  t276 = zext<?>(v21499)
  t277 = zext<?>(v21502)
  t278 = (v21503 << 0x15)
  t279 = (v21473 | v21513)
  t280 = zext<?>(v21527)
  t281 = zext<?>(v21547)
  t282 = zext<?>(v21550)
  t283 = (v21551 << 0x2a)
  t284 = (v21520 & v21568)
  t285 = (v21570 | v21561)
  t286 = zext<?>(v21584)
  t287 = concat(extract<63:8>(v21561), (((~(v21594) & ~(v21598)) == 1) ? 0x1 : 0x0))
  t288 = concat(extract<63:8>(v21561), ((((~(v21594) & ~(v21598)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v21609)))
  t289 = zext<?>(v21619)
  t290 = (v21620 << 0x3f)
  t291 = ((extract<0:0>((v21577 >> 0x3f)) == 0) ? v21577 : (v21577 & (v21577 - 0x8000000000000000)))
  t292 = (v21630 | v21622)
  t293 = (v21639 - v21632)
  t294 = (v21641 * v20581)
  t295 = zext<?>(v21653)
  t296 = zext<?>(v21667)
  t297 = zext<?>(v21685)
  t298 = zext<?>(v21690)
  t299 = (v21691 << 0x15)
  t300 = (v21668 | v21701)
  t301 = zext<?>(v21715)
  t302 = zext<?>(v21731)
  t303 = zext<?>(v21747)
  t304 = (v21748 << 0x2a)
  t305 = (v21708 & v21765)
  t306 = (v21767 | v21758)
  t307 = zext<?>(v21781)
  t308 = concat(extract<63:8>(v21758), (((~(v21791) & ~(v21795)) == 1) ? 0x1 : 0x0))
  t309 = concat(extract<63:8>(v21758), ((((~(v21791) & ~(v21795)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v21799)))
  t310 = zext<?>(v21809)
  t311 = (v21810 << 0x3f)
  t312 = ((extract<0:0>((v21774 >> 0x3f)) == 0) ? v21774 : (v21774 & (v21774 - 0x8000000000000000)))
  t313 = (v21820 | v21812)
  t314 = (v21829 - v21822)
  t315 = (v21831 * v21839)
  t316 = zext<?>(v21845)
  t317 = zext<?>(v21848)
  t318 = zext<?>(v21864)
  t319 = (v21865 << 0x15)
  t320 = (v21849 | v21875)
  t321 = zext<?>(v21889)
  t322 = zext<?>(v21905)
  t323 = zext<?>(v21908)
  t324 = (v21909 << 0x2a)
  t325 = (v21882 & v21926)
  t326 = (v21928 | v21919)
  t327 = zext<?>(v21942)
  t328 = concat(0x0, (((~(v21952) & ~(v21956)) == 1) ? 0x1 : 0x0))
  t329 = concat(0x0, ((((~(v21952) & ~(v21956)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v21799)))
  t330 = zext<?>(v21994)
  t331 = (v21995 << 0x3f)
  t332 = ((extract<0:0>((v21935 >> 0x3f)) == 0) ? v21935 : (v21935 & (v21935 - 0x8000000000000000)))
  t333 = (v22005 | v21997)
  t334 = (v22016 - v22007)
  t335 = (v22018 * v21839)
  t336 = (v22047 & v22043)
  t337 = (0x1f + v22045)
  t338 = (v22067 & v22043)
  t339 = (v22076 >> 0x23)
  t340 = zext<?>(v22093)
  t341 = zext<?>(v22096)
  t342 = (v22097 << 0x23)
  t343 = (v22069 - v22014)
  t344 = (v22112 + v22105)
  t345 = (v22120 * v21839)
  t346 = (0xffffffffffffff68 + v20485)
  t347 = (v22134 - v22014)
  t348 = (0x1e + v22045)
  t349 = (v22144 & v22043)
  t350 = zext<?>(v22161)
  t351 = zext<?>(v22164)
  t352 = (v22165 << 0x23)
  t353 = (v22146 - v22132)
  t354 = (v22180 + v22173)
  t355 = (v22565 * v22573)
  t356 = (0x1d + v22045)
  t357 = (v22581 & v22583)
  t358 = zext<?>(v22600)
  t359 = zext<?>(v22603)
  t360 = (v22604 << 0x23)
  t361 = (v22612 | v22585)
  t362 = (v22919 - v22695)
  t363 = (v22695 - v22198)
  t364 = (v22953 + v22929)
  t365 = (v22957 * v22573)
  t366 = zext<?>(v22986)
  t367 = zext<?>(v22991)
  t368 = concat(0x0, ((v23008 == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v23018)
  t370 = (v23027 << 0x15)
  t371 = (v22992 | v23029)
  t372 = concat(0x0, ((v23055 == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v23059)
  t374 = zext<?>(v23069)
  t375 = zext<?>(v23078)
  t376 = (v23070 << 0x2a)
  t377 = (v23036 & v23093)
  t378 = (v23095 | v23086)
  t379 = concat(extract<63:8>(v23079), ((v23114 == 1) ? 0x1 : 0x0))
  t380 = concat(0x0, (((v23008 == 1) ? 0x1 : 0x0) & ((v23114 == 1) ? 0x1 : 0x0)))
  t381 = concat(0x0, ((((v23008 == 1) ? 0x1 : 0x0) & ((v23114 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v23125)))
  t382 = zext<?>(v23135)
  t383 = (v23136 << 0x3f)
  t384 = ((extract<0:0>((v23102 >> 0x3f)) == 0) ? v23102 : (v23102 & (v23102 - 0x8000000000000000)))
  t385 = (v23146 | v23138)
  t386 = (0x1128 + v22045)
  t387 = (v23155 & v23157)
  t388 = zext<?>(v23174)
  t389 = (v23175 << 0x23)
  t390 = (v23183 | v23159)
  t391 = (v23498 - v23190)
  t392 = (v23190 - v23148)
  t393 = (v23528 + v23524)
  t394 = (v23536 * v22573)
  t395 = zext<?>(v23554)
  t396 = zext<?>(v23559)
  t397 = extract<63:56>(v2048)
  t398 = extract<55:48>(v2048)
  t399 = extract<47:40>(v2048)
  t400 = extract<39:32>(v2048)
  t401 = extract<31:24>(v2048)
  t402 = extract<23:16>(v2048)
  t403 = extract<15:8>(v2048)
  t404 = extract<63:56>(v2050)
  t405 = extract<55:48>(v2050)
  t406 = extract<47:40>(v2050)
  t407 = extract<39:32>(v2050)
  t408 = extract<31:24>(v2050)
  t409 = extract<23:16>(v2050)
  t410 = extract<15:8>(v2050)
  t411 = extract<63:56>(v2054)
  t412 = extract<55:48>(v2054)
  t413 = extract<47:40>(v2054)
  t414 = extract<39:32>(v2054)
  t415 = extract<31:24>(v2054)
  t416 = extract<23:16>(v2054)
  t417 = extract<15:8>(v2054)
  t418 = extract<63:56>(v2058)
  t419 = extract<55:48>(v2058)
  t420 = extract<47:40>(v2058)
  t421 = extract<39:32>(v2058)
  t422 = extract<31:24>(v2058)
  t423 = extract<23:16>(v2058)
  t424 = extract<15:8>(v2058)
  t425 = extract<63:56>(v2056)
  t426 = extract<55:48>(v2056)
  t427 = extract<47:40>(v2056)
  t428 = extract<39:32>(v2056)
  t429 = extract<31:24>(v2056)
  t430 = extract<23:16>(v2056)
  t431 = extract<15:8>(v2056)
  t432 = extract<63:56>(v2051)
  t433 = extract<55:48>(v2051)
  t434 = extract<47:40>(v2051)
  t435 = extract<39:32>(v2051)
  t436 = extract<31:24>(v2051)
  t437 = extract<23:16>(v2051)
  t438 = extract<15:8>(v2051)
  t439 = extract<63:56>(v2053)
  t440 = extract<55:48>(v2053)
  t441 = extract<47:40>(v2053)
  t442 = extract<39:32>(v2053)
  t443 = extract<31:24>(v2053)
  t444 = extract<23:16>(v2053)
  t445 = extract<15:8>(v2053)
  t446 = extract<63:56>(v2055)
  t447 = extract<55:48>(v2055)
  t448 = extract<47:40>(v2055)
  t449 = extract<39:32>(v2055)
  t450 = extract<31:24>(v2055)
  t451 = extract<23:16>(v2055)
  t452 = extract<15:8>(v2055)
  t453 = extract<63:56>(v2057)
  t454 = extract<55:48>(v2057)
  t455 = extract<47:40>(v2057)
  t456 = extract<39:32>(v2057)
  t457 = extract<31:24>(v2057)
  t458 = extract<23:16>(v2057)
  t459 = extract<15:8>(v2057)
  t460 = extract<63:56>(v2403)
  t461 = extract<55:48>(v2403)
  t462 = extract<47:40>(v2403)
  t463 = extract<39:32>(v2403)
  t464 = extract<31:24>(v2403)
  t465 = extract<23:16>(v2403)
  t466 = extract<15:8>(v2403)
  t467 = extract<63:56>(v2059)
  t468 = extract<55:48>(v2059)
  t469 = extract<47:40>(v2059)
  t470 = extract<39:32>(v2059)
  t471 = extract<31:24>(v2059)
  t472 = extract<23:16>(v2059)
  t473 = extract<15:8>(v2059)
  t474 = extract<63:56>(v2049)
  t475 = extract<55:48>(v2049)
  t476 = extract<47:40>(v2049)
  t477 = extract<39:32>(v2049)
  t478 = extract<31:24>(v2049)
  t479 = extract<23:16>(v2049)
  t480 = extract<15:8>(v2049)
  t481 = extract<63:56>(v2844)
  t482 = extract<55:48>(v2844)
  t483 = extract<47:40>(v2844)
  t484 = extract<39:32>(v2844)
  t485 = extract<31:24>(v2844)
  t486 = extract<23:16>(v2844)
  t487 = extract<15:8>(v2844)
  t488 = extract<63:56>(v2984)
  t489 = extract<55:48>(v2984)
  t490 = extract<47:40>(v2984)
  t491 = extract<39:32>(v2984)
  t492 = extract<31:24>(v2984)
  t493 = extract<23:16>(v2984)
  t494 = extract<15:8>(v2984)
  t495 = extract<63:56>(v3010)
  t496 = extract<55:48>(v3010)
  t497 = extract<47:40>(v3010)
  t498 = extract<39:32>(v3010)
  t499 = extract<31:24>(v3010)
  t500 = extract<23:16>(v3010)
  t501 = extract<15:8>(v3010)
  t502 = extract<63:56>(v3023)
  t503 = extract<55:48>(v3023)
  t504 = extract<47:40>(v3023)
  t505 = extract<39:32>(v3023)
  t506 = extract<31:24>(v3023)
  t507 = extract<23:16>(v3023)
  t508 = extract<15:8>(v3023)
  t509 = extract<63:56>(v3332)
  t510 = extract<55:48>(v3332)
  t511 = extract<47:40>(v3332)
  t512 = extract<39:32>(v3332)
  t513 = extract<31:24>(v3332)
  t514 = extract<23:16>(v3332)
  t515 = extract<15:8>(v3332)
  t516 = (v8660 - v8667)
  t517 = (extract<31:0>(v8697) & extract<31:0>(v8609))
  t518 = extract<63:56>(v8827)
  t519 = extract<55:48>(v8827)
  t520 = extract<47:40>(v8827)
  t521 = extract<39:32>(v8827)
  t522 = extract<31:24>(v8827)
  t523 = extract<23:16>(v8827)
  t524 = extract<15:8>(v8827)
  t525 = extract<63:56>(v9546)
  t526 = extract<55:48>(v9546)
  t527 = extract<47:40>(v9546)
  t528 = extract<39:32>(v9546)
  t529 = extract<31:24>(v9546)
  t530 = extract<23:16>(v9546)
  t531 = extract<15:8>(v9546)
  t532 = (v10127 - v10134)
  t533 = ((v10142 == 1) ? 0x1 : 0x0)
  t534 = (v10201 - v10208)
  t535 = ((v10216 == 1) ? 0x1 : 0x0)
  t536 = (v10275 - v10282)
  t537 = ((v10290 == 1) ? 0x1 : 0x0)
  t538 = extract<63:56>(v10349)
  t539 = extract<55:48>(v10349)
  t540 = extract<47:40>(v10349)
  t541 = extract<39:32>(v10349)
  t542 = extract<31:24>(v10349)
  t543 = extract<23:16>(v10349)
  t544 = extract<15:8>(v10349)
  t545 = extract<31:0>(v10218)
  t546 = ((((v10216 == 1) ? 0x1 : 0x0) & ((v10142 == 1) ? 0x1 : 0x0)) & ((v10290 == 1) ? 0x1 : 0x0))
  t547 = zext<?>(v10475)
  t548 = (v10476 & 0x1)
  t549 = extract<63:56>(v10480)
  t550 = extract<55:48>(v10480)
  t551 = extract<47:40>(v10480)
  t552 = extract<39:32>(v10480)
  t553 = extract<31:24>(v10479)
  t554 = extract<23:16>(v10479)
  t555 = extract<15:8>(v10479)
  t556 = extract<63:56>(v10544)
  t557 = extract<55:48>(v10544)
  t558 = extract<47:40>(v10544)
  t559 = extract<39:32>(v10544)
  t560 = extract<31:24>(v10544)
  t561 = extract<23:16>(v10544)
  t562 = extract<15:8>(v10544)
  t563 = ((((v10216 == 1) ? 0x1 : 0x0) & ((v10290 == 1) ? 0x1 : 0x0)) & ((v10142 == 1) ? 0x1 : 0x0))
  t564 = zext<?>(v12198)
  t565 = (v12199 | 0x17dd2ed3)
  t566 = (v12204 & 0x1)
  t567 = extract<63:56>(v12213)
  t568 = extract<55:48>(v12213)
  t569 = extract<47:40>(v12213)
  t570 = extract<39:32>(v12213)
  t571 = extract<31:24>(v12212)
  t572 = extract<23:16>(v12212)
  t573 = extract<15:8>(v12212)
  t574 = extract<63:56>(v12255)
  t575 = extract<55:48>(v12255)
  t576 = extract<47:40>(v12255)
  t577 = extract<39:32>(v12255)
  t578 = extract<31:24>(v12255)
  t579 = extract<23:16>(v12255)
  t580 = extract<15:8>(v12255)
  t581 = extract<63:56>(v12274)
  t582 = extract<55:48>(v12274)
  t583 = extract<47:40>(v12274)
  t584 = extract<39:32>(v12274)
  t585 = extract<31:24>(v12274)
  t586 = extract<23:16>(v12274)
  t587 = extract<15:8>(v12274)
  t588 = extract<63:56>(v12487)
  t589 = extract<55:48>(v12487)
  t590 = extract<47:40>(v12487)
  t591 = extract<39:32>(v12487)
  t592 = extract<31:24>(v12487)
  t593 = extract<23:16>(v12487)
  t594 = extract<15:8>(v12487)
  t595 = extract<63:56>(v12518)
  t596 = extract<55:48>(v12518)
  t597 = extract<47:40>(v12518)
  t598 = extract<39:32>(v12518)
  t599 = extract<31:24>(v12518)
  t600 = extract<23:16>(v12518)
  t601 = extract<15:8>(v12518)
  t602 = extract<63:56>(v12315)
  t603 = extract<55:48>(v12315)
  t604 = extract<47:40>(v12315)
  t605 = extract<39:32>(v12315)
  t606 = extract<31:24>(v12315)
  t607 = extract<23:16>(v12315)
  t608 = extract<15:8>(v12315)
  t609 = extract<63:56>(v12727)
  t610 = extract<55:48>(v12727)
  t611 = extract<47:40>(v12727)
  t612 = extract<39:32>(v12727)
  t613 = extract<31:24>(v12727)
  t614 = extract<23:16>(v12727)
  t615 = extract<15:8>(v12727)
  t616 = extract<63:56>(v12987)
  t617 = extract<55:48>(v12987)
  t618 = extract<47:40>(v12987)
  t619 = extract<39:32>(v12987)
  t620 = extract<31:24>(v12987)
  t621 = extract<23:16>(v12987)
  t622 = extract<15:8>(v12987)
  t623 = extract<63:56>(v18226)
  t624 = extract<55:48>(v18226)
  t625 = extract<47:40>(v18226)
  t626 = extract<39:32>(v18226)
  t627 = extract<31:24>(v18226)
  t628 = extract<23:16>(v18226)
  t629 = extract<15:8>(v18226)
  t630 = extract<63:56>(v18239)
  t631 = extract<55:48>(v18239)
  t632 = extract<47:40>(v18239)
  t633 = extract<39:32>(v18239)
  t634 = extract<31:24>(v18239)
  t635 = extract<23:16>(v18239)
  t636 = extract<15:8>(v18239)
  t637 = extract<63:56>(v18252)
  t638 = extract<55:48>(v18252)
  t639 = extract<47:40>(v18252)
  t640 = extract<39:32>(v18252)
  t641 = extract<31:24>(v18252)
  t642 = extract<23:16>(v18252)
  t643 = extract<15:8>(v18252)
  t644 = extract<63:56>(v18265)
  t645 = extract<55:48>(v18265)
  t646 = extract<47:40>(v18265)
  t647 = extract<39:32>(v18265)
  t648 = extract<31:24>(v18265)
  t649 = extract<23:16>(v18265)
  t650 = extract<15:8>(v18265)
  t651 = extract<63:56>(v18278)
  t652 = extract<55:48>(v18278)
  t653 = extract<47:40>(v18278)
  t654 = extract<39:32>(v18278)
  t655 = extract<31:24>(v18278)
  t656 = extract<23:16>(v18278)
  t657 = extract<15:8>(v18278)
  t658 = extract<63:56>(v18304)
  t659 = extract<55:48>(v18304)
  t660 = extract<47:40>(v18304)
  t661 = extract<39:32>(v18304)
  t662 = extract<31:24>(v18304)
  t663 = extract<23:16>(v18304)
  t664 = extract<15:8>(v18304)
  t665 = extract<63:56>(v18454)
  t666 = extract<55:48>(v18454)
  t667 = extract<47:40>(v18454)
  t668 = extract<39:32>(v18454)
  t669 = extract<31:24>(v18454)
  t670 = extract<23:16>(v18454)
  t671 = extract<15:8>(v18454)
  t672 = extract<63:56>(v18666)
  t673 = extract<55:48>(v18666)
  t674 = extract<47:40>(v18666)
  t675 = extract<39:32>(v18666)
  t676 = extract<31:24>(v18666)
  t677 = extract<23:16>(v18666)
  t678 = extract<15:8>(v18666)
  t679 = extract<63:56>(v18674)
  t680 = extract<55:48>(v18674)
  t681 = extract<47:40>(v18674)
  t682 = extract<39:32>(v18674)
  t683 = extract<31:24>(v18674)
  t684 = extract<23:16>(v18674)
  t685 = extract<15:8>(v18674)
  t686 = extract<63:56>(v19141)
  t687 = extract<55:48>(v19141)
  t688 = extract<47:40>(v19141)
  t689 = extract<39:32>(v19141)
  t690 = extract<31:24>(v19141)
  t691 = extract<23:16>(v19141)
  t692 = extract<15:8>(v19141)
  t693 = extract<63:56>(v19194)
  t694 = extract<55:48>(v19194)
  t695 = extract<47:40>(v19194)
  t696 = extract<39:32>(v19194)
  t697 = extract<31:24>(v19194)
  t698 = extract<23:16>(v19194)
  t699 = extract<15:8>(v19194)
  t700 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v18229, v18230, v18231, v18232, v18233, v18234, v18235, v18236)
  t701 = concat(v18255, v18256, v18257, v18258, v18259, v18260, v18261, v18262, v18242, v18243, v18244, v18245, v18246, v18247, v18248, v18249)
  t702 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t703 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t704 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t705 = concat(v18268, v18269, v18270, v18271, v18272, v18273, v18274, v18275, v2285, v2286, v2287, v2288, v2289, v2290, v2291, v2292)
  t706 = concat(v18281, v18282, v18283, v18284, v18285, v18286, v18287, v18288, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t707 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v18294, v18295, v18296, v18297, v18298, v18299, v18300, v18301)
  t708 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v18307, v18308, v18309, v18310, v18311, v18312, v18313, v18314)
  t709 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v18457, v18458, v18459, v18460, v18461, v18462, v18463, v18464)
  t710 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t711 = concat(v18980, v18981, v18982, v18983, v18984, v18985, v18986, v18987, v18867, v18868, v18869, v18870, v18871, v18872, v18873, v18874)
  t712 = concat(v18991, v18992, v18993, v18994, v18995, v18996, v18997, v18998, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t713 = concat(v19150, v19151, v19152, v19153, v19154, v19155, v19156, v19157, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t714 = extract<63:56>(v20413)
  t715 = extract<55:48>(v20413)
  t716 = extract<47:40>(v20413)
  t717 = extract<39:32>(v20413)
  t718 = extract<31:24>(v20413)
  t719 = extract<23:16>(v20413)
  t720 = extract<15:8>(v20413)
  t721 = extract<63:56>(v20434)
  t722 = extract<55:48>(v20434)
  t723 = extract<47:40>(v20434)
  t724 = extract<39:32>(v20434)
  t725 = extract<31:24>(v20434)
  t726 = extract<23:16>(v20434)
  t727 = extract<15:8>(v20434)
  t728 = extract<63:56>(v19351)
  t729 = extract<55:48>(v19351)
  t730 = extract<47:40>(v19351)
  t731 = extract<39:32>(v19351)
  t732 = extract<31:24>(v19351)
  t733 = extract<23:16>(v19351)
  t734 = extract<15:8>(v19351)
  t735 = extract<63:56>(v20495)
  t736 = extract<55:48>(v20495)
  t737 = extract<47:40>(v20495)
  t738 = extract<39:32>(v20495)
  t739 = extract<31:24>(v20495)
  t740 = extract<23:16>(v20495)
  t741 = extract<15:8>(v20495)
  t742 = extract<63:56>(v20508)
  t743 = extract<55:48>(v20508)
  t744 = extract<47:40>(v20508)
  t745 = extract<39:32>(v20508)
  t746 = extract<31:24>(v20508)
  t747 = extract<23:16>(v20508)
  t748 = extract<15:8>(v20508)
  t749 = extract<63:56>(v20521)
  t750 = extract<55:48>(v20521)
  t751 = extract<47:40>(v20521)
  t752 = extract<39:32>(v20521)
  t753 = extract<31:24>(v20521)
  t754 = extract<23:16>(v20521)
  t755 = extract<15:8>(v20521)
  t756 = extract<63:56>(v20534)
  t757 = extract<55:48>(v20534)
  t758 = extract<47:40>(v20534)
  t759 = extract<39:32>(v20534)
  t760 = extract<31:24>(v20534)
  t761 = extract<23:16>(v20534)
  t762 = extract<15:8>(v20534)
  t763 = extract<63:56>(v20547)
  t764 = extract<55:48>(v20547)
  t765 = extract<47:40>(v20547)
  t766 = extract<39:32>(v20547)
  t767 = extract<31:24>(v20547)
  t768 = extract<23:16>(v20547)
  t769 = extract<15:8>(v20547)
  t770 = (v20562 - v20564)
  t771 = extract<63:56>(v20622)
  t772 = extract<55:48>(v20622)
  t773 = extract<47:40>(v20622)
  t774 = extract<39:32>(v20622)
  t775 = extract<31:24>(v20622)
  t776 = extract<23:16>(v20622)
  t777 = extract<15:8>(v20622)
  t778 = extract<63:56>(v20652)
  t779 = extract<55:48>(v20652)
  t780 = extract<47:40>(v20652)
  t781 = extract<39:32>(v20652)
  t782 = extract<31:24>(v20652)
  t783 = extract<23:16>(v20652)
  t784 = extract<15:8>(v20652)
  t785 = extract<63:56>(v20680)
  t786 = extract<55:48>(v20680)
  t787 = extract<47:40>(v20680)
  t788 = extract<39:32>(v20680)
  t789 = extract<31:24>(v20680)
  t790 = extract<23:16>(v20680)
  t791 = extract<15:8>(v20680)
  t792 = extract<63:56>(v20693)
  t793 = extract<55:48>(v20693)
  t794 = extract<47:40>(v20693)
  t795 = extract<39:32>(v20693)
  t796 = extract<31:24>(v20693)
  t797 = extract<23:16>(v20693)
  t798 = extract<15:8>(v20693)
  t799 = extract<63:56>(v20706)
  t800 = extract<55:48>(v20706)
  t801 = extract<47:40>(v20706)
  t802 = extract<39:32>(v20706)
  t803 = extract<31:24>(v20706)
  t804 = extract<23:16>(v20706)
  t805 = extract<15:8>(v20706)
  t806 = extract<63:56>(v20719)
  t807 = extract<55:48>(v20719)
  t808 = extract<47:40>(v20719)
  t809 = extract<39:32>(v20719)
  t810 = extract<31:24>(v20719)
  t811 = extract<23:16>(v20719)
  t812 = extract<15:8>(v20719)
  t813 = extract<63:56>(v20732)
  t814 = extract<55:48>(v20732)
  t815 = extract<47:40>(v20732)
  t816 = extract<39:32>(v20732)
  t817 = extract<31:24>(v20732)
  t818 = extract<23:16>(v20732)
  t819 = extract<15:8>(v20732)
  t820 = extract<63:56>(v20745)
  t821 = extract<55:48>(v20745)
  t822 = extract<47:40>(v20745)
  t823 = extract<39:32>(v20745)
  t824 = extract<31:24>(v20745)
  t825 = extract<23:16>(v20745)
  t826 = extract<15:8>(v20745)
  t827 = extract<63:56>(v20678)
  t828 = extract<55:48>(v20678)
  t829 = extract<47:40>(v20678)
  t830 = extract<39:32>(v20678)
  t831 = extract<31:24>(v20678)
  t832 = extract<23:16>(v20678)
  t833 = extract<15:8>(v20678)
  t834 = extract<63:56>(v20560)
  t835 = extract<55:48>(v20560)
  t836 = extract<47:40>(v20560)
  t837 = extract<39:32>(v20560)
  t838 = extract<31:24>(v20560)
  t839 = extract<23:16>(v20560)
  t840 = extract<15:8>(v20560)
  t841 = extract<31:0>(v21082)
  t842 = (v21088 & 0x1fffff)
  t843 = extract<31:0>((0x70 + v21082))
  t844 = (v21101 & 0x1fffff)
  t845 = extract<63:56>(v21114)
  t846 = extract<55:48>(v21114)
  t847 = extract<47:40>(v21114)
  t848 = extract<39:32>(v21114)
  t849 = extract<31:24>(v21114)
  t850 = extract<23:16>(v21114)
  t851 = extract<15:8>(v21114)
  t852 = extract<31:0>(v21114)
  t853 = (v21132 & 0x1fffff)
  t854 = extract<31:24>(v21135)
  t855 = extract<23:16>(v21135)
  t856 = extract<15:8>(v21135)
  t857 = (v21104 - v21091)
  t858 = (v21162 + zext<?>(v21156))
  t859 = (v21165 & 0x1fffff)
  t860 = extract<31:0>(v21200)
  t861 = (v21207 & 0x1fffff)
  t862 = (v21190 - v21135)
  t863 = (v21226 + zext<?>(v21220))
  t864 = extract<63:56>(v21068)
  t865 = extract<55:48>(v21068)
  t866 = extract<47:40>(v21068)
  t867 = extract<39:32>(v21068)
  t868 = extract<31:24>(v21068)
  t869 = extract<23:16>(v21068)
  t870 = extract<15:8>(v21068)
  t871 = (v21231 & 0x1fffff)
  t872 = extract<63:56>(v21288)
  t873 = extract<55:48>(v21288)
  t874 = extract<47:40>(v21288)
  t875 = extract<39:32>(v21288)
  t876 = extract<31:24>(v21288)
  t877 = extract<23:16>(v21288)
  t878 = extract<15:8>(v21288)
  t879 = (v21210 - v21278)
  t880 = ((((~(v21308) & ~(v21312)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v21288))
  t881 = zext<?>(v21325)
  t882 = extract<63:56>(v21014)
  t883 = extract<55:48>(v21014)
  t884 = extract<47:40>(v21014)
  t885 = extract<39:32>(v21014)
  t886 = extract<31:24>(v21014)
  t887 = extract<23:16>(v21014)
  t888 = extract<15:8>(v21014)
  t889 = extract<63:56>(v21433)
  t890 = extract<55:48>(v21433)
  t891 = extract<47:40>(v21433)
  t892 = extract<39:32>(v21433)
  t893 = extract<31:24>(v21433)
  t894 = extract<23:16>(v21433)
  t895 = extract<15:8>(v21433)
  t896 = extract<31:0>((0xf8 + v21082))
  t897 = (v21467 & 0x1fffff)
  t898 = extract<31:24>(v21091)
  t899 = extract<23:16>(v21091)
  t900 = extract<15:8>(v21091)
  t901 = (v21472 - v21091)
  t902 = extract<31:0>(v21497)
  t903 = (v21499 + zext<?>(v21491))
  t904 = (v21502 & 0x1fffff)
  t905 = (v21527 - v21135)
  t906 = extract<31:0>(v21229)
  t907 = (v21547 + zext<?>(v21541))
  t908 = (v21550 & 0x1fffff)
  t909 = (v21210 - v21584)
  t910 = extract<31:24>(v21210)
  t911 = extract<23:16>(v21210)
  t912 = extract<15:8>(v21210)
  t913 = ((((~(v21594) & ~(v21598)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v21609))
  t914 = zext<?>(v21618)
  t915 = extract<31:0>((0x100 + v21082))
  t916 = extract<63:56>(v21082)
  t917 = extract<55:48>(v21082)
  t918 = extract<47:40>(v21082)
  t919 = extract<39:32>(v21082)
  t920 = extract<31:24>(v21082)
  t921 = extract<23:16>(v21082)
  t922 = extract<15:8>(v21082)
  t923 = (v21653 & 0x1fffff)
  t924 = (v21667 - v21091)
  t925 = (v21685 + zext<?>(v21679))
  t926 = (v21690 & 0x1fffff)
  t927 = (v21715 - v21135)
  t928 = extract<63:56>(v21229)
  t929 = extract<55:48>(v21229)
  t930 = extract<47:40>(v21229)
  t931 = extract<39:32>(v21229)
  t932 = extract<31:24>(v21229)
  t933 = extract<23:16>(v21229)
  t934 = extract<15:8>(v21229)
  t935 = (v21731 + zext<?>(v21725))
  t936 = (v21747 & 0x1fffff)
  t937 = (v21210 - v21781)
  t938 = ((((~(v21791) & ~(v21795)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v21799))
  t939 = zext<?>(v21808)
  t940 = extract<31:0>((0x108 + v21082))
  t941 = (v21845 & 0x1fffff)
  t942 = (v21848 - v21091)
  t943 = (extract<31:0>(v21688) + zext<?>(v21858))
  t944 = (v21864 & 0x1fffff)
  t945 = (v21889 - v21135)
  t946 = extract<31:0>(v21734)
  t947 = (v21905 + zext<?>(v21899))
  t948 = (v21908 & 0x1fffff)
  t949 = (v21210 - v21942)
  t950 = ((((~(v21952) & ~(v21956)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v21799))
  t951 = zext<?>(v21993)
  t952 = extract<63:56>(v22049)
  t953 = extract<55:48>(v22049)
  t954 = extract<47:40>(v22049)
  t955 = extract<39:32>(v22049)
  t956 = extract<31:24>(v22049)
  t957 = extract<23:16>(v22049)
  t958 = extract<15:8>(v22049)
  t959 = (v22069 - v22049)
  t960 = extract<31:0>(v22078)
  t961 = (v22093 + zext<?>(v22087))
  t962 = (v22146 - 0x1e)
  t963 = (v22161 + zext<?>(v22155))
  t964 = extract<63:56>(v20390)
  t965 = extract<55:48>(v20390)
  t966 = extract<47:40>(v20390)
  t967 = extract<39:32>(v20390)
  t968 = extract<31:24>(v20390)
  t969 = extract<23:16>(v20390)
  t970 = extract<15:8>(v20390)
  t971 = (v22585 - v22049)
  t972 = (v22600 + zext<?>(v22594))
  t973 = extract<31:0>((v22984 + v22982))
  t974 = (v22986 & 0x1fffff)
  t975 = (v22991 - 0x110)
  t976 = (extract<31:0>(v23016) + extract<31:0>(v23014))
  t977 = (v23018 & 0x1fffff)
  t978 = (extract<31:0>(v23057) & extract<31:0>(v23014))
  t979 = (v23059 + extract<31:0>(v23067))
  t980 = (v23018 | v23069)
  t981 = (v23078 & 0x1fffff)
  t982 = ((((v23008 == 1) ? 0x1 : 0x0) & ((v23114 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v23125))
  t983 = zext<?>(v23134)
  t984 = (v23159 - v22049)
  t985 = (extract<31:0>(v22078) + zext<?>(v23168))
  t986 = extract<31:0>((v23552 + v23550))
  t987 = (v23554 & 0x1fffff)
  t988 = (v23559 - 0x118)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14133474e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141423a6f: mov rbp, rsp
    rbp = v2783;

    // 0x141423a85: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141423a9c: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141423aab: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x141423afa: mov rax, r8
    rax = v2927;

    // 0x141423afd: mov rbx, r8
    rbx = v2927;

    // 0x141423b00: sub rax, rsi
    rax = t1;

    // 0x141423b08: mov rcx, rdx
    rcx = v2948;

    // 0x141423b0b: mov r11, rdx
    r11 = v2948;

    // 0x141423b12: imul rcx, rax
    rcx = v2933;

    // 0x141423b16: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141423b1e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141423b2d: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141423b3c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141423b4b: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141423b5a: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141423ba2: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x141423bc3: sub rax, rcx
    rax = t2;

    // 0x141423bd0: add rdx, rax
    rdx = t3;

    // 0x141423bd3: imul rdx, r11
    rdx = v3122;

    // 0x141423bd7: add rcx, rsi
    rcx = t4;

    // 0x141423bda: add rcx, rdx
    rcx = t5;

    // 0x141423bfe: mov rcx, rbx
    rcx = v2931;

    // 0x141423c04: mov rdx, rcx
    rdx = v3176;

    // 0x141423c17: imul rsi, r11
    rsi = v3196;

    // 0x141423c57: imul rdx, r11
    rdx = v3269;

    // 0x141423c6b: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x141423c84: mov rcx, r9
    rcx = v3023;

    // 0x141423c87: sub rcx, rdx
    rcx = t6;

    // 0x141423c8a: add rcx, rax
    rcx = t7;

    // 0x141423c97: add rax, rcx
    rax = t8;

    // 0x141423ca1: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x141423ca6: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x141423cb3: mov rsi, rax
    rsi = v3355;

    // 0x141423ce9: mov rdx, rsi
    rdx = v3359;

    // 0x141423cfa: mov r11, rbx
    r11 = v3379;

    // 0x141423d20: mov rcx, rbx
    rcx = v3379;

    // 0x141423d27: mov r15, rsi
    r15 = v3359;

    // 0x141423d4f: mov rcx, rbx
    rcx = v3379;

    // 0x141423d56: mov rdx, rsi
    rdx = v3359;

    // 0x141423d92: mov r14, rsi
    r14 = v3359;

    // 0x141423e4a: mov rax, r8
    rax = v3950;

    // 0x141423e5b: mov r15, rax
    r15 = v4071;

    // 0x141423e5e: mov rsi, rax
    rsi = v4071;

    // 0x141423e61: xor r15, rdx
    r15 = v4078;

    // 0x141423e68: mov rcx, r15
    rcx = v4091;

    // 0x141423e6f: mov rax, r15
    rax = v4091;

    // 0x141423e8a: mov r15, rsi
    r15 = v4082;

    // 0x141423e8d: mov r14, rsi
    r14 = v4082;

    // 0x141423e90: xor r15, rdx
    r15 = v4131;

    // 0x141423e97: mov rcx, r15
    rcx = v4144;

    // 0x141423ea5: mov r12, r15
    r12 = v4144;

    // 0x141423eb9: mov r8, rax
    r8 = v4127;

    // 0x141423ee7: mov r15, r14
    r15 = v4135;

    // 0x141423ef1: xor r15, rdx
    r15 = v4240;

    // 0x141423ef8: mov rcx, r15
    rcx = v4262;

    // 0x141423eff: mov r12, r15
    r12 = v4262;

    // 0x141423f43: mov r15, r14
    r15 = v4135;

    // 0x141423f46: xor r15, rdx
    r15 = v4356;

    // 0x141423f4d: mov rcx, r15
    rcx = v4367;

    // 0x141423f54: mov r12, r15
    r12 = v4367;

    // 0x141423fa8: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3152;

    // 0x14142403b: mov rdx, r13
    rdx = v3368;

    // 0x141424042: mov r8, qword ptr [rbp - 0x18]
    r8 = v3390;

    // 0x141424046: mov rcx, r8
    rcx = v4766;

    // 0x141424067: mov rdx, r13
    rdx = v3368;

    // 0x14142406e: mov rdi, r8
    rdi = v4766;

    // 0x141424071: mov r9, r8
    r9 = v4766;

    // 0x1414240da: mov r8, r9
    r8 = v4838;

    // 0x14142410f: mov rdx, r13
    rdx = v3368;

    // 0x141424116: mov rcx, r8
    rcx = v5019;

    // 0x141424119: mov r9, r8
    r9 = v5019;

    // 0x141424125: mov rdx, rax
    rdx = v5142;

    // 0x14142412c: or r10, rdx
    r10 = v5146;

    // 0x14142412f: mov r14, qword ptr [rbp - 0x38]
    r14 = v3730;

    // 0x141424133: mov r11, r14
    r11 = v5160;

    // 0x14142413a: mov r8, rbx
    r8 = v3379;

    // 0x141424146: mov rdi, r13
    rdi = v3368;

    // 0x141424151: mov rdi, r14
    rdi = v5160;

    // 0x141424160: mov r9, rbx
    r9 = v3379;

    // 0x14142419c: or r10, rcx
    r10 = v5304;

    // 0x1414241ac: mov rcx, rdx
    rcx = v5339;

    // 0x1414241c0: or r10, rcx
    r10 = v5343;

    // 0x141424216: or r10, rax
    r10 = v5481;

    // 0x141424219: mov rax, rbx
    rax = v3379;

    // 0x141424220: mov rcx, r14
    rcx = v5160;

    // 0x14142422c: mov rax, rsi
    rax = v5530;

    // 0x141424240: or r10, rax
    r10 = v5534;

    // 0x141424248: mov rax, rbx
    rax = v3379;

    // 0x14142424f: mov r15, r14
    r15 = v5160;

    // 0x141424289: or r10, rax
    r10 = v5661;

    // 0x141424292: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3390;

    // 0x1414242a0: mov rax, rsi
    rax = v5712;

    // 0x1414242b4: or r10, rax
    r10 = v5716;

    // 0x1414242fc: or r10, rax
    r10 = v5843;

    // 0x141424309: mov r12, r10
    r12 = v5859;

    // 0x14142430c: xor r12, rax
    r12 = v5866;

    // 0x141424313: mov rcx, r12
    rcx = v5877;

    // 0x14142431a: mov rdx, r12
    rdx = v5877;

    // 0x141424335: mov rsi, r10
    rsi = v5859;

    // 0x141424338: xor rsi, rax
    rsi = v5917;

    // 0x14142433f: mov rcx, rsi
    rcx = v5928;

    // 0x141424346: mov r12, rsi
    r12 = v5928;

    // 0x14142435a: mov r15, rdx
    r15 = v5913;

    // 0x141424386: mov rax, r10
    rax = v5859;

    // 0x141424389: xor rax, r12
    rax = v6013;

    // 0x141424390: mov rcx, rax
    rcx = v6024;

    // 0x141424397: mov rsi, rax
    rsi = v6024;

    // 0x1414243b6: mov r12, r15
    r12 = v5975;

    // 0x141424401: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3152;

    // 0x14142443e: mov rdi, rsi
    rdi = v6215;

    // 0x1414244dc: mov rax, rbx
    rax = v3379;

    // 0x1414244e3: mov rcx, r14
    rcx = v5160;

    // 0x14142453d: mov r9, qword ptr [rbp - 0x18]
    r9 = v3390;

    // 0x141424548: mov rax, r8
    rax = v6755;

    // 0x14142454f: or r11, rax
    r11 = v6759;

    // 0x1414245a0: or r11, rax
    r11 = v6897;

    // 0x1414245b3: mov rax, rsi
    rax = v6937;

    // 0x1414245c7: or r11, rax
    r11 = v6941;

    // 0x14142460f: or r11, rax
    r11 = v7077;

    // 0x141424612: mov rax, r9
    rax = v6745;

    // 0x141424619: mov rcx, r13
    rcx = v3368;

    // 0x141424625: mov rax, rsi
    rax = v7117;

    // 0x141424639: or r11, rax
    r11 = v7121;

    // 0x141424641: mov rax, r9
    rax = v6745;

    // 0x141424648: mov rdx, r13
    rdx = v3368;

    // 0x141424681: or r11, rax
    r11 = v7257;

    // 0x141424691: mov rax, r13
    rax = v3368;

    // 0x141424698: mov rcx, r9
    rcx = v6745;

    // 0x1414246a6: mov rax, rsi
    rax = v7308;

    // 0x1414246ad: or r11, rax
    r11 = v7312;

    // 0x1414246f8: or r11, rax
    r11 = v7442;

    // 0x141424705: mov rdx, r11
    rdx = v7449;

    // 0x141424708: xor rdx, rax
    rdx = v7456;

    // 0x14142470f: mov rcx, rdx
    rcx = v7467;

    // 0x141424716: mov r15, rdx
    r15 = v7467;

    // 0x141424731: mov rdx, r11
    rdx = v7449;

    // 0x141424734: xor rdx, rax
    rdx = v7507;

    // 0x14142473b: mov rcx, rdx
    rcx = v7518;

    // 0x141424742: mov rsi, rdx
    rsi = v7518;

    // 0x141424781: mov rdx, r11
    rdx = v7449;

    // 0x141424784: xor rdx, rax
    rdx = v7601;

    // 0x14142478b: mov rcx, rdx
    rcx = v7612;

    // 0x141424792: mov rsi, rdx
    rsi = v7612;

    // 0x1414247d3: mov rdx, r10
    rdx = v5859;

    // 0x1414247d6: xor rdx, rax
    rdx = v7707;

    // 0x1414247dd: mov rcx, rdx
    rcx = v7718;

    // 0x1414247e4: mov rsi, rdx
    rsi = v7718;

    // 0x141424821: mov rdx, r11
    rdx = v7449;

    // 0x141424824: xor rdx, rax
    rdx = v7801;

    // 0x14142482b: mov rcx, rdx
    rcx = v7812;

    // 0x141424832: mov rsi, rdx
    rsi = v7812;

    // 0x14142487a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3332;

    // 0x141424881: imul rdx, rcx
    rdx = v7944;

    // 0x141424896: mov rax, r12
    rax = v7954;

    // 0x141424899: sub rax, rdx
    rax = t9;

    // 0x14142489c: add rdx, r14
    rdx = t10;

    // 0x14142489f: mov r9, qword ptr [rbp - 0x30]
    r9 = v2948;

    // 0x1414248a3: imul rax, r9
    rax = v7964;

    // 0x1414248b5: mov rsi, rax
    rsi = v7986;

    // 0x1414248d6: add r8, rax
    r8 = v8038;

    // 0x1414248d9: imul r8, rcx
    r8 = v8046;

    // 0x1414248dd: mov rax, r12
    rax = v7954;

    // 0x1414248e6: imul rax, r9
    rax = v8060;

    // 0x1414248ee: mov rax, r13
    rax = v8080;

    // 0x1414248fa: lea r8, [rsi + r13]
    r8 = v8091;

    // 0x14142490e: add r8, rax
    r8 = v8125;

    // 0x141424911: imul r8, rcx
    r8 = v8133;

    // 0x141424915: mov rax, r12
    rax = v7954;

    // 0x14142491e: imul rax, r9
    rax = v8147;

    // 0x141424926: mov rsi, rax
    rsi = v8167;

    // 0x141424944: add r8, rax
    r8 = v8217;

    // 0x141424947: imul r8, rcx
    r8 = v8225;

    // 0x14142494b: mov rax, r12
    rax = v7954;

    // 0x141424954: imul rax, r9
    rax = v8239;

    // 0x141424975: add rsi, rax
    rsi = v8300;

    // 0x141424978: imul rsi, rcx
    rsi = v8308;

    // 0x14142498c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3023;

    // 0x141424990: mov rsi, rdi
    rsi = v8338;

    // 0x141424993: xor rsi, rax
    rsi = t11;

    // 0x141424996: imul rsi, rax
    rsi = t12;

    // 0x14142499a: mov rcx, rsi
    rcx = v8349;

    // 0x14142499d: shr rcx, 0x3c
    rcx = t13;

    // 0x1414249a1: mov rdx, rsi
    rdx = v8349;

    // 0x1414249a4: shr rdx, 0x20
    rdx = t14;

    // 0x1414249a8: shr rdx, cl
    rdx = t15;

    // 0x1414249ab: imul r12, r9
    r12 = v8328;

    // 0x1414249af: xor rdx, rsi
    rdx = t16;

    // 0x1414249b2: imul rdx, rax
    rdx = t17;

    // 0x1414249c0: mov rsi, rdi
    rsi = v8338;

    // 0x1414249c3: xor rsi, rax
    rsi = t18;

    // 0x1414249c6: imul rsi, rax
    rsi = t19;

    // 0x1414249ca: mov rcx, rsi
    rcx = v8404;

    // 0x1414249cd: shr rcx, 0x3c
    rcx = t20;

    // 0x1414249d1: mov r8, rsi
    r8 = v8404;

    // 0x1414249d4: shr r8, 0x20
    r8 = t21;

    // 0x1414249d8: shr r8, cl
    r8 = t22;

    // 0x1414249db: xor r8, rsi
    r8 = t23;

    // 0x1414249de: imul r8, rax
    r8 = t24;

    // 0x1414249e2: xor r8, rdx
    r8 = t25;

    // 0x1414249ef: add rax, r8
    rax = t26;

    // 0x1414249fc: mov r9, rdi
    r9 = v8338;

    // 0x1414249ff: xor r9, rsi
    r9 = t27;

    // 0x141424a02: imul r9, rsi
    r9 = t28;

    // 0x141424a06: mov rcx, r9
    rcx = v8472;

    // 0x141424a09: shr rcx, 0x3c
    rcx = t29;

    // 0x141424a0d: mov r8, r9
    r8 = v8472;

    // 0x141424a10: shr r8, 0x20
    r8 = t30;

    // 0x141424a14: shr r8, cl
    r8 = t31;

    // 0x141424a17: xor r8, r9
    r8 = t32;

    // 0x141424a1a: imul r8, rsi
    r8 = t33;

    // 0x141424a1e: xor r8, rdx
    r8 = t34;

    // 0x141424a2b: mov r9, rdi
    r9 = v8338;

    // 0x141424a2e: xor r9, rsi
    r9 = t35;

    // 0x141424a31: imul r9, rsi
    r9 = t36;

    // 0x141424a35: mov rcx, r9
    rcx = v8530;

    // 0x141424a38: shr rcx, 0x3c
    rcx = t37;

    // 0x141424a3c: mov rbx, r9
    rbx = v8530;

    // 0x141424a3f: shr rbx, 0x20
    rbx = t38;

    // 0x141424a43: shr rbx, cl
    rbx = t39;

    // 0x141424a50: xor rcx, r8
    rcx = t40;

    // 0x141424a53: xor rbx, r9
    rbx = t41;

    // 0x141424a56: imul rbx, rsi
    rbx = t42;

    // 0x141424a5a: xor rbx, rdx
    rbx = t43;

    // 0x141424a67: xor rsi, rbx
    rsi = t44;

    // 0x141424a6c: or rsi, rcx
    rsi = t45;

    // 0x141424a6f: sete bl
    rbx = t46;

    // 0x141424a7c: xor rdi, rsi
    rdi = t47;

    // 0x141424a7f: imul rdi, rsi
    rdi = t48;

    // 0x141424a83: mov rcx, rdi
    rcx = v8620;

    // 0x141424a86: shr rcx, 0x3c
    rcx = t49;

    // 0x141424a8a: mov r8, rdi
    r8 = v8620;

    // 0x141424a8d: shr r8, 0x20
    r8 = t50;

    // 0x141424a91: shr r8, cl
    r8 = t51;

    // 0x141424a94: xor r8, rdi
    r8 = t52;

    // 0x141424a97: imul r8, rsi
    r8 = t53;

    // 0x141424a9b: xor r8, rdx
    r8 = t54;

    // 0x141424ab5: sete dl
    rdx = t55;

    // 0x141424ab8: and edx, ebx
    rdx = t56;

    // 0x141424aba: imul rdx, rax
    rdx = t57;

    // 0x141424ac8: sub rsi, rdx
    rsi = t58;

    // 0x141424ad5: xor r10, r12
    r10 = v8721;

    // 0x141424adc: mov rcx, r10
    rcx = v8730;

    // 0x141424ae3: mov r9, r10
    r9 = v8730;

    // 0x141424aed: mov rax, qword ptr [rbp - 0x60]
    rax = v2857;

    // 0x141424af6: mov r14, rcx
    r14 = v8763;

    // 0x141424afd: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4135;

    // 0x141424b0e: xor rdi, r8
    rdi = v8785;

    // 0x141424b15: mov rcx, rdi
    rcx = v8794;

    // 0x141424b1c: mov rbx, rdi
    rbx = v8794;

    // 0x141424b26: imul rsi, r14
    rsi = v8713;

    // 0x141424b2a: add rsi, rdx
    rsi = t59;

    // 0x141424b5f: xor r11, rax
    r11 = v8901;

    // 0x141424b66: mov rcx, r11
    rcx = v8910;

    // 0x141424b6d: mov r10, r11
    r10 = v8910;

    // 0x141424b97: mov rcx, r10
    rcx = v8982;

    // 0x141424b9a: mov r14, r10
    r14 = v8982;

    // 0x141424ba4: sub rcx, rsi
    rcx = t60;

    // 0x141424bb1: add rax, rcx
    rax = t61;

    // 0x141424bb4: mov rdx, rax
    rdx = v9015;

    // 0x141424bc1: mov r9, r13
    r9 = v8080;

    // 0x141424bc4: xor r9, r8
    r9 = v9025;

    // 0x141424bcb: mov rcx, r9
    rcx = v9036;

    // 0x141424bd2: mov rdi, r9
    rdi = v9036;

    // 0x141424be9: mov r11, r13
    r11 = v8080;

    // 0x141424bec: xor r11, r10
    r11 = v9072;

    // 0x141424bf3: mov rcx, r11
    rcx = v9083;

    // 0x141424bfa: mov r9, r11
    r9 = v9083;

    // 0x141424c1c: mov r10, r13
    r10 = v8080;

    // 0x141424c1f: xor r10, r8
    r10 = v9134;

    // 0x141424c26: mov rcx, r10
    rcx = v9145;

    // 0x141424c2d: mov r11, r10
    r11 = v9145;

    // 0x141424c44: mov rbx, rcx
    rbx = v9176;

    // 0x141424c7b: xor r13, r9
    r13 = v9243;

    // 0x141424c82: mov rcx, r13
    rcx = v9252;

    // 0x141424c89: mov r10, r13
    r10 = v9252;

    // 0x141424cc4: mov r11, qword ptr [rbp - 0x68]
    r11 = v8684;

    // 0x141424cc8: mov r9, r11
    r9 = v9337;

    // 0x141424ccb: xor r9, r8
    r9 = v9335;

    // 0x141424cd2: mov rcx, r9
    rcx = v9348;

    // 0x141424cd9: mov rdi, r9
    rdi = v9348;

    // 0x141424cf4: mov r10, r11
    r10 = v9337;

    // 0x141424cf7: xor r10, r8
    r10 = v9388;

    // 0x141424cfe: mov rcx, r10
    rcx = v9399;

    // 0x141424d05: mov r9, r10
    r9 = v9399;

    // 0x141424d64: imul rdx, rax
    rdx = v9023;

    // 0x141424d95: mov r10, r11
    r10 = v9337;

    // 0x141424d98: mov rdx, r11
    rdx = v9337;

    // 0x141424d9b: xor r10, r9
    r10 = v9594;

    // 0x141424da2: mov rcx, r10
    rcx = v9607;

    // 0x141424da9: mov r11, r10
    r11 = v9607;

    // 0x141424de1: mov r10, rdx
    r10 = v9598;

    // 0x141424de4: xor r10, r9
    r10 = v9680;

    // 0x141424deb: mov rcx, r10
    rcx = v9691;

    // 0x141424df2: mov r11, r10
    r11 = v9691;

    // 0x141424e47: xor rdx, r9
    rdx = v9821;

    // 0x141424e4e: mov rcx, rdx
    rcx = v9830;

    // 0x141424e55: mov r11, rdx
    r11 = v9830;

    // 0x141424e65: mov rax, rcx
    rax = v9861;

    // 0x141424e8a: mov rcx, r11
    rcx = v9909;

    // 0x141424e8d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8827;

    // 0x141424e91: sub rcx, rbx
    rcx = t62;

    // 0x141424e94: add rcx, r14
    rcx = t63;

    // 0x141424e97: mov r14, qword ptr [rbp - 0x30]
    r14 = v9546;

    // 0x141424e9b: sub rcx, r14
    rcx = t64;

    // 0x141424ea8: add rdx, rcx
    rdx = t65;

    // 0x141424eb5: mov r11, qword ptr [rbp - 0x88]
    r11 = v2984;

    // 0x141424ebc: mov r9, r11
    r9 = v9969;

    // 0x141424ebf: xor r9, r8
    r9 = t66;

    // 0x141424ec2: imul r9, r8
    r9 = t67;

    // 0x141424ec6: mov rcx, r9
    rcx = v9980;

    // 0x141424ec9: shr rcx, 0x3c
    rcx = t68;

    // 0x141424ecd: mov rdi, r9
    rdi = v9980;

    // 0x141424ed0: shr rdi, 0x20
    rdi = t69;

    // 0x141424ed4: shr rdi, cl
    rdi = t70;

    // 0x141424ed7: xor rdi, r9
    rdi = t71;

    // 0x141424ee4: mov r10, r11
    r10 = v9969;

    // 0x141424ee7: mov rsi, r11
    rsi = v9969;

    // 0x141424eea: xor r10, r9
    r10 = t72;

    // 0x141424eed: imul r10, r9
    r10 = t73;

    // 0x141424ef1: mov rcx, r10
    rcx = v10029;

    // 0x141424ef4: shr rcx, 0x3c
    rcx = t74;

    // 0x141424ef8: mov r11, r10
    r11 = v10029;

    // 0x141424efb: shr r11, 0x20
    r11 = t75;

    // 0x141424eff: shr r11, cl
    r11 = t76;

    // 0x141424f02: imul rdi, r8
    rdi = t77;

    // 0x141424f06: xor r11, r10
    r11 = t78;

    // 0x141424f09: imul r11, r9
    r11 = t79;

    // 0x141424f0d: imul rdx, rax
    rdx = v9959;

    // 0x141424f11: mov rax, qword ptr [rbp - 0x60]
    rax = v2857;

    // 0x141424f21: lea r8, [r14 + rdx]
    r8 = t80;

    // 0x141424f25: add r8, rbx
    r8 = t81;

    // 0x141424f32: sub r9, r8
    r9 = t82;

    // 0x141424f3f: imul r9, rax
    r9 = v10102;

    // 0x141424f43: xor r11, rdi
    r11 = t83;

    // 0x141424f53: sete r13b
    r13 = t84;

    // 0x141424f65: mov r11, rsi
    r11 = v10020;

    // 0x141424f68: xor r11, r10
    r11 = t85;

    // 0x141424f6b: imul r11, r10
    r11 = t86;

    // 0x141424f6f: mov rcx, r11
    rcx = v10161;

    // 0x141424f72: shr rcx, 0x3c
    rcx = t87;

    // 0x141424f76: mov r14, r11
    r14 = v10161;

    // 0x141424f79: shr r14, 0x20
    r14 = t88;

    // 0x141424f7d: shr r14, cl
    r14 = t89;

    // 0x141424f80: xor r14, r11
    r14 = t90;

    // 0x141424f83: imul r14, r10
    r14 = t91;

    // 0x141424f87: xor r14, rdi
    r14 = t92;

    // 0x141424f97: sete r14b
    r14 = t93;

    // 0x141424fa9: mov r11, rsi
    r11 = v10020;

    // 0x141424fac: xor r11, r10
    r11 = t94;

    // 0x141424faf: imul r11, r10
    r11 = t95;

    // 0x141424fb3: mov rcx, r11
    rcx = v10235;

    // 0x141424fb6: shr rcx, 0x3c
    rcx = t96;

    // 0x141424fba: mov r15, r11
    r15 = v10235;

    // 0x141424fbd: shr r15, 0x20
    r15 = t97;

    // 0x141424fc1: shr r15, cl
    r15 = t98;

    // 0x141424fc4: xor r15, r11
    r15 = t99;

    // 0x141424fc7: imul r15, r10
    r15 = t100;

    // 0x141424fcb: xor r15, rdi
    r15 = t101;

    // 0x141424fdb: sete r15b
    r15 = t102;

    // 0x141424fed: mov r11, rsi
    r11 = v10020;

    // 0x141424ff0: xor r11, r10
    r11 = t103;

    // 0x141424ff3: imul r11, r10
    r11 = t104;

    // 0x141424ff7: mov rcx, r11
    rcx = v10309;

    // 0x141424ffa: shr rcx, 0x3c
    rcx = t105;

    // 0x141424ffe: mov rbx, r11
    rbx = v10309;

    // 0x141425001: shr rbx, 0x20
    rbx = t106;

    // 0x141425005: shr rbx, cl
    rbx = t107;

    // 0x141425008: xor rbx, r11
    rbx = t108;

    // 0x14142500b: imul rbx, r10
    rbx = t109;

    // 0x14142500f: xor rbx, rdi
    rbx = t110;

    // 0x141425019: mov rcx, rbx
    rcx = v10349;

    // 0x14142501c: sub rcx, qword ptr [rbp - 0x20]
    rcx = t111;

    // 0x141425020: sub rcx, qword ptr [rbp - 0x30]
    rcx = t112;

    // 0x141425024: sub rcx, rdx
    rcx = t113;

    // 0x141425027: sub rcx, r9
    rcx = t114;

    // 0x141425034: add rdx, rcx
    rdx = t115;

    // 0x141425037: add r8, qword ptr [rbp - 0x138]
    r8 = t116;

    // 0x14142503e: add r8, r9
    r8 = t117;

    // 0x14142504b: add rax, r8
    rax = t118;

    // 0x14142504e: mov r9, rax
    r9 = v10429;

    // 0x141425051: mov rax, qword ptr [rbp - 0x198]
    rax = v5468;

    // 0x141425061: mov rcx, rax
    rcx = v10448;

    // 0x141425064: mov eax, r14d
    rax = t119;

    // 0x141425067: and al, r13b
    rax = t120;

    // 0x14142506a: and al, r15b
    rax = t121;

    // 0x14142506d: movzx eax, al
    rax = t122;

    // 0x141425070: and eax, r12d
    rax = t123;

    // 0x141425077: imul rdx, rax
    rdx = t124;

    // 0x141425088: mov r8, rax
    r8 = v10502;

    // 0x14142508b: xor r8, rsi
    r8 = v10504;

    // 0x141425092: mov rcx, r8
    rcx = v10515;

    // 0x141425099: mov rdi, r8
    rdi = v10515;

    // 0x1414250a3: add r9, rdx
    r9 = t125;

    // 0x1414250bb: mov r8, rax
    r8 = v10502;

    // 0x1414250be: xor r8, rsi
    r8 = v10574;

    // 0x1414250c5: mov rcx, r8
    rcx = v10585;

    // 0x1414250cc: mov rdx, r8
    rdx = v10585;

    // 0x1414250f7: mov r8, rax
    r8 = v10502;

    // 0x1414250fa: xor r8, rdi
    r8 = v10641;

    // 0x141425101: mov rcx, r8
    rcx = v10652;

    // 0x141425108: mov r9, r8
    r9 = v10652;

    // 0x141425133: xor rax, r8
    rax = v10708;

    // 0x14142513a: mov rcx, rax
    rcx = v10717;

    // 0x141425141: mov r9, rax
    r9 = v10717;

    // 0x14142514b: or rdi, rsi
    rdi = v10634;

    // 0x141425165: or rax, rdi
    rax = v10746;

    // 0x141425187: mov r8, rdx
    r8 = v10806;

    // 0x14142518a: xor r8, rdi
    r8 = v10808;

    // 0x141425191: mov rcx, r8
    rcx = v10819;

    // 0x141425198: mov rsi, r8
    rsi = v10819;

    // 0x1414251af: mov r10, rdx
    r10 = v10806;

    // 0x1414251b2: xor r10, r9
    r10 = v10855;

    // 0x1414251b9: mov rcx, r10
    rcx = v10866;

    // 0x1414251c0: mov r8, r10
    r8 = v10866;

    // 0x1414251e2: mov r9, rdx
    r9 = v10806;

    // 0x1414251e5: xor r9, rdi
    r9 = v10917;

    // 0x1414251ec: mov rcx, r9
    rcx = v10928;

    // 0x1414251f3: mov r10, r9
    r10 = v10928;

    // 0x141425221: or r8, rcx
    r8 = v10959;

    // 0x14142522e: xor rdx, rdi
    rdx = v11000;

    // 0x141425235: mov rcx, rdx
    rcx = v11009;

    // 0x14142523c: mov r9, rdx
    r9 = v11009;

    // 0x141425261: or rcx, r8
    rcx = v10993;

    // 0x141425268: mov rcx, qword ptr [rbp - 0x178]
    rcx = v7064;

    // 0x141425288: mov r9, rdx
    r9 = v11113;

    // 0x14142528b: xor r9, r8
    r9 = v11115;

    // 0x141425292: mov rcx, r9
    rcx = v11126;

    // 0x141425299: mov rsi, r9
    rsi = v11126;

    // 0x1414252bb: mov r8, rdx
    r8 = v11113;

    // 0x1414252be: xor r8, rax
    r8 = v11176;

    // 0x1414252c5: mov rcx, r8
    rcx = v11187;

    // 0x1414252cc: mov rdi, r8
    rdi = v11187;

    // 0x1414252ea: mov r9, rdx
    r9 = v11113;

    // 0x1414252ed: xor r9, r8
    r9 = v11234;

    // 0x1414252f4: mov rcx, r9
    rcx = v11245;

    // 0x1414252fb: mov rax, r9
    rax = v11245;

    // 0x141425326: xor rdx, rdi
    rdx = v11301;

    // 0x14142532d: mov rcx, rdx
    rcx = v11310;

    // 0x141425334: mov r8, rdx
    r8 = v11310;

    // 0x14142534b: or rcx, r10
    rcx = v11276;

    // 0x141425367: or rax, rcx
    rax = v11348;

    // 0x141425382: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v4651;

    // 0x141425389: mov rdi, r9
    rdi = v11416;

    // 0x14142538c: xor rdi, rsi
    rdi = v11414;

    // 0x141425393: mov rcx, rdi
    rcx = v11427;

    // 0x14142539a: mov rax, rdi
    rax = v11427;

    // 0x1414253b8: mov rsi, r9
    rsi = v11416;

    // 0x1414253bb: xor rsi, rdx
    rsi = v11475;

    // 0x1414253c2: mov rcx, rsi
    rcx = v11486;

    // 0x1414253c9: mov rdi, rsi
    rdi = v11486;

    // 0x1414253f4: mov rdi, r9
    rdi = v11416;

    // 0x1414253f7: xor rdi, rsi
    rdi = v11542;

    // 0x1414253fe: mov rcx, rdi
    rcx = v11553;

    // 0x141425405: mov r8, rdi
    r8 = v11553;

    // 0x141425430: mov r8, r9
    r8 = v11416;

    // 0x141425433: xor r8, rdi
    r8 = v11609;

    // 0x14142543a: mov rcx, r8
    rcx = v11620;

    // 0x14142543d: mov r9, r8
    r9 = v11620;

    // 0x14142544b: or rsi, rdx
    rsi = v11535;

    // 0x141425467: or rax, rsi
    rax = v11649;

    // 0x141425489: mov r13, qword ptr [rbp - 0x60]
    r13 = v2857;

    // 0x1414254bd: mov rax, rdi
    rax = v11779;

    // 0x1414254c3: mov r9, rax
    r9 = v11790;

    // 0x1414254de: mov r14, qword ptr [rbp - 0x208]
    r14 = v2831;

    // 0x1414254e5: sub r9, r14
    r9 = v11795;

    // 0x1414254e8: mov rbx, qword ptr [rbp - 0x210]
    rbx = v2805;

    // 0x1414254ef: sbb r15, rbx
    r15 = v11815;

    // 0x1414254f2: mov r8, r15
    r8 = v11835;

    // 0x1414254f5: mov rax, qword ptr [rbp - 0x18]
    rax = v8763;

    // 0x1414254f9: imul r8, rax
    r8 = v11843;

    // 0x1414254fd: mov rsi, r9
    rsi = v11825;

    // 0x141425500: imul rsi, rax
    rsi = v11851;

    // 0x141425504: mov r10, rsi
    r10 = v11853;

    // 0x141425507: add r10, r14
    r10 = v11857;

    // 0x14142550a: mov r11, r8
    r11 = v11847;

    // 0x14142550d: adc r11, rbx
    r11 = v11867;

    // 0x14142552c: mov rax, rdi
    rax = v11779;

    // 0x141425538: sub rax, r14
    rax = v11891;

    // 0x14142553b: sbb r12, rbx
    r12 = v11904;

    // 0x14142553e: mov rdi, rsi
    rdi = v11853;

    // 0x141425574: imul r12, rcx
    r12 = v11956;

    // 0x141425578: imul rax, rcx
    rax = v11948;

    // 0x1414255c0: imul r15, rcx
    r15 = v12139;

    // 0x1414255c4: imul r9, rcx
    r9 = v12131;

    // 0x1414255ce: mov al, byte ptr [rbp - 4]
    rax = t126;

    // 0x1414255d1: and al, byte ptr [rbp - 3]
    rax = t127;

    // 0x1414255d4: and al, byte ptr [rbp - 5]
    rax = t128;

    // 0x1414255d7: movzx eax, al
    rax = t129;

    // 0x1414255da: mov rsi, r13
    rsi = v11736;

    // 0x1414255dd: or eax, esi
    rax = t130;

    // 0x1414255df: and eax, dword ptr [rbp - 0x90]
    rax = t131;

    // 0x1414255ef: imul rbx, rax
    rbx = t132;

    // 0x1414255f3: imul rdi, rax
    rdi = t133;

    // 0x1414255f7: add rdi, r10
    rdi = t134;

    // 0x141425601: adc rbx, r11
    rbx = t135;

    // 0x141425608: mov rcx, qword ptr [rbp - 0x148]
    rcx = v9749;

    // 0x14142560f: or rcx, qword ptr [rbp - 0x158]
    rcx = v9570;

    // 0x141425616: mov r13, qword ptr [rbp - 0x20]
    r13 = v10480;

    // 0x14142561a: mov rax, r13
    rax = v12302;

    // 0x14142561d: mov r14, qword ptr [rbp - 0x140]
    r14 = v10110;

    // 0x141425624: or rax, r14
    rax = t136;

    // 0x141425627: mov rbx, rax
    rbx = v12308;

    // 0x14142562a: or rcx, qword ptr [rbp - 0x150]
    rcx = v9656;

    // 0x141425631: setne al
    rax = t137;

    // 0x141425634: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4337;

    // 0x141425642: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4221;

    // 0x14142564b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4440;

    // 0x141425654: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6114;

    // 0x14142565a: mov r11, qword ptr [rbp - 0x190]
    r11 = v7782;

    // 0x141425666: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v5994;

    // 0x141425672: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v7683;

    // 0x14142567e: mov r9, qword ptr [rbp - 0x188]
    r9 = v7883;

    // 0x14142568a: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v7582;

    // 0x1414256a4: mov r15, qword ptr [rbp - 0xa0]
    r15 = v9528;

    // 0x1414256b3: or rcx, rbx
    rcx = v12315;

    // 0x1414256c0: imul rax, rcx
    rax = t138;

    // 0x1414256ce: add rdx, rax
    rdx = t139;

    // 0x1414256d1: imul rdx, qword ptr [rbp - 0x218]
    rdx = t140;

    // 0x1414256e7: imul rax, rcx
    rax = t141;

    // 0x1414256f5: add rcx, rax
    rcx = t142;

    // 0x1414256f8: imul rcx, qword ptr [rbp - 0x88]
    rcx = t143;

    // 0x141425707: mov rcx, r14
    rcx = v12306;

    // 0x14142570d: mov r8, qword ptr [rbp - 0x220]
    r8 = v2997;

    // 0x141425714: mov r14, qword ptr [rbp - 0x68]
    r14 = v8684;

    // 0x141425718: sub r8, r14
    r8 = v12542;

    // 0x14142571d: mov rdx, qword ptr [rbp - 0x160]
    rdx = v9301;

    // 0x14142572e: mov rsi, qword ptr [rbp - 0x170]
    rsi = v9230;

    // 0x14142573a: or rdx, r13
    rdx = t144;

    // 0x14142573d: or rdx, qword ptr [rbp - 0xb8]
    rdx = v12583;

    // 0x141425744: or rdx, qword ptr [rbp - 0xc0]
    rdx = v12590;

    // 0x14142574b: or rdx, qword ptr [rbp - 0xb0]
    rdx = v12597;

    // 0x141425752: or rdx, qword ptr [rbp - 0x80]
    rdx = v12604;

    // 0x141425756: or rdx, r11
    rdx = v12611;

    // 0x141425759: or rdx, r12
    rdx = v12618;

    // 0x14142575c: or rdx, r10
    rdx = v12625;

    // 0x14142575f: or rdx, r9
    rdx = v12632;

    // 0x141425762: or rdx, rdi
    rdx = v12639;

    // 0x141425765: or rdx, rsi
    rdx = v12646;

    // 0x141425768: mov r10, qword ptr [rbp - 0x98]
    r10 = v9861;

    // 0x14142576f: or rdx, r10
    rdx = t145;

    // 0x141425776: mov r11, rdx
    r11 = v12669;

    // 0x141425779: mov rdx, qword ptr [rbp - 0x228]
    rdx = v2844;

    // 0x141425780: mov rsi, qword ptr [rbp - 0x230]
    rsi = v3088;

    // 0x141425787: sub rdx, rsi
    rdx = t146;

    // 0x141425791: mov r8, rbx
    r8 = v12315;

    // 0x141425794: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8763;

    // 0x141425798: or r8, rdi
    r8 = t147;

    // 0x14142579b: or r8, r15
    r8 = t148;

    // 0x14142579e: or r8, r10
    r8 = t149;

    // 0x1414257a1: imul r8, rdx
    r8 = t150;

    // 0x1414257a5: add r8, rsi
    r8 = t151;

    // 0x1414257bd: mov r9, qword ptr [rbp - 0x238]
    r9 = v3010;

    // 0x1414257c4: sub rax, r9
    rax = t152;

    // 0x1414257d1: add rsi, rax
    rsi = t153;

    // 0x1414257d4: or r15, rdi
    r15 = v12446;

    // 0x1414257e1: mov r8, r14
    r8 = v12544;

    // 0x1414257e4: xor r8, rdi
    r8 = v12782;

    // 0x1414257eb: mov rcx, r8
    rcx = v12793;

    // 0x1414257f2: mov rdx, r8
    rdx = v12793;

    // 0x1414257f9: shr rdx, cl
    rdx = v12808;

    // 0x1414257fc: imul r15, rsi
    r15 = v12767;

    // 0x141425807: add r11, r14
    r11 = v12544;

    // 0x14142581b: xor r14, rsi
    r14 = v12856;

    // 0x141425822: mov rcx, r14
    rcx = v12865;

    // 0x141425829: mov rdi, r14
    rdi = v12865;

    // 0x141425858: mov rcx, r9
    rcx = v12755;

    // 0x14142585b: sub rdx, r9
    rdx = t154;

    // 0x14142585e: sub rdx, r15
    rdx = t155;

    // 0x14142586b: add rsi, rdx
    rsi = t156;

    // 0x14142586e: imul rsi, r10
    rsi = v12947;

    // 0x141425872: add rsi, r15
    rsi = t157;

    // 0x141425875: add rcx, rsi
    rcx = t158;

    // 0x141425878: neg rsi
    rsi = t159;

    // 0x14142587b: imul rsi, rbx
    rsi = t160;

    // 0x14142587f: add rsi, rcx
    rsi = t161;

    // 0x141425889: mov rax, qword ptr [rbp - 0x1b8]
    rax = v6884;

    // 0x1414258a6: mov rsi, rax
    rsi = v13023;

    // 0x1414258a9: xor rsi, rdx
    rsi = v13025;

    // 0x1414258b0: mov rcx, rsi
    rcx = v13036;

    // 0x1414258b7: mov r8, rsi
    r8 = v13036;

    // 0x1414258e0: mov r9, rax
    r9 = v13023;

    // 0x1414258e3: xor r9, rdx
    r9 = v13085;

    // 0x1414258ea: mov rcx, r9
    rcx = v13096;

    // 0x1414258f1: mov rsi, r9
    rsi = v13096;

    // 0x14142591c: mov r9, rax
    r9 = v13023;

    // 0x14142591f: xor r9, r8
    r9 = v13152;

    // 0x141425926: mov rcx, r9
    rcx = v13163;

    // 0x14142592d: mov r10, r9
    r10 = v13163;

    // 0x141425958: xor rax, r9
    rax = v13219;

    // 0x14142595f: mov rcx, rax
    rcx = v13228;

    // 0x141425966: mov r10, rax
    r10 = v13228;

    // 0x141425970: or r8, rdx
    r8 = v13145;

    // 0x14142598a: or rax, r8
    rax = v13257;

    // 0x141425990: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v5830;

    // 0x1414259ad: mov r8, rsi
    r8 = v13317;

    // 0x1414259b0: xor r8, rdx
    r8 = v13319;

    // 0x1414259b7: mov rcx, r8
    rcx = v13330;

    // 0x1414259be: mov r9, r8
    r9 = v13330;

    // 0x1414259d5: mov r11, rsi
    r11 = v13317;

    // 0x1414259d8: xor r11, r10
    r11 = v13366;

    // 0x1414259df: mov rcx, r11
    rcx = v13377;

    // 0x1414259e6: mov r8, r11
    r8 = v13377;

    // 0x141425a08: mov r10, rsi
    r10 = v13317;

    // 0x141425a0b: xor r10, rdx
    r10 = v13428;

    // 0x141425a12: mov rcx, r10
    rcx = v13439;

    // 0x141425a19: mov r11, r10
    r11 = v13439;

    // 0x141425a47: or r9, rcx
    r9 = v13470;

    // 0x141425a54: xor rsi, rdx
    rsi = v13511;

    // 0x141425a5b: mov rcx, rsi
    rcx = v13520;

    // 0x141425a62: mov r10, rsi
    r10 = v13520;

    // 0x141425a87: or rcx, r9
    rcx = v13504;

    // 0x141425aad: mov r11, r8
    r11 = v13624;

    // 0x141425ab0: xor r11, r10
    r11 = v13626;

    // 0x141425ab7: mov rcx, r11
    rcx = v13637;

    // 0x141425abe: mov r9, r11
    r9 = v13637;

    // 0x141425ade: mov r10, r8
    r10 = v13624;

    // 0x141425ae1: xor r10, rax
    r10 = v13687;

    // 0x141425ae8: mov rcx, r10
    rcx = v13698;

    // 0x141425aef: mov rdx, r10
    rdx = v13698;

    // 0x141425b0d: mov r11, r8
    r11 = v13624;

    // 0x141425b10: xor r11, r10
    r11 = v13745;

    // 0x141425b17: mov rcx, r11
    rcx = v13756;

    // 0x141425b1e: mov rax, r11
    rax = v13756;

    // 0x141425b49: xor r8, rdx
    r8 = v13812;

    // 0x141425b50: mov rcx, r8
    rcx = v13821;

    // 0x141425b57: mov r10, r8
    r10 = v13821;

    // 0x141425b5e: shr r10, cl
    r10 = v13836;

    // 0x141425b6e: or rcx, rbx
    rcx = v13787;

    // 0x141425b8a: or rax, rcx
    rax = v13859;

    // 0x141425ba4: mov r11, qword ptr [rbp - 0x240]
    r11 = v3595;

    // 0x141425bab: mov r9, r11
    r9 = v13927;

    // 0x141425bae: xor r9, rax
    r9 = v13925;

    // 0x141425bb5: mov rcx, r9
    rcx = v13938;

    // 0x141425bbc: mov r8, r9
    r8 = v13938;

    // 0x141425bd9: mov r9, r11
    r9 = v13927;

    // 0x141425bdc: xor r9, rdx
    r9 = v13986;

    // 0x141425be3: mov rcx, r9
    rcx = v13997;

    // 0x141425bea: mov rax, r9
    rax = v13997;

    // 0x141425c15: mov r9, r11
    r9 = v13927;

    // 0x141425c18: xor r9, r8
    r9 = v14053;

    // 0x141425c1f: mov rcx, r9
    rcx = v14064;

    // 0x141425c26: mov r10, r9
    r10 = v14064;

    // 0x141425c51: mov r10, r11
    r10 = v13927;

    // 0x141425c54: xor r10, r9
    r10 = v14120;

    // 0x141425c5b: mov rcx, r10
    rcx = v14131;

    // 0x141425c5e: mov r11, r10
    r11 = v14131;

    // 0x141425c6c: or r8, rdx
    r8 = v14046;

    // 0x141425c88: or rax, r8
    rax = v14160;

    // 0x141425c9a: mov rax, qword ptr [rbp - 0x1d8]
    rax = v7429;

    // 0x141425cb7: mov r8, rax
    r8 = v14251;

    // 0x141425cba: xor r8, rdx
    r8 = v14253;

    // 0x141425cc1: mov rcx, r8
    rcx = v14264;

    // 0x141425cc8: mov r9, r8
    r9 = v14264;

    // 0x141425cdf: mov r11, rax
    r11 = v14251;

    // 0x141425ce2: xor r11, r10
    r11 = v14300;

    // 0x141425ce9: mov rcx, r11
    rcx = v14311;

    // 0x141425cf0: mov r8, r11
    r8 = v14311;

    // 0x141425d12: mov r10, rax
    r10 = v14251;

    // 0x141425d15: xor r10, rdx
    r10 = v14362;

    // 0x141425d1c: mov rcx, r10
    rcx = v14373;

    // 0x141425d23: mov r11, r10
    r11 = v14373;

    // 0x141425d51: or r9, rcx
    r9 = v14404;

    // 0x141425d5e: xor rax, rdx
    rax = v14445;

    // 0x141425d65: mov rcx, rax
    rcx = v14454;

    // 0x141425d6c: mov r10, rax
    r10 = v14454;

    // 0x141425d8f: or rax, r9
    rax = v14438;

    // 0x141425d95: mov rax, qword ptr [rbp - 0x1f8]
    rax = v7244;

    // 0x141425db8: mov r10, rax
    r10 = v14558;

    // 0x141425dbb: xor r10, r8
    r10 = v14560;

    // 0x141425dc2: mov rcx, r10
    rcx = v14571;

    // 0x141425dc9: mov r9, r10
    r9 = v14571;

    // 0x141425de7: mov r10, rax
    r10 = v14558;

    // 0x141425dea: xor r10, rdx
    r10 = v14618;

    // 0x141425df1: mov rcx, r10
    rcx = v14629;

    // 0x141425df8: mov r8, r10
    r8 = v14629;

    // 0x141425e23: mov r10, rax
    r10 = v14558;

    // 0x141425e26: xor r10, r9
    r10 = v14685;

    // 0x141425e2d: mov rcx, r10
    rcx = v14696;

    // 0x141425e34: mov r11, r10
    r11 = v14696;

    // 0x141425e5f: xor rax, r10
    rax = v14752;

    // 0x141425e66: mov rcx, rax
    rcx = v14761;

    // 0x141425e6d: mov r11, rax
    r11 = v14761;

    // 0x141425e77: or r9, rdx
    r9 = v14678;

    // 0x141425e93: or rax, r9
    rax = v14790;

    // 0x141425ea9: and rsi, rax
    rsi = v14855;

    // 0x141425ecb: mov r9, rax
    r9 = v14888;

    // 0x141425ece: xor r9, rdx
    r9 = v14890;

    // 0x141425ed5: mov rcx, r9
    rcx = v14901;

    // 0x141425edc: mov r8, r9
    r8 = v14901;

    // 0x141425ef0: mov r11, rax
    r11 = v14888;

    // 0x141425ef3: xor r11, r10
    r11 = v14930;

    // 0x141425efa: mov rcx, r11
    rcx = v14941;

    // 0x141425f01: mov rbx, r11
    rbx = v14941;

    // 0x141425f33: mov r10, rax
    r10 = v14888;

    // 0x141425f36: xor r10, rdx
    r10 = v15008;

    // 0x141425f3d: mov rcx, r10
    rcx = v15019;

    // 0x141425f44: mov r11, r10
    r11 = v15019;

    // 0x141425f65: or rdx, r9
    rdx = v15001;

    // 0x141425f72: xor rax, r9
    rax = v15082;

    // 0x141425f79: mov rcx, rax
    rcx = v15091;

    // 0x141425f80: mov r10, rax
    r10 = v15091;

    // 0x141425fa3: or rax, rdx
    rax = v15075;

    // 0x141425fb3: and rsi, rax
    rsi = v15163;

    // 0x141425fc1: mov r11, rsi
    r11 = v15189;

    // 0x141425fcb: mov rcx, qword ptr [rbp - 0x248]
    rcx = v5291;

    // 0x141425fe9: mov rbx, r8
    rbx = v15224;

    // 0x141425fec: xor rbx, rdx
    rbx = v15226;

    // 0x141425ff3: mov rcx, rbx
    rcx = v15237;

    // 0x141425ffa: mov r10, rbx
    r10 = v15237;

    // 0x141426004: mov rdi, r9
    rdi = v15198;

    // 0x14142601b: mov rbx, r8
    rbx = v15224;

    // 0x14142601e: xor rbx, rdx
    rbx = v15287;

    // 0x141426025: mov rcx, rbx
    rcx = v15298;

    // 0x14142602c: mov rsi, rbx
    rsi = v15298;

    // 0x141426057: mov rbx, r8
    rbx = v15224;

    // 0x14142605a: xor rbx, r10
    rbx = v15354;

    // 0x141426061: mov rcx, rbx
    rcx = v15365;

    // 0x141426068: mov r14, rbx
    r14 = v15365;

    // 0x141426093: xor r8, rbx
    r8 = v15421;

    // 0x14142609a: mov rcx, r8
    rcx = v15430;

    // 0x1414260a1: mov r14, r8
    r14 = v15430;

    // 0x1414260ab: or r10, rdx
    r10 = v15347;

    // 0x1414260d1: and r11, r15
    r11 = v15501;

    // 0x1414260d9: or rcx, r10
    rcx = v15459;

    // 0x141426106: mov r10, rax
    r10 = v15574;

    // 0x141426109: xor r10, rdx
    r10 = v15576;

    // 0x141426110: mov rcx, r10
    rcx = v15587;

    // 0x141426117: mov r8, r10
    r8 = v15587;

    // 0x14142612b: mov r14, rax
    r14 = v15574;

    // 0x14142612e: xor r14, rbx
    r14 = v15616;

    // 0x141426135: mov rcx, r14
    rcx = v15627;

    // 0x14142613c: mov r12, r14
    r12 = v15627;

    // 0x14142616e: mov rbx, rax
    rbx = v15574;

    // 0x141426171: xor rbx, r10
    rbx = v15694;

    // 0x141426178: mov rcx, rbx
    rcx = v15705;

    // 0x14142617f: mov r14, rbx
    r14 = v15705;

    // 0x1414261a0: or r10, rdx
    r10 = v15687;

    // 0x1414261ad: xor rax, rdx
    rax = v15768;

    // 0x1414261b4: mov rcx, rax
    rcx = v15777;

    // 0x1414261bb: mov rbx, rax
    rbx = v15777;

    // 0x1414261de: or rax, r10
    rax = v15761;

    // 0x141426206: mov rbx, rax
    rbx = v15873;

    // 0x141426209: xor rbx, r8
    rbx = v15875;

    // 0x141426210: mov rcx, rbx
    rcx = v15886;

    // 0x141426217: mov r10, rbx
    r10 = v15886;

    // 0x141426237: mov rbx, rax
    rbx = v15873;

    // 0x14142623a: xor rbx, rdx
    rbx = v15941;

    // 0x141426241: mov rcx, rbx
    rcx = v15952;

    // 0x141426248: mov r8, rbx
    r8 = v15952;

    // 0x141426266: mov r14, rax
    r14 = v15873;

    // 0x141426269: xor r14, rbx
    r14 = v15999;

    // 0x141426270: mov rcx, r14
    rcx = v16010;

    // 0x141426277: mov rdx, r14
    rdx = v16010;

    // 0x1414262a2: xor rax, r10
    rax = v16066;

    // 0x1414262a9: mov rcx, rax
    rcx = v16075;

    // 0x1414262b0: mov rbx, rax
    rbx = v16075;

    // 0x1414262c7: or rcx, r12
    rcx = v16041;

    // 0x1414262e3: or rax, rcx
    rax = v16113;

    // 0x141426310: mov r10, rax
    r10 = v16202;

    // 0x141426313: xor r10, rdx
    r10 = v16204;

    // 0x14142631a: mov rcx, r10
    rcx = v16215;

    // 0x141426321: mov r8, r10
    r8 = v16215;

    // 0x141426335: mov r14, rax
    r14 = v16202;

    // 0x141426338: xor r14, rbx
    r14 = v16244;

    // 0x14142633f: mov rcx, r14
    rcx = v16255;

    // 0x141426346: mov r12, r14
    r12 = v16255;

    // 0x141426378: mov rbx, rax
    rbx = v16202;

    // 0x14142637b: xor rbx, rdx
    rbx = v16322;

    // 0x141426382: mov rcx, rbx
    rcx = v16333;

    // 0x141426389: mov r14, rbx
    r14 = v16333;

    // 0x1414263aa: or rdx, r10
    rdx = v16315;

    // 0x1414263b7: xor rax, r10
    rax = v16396;

    // 0x1414263be: mov rcx, rax
    rcx = v16405;

    // 0x1414263c5: mov rbx, rax
    rbx = v16405;

    // 0x1414263e8: or rax, rdx
    rax = v16389;

    // 0x141426419: mov r8, rax
    r8 = v16523;

    // 0x14142641c: xor r8, rdx
    r8 = v16525;

    // 0x141426423: mov rcx, r8
    rcx = v16536;

    // 0x14142642a: mov r10, r8
    r10 = v16536;

    // 0x141426441: mov r14, rax
    r14 = v16523;

    // 0x141426444: xor r14, rbx
    r14 = v16572;

    // 0x14142644b: mov rcx, r14
    rcx = v16583;

    // 0x141426452: mov r8, r14
    r8 = v16583;

    // 0x141426474: mov rbx, rax
    rbx = v16523;

    // 0x141426477: xor rbx, rdx
    rbx = v16634;

    // 0x14142647e: mov rcx, rbx
    rcx = v16645;

    // 0x141426485: mov r14, rbx
    r14 = v16645;

    // 0x1414264b3: or rdx, rcx
    rdx = v16676;

    // 0x1414264c0: xor rax, r10
    rax = v16717;

    // 0x1414264c7: mov rcx, rax
    rcx = v16726;

    // 0x1414264ce: mov rbx, rax
    rbx = v16726;

    // 0x1414264f1: or rax, rdx
    rax = v16710;

    // 0x141426529: mov r8, rsi
    r8 = v16846;

    // 0x14142652c: xor r8, rdx
    r8 = v16848;

    // 0x141426533: mov rcx, r8
    rcx = v16859;

    // 0x14142653a: mov r10, r8
    r10 = v16859;

    // 0x141426551: mov r14, rsi
    r14 = v16846;

    // 0x141426554: xor r14, rbx
    r14 = v16895;

    // 0x14142655b: mov rcx, r14
    rcx = v16906;

    // 0x141426562: mov r8, r14
    r8 = v16906;

    // 0x141426584: mov rbx, rsi
    rbx = v16846;

    // 0x141426587: xor rbx, rdx
    rbx = v16957;

    // 0x14142658e: mov rcx, rbx
    rcx = v16968;

    // 0x141426595: mov r14, rbx
    r14 = v16968;

    // 0x1414265c3: or rdx, rcx
    rdx = v16999;

    // 0x1414265d0: xor rsi, r10
    rsi = v17040;

    // 0x1414265d7: mov rcx, rsi
    rcx = v17049;

    // 0x1414265de: mov rbx, rsi
    rbx = v17049;

    // 0x141426601: or rcx, rdx
    rcx = v17033;

    // 0x141426612: and r14, rax
    r14 = v17121;

    // 0x14142661e: mov rax, r14
    rax = v17145;

    // 0x141426621: and rax, r15
    rax = v15501;

    // 0x141426632: and r9, r15
    r9 = v15268;

    // 0x141426635: mov r8, r15
    r8 = v15501;

    // 0x141426649: mov rbx, rax
    rbx = v17217;

    // 0x14142664c: mov r15, rax
    r15 = v17217;

    // 0x14142665a: mov rax, qword ptr [rbp - 0x258]
    rax = v5648;

    // 0x141426677: mov rdx, rdi
    rdx = v17271;

    // 0x14142667a: xor rdx, rax
    rdx = v17273;

    // 0x141426681: mov rcx, rdx
    rcx = v17284;

    // 0x141426688: mov r12, rdx
    r12 = v17284;

    // 0x14142669c: mov rsi, rdi
    rsi = v17271;

    // 0x14142669f: xor rsi, r13
    rsi = v17313;

    // 0x1414266a6: mov rcx, rsi
    rcx = v17324;

    // 0x1414266ad: mov r9, rsi
    r9 = v17324;

    // 0x1414266df: mov rsi, rdi
    rsi = v17271;

    // 0x1414266e2: xor rsi, rax
    rsi = v17391;

    // 0x1414266e9: mov rcx, rsi
    rcx = v17402;

    // 0x1414266f0: mov r9, rsi
    r9 = v17402;

    // 0x141426711: or rax, rdx
    rax = v17384;

    // 0x14142671e: xor rdi, rdx
    rdi = v17465;

    // 0x141426725: mov rcx, rdi
    rcx = v17474;

    // 0x14142672c: mov rsi, rdi
    rsi = v17474;

    // 0x14142674d: and rbx, r8
    rbx = v17196;

    // 0x141426754: or rcx, rax
    rcx = v17458;

    // 0x141426778: mov rsi, r12
    rsi = v17570;

    // 0x14142677b: xor rsi, rax
    rsi = v17572;

    // 0x141426782: mov rcx, rsi
    rcx = v17583;

    // 0x141426789: mov rdx, rsi
    rdx = v17583;

    // 0x1414267a4: mov rsi, r12
    rsi = v17570;

    // 0x1414267a7: xor rsi, rax
    rsi = v17623;

    // 0x1414267ae: mov rcx, rsi
    rcx = v17634;

    // 0x1414267b5: mov r13, rsi
    r13 = v17634;

    // 0x1414267d3: mov rdi, r12
    rdi = v17570;

    // 0x1414267d6: xor rdi, r8
    rdi = v17681;

    // 0x1414267dd: mov rcx, rdi
    rcx = v17692;

    // 0x1414267e4: mov rax, rdi
    rax = v17692;

    // 0x1414267eb: shr rax, cl
    rax = v17707;

    // 0x14142680f: xor r12, rdx
    r12 = v17748;

    // 0x141426816: mov rcx, r12
    rcx = v17757;

    // 0x14142681d: mov rdi, r12
    rdi = v17757;

    // 0x141426824: shr rdi, cl
    rdi = v17772;

    // 0x141426834: or rcx, rsi
    rcx = v17723;

    // 0x141426853: or rax, rcx
    rax = v17795;

    // 0x141426866: mov r13, qword ptr [rbp - 0x268]
    r13 = v6280;

    // 0x14142686d: mov rsi, r13
    rsi = v17862;

    // 0x141426870: xor rsi, rax
    rsi = v17860;

    // 0x141426877: mov rcx, rsi
    rcx = v17873;

    // 0x14142687e: mov r12, rsi
    r12 = v17873;

    // 0x1414268a0: mov rsi, r13
    rsi = v17862;

    // 0x1414268a3: xor rsi, rax
    rsi = v17923;

    // 0x1414268aa: mov rcx, rsi
    rcx = v17934;

    // 0x1414268b1: mov rdx, rsi
    rdx = v17934;

    // 0x1414268cf: mov rdi, r13
    rdi = v17862;

    // 0x1414268d2: xor rdi, rsi
    rdi = v17981;

    // 0x1414268d9: mov rcx, rdi
    rcx = v17992;

    // 0x1414268e0: mov rax, rdi
    rax = v17992;

    // 0x14142690b: mov rdi, r13
    rdi = v17862;

    // 0x14142690e: xor rdi, rdx
    rdi = v18048;

    // 0x141426915: mov rcx, rdi
    rcx = v18059;

    // 0x14142691c: mov rsi, rdi
    rsi = v18059;

    // 0x141426933: or rcx, r8
    rcx = v18023;

    // 0x14142694f: or rax, rcx
    rax = v18097;

    // 0x141426974: and rax, rcx
    rax = v18180;

    // 0x14142698b: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x141426992: mov rax, qword ptr [rbp - 0x50]
    rax = v10544;

    // 0x14142699a: mov rax, qword ptr [rbp - 0x90]
    rax = v12255;

    // 0x1414269a6: mov rax, qword ptr [rbp - 0x78]
    rax = v12274;

    // 0x1414269af: mov rax, qword ptr [rbp - 0x38]
    rax = v12487;

    // 0x1414269bb: mov rax, qword ptr [rbp - 0x88]
    rax = v12518;

    // 0x1414269ca: mov rax, qword ptr [rbp - 0xb0]
    rax = v12837;

    // 0x1414269d9: mov rax, qword ptr [rbp - 0xc0]
    rax = v12727;

    // 0x1414269e8: seta al
    rax = t162;

    // 0x141426a08: mov r13, r15
    r13 = v18352;

    // 0x141426a15: mov rdi, qword ptr [rbp - 0x80]
    rdi = v17236;

    // 0x141426a27: mov rax, rdi
    rax = v18363;

    // 0x141426a2d: mov rcx, rax
    rcx = v18373;

    // 0x141426a3a: mov r9, qword ptr [rbp - 0x270]
    r9 = v3049;

    // 0x141426a41: sub rcx, r9
    rcx = v18378;

    // 0x141426a44: mov r8, qword ptr [rbp - 0x278]
    r8 = v3036;

    // 0x141426a4b: sbb r10, r8
    r10 = v18392;

    // 0x141426a4e: mov rbx, r10
    rbx = v18412;

    // 0x141426a51: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8763;

    // 0x141426a55: imul rbx, rsi
    rbx = v18420;

    // 0x141426a59: mov r15, rcx
    r15 = v18402;

    // 0x141426a5c: imul r15, rsi
    r15 = v18428;

    // 0x141426a60: mov r11, r15
    r11 = v18430;

    // 0x141426a63: add r11, r9
    r11 = v18434;

    // 0x141426a66: mov r14, rbx
    r14 = v18424;

    // 0x141426a69: adc r14, r8
    r14 = v18444;

    // 0x141426a6c: mov rax, qword ptr [rbp - 0xb8]
    rax = v12987;

    // 0x141426a93: mov rax, rdi
    rax = v18363;

    // 0x141426a9c: mov rsi, r13
    rsi = v18359;

    // 0x141426aa6: sub rax, r9
    rax = v18477;

    // 0x141426aa9: sbb rsi, r8
    rsi = v18496;

    // 0x141426aac: mov r9, r15
    r9 = v18430;

    // 0x141426ac1: mov r12, qword ptr [rbp - 0x58]
    r12 = v11995;

    // 0x141426ac5: imul rsi, r12
    rsi = v18548;

    // 0x141426ac9: imul rax, r12
    rax = v18540;

    // 0x141426adf: mov rax, qword ptr [rbp - 0x28]
    rax = v12108;

    // 0x141426ae3: imul r10, rax
    r10 = v18606;

    // 0x141426ae7: imul rcx, rax
    rcx = v18598;

    // 0x141426af7: mov rax, qword ptr [rbp - 0x40]
    rax = v12213;

    // 0x141426afb: imul r8, rax
    r8 = t163;

    // 0x141426aff: imul r9, rax
    r9 = t164;

    // 0x141426b03: add r9, r11
    r9 = t165;

    // 0x141426b06: adc r8, r14
    r8 = t166;

    // 0x141426b13: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3152;

    // 0x141426b1a: mov rax, rsi
    rax = v18684;

    // 0x141426b20: mov rdi, rax
    rdi = v18688;

    // 0x141426b23: mov rcx, rdx
    rcx = v18689;

    // 0x141426b34: mov rax, rsi
    rax = v18684;

    // 0x141426b37: add rcx, rdx
    rcx = v18699;

    // 0x141426b3a: mov r13, qword ptr [rbp - 0x280]
    r13 = v3075;

    // 0x141426b41: sub rdi, r13
    rdi = v18693;

    // 0x141426b44: mov r15, qword ptr [rbp - 0x288]
    r15 = v3062;

    // 0x141426b4b: sbb rcx, r15
    rcx = v18705;

    // 0x141426b4e: mov rbx, rcx
    rbx = v18725;

    // 0x141426b51: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8763;

    // 0x141426b59: mov r14, rdi
    r14 = v18715;

    // 0x141426b60: mov rsi, r14
    rsi = v18743;

    // 0x141426b63: add rsi, r13
    rsi = v18713;

    // 0x141426b66: mov r10, rbx
    r10 = v18737;

    // 0x141426b87: add rdx, r11
    rdx = v18769;

    // 0x141426b8a: sub rax, r13
    rax = v18775;

    // 0x141426b8d: sbb rdx, r15
    rdx = v18780;

    // 0x141426b90: mov r11, r14
    r11 = v18743;

    // 0x141426b9c: sbb r15, rbx
    r15 = v18814;

    // 0x141426b9f: sub rax, r14
    rax = v18788;

    // 0x141426ba2: sbb rdx, rbx
    rdx = v18796;

    // 0x141426bad: add rsi, rax
    rsi = v18844;

    // 0x141426bb3: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x141426bc2: sub r11, rax
    r11 = v18806;

    // 0x141426bc5: mov rax, r15
    rax = v18816;

    // 0x141426bc8: sbb rax, rdx
    rax = v18885;

    // 0x141426bcb: add rdi, r11
    rdi = v18877;

    // 0x141426bd1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12108;

    // 0x141426bdd: add rsi, rdi
    rsi = v18917;

    // 0x141426be3: sub r11, rdi
    r11 = v18877;

    // 0x141426be6: sbb rax, rcx
    rax = v18887;

    // 0x141426be9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12213;

    // 0x141426bf5: add r11, rsi
    r11 = v18921;

    // 0x141426c24: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9894;

    // 0x141426c2f: mov r11, qword ptr [rbp - 0xa0]
    r11 = v9528;

    // 0x141426c36: imul rax, r11
    rax = v19014;

    // 0x141426c3d: mov rdx, rcx
    rdx = v19038;

    // 0x141426c5b: mov r10, qword ptr [rbp - 0x98]
    r10 = v9861;

    // 0x141426c62: imul rcx, r10
    rcx = v19050;

    // 0x141426c69: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2818;

    // 0x141426c96: mov r9, qword ptr [rbp - 0xa8]
    r9 = v12315;

    // 0x141426c9d: imul rsi, r9
    rsi = t167;

    // 0x141426ca1: add rcx, rsi
    rcx = t168;

    // 0x141426cb6: add rax, qword ptr [rbp - 0xc8]
    rax = t169;

    // 0x141426cbd: imul rax, qword ptr [rbp - 0x20]
    rax = t170;

    // 0x141426cc2: mov r8, qword ptr [rbp - 0x290]
    r8 = v2971;

    // 0x141426cd9: add rcx, rax
    rcx = t171;

    // 0x141426cf5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8763;

    // 0x141426cf9: imul rsi, rdx
    rsi = v19215;

    // 0x141426d0a: imul rax, r11
    rax = v19231;

    // 0x141426d18: imul rdx, rcx
    rdx = v19243;

    // 0x141426d22: imul rcx, r10
    rcx = v19257;

    // 0x141426d29: mov rdi, rsi
    rdi = v19269;

    // 0x141426d39: imul rsi, r9
    rsi = t172;

    // 0x141426d46: add rdx, rsi
    rdx = t173;

    // 0x141426d53: add rax, rdx
    rax = t174;

    // 0x141426d56: add rax, qword ptr [rbp - 0x50]
    rax = t175;

    // 0x141426d61: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v19141;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v19194;

    // 0x14038d534: mov rsp, r12
    rsp = v18864;

    // 0x14038d537: lea rdx, [r12 + rax]
    rdx = t176;

    // 0x14038d554: add rsp, rax
    rsp = t177;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t178;
    zmm0 = t179;
    zmm0 = t180;
    zmm0 = t181;
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;

    // 0x14038d56b: mov r12, rsp
    r12 = v19373;

    // 0x14038d56e: and rsp, 0xfffffffffffffff0
    rsp = t192;

    // 0x14038d572: sub rsp, 8
    rsp = t193;

    // 0x14280a12f: mov rax, qword ptr [r12]
    rax = v18226;

    // 0x14280a13d: add rcx, rax
    rcx = t194;

    // 0x14280a14e: add rdx, rax
    rdx = t195;

    // 0x14280a159: add rcx, qword ptr [r12 + 0xc0]
    rcx = t196;

    // 0x14280a16b: add rax, rcx
    rax = t197;

    // 0x14086c163: push rbp
    rsp = t198;

    // 0x14086c164: mov rbp, rsp
    rbp = v20473;

    // 0x14086c167: sub rsp, 0x1d8
    rsp = t199;

    // 0x14086c16e: mov rax, qword ptr [r12]
    rax = v20413;

    // 0x14086c179: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14086c185: mov rax, qword ptr [r12 + 0x18]
    rax = v18252;

    // 0x14086c191: mov rax, qword ptr [r12 + 0x10]
    rax = v18239;

    // 0x14086c19d: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x14086c1a9: mov r11, qword ptr [r12 + 0xa8]
    r11 = v18265;

    // 0x14086c1b1: mov rsi, qword ptr [r12 + 0x198]
    rsi = v20434;

    // 0x14086c1c8: seta bl
    rbx = t200;

    // 0x14086c1cb: lea r13, [rbp - 0xa0]
    r13 = t201;

    // 0x14086c1d2: mov rcx, r11
    rcx = v20560;

    // 0x14086c1d5: sub rcx, r13
    rcx = t202;

    // 0x14086c1e2: xor rax, rsi
    rax = t203;

    // 0x14086c1e5: add rax, rcx
    rax = t204;

    // 0x14086c1f2: add rdx, rax
    rdx = t205;

    // 0x14086c1f5: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x14086c204: imul rdx, rbx
    rdx = t206;

    // 0x14086c217: mov rax, qword ptr [r12 + 0xe8]
    rax = v18278;

    // 0x14086c235: mov rax, qword ptr [r12 + 0x100]
    rax = v18304;

    // 0x14086c23d: mov r10, qword ptr [r12 + 0x120]
    r10 = v18454;

    // 0x14086c24c: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14086c25b: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14086c26a: mov rdi, qword ptr [r12 + 0x168]
    rdi = v18674;

    // 0x14086c279: mov rdi, qword ptr [r12 + 0x160]
    rdi = v18666;

    // 0x14086c288: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14086c2c0: xor rax, rsi
    rax = t207;

    // 0x14086c2c3: add rax, rcx
    rax = t208;

    // 0x14086c2d0: add rdx, rax
    rdx = t209;

    // 0x14086c2d3: imul rdx, rbx
    rdx = t210;

    // 0x14086c2e5: xor rax, rsi
    rax = t211;

    // 0x14086c2e8: add rax, rcx
    rax = t212;

    // 0x14086c2f5: add rdx, rax
    rdx = t213;

    // 0x14086c2f8: imul rdx, rbx
    rdx = t214;

    // 0x14086c30a: xor rax, rsi
    rax = t215;

    // 0x14086c30d: add rax, rcx
    rax = t216;

    // 0x14086c31a: add rdx, rax
    rdx = t217;

    // 0x14086c31d: imul rdx, rbx
    rdx = t218;

    // 0x14086c32f: xor rax, rsi
    rax = t219;

    // 0x14086c332: add rax, rcx
    rax = t220;

    // 0x14086c33f: add rdx, rax
    rdx = t221;

    // 0x14086c342: imul rdx, rbx
    rdx = t222;

    // 0x14086c354: xor rax, rsi
    rax = t223;

    // 0x14086c357: add rax, rcx
    rax = t224;

    // 0x14086c364: add rcx, rax
    rcx = t225;

    // 0x14086c367: imul rcx, rbx
    rcx = t226;

    // 0x14086c379: xor rdi, rsi
    rdi = t227;

    // 0x14086c37c: mov r9, rsi
    r9 = v20562;

    // 0x14086c37f: mov rcx, r11
    rcx = v20560;

    // 0x14086c389: add rdi, r11
    rdi = t228;

    // 0x14086c38c: mov rax, rdi
    rax = v21029;

    // 0x14086c38f: sub rax, r13
    rax = t229;

    // 0x14086c39c: add r10, rax
    r10 = t230;

    // 0x14086c3a9: xor rax, rsi
    rax = t231;

    // 0x14086c3b6: add r11, rax
    r11 = t232;

    // 0x14086c3b9: imul r10, rbx
    r10 = t233;

    // 0x14086c3c7: imul rsi, rcx
    rsi = t234;

    // 0x14086c3d1: mov ecx, esi
    rcx = t235;

    // 0x14086c3d3: and ecx, r14d
    rcx = t236;

    // 0x14086c3d6: mov edx, ecx
    rdx = t236;

    // 0x14086c3d8: lea r8d, [rsi + 0x70]
    r8 = t237;

    // 0x14086c3dc: and r8d, r14d
    r8 = t238;

    // 0x14086c3df: mov r15, rsi
    r15 = v21082;

    // 0x14086c3e2: shr r15, 0x15
    r15 = t239;

    // 0x14086c3ea: mov eax, r15d
    rax = t240;

    // 0x14086c3ed: and eax, r14d
    rax = t241;

    // 0x14086c3f0: mov r13d, eax
    r13 = t241;

    // 0x14086c3fe: mov eax, r15d
    rax = t242;

    // 0x14086c401: adc eax, 0
    rax = t243;

    // 0x14086c404: mov r15d, eax
    r15 = t243;

    // 0x14086c407: shl rax, 0x15
    rax = t244;

    // 0x14086c40b: or r8, rax
    r8 = t245;

    // 0x14086c40e: and r15d, ecx
    r15 = t246;

    // 0x14086c411: mov rax, rsi
    rax = v21082;

    // 0x14086c414: shr rax, 0x2a
    rax = t247;

    // 0x14086c418: mov r14d, eax
    r14 = t248;

    // 0x14086c41b: and r14d, ecx
    r14 = t249;

    // 0x14086c421: mov r15d, eax
    r15 = t250;

    // 0x14086c424: mov r13, rax
    r13 = v21200;

    // 0x14086c427: adc r15d, 0
    r15 = t251;

    // 0x14086c42b: lea rax, [rbp - 0xa0]
    rax = t201;

    // 0x14086c436: mov r10d, r15d
    r10 = t251;

    // 0x14086c439: shl r15, 0x2a
    r15 = t252;

    // 0x14086c447: and r8, rax
    r8 = t253;

    // 0x14086c44a: or r8, r15
    r8 = t254;

    // 0x14086c44d: and r10d, ecx
    r10 = t255;

    // 0x14086c450: mov rcx, rsi
    rcx = v21082;

    // 0x14086c453: shr rcx, 0x3f
    rcx = t256;

    // 0x14086c45e: mov r15d, r14d
    r15 = t249;

    // 0x14086c461: seta al
    rax = t257;

    // 0x14086c464: xor al, cl
    rax = t258;

    // 0x14086c466: movzx eax, al
    rax = t259;

    // 0x14086c469: shl rax, 0x3f
    rax = t260;

    // 0x14086c46d: btr r8, 0x3f
    r8 = t261;

    // 0x14086c472: or r8, rax
    r8 = t262;

    // 0x14086c483: xor rax, r9
    rax = t263;

    // 0x14086c486: add rax, qword ptr [rbp - 0x138]
    rax = t264;

    // 0x14086c48d: sub rax, r8
    rax = t265;

    // 0x14086c49a: add r10, rax
    r10 = t266;

    // 0x14086c4a7: xor rax, r9
    rax = t267;

    // 0x14086c4aa: sub rdi, rax
    rdi = t268;

    // 0x14086c4b7: add r11, rdi
    r11 = t269;

    // 0x14086c4c4: add rdi, rax
    rdi = t270;

    // 0x14086c4c7: imul r11, rbx
    r11 = t271;

    // 0x14086c4cb: add rdi, r11
    rdi = t272;

    // 0x14086c4ce: imul r10, rbx
    r10 = t273;

    // 0x14086c4da: lea edi, [rsi + 0xf8]
    rdi = t274;

    // 0x14086c4e5: and edi, ecx
    rdi = t275;

    // 0x14086c4e7: mov r11d, edx
    r11 = t236;

    // 0x14086c4ef: mov r9, qword ptr [rbp - 0x28]
    r9 = v21114;

    // 0x14086c4f3: mov eax, r9d
    rax = t276;

    // 0x14086c4f6: adc eax, 0
    rax = t277;

    // 0x14086c4f9: mov r8d, eax
    r8 = t277;

    // 0x14086c4fc: shl rax, 0x15
    rax = t278;

    // 0x14086c500: or rdi, rax
    rdi = t279;

    // 0x14086c503: and r8d, ecx
    r8 = t280;

    // 0x14086c50b: mov ecx, dword ptr [rbp - 8]
    rcx = t241;

    // 0x14086c511: mov eax, r13d
    rax = t281;

    // 0x14086c514: adc eax, 0
    rax = t282;

    // 0x14086c517: mov r8d, eax
    r8 = t282;

    // 0x14086c51a: shl rax, 0x2a
    rax = t283;

    // 0x14086c528: and rdi, r10
    rdi = t284;

    // 0x14086c52b: or rdi, rax
    rdi = t285;

    // 0x14086c52e: and r8d, edx
    r8 = t286;

    // 0x14086c538: seta al
    rax = t287;

    // 0x14086c53b: mov r14, qword ptr [rbp - 0x18]
    r14 = v21288;

    // 0x14086c53f: xor al, r14b
    rax = t288;

    // 0x14086c542: movzx eax, al
    rax = t289;

    // 0x14086c545: shl rax, 0x3f
    rax = t290;

    // 0x14086c549: btr rdi, 0x3f
    rdi = t291;

    // 0x14086c54e: or rdi, rax
    rdi = t292;

    // 0x14086c551: lea r8, [rbp - 0xa0]
    r8 = t201;

    // 0x14086c558: sub r8, rdi
    r8 = t293;

    // 0x14086c55b: imul r8, rbx
    r8 = t294;

    // 0x14086c55f: lea r10d, [rsi + 0x100]
    r10 = t295;

    // 0x14086c56d: and r10d, edx
    r10 = t296;

    // 0x14086c578: mov eax, r9d
    rax = t297;

    // 0x14086c57b: mov rdx, r9
    rdx = v21497;

    // 0x14086c57e: adc eax, 0
    rax = t298;

    // 0x14086c581: mov r11d, eax
    r11 = t298;

    // 0x14086c584: shl rax, 0x15
    rax = t299;

    // 0x14086c588: or r10, rax
    r10 = t300;

    // 0x14086c58b: and r11d, ebx
    r11 = t301;

    // 0x14086c591: mov eax, r13d
    rax = t302;

    // 0x14086c594: mov r9, r13
    r9 = v21229;

    // 0x14086c59b: adc eax, 0
    rax = t303;

    // 0x14086c59e: mov r11d, eax
    r11 = t303;

    // 0x14086c5a1: shl rax, 0x2a
    rax = t304;

    // 0x14086c5af: and r10, r13
    r10 = t305;

    // 0x14086c5b2: or r10, rax
    r10 = t306;

    // 0x14086c5b5: and r11d, ebx
    r11 = t307;

    // 0x14086c5bb: seta al
    rax = t308;

    // 0x14086c5be: mov r13, r14
    r13 = v21609;

    // 0x14086c5c1: xor al, r13b
    rax = t309;

    // 0x14086c5c4: movzx eax, al
    rax = t310;

    // 0x14086c5c7: shl rax, 0x3f
    rax = t311;

    // 0x14086c5cb: btr r10, 0x3f
    r10 = t312;

    // 0x14086c5d0: or r10, rax
    r10 = t313;

    // 0x14086c5d3: lea rax, [rbp - 0xa0]
    rax = t201;

    // 0x14086c5da: sub rax, r10
    rax = t314;

    // 0x14086c5dd: mov r14, qword ptr [rbp - 0x38]
    r14 = v20581;

    // 0x14086c5e1: imul rax, r14
    rax = t315;

    // 0x14086c5e5: lea r11d, [rsi + 0x108]
    r11 = t316;

    // 0x14086c5ec: and r11d, ebx
    r11 = t317;

    // 0x14086c5f3: adc edx, 0
    rdx = t318;

    // 0x14086c5f6: mov r15d, edx
    r15 = t318;

    // 0x14086c5f9: shl rdx, 0x15
    rdx = t319;

    // 0x14086c5fd: or r11, rdx
    r11 = t320;

    // 0x14086c600: and r15d, ebx
    r15 = t321;

    // 0x14086c606: mov ecx, r9d
    rcx = t322;

    // 0x14086c609: adc ecx, 0
    rcx = t323;

    // 0x14086c60c: mov edx, ecx
    rdx = t323;

    // 0x14086c60e: shl rcx, 0x2a
    rcx = t324;

    // 0x14086c61c: and r11, rsi
    r11 = t325;

    // 0x14086c61f: or r11, rcx
    r11 = t326;

    // 0x14086c622: and edx, ebx
    rdx = t327;

    // 0x14086c627: mov rcx, qword ptr [r8 + rdi]
    rcx = v4651;

    // 0x14086c632: mov rax, qword ptr [rax + r10]
    rax = v4651;

    // 0x14086c63d: seta al
    rax = t328;

    // 0x14086c640: xor al, r13b
    rax = t329;

    // 0x14086c643: movzx eax, al
    rax = t330;

    // 0x14086c646: shl rax, 0x3f
    rax = t331;

    // 0x14086c64a: btr r11, 0x3f
    r11 = t332;

    // 0x14086c64f: or r11, rax
    r11 = t333;

    // 0x14086c652: lea rdi, [rbp - 0xa0]
    rdi = t201;

    // 0x14086c659: mov rax, rdi
    rax = v22014;

    // 0x14086c65c: sub rax, r11
    rax = t334;

    // 0x14086c65f: imul rax, r14
    rax = t335;

    // 0x14086c663: mov rax, qword ptr [rax + r11]
    rax = v4651;

    // 0x14086c678: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v20652;

    // 0x14086c67f: mov r8, rbx
    r8 = v22045;

    // 0x14086c682: and r8, r10
    r8 = t336;

    // 0x14086c689: lea rax, [rbx + 0x1f]
    rax = t337;

    // 0x14086c68d: and rax, r10
    rax = t338;

    // 0x14086c690: mov r9, rbx
    r9 = v22045;

    // 0x14086c693: shr r9, 0x23
    r9 = t339;

    // 0x14086c69a: mov ecx, r9d
    rcx = t340;

    // 0x14086c69d: adc ecx, 0
    rcx = t341;

    // 0x14086c6a0: shl rcx, 0x23
    rcx = t342;

    // 0x14086c6a4: sub rax, rdi
    rax = t343;

    // 0x14086c6a7: add rax, rcx
    rax = t344;

    // 0x14086c6aa: imul rax, r14
    rax = t345;

    // 0x14086c6ae: lea r13, [rbp - 0x98]
    r13 = t346;

    // 0x14086c6b5: mov r11, r13
    r11 = v22132;

    // 0x14086c6b8: sub r11, rdi
    r11 = t347;

    // 0x14086c6bb: lea r8, [rbx + 0x1e]
    r8 = t348;

    // 0x14086c6bf: and r8, r10
    r8 = t349;

    // 0x14086c6c6: mov ecx, r9d
    rcx = t350;

    // 0x14086c6c9: adc ecx, 0
    rcx = t351;

    // 0x14086c6cc: shl rcx, 0x23
    rcx = t352;

    // 0x14086c6d0: sub r8, r13
    r8 = t353;

    // 0x14086c6d3: add r8, rcx
    r8 = t354;

    // 0x14086c6da: mov r13, rdi
    r13 = v22014;

    // 0x14086c6e7: mov r10, rax
    r10 = v22196;

    // 0x14086c6ea: mov rsi, rax
    rsi = v22196;

    // 0x14086c6ed: xor r10, rdx
    r10 = v22200;

    // 0x14086c6f4: mov rcx, r10
    rcx = v22213;

    // 0x14086c6fb: mov rax, r10
    rax = v22213;

    // 0x14086c712: mov r15, rsi
    r15 = v22204;

    // 0x14086c715: xor r15, r10
    r15 = v22249;

    // 0x14086c71c: mov rcx, r15
    rcx = v22260;

    // 0x14086c72a: mov rdi, r15
    rdi = v22260;

    // 0x14086c764: mov rdx, rsi
    rdx = v22204;

    // 0x14086c767: xor rdx, rax
    rdx = v22350;

    // 0x14086c76e: mov rcx, rdx
    rcx = v22361;

    // 0x14086c775: mov r10, rdx
    r10 = v22361;

    // 0x14086c789: mov r12, rdi
    r12 = v22311;

    // 0x14086c7b1: mov rdx, rsi
    rdx = v22204;

    // 0x14086c7b4: mov r14, rsi
    r14 = v22204;

    // 0x14086c7b7: xor rdx, rax
    rdx = v22451;

    // 0x14086c7be: mov rcx, rdx
    rcx = v22464;

    // 0x14086c7c5: mov r10, rdx
    r10 = v22464;

    // 0x14086c806: add r8, r11
    r8 = v22136;

    // 0x14086c809: mov rdi, qword ptr [rbp - 0x38]
    rdi = v20581;

    // 0x14086c80d: imul r8, rdi
    r8 = t355;

    // 0x14086c816: lea rsi, [rbx + 0x1d]
    rsi = t356;

    // 0x14086c824: and rsi, rcx
    rsi = t357;

    // 0x14086c82b: mov r8d, r9d
    r8 = t358;

    // 0x14086c82e: adc r8d, 0
    r8 = t359;

    // 0x14086c832: shl r8, 0x23
    r8 = t360;

    // 0x14086c855: mov r15, rdx
    r15 = v22637;

    // 0x14086c858: xor r15, r10
    r15 = v22655;

    // 0x14086c85f: mov rcx, r15
    rcx = v22666;

    // 0x14086c866: mov rax, r15
    rax = v22666;

    // 0x14086c870: or r8, rsi
    r8 = t361;

    // 0x14086c884: mov r15, rdx
    r15 = v22637;

    // 0x14086c887: xor r15, rsi
    r15 = v22713;

    // 0x14086c88e: mov rcx, r15
    rcx = v22724;

    // 0x14086c895: mov r10, r15
    r10 = v22724;

    // 0x14086c8c0: mov r11, rdx
    r11 = v22637;

    // 0x14086c8c3: xor r11, rax
    r11 = v22780;

    // 0x14086c8ca: mov rcx, r11
    rcx = v22791;

    // 0x14086c8d1: mov r15, r11
    r15 = v22791;

    // 0x14086c8fc: xor rdx, r11
    rdx = v22847;

    // 0x14086c903: mov rcx, rdx
    rcx = v22856;

    // 0x14086c90a: mov r15, rdx
    r15 = v22856;

    // 0x14086c92e: lea rdx, [rbp - 0x98]
    rdx = t346;

    // 0x14086c935: sub rdx, r8
    rdx = t362;

    // 0x14086c938: sub r8, r13
    r8 = t363;

    // 0x14086c944: imul rsi, rdx
    rsi = v22921;

    // 0x14086c948: add rsi, r8
    rsi = t364;

    // 0x14086c94b: imul rsi, rdi
    rsi = t365;

    // 0x14086c960: mov rax, qword ptr [rbp - 0xd8]
    rax = v21082;

    // 0x14086c967: lea r8d, [rax + rcx]
    r8 = t366;

    // 0x14086c970: and r8d, eax
    r8 = t367;

    // 0x14086c978: setb al
    rax = t368;

    // 0x14086c97b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v21114;

    // 0x14086c97f: add ecx, eax
    rcx = t369;

    // 0x14086c981: mov rdx, rcx
    rdx = v23019;

    // 0x14086c984: shl rdx, 0x15
    rdx = t370;

    // 0x14086c988: or r8, rdx
    r8 = t371;

    // 0x14086c993: sete dl
    rdx = t372;

    // 0x14086c996: and edx, eax
    rdx = t373;

    // 0x14086c998: mov r13, qword ptr [rbp - 0x10]
    r13 = v21229;

    // 0x14086c99c: add edx, r13d
    rdx = t374;

    // 0x14086c99f: or ecx, edx
    rcx = t375;

    // 0x14086c9a1: shl rdx, 0x2a
    rdx = t376;

    // 0x14086c9af: and r8, r10
    r8 = t377;

    // 0x14086c9b2: or r8, rdx
    r8 = t378;

    // 0x14086c9bb: sete cl
    rcx = t379;

    // 0x14086c9be: and al, cl
    rax = t380;

    // 0x14086c9c0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v21288;

    // 0x14086c9c4: xor al, dl
    rax = t381;

    // 0x14086c9c6: movzx eax, al
    rax = t382;

    // 0x14086c9c9: shl rax, 0x3f
    rax = t383;

    // 0x14086c9cd: btr r8, 0x3f
    r8 = t384;

    // 0x14086c9d2: or r8, rax
    r8 = t385;

    // 0x14086c9d5: lea rax, [rbx + 0x1128]
    rax = t386;

    // 0x14086c9e6: and rax, rcx
    rax = t387;

    // 0x14086c9ed: adc r9d, 0
    r9 = t388;

    // 0x14086c9f1: shl r9, 0x23
    r9 = t389;

    // 0x14086c9f5: or r9, rax
    r9 = t390;

    // 0x14086ca16: mov r10, rax
    r10 = v23234;

    // 0x14086ca19: xor r10, rsi
    r10 = v23241;

    // 0x14086ca20: mov rcx, r10
    rcx = v23252;

    // 0x14086ca27: mov r11, r10
    r11 = v23252;

    // 0x14086ca3b: mov r14, rax
    r14 = v23234;

    // 0x14086ca3e: xor r14, rbx
    r14 = v23281;

    // 0x14086ca45: mov rcx, r14
    rcx = v23292;

    // 0x14086ca4c: mov r15, r14
    r15 = v23292;

    // 0x14086ca59: imul r11, rsi
    r11 = 0x30bc537d2492da40;

    // 0x14086ca64: xor r15, r11
    r15 = 0x53a757d0c618071d;

    // 0x14086ca7e: mov rbx, rax
    rbx = v23234;

    // 0x14086ca81: xor rbx, rsi
    rbx = v23359;

    // 0x14086ca88: mov rcx, rbx
    rcx = v23370;

    // 0x14086ca8f: mov r14, rbx
    r14 = v23370;

    // 0x14086cabd: xor rax, r10
    rax = v23433;

    // 0x14086cac4: mov rcx, rax
    rcx = v23442;

    // 0x14086cacb: mov rbx, rax
    rbx = v23442;

    // 0x14086cadc: xor rbx, r11
    rbx = 0x9da39373af3557ad;

    // 0x14086caec: lea r10, [rbp - 0x98]
    r10 = t346;

    // 0x14086caf3: sub r10, r9
    r10 = t391;

    // 0x14086cafc: setne r14b
    r14 = 0x1;

    // 0x14086cb00: imul r10, r14
    r10 = v23500;

    // 0x14086cb04: sub r9, r8
    r9 = t392;

    // 0x14086cb07: add r9, r10
    r9 = t393;

    // 0x14086cb0a: imul r9, rdi
    r9 = t394;

    // 0x14086cb0e: mov r10, qword ptr [r9 + r8]
    r10 = v5994;

    // 0x14086cb12: mov esi, 0x118
    rsi = 0x118;

    // 0x14086cb17: mov r12, qword ptr [rbp - 0xd8]
    r12 = v21082;

    // 0x14086cb1e: lea edi, [r12 + rsi]
    rdi = t395;

    // 0x14086cb22: mov eax, 0x1fffff
    rax = 0x1fffff;

    // 0x14086cb27: and edi, eax
    rdi = t396;

    // 0x14086cb29: xor ecx, ecx
    rcx = 0x0;

    // 0x1403fb283: call 0x14038d063
    *(uint64_t*)0x7fff001fee38 = 0x1403fb288;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t404;
    *(uint8_t*)0x7fff001fee76 = t405;
    *(uint8_t*)0x7fff001fee75 = t406;
    *(uint8_t*)0x7fff001fee74 = t407;
    *(uint8_t*)0x7fff001fee73 = t408;
    *(uint8_t*)0x7fff001fee72 = t409;
    *(uint8_t*)0x7fff001fee71 = t410;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t411;
    *(uint8_t*)0x7fff001fee96 = t412;
    *(uint8_t*)0x7fff001fee95 = t413;
    *(uint8_t*)0x7fff001fee94 = t414;
    *(uint8_t*)0x7fff001fee93 = t415;
    *(uint8_t*)0x7fff001fee92 = t416;
    *(uint8_t*)0x7fff001fee91 = t417;
    *(uint64_t*)0x7fff001fee90 = v2054;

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
    *(uint8_t*)0x7fff001feecf = t418;
    *(uint8_t*)0x7fff001feece = t419;
    *(uint8_t*)0x7fff001feecd = t420;
    *(uint8_t*)0x7fff001feecc = t421;
    *(uint8_t*)0x7fff001feecb = t422;
    *(uint8_t*)0x7fff001feeca = t423;
    *(uint8_t*)0x7fff001feec9 = t424;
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
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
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
    *(uint8_t*)0x7fff001fef2f = t432;
    *(uint8_t*)0x7fff001fef2e = t433;
    *(uint8_t*)0x7fff001fef2d = t434;
    *(uint8_t*)0x7fff001fef2c = t435;
    *(uint8_t*)0x7fff001fef2b = t436;
    *(uint8_t*)0x7fff001fef2a = t437;
    *(uint8_t*)0x7fff001fef29 = t438;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t439;
    *(uint8_t*)0x7fff001fef3e = t440;
    *(uint8_t*)0x7fff001fef3d = t441;
    *(uint8_t*)0x7fff001fef3c = t442;
    *(uint8_t*)0x7fff001fef3b = t443;
    *(uint8_t*)0x7fff001fef3a = t444;
    *(uint8_t*)0x7fff001fef39 = t445;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t446;
    *(uint8_t*)0x7fff001fef46 = t447;
    *(uint8_t*)0x7fff001fef45 = t448;
    *(uint8_t*)0x7fff001fef44 = t449;
    *(uint8_t*)0x7fff001fef43 = t450;
    *(uint8_t*)0x7fff001fef42 = t451;
    *(uint8_t*)0x7fff001fef41 = t452;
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
    *(uint8_t*)0x7fff001fef67 = t453;
    *(uint8_t*)0x7fff001fef66 = t454;
    *(uint8_t*)0x7fff001fef65 = t455;
    *(uint8_t*)0x7fff001fef64 = t456;
    *(uint8_t*)0x7fff001fef63 = t457;
    *(uint8_t*)0x7fff001fef62 = t458;
    *(uint8_t*)0x7fff001fef61 = t459;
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
    *(uint8_t*)0x7fff001fef97 = t460;
    *(uint8_t*)0x7fff001fef96 = t461;
    *(uint8_t*)0x7fff001fef95 = t462;
    *(uint8_t*)0x7fff001fef94 = t463;
    *(uint8_t*)0x7fff001fef93 = t464;
    *(uint8_t*)0x7fff001fef92 = t465;
    *(uint8_t*)0x7fff001fef91 = t466;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t467;
    *(uint8_t*)0x7fff001fef9e = t468;
    *(uint8_t*)0x7fff001fef9d = t469;
    *(uint8_t*)0x7fff001fef9c = t470;
    *(uint8_t*)0x7fff001fef9b = t471;
    *(uint8_t*)0x7fff001fef9a = t472;
    *(uint8_t*)0x7fff001fef99 = t473;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t474;
    *(uint8_t*)0x7fff001fefb6 = t475;
    *(uint8_t*)0x7fff001fefb5 = t476;
    *(uint8_t*)0x7fff001fefb4 = t477;
    *(uint8_t*)0x7fff001fefb3 = t478;
    *(uint8_t*)0x7fff001fefb2 = t479;
    *(uint8_t*)0x7fff001fefb1 = t480;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403fb292: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14133475f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14133476d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141334782: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141423a6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t453;
    *(uint8_t*)0x7fff001fee36 = t454;
    *(uint8_t*)0x7fff001fee35 = t455;
    *(uint8_t*)0x7fff001fee34 = t456;
    *(uint8_t*)0x7fff001fee33 = t457;
    *(uint8_t*)0x7fff001fee32 = t458;
    *(uint8_t*)0x7fff001fee31 = t459;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141423a7e: mov qword ptr [rbp - 0x210], rax
    *(uint64_t*)0x7fff001fec20 = v2805;

    // 0x141423a89: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v2818;

    // 0x141423a95: mov qword ptr [rbp - 0x208], rax
    *(uint64_t*)0x7fff001fec28 = v2831;

    // 0x141423aa4: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = t481;
    *(uint8_t*)0x7fff001fec0e = t482;
    *(uint8_t*)0x7fff001fec0d = t483;
    *(uint8_t*)0x7fff001fec0c = t484;
    *(uint8_t*)0x7fff001fec0b = t485;
    *(uint8_t*)0x7fff001fec0a = t486;
    *(uint8_t*)0x7fff001fec09 = t487;
    *(uint64_t*)0x7fff001fec08 = v2844;

    // 0x141423abf: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb3aeac913a858930;

    // 0x141423ac5: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x141423ad4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6c893c96247abc08;

    // 0x141423ada: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x141423aea: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb3aeac913a85892f;

    // 0x141423b0e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2948;

    // 0x141423b26: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x1;
    *(uint8_t*)0x7fff001feba3 = 0x40;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x3d;
    *(uint64_t*)0x7fff001feba0 = v2971;

    // 0x141423b35: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t488;
    *(uint8_t*)0x7fff001fedae = t489;
    *(uint8_t*)0x7fff001fedad = t490;
    *(uint8_t*)0x7fff001fedac = t491;
    *(uint8_t*)0x7fff001fedab = t492;
    *(uint8_t*)0x7fff001fedaa = t493;
    *(uint8_t*)0x7fff001feda9 = t494;
    *(uint64_t*)0x7fff001feda8 = v2984;

    // 0x141423b44: mov qword ptr [rbp - 0x220], rdx
    *(uint64_t*)0x7fff001fec10 = v2997;

    // 0x141423b53: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = t495;
    *(uint8_t*)0x7fff001febfe = t496;
    *(uint8_t*)0x7fff001febfd = t497;
    *(uint8_t*)0x7fff001febfc = t498;
    *(uint8_t*)0x7fff001febfb = t499;
    *(uint8_t*)0x7fff001febfa = t500;
    *(uint8_t*)0x7fff001febf9 = t501;
    *(uint64_t*)0x7fff001febf8 = v3010;

    // 0x141423b62: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t502;
    *(uint8_t*)0x7fff001fedce = t503;
    *(uint8_t*)0x7fff001fedcd = t504;
    *(uint8_t*)0x7fff001fedcc = t505;
    *(uint8_t*)0x7fff001fedcb = t506;
    *(uint8_t*)0x7fff001fedca = t507;
    *(uint8_t*)0x7fff001fedc9 = t508;
    *(uint64_t*)0x7fff001fedc8 = v3023;

    // 0x141423b6e: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3036;

    // 0x141423b7d: mov qword ptr [rbp - 0x270], rdx
    *(uint64_t*)0x7fff001febc0 = v3049;

    // 0x141423b8c: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v3062;

    // 0x141423b9b: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v3075;

    // 0x141423baa: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0xfe;
    *(uint8_t*)0x7fff001fec06 = 0xa1;
    *(uint8_t*)0x7fff001fec05 = 0x22;
    *(uint8_t*)0x7fff001fec04 = 0x9d;
    *(uint8_t*)0x7fff001fec03 = 0xb1;
    *(uint8_t*)0x7fff001fec02 = 0xde;
    *(uint8_t*)0x7fff001fec01 = 0xa7;
    *(uint64_t*)0x7fff001fec00 = v3088;

    // 0x141423bea: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3152;

    // 0x141423c1e: mov qword ptr [rbp - 0x218], r8
    *(uint64_t*)0x7fff001fec18 = v2969;

    // 0x141423c40: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2857;

    // 0x141423c9a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t509;
    *(uint8_t*)0x7fff001fed66 = t510;
    *(uint8_t*)0x7fff001fed65 = t511;
    *(uint8_t*)0x7fff001fed64 = t512;
    *(uint8_t*)0x7fff001fed63 = t513;
    *(uint8_t*)0x7fff001fed62 = t514;
    *(uint8_t*)0x7fff001fed61 = t515;
    *(uint64_t*)0x7fff001fed60 = v3332;

    // 0x141423cd7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3390;

    // 0x141423cf0: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3437;

    // 0x141423d08: cmp r14b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141423d15: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141423d45: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3595;

    // 0x141423d5f: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x141423d65: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141423d6b: cmp r15b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141423d77: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x141423dc2: mov dword ptr [rbp - 0x120], esi
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x141423dc8: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141423dce: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141423dda: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x141423df6: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3730;

    // 0x141423e25: mov dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x141423e2b: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141423e30: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141423e3c: mov dword ptr [rbp - 0x10c], ecx
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x141423e9e: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141423ec8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141423ece: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4221;

    // 0x141423eea: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v4135;

    // 0x141423f13: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4202;

    // 0x141423f23: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141423f29: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4337;

    // 0x141423f79: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141423f7f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4440;

    // 0x141423f97: mov dword ptr [rbp - 0x20], r10d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141423fce: cmp cl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141423fd4: cmp r12b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141423fff: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4651;

    // 0x14142400b: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141424011: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141424017: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141424027: mov dword ptr [rbp - 0x114], ecx
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x141424078: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141424083: mov dword ptr [rbp - 0x100], eax
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x141424089: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141424091: mov dword ptr [rbp - 0xfc], ecx
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x1414240e1: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414240ed: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1414240f3: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414240fb: mov dword ptr [rbp - 0xec], ecx
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x141424167: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141424173: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v5257;

    // 0x14142417a: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141424184: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v5291;

    // 0x1414241e2: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5410;

    // 0x1414241e9: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414241ef: cmp r15b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414241fe: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5468;

    // 0x14142425a: mov qword ptr [rbp - 0x260], rsi
    *(uint64_t*)0x7fff001febd0 = v5590;

    // 0x141424261: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141424266: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141424271: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v5648;

    // 0x1414242c9: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414242d5: mov qword ptr [rbp - 0x1f0], rsi
    *(uint64_t*)0x7fff001fec40 = v5796;

    // 0x1414242dc: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414242e4: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint64_t*)0x7fff001fec48 = v5830;

    // 0x141424369: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142436f: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5994;

    // 0x1414243b9: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v5975;

    // 0x1414243cc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414243d2: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6114;

    // 0x1414243e4: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414243f3: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141424432: mov qword ptr [rbp - 0x268], rax
    *(uint64_t*)0x7fff001febc8 = v6280;

    // 0x14142444e: mov dword ptr [rbp - 0xe8], r8d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x141424455: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142445a: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14142446d: mov dword ptr [rbp - 0xe4], eax
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x1414244af: mov dword ptr [rbp - 0xf8], r9d
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1414244b6: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414244bc: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414244d0: mov dword ptr [rbp - 0xf4], eax
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x14142450f: mov dword ptr [rbp - 0x108], edx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x141424515: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142451a: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14142452e: mov dword ptr [rbp - 0x104], eax
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x14142456b: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141424578: mov qword ptr [rbp - 0x1c0], r8
    *(uint64_t*)0x7fff001fec70 = v6841;

    // 0x14142457f: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141424595: mov qword ptr [rbp - 0x1b8], rax
    *(uint64_t*)0x7fff001fec78 = v6884;

    // 0x1414245dc: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6995;

    // 0x1414245e3: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414245ec: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141424604: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v7064;

    // 0x141424653: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v7177;

    // 0x14142465a: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142465f: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141424676: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v7244;

    // 0x1414246c0: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414246ce: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v7386;

    // 0x1414246d5: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414246ed: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v7429;

    // 0x141424762: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141424768: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v7582;

    // 0x1414247b4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414247ba: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v7683;

    // 0x1414247c6: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x141424804: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142480a: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v7782;

    // 0x141424854: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142485a: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v7883;

    // 0x141424864: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1414248c9: cmp r8, rsi
    *(bytes<0>*)<sym> = v8001;

    // 0x141424901: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141424937: cmp r8, rsi
    *(bytes<0>*)<sym> = v8180;

    // 0x141424967: cmp rsi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141424aaa: cmp r8, rcx
    *(bytes<0>*)<sym> = t516;

    // 0x141424ab1: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8684;

    // 0x141424ab8: and edx, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x141424af9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8763;

    // 0x141424b2d: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t518;
    *(uint8_t*)0x7fff001fee16 = t519;
    *(uint8_t*)0x7fff001fee15 = t520;
    *(uint8_t*)0x7fff001fee14 = t521;
    *(uint8_t*)0x7fff001fee13 = t522;
    *(uint8_t*)0x7fff001fee12 = t523;
    *(uint8_t*)0x7fff001fee11 = t524;
    *(uint64_t*)0x7fff001fee10 = v8827;

    // 0x141424b4c: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x67bbfd33;

    // 0x141424b9d: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v8982;

    // 0x141424c47: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v9176;

    // 0x141424c6a: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v9230;

    // 0x141424caa: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v9301;

    // 0x141424d5d: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v9528;

    // 0x141424d68: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t525;
    *(uint8_t*)0x7fff001fee06 = t526;
    *(uint8_t*)0x7fff001fee05 = t527;
    *(uint8_t*)0x7fff001fee04 = t528;
    *(uint8_t*)0x7fff001fee03 = t529;
    *(uint8_t*)0x7fff001fee02 = t530;
    *(uint8_t*)0x7fff001fee01 = t531;
    *(uint64_t*)0x7fff001fee00 = v9546;

    // 0x141424d7c: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v9570;

    // 0x141424dca: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v9656;

    // 0x141424e17: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v9749;

    // 0x141424e68: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v9861;

    // 0x141424e7c: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v9894;

    // 0x141424e86: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v9909;

    // 0x141424f38: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v10110;

    // 0x141424f50: cmp r11, rcx
    *(bytes<0>*)<sym> = t532;

    // 0x141424f57: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = t533;
    *(uint8_t*)0x7fff001fee2b = t533;

    // 0x141424f94: cmp r14, rcx
    *(bytes<0>*)<sym> = t534;

    // 0x141424f9b: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t535;
    *(uint8_t*)0x7fff001fee2c = t535;

    // 0x141424fd8: cmp r15, rcx
    *(bytes<0>*)<sym> = t536;

    // 0x141424fdf: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t537;
    *(uint8_t*)0x7fff001fee2d = t537;

    // 0x141425012: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t538;
    *(uint8_t*)0x7fff001fed6e = t539;
    *(uint8_t*)0x7fff001fed6d = t540;
    *(uint8_t*)0x7fff001fed6c = t541;
    *(uint8_t*)0x7fff001fed6b = t542;
    *(uint8_t*)0x7fff001fed6a = t543;
    *(uint8_t*)0x7fff001fed69 = t544;
    *(uint64_t*)0x7fff001fed68 = v10349;

    // 0x141425064: mov eax, r14d
    *(bytes<0>*)<sym> = t545;

    // 0x14142506d: movzx eax, al
    *(bytes<0>*)<sym> = t546;
    *(bytes<0>*)<sym> = t547;

    // 0x141425070: and eax, r12d
    *(bytes<0>*)<sym> = t548;

    // 0x141425073: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t549;
    *(uint8_t*)0x7fff001fee16 = t550;
    *(uint8_t*)0x7fff001fee15 = t551;
    *(uint8_t*)0x7fff001fee14 = t552;
    *(uint8_t*)0x7fff001fee13 = t553;
    *(uint8_t*)0x7fff001fee12 = t554;
    *(uint8_t*)0x7fff001fee11 = t555;
    *(uint64_t*)0x7fff001fee10 = v10480;

    // 0x1414250a6: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t556;
    *(uint8_t*)0x7fff001fede6 = t557;
    *(uint8_t*)0x7fff001fede5 = t558;
    *(uint8_t*)0x7fff001fede4 = t559;
    *(uint8_t*)0x7fff001fede3 = t560;
    *(uint8_t*)0x7fff001fede2 = t561;
    *(uint8_t*)0x7fff001fede1 = t562;
    *(uint64_t*)0x7fff001fede0 = v10544;

    // 0x14142547b: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v11715;

    // 0x141425570: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11995;

    // 0x1414255bc: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v12108;

    // 0x1414255d7: movzx eax, al
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x1414255dd: or eax, esi
    *(bytes<0>*)<sym> = t565;

    // 0x1414255df: and eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t566;

    // 0x1414255e5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t567;
    *(uint8_t*)0x7fff001fedf6 = t568;
    *(uint8_t*)0x7fff001fedf5 = t569;
    *(uint8_t*)0x7fff001fedf4 = t570;
    *(uint8_t*)0x7fff001fedf3 = t571;
    *(uint8_t*)0x7fff001fedf2 = t572;
    *(uint8_t*)0x7fff001fedf1 = t573;
    *(uint64_t*)0x7fff001fedf0 = v12213;

    // 0x1414255fa: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t574;
    *(uint8_t*)0x7fff001feda6 = t575;
    *(uint8_t*)0x7fff001feda5 = t576;
    *(uint8_t*)0x7fff001feda4 = t577;
    *(uint8_t*)0x7fff001feda3 = t578;
    *(uint8_t*)0x7fff001feda2 = t579;
    *(uint8_t*)0x7fff001feda1 = t580;
    *(uint64_t*)0x7fff001feda0 = v12255;

    // 0x141425604: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t581;
    *(uint8_t*)0x7fff001fedbe = t582;
    *(uint8_t*)0x7fff001fedbd = t583;
    *(uint8_t*)0x7fff001fedbc = t584;
    *(uint8_t*)0x7fff001fedbb = t585;
    *(uint8_t*)0x7fff001fedba = t586;
    *(uint8_t*)0x7fff001fedb9 = t587;
    *(uint64_t*)0x7fff001fedb8 = v12274;

    // 0x1414256d9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t588;
    *(uint8_t*)0x7fff001fedfe = t589;
    *(uint8_t*)0x7fff001fedfd = t590;
    *(uint8_t*)0x7fff001fedfc = t591;
    *(uint8_t*)0x7fff001fedfb = t592;
    *(uint8_t*)0x7fff001fedfa = t593;
    *(uint8_t*)0x7fff001fedf9 = t594;
    *(uint64_t*)0x7fff001fedf8 = v12487;

    // 0x141425700: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t595;
    *(uint8_t*)0x7fff001fedae = t596;
    *(uint8_t*)0x7fff001fedad = t597;
    *(uint8_t*)0x7fff001fedac = t598;
    *(uint8_t*)0x7fff001fedab = t599;
    *(uint8_t*)0x7fff001fedaa = t600;
    *(uint8_t*)0x7fff001feda9 = t601;
    *(uint64_t*)0x7fff001feda8 = v12518;

    // 0x14142578a: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t602;
    *(uint8_t*)0x7fff001fed8e = t603;
    *(uint8_t*)0x7fff001fed8d = t604;
    *(uint8_t*)0x7fff001fed8c = t605;
    *(uint8_t*)0x7fff001fed8b = t606;
    *(uint8_t*)0x7fff001fed8a = t607;
    *(uint8_t*)0x7fff001fed89 = t608;
    *(uint64_t*)0x7fff001fed88 = v12315;

    // 0x1414257a8: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t609;
    *(uint8_t*)0x7fff001fed76 = t610;
    *(uint8_t*)0x7fff001fed75 = t611;
    *(uint8_t*)0x7fff001fed74 = t612;
    *(uint8_t*)0x7fff001fed73 = t613;
    *(uint8_t*)0x7fff001fed72 = t614;
    *(uint8_t*)0x7fff001fed71 = t615;
    *(uint64_t*)0x7fff001fed70 = v12727;

    // 0x14142580a: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v12837;

    // 0x141425882: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t616;
    *(uint8_t*)0x7fff001fed7e = t617;
    *(uint8_t*)0x7fff001fed7d = t618;
    *(uint8_t*)0x7fff001fed7c = t619;
    *(uint8_t*)0x7fff001fed7b = t620;
    *(uint8_t*)0x7fff001fed7a = t621;
    *(uint8_t*)0x7fff001fed79 = t622;
    *(uint64_t*)0x7fff001fed78 = v12987;

    // 0x141426624: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v17154;

    // 0x14142662b: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x1;

    // 0x14142663b: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x1;

    // 0x141426656: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v17236;

    // 0x141426977: cmp qword ptr [rbp - 0x70], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141426988: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141426996: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t623;
    *(uint8_t*)0x7fff001fee46 = t624;
    *(uint8_t*)0x7fff001fee45 = t625;
    *(uint8_t*)0x7fff001fee44 = t626;
    *(uint8_t*)0x7fff001fee43 = t627;
    *(uint8_t*)0x7fff001fee42 = t628;
    *(uint8_t*)0x7fff001fee41 = t629;
    *(uint64_t*)0x7fff001fee40 = v18226;

    // 0x1414269a1: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = t630;
    *(uint8_t*)0x7fff001fee56 = t631;
    *(uint8_t*)0x7fff001fee55 = t632;
    *(uint8_t*)0x7fff001fee54 = t633;
    *(uint8_t*)0x7fff001fee53 = t634;
    *(uint8_t*)0x7fff001fee52 = t635;
    *(uint8_t*)0x7fff001fee51 = t636;
    *(uint64_t*)0x7fff001fee50 = v18239;

    // 0x1414269aa: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = t637;
    *(uint8_t*)0x7fff001fee5e = t638;
    *(uint8_t*)0x7fff001fee5d = t639;
    *(uint8_t*)0x7fff001fee5c = t640;
    *(uint8_t*)0x7fff001fee5b = t641;
    *(uint8_t*)0x7fff001fee5a = t642;
    *(uint8_t*)0x7fff001fee59 = t643;
    *(uint64_t*)0x7fff001fee58 = v18252;

    // 0x1414269b3: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t644;
    *(uint8_t*)0x7fff001feeee = t645;
    *(uint8_t*)0x7fff001feeed = t646;
    *(uint8_t*)0x7fff001feeec = t647;
    *(uint8_t*)0x7fff001feeeb = t648;
    *(uint8_t*)0x7fff001feeea = t649;
    *(uint8_t*)0x7fff001feee9 = t650;
    *(uint64_t*)0x7fff001feee8 = v18265;

    // 0x1414269c2: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t651;
    *(uint8_t*)0x7fff001fef2e = t652;
    *(uint8_t*)0x7fff001fef2d = t653;
    *(uint8_t*)0x7fff001fef2c = t654;
    *(uint8_t*)0x7fff001fef2b = t655;
    *(uint8_t*)0x7fff001fef2a = t656;
    *(uint8_t*)0x7fff001fef29 = t657;
    *(uint64_t*)0x7fff001fef28 = v18278;

    // 0x1414269d1: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v18291;

    // 0x1414269e0: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t658;
    *(uint8_t*)0x7fff001fef46 = t659;
    *(uint8_t*)0x7fff001fef45 = t660;
    *(uint8_t*)0x7fff001fef44 = t661;
    *(uint8_t*)0x7fff001fef43 = t662;
    *(uint8_t*)0x7fff001fef42 = t663;
    *(uint8_t*)0x7fff001fef41 = t664;
    *(uint64_t*)0x7fff001fef40 = v18304;

    // 0x141426a73: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t665;
    *(uint8_t*)0x7fff001fef66 = t666;
    *(uint8_t*)0x7fff001fef65 = t667;
    *(uint8_t*)0x7fff001fef64 = t668;
    *(uint8_t*)0x7fff001fef63 = t669;
    *(uint8_t*)0x7fff001fef62 = t670;
    *(uint8_t*)0x7fff001fef61 = t671;
    *(uint64_t*)0x7fff001fef60 = v18454;

    // 0x141426bba: mov qword ptr [r12 + 0x160], r9
    *(uint8_t*)0x7fff001fefa7 = t672;
    *(uint8_t*)0x7fff001fefa6 = t673;
    *(uint8_t*)0x7fff001fefa5 = t674;
    *(uint8_t*)0x7fff001fefa4 = t675;
    *(uint8_t*)0x7fff001fefa3 = t676;
    *(uint8_t*)0x7fff001fefa2 = t677;
    *(uint8_t*)0x7fff001fefa1 = t678;
    *(uint64_t*)0x7fff001fefa0 = v18666;

    // 0x141426bfb: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t679;
    *(uint8_t*)0x7fff001fefae = t680;
    *(uint8_t*)0x7fff001fefad = t681;
    *(uint8_t*)0x7fff001fefac = t682;
    *(uint8_t*)0x7fff001fefab = t683;
    *(uint8_t*)0x7fff001fefaa = t684;
    *(uint8_t*)0x7fff001fefa9 = t685;
    *(uint64_t*)0x7fff001fefa8 = v18674;

    // 0x141426c03: mov qword ptr [r12 + 0x178], r11
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v18963;

    // 0x141426c0b: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v18971;

    // 0x141426ca4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t686;
    *(uint8_t*)0x7fff001fefde = t687;
    *(uint8_t*)0x7fff001fefdd = t688;
    *(uint8_t*)0x7fff001fefdc = t689;
    *(uint8_t*)0x7fff001fefdb = t690;
    *(uint8_t*)0x7fff001fefda = t691;
    *(uint8_t*)0x7fff001fefd9 = t692;
    *(uint64_t*)0x7fff001fefd8 = v19141;

    // 0x141426cdc: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t693;
    *(uint8_t*)0x7fff001fefe6 = t694;
    *(uint8_t*)0x7fff001fefe5 = t695;
    *(uint8_t*)0x7fff001fefe4 = t696;
    *(uint8_t*)0x7fff001fefe3 = t697;
    *(uint8_t*)0x7fff001fefe2 = t698;
    *(uint8_t*)0x7fff001fefe1 = t699;
    *(uint64_t*)0x7fff001fefe0 = v19194;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v19355;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t700;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed27 = v2075;
    *(uint8_t*)0x7fff001fed26 = v2076;
    *(uint8_t*)0x7fff001fed25 = v2077;
    *(uint8_t*)0x7fff001fed24 = v2078;
    *(uint8_t*)0x7fff001fed23 = v2079;
    *(uint8_t*)0x7fff001fed22 = v2080;
    *(uint8_t*)0x7fff001fed21 = v2081;
    *(uint8_t*)0x7fff001fed20 = v2082;
    *(uint8_t*)0x7fff001fed1f = v18229;
    *(uint8_t*)0x7fff001fed1e = v18230;
    *(uint8_t*)0x7fff001fed1d = v18231;
    *(uint8_t*)0x7fff001fed1c = v18232;
    *(uint8_t*)0x7fff001fed1b = v18233;
    *(uint8_t*)0x7fff001fed1a = v18234;
    *(uint8_t*)0x7fff001fed19 = v18235;
    *(uint128_t*)0x7fff001fed18 = v19388;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t701;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed37 = v18255;
    *(uint8_t*)0x7fff001fed36 = v18256;
    *(uint8_t*)0x7fff001fed35 = v18257;
    *(uint8_t*)0x7fff001fed34 = v18258;
    *(uint8_t*)0x7fff001fed33 = v18259;
    *(uint8_t*)0x7fff001fed32 = v18260;
    *(uint8_t*)0x7fff001fed31 = v18261;
    *(uint8_t*)0x7fff001fed30 = v18262;
    *(uint8_t*)0x7fff001fed2f = v18242;
    *(uint8_t*)0x7fff001fed2e = v18243;
    *(uint8_t*)0x7fff001fed2d = v18244;
    *(uint8_t*)0x7fff001fed2c = v18245;
    *(uint8_t*)0x7fff001fed2b = v18246;
    *(uint8_t*)0x7fff001fed2a = v18247;
    *(uint8_t*)0x7fff001fed29 = v18248;
    *(uint128_t*)0x7fff001fed28 = v19427;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint128_t*)0x7fff001fed38 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t702;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed57 = v2143;
    *(uint8_t*)0x7fff001fed56 = v2144;
    *(uint8_t*)0x7fff001fed55 = v2145;
    *(uint8_t*)0x7fff001fed54 = v2146;
    *(uint8_t*)0x7fff001fed53 = v2147;
    *(uint8_t*)0x7fff001fed52 = v2148;
    *(uint8_t*)0x7fff001fed51 = v2149;
    *(uint8_t*)0x7fff001fed4f = v2124;
    *(uint8_t*)0x7fff001fed4e = v2125;
    *(uint8_t*)0x7fff001fed4d = v2126;
    *(uint8_t*)0x7fff001fed4c = v2127;
    *(uint8_t*)0x7fff001fed4b = v2128;
    *(uint8_t*)0x7fff001fed4a = v2129;
    *(uint8_t*)0x7fff001fed49 = v2130;
    *(uint128_t*)0x7fff001fed48 = v19504;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint128_t*)0x7fff001fed58 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t703;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed77 = v2184;
    *(uint8_t*)0x7fff001fed76 = v2185;
    *(uint8_t*)0x7fff001fed75 = v2186;
    *(uint8_t*)0x7fff001fed74 = v2187;
    *(uint8_t*)0x7fff001fed73 = v2188;
    *(uint8_t*)0x7fff001fed72 = v2189;
    *(uint8_t*)0x7fff001fed71 = v2190;
    *(uint8_t*)0x7fff001fed6f = v2165;
    *(uint8_t*)0x7fff001fed6e = v2166;
    *(uint8_t*)0x7fff001fed6d = v2167;
    *(uint8_t*)0x7fff001fed6c = v2168;
    *(uint8_t*)0x7fff001fed6b = v2169;
    *(uint8_t*)0x7fff001fed6a = v2170;
    *(uint8_t*)0x7fff001fed69 = v2171;
    *(uint128_t*)0x7fff001fed68 = v19581;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint128_t*)0x7fff001fed88 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t704;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feda7 = v2233;
    *(uint8_t*)0x7fff001feda6 = v2234;
    *(uint8_t*)0x7fff001feda5 = v2235;
    *(uint8_t*)0x7fff001feda4 = v2236;
    *(uint8_t*)0x7fff001feda3 = v2237;
    *(uint8_t*)0x7fff001feda2 = v2238;
    *(uint8_t*)0x7fff001feda1 = v2239;
    *(uint8_t*)0x7fff001fed9f = v2214;
    *(uint8_t*)0x7fff001fed9e = v2215;
    *(uint8_t*)0x7fff001fed9d = v2216;
    *(uint8_t*)0x7fff001fed9c = v2217;
    *(uint8_t*)0x7fff001fed9b = v2218;
    *(uint8_t*)0x7fff001fed9a = v2219;
    *(uint8_t*)0x7fff001fed99 = v2220;
    *(uint128_t*)0x7fff001fed98 = v19696;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint128_t*)0x7fff001feda8 = 0x2;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t705;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = v18268;
    *(uint8_t*)0x7fff001fedc6 = v18269;
    *(uint8_t*)0x7fff001fedc5 = v18270;
    *(uint8_t*)0x7fff001fedc4 = v18271;
    *(uint8_t*)0x7fff001fedc3 = v18272;
    *(uint8_t*)0x7fff001fedc2 = v18273;
    *(uint8_t*)0x7fff001fedc1 = v18274;
    *(uint8_t*)0x7fff001fedbf = v2285;
    *(uint8_t*)0x7fff001fedbe = v2286;
    *(uint8_t*)0x7fff001fedbd = v2287;
    *(uint8_t*)0x7fff001fedbc = v2288;
    *(uint8_t*)0x7fff001fedbb = v2289;
    *(uint8_t*)0x7fff001fedba = v2290;
    *(uint8_t*)0x7fff001fedb9 = v2291;
    *(uint128_t*)0x7fff001fedb8 = v19773;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint128_t*)0x7fff001fedc8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint128_t*)0x7fff001fedd8 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t706;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = v18281;
    *(uint8_t*)0x7fff001fee06 = v18282;
    *(uint8_t*)0x7fff001fee05 = v18283;
    *(uint8_t*)0x7fff001fee04 = v18284;
    *(uint8_t*)0x7fff001fee03 = v18285;
    *(uint8_t*)0x7fff001fee02 = v18286;
    *(uint8_t*)0x7fff001fee01 = v18287;
    *(uint8_t*)0x7fff001fedff = v2431;
    *(uint8_t*)0x7fff001fedfe = v2432;
    *(uint8_t*)0x7fff001fedfd = v2433;
    *(uint8_t*)0x7fff001fedfc = v2434;
    *(uint8_t*)0x7fff001fedfb = v2435;
    *(uint8_t*)0x7fff001fedfa = v2436;
    *(uint8_t*)0x7fff001fedf9 = v2437;
    *(uint128_t*)0x7fff001fedf8 = v19926;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t707;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v2472;
    *(uint8_t*)0x7fff001fee16 = v2473;
    *(uint8_t*)0x7fff001fee15 = v2474;
    *(uint8_t*)0x7fff001fee14 = v2475;
    *(uint8_t*)0x7fff001fee13 = v2476;
    *(uint8_t*)0x7fff001fee12 = v2477;
    *(uint8_t*)0x7fff001fee11 = v2478;
    *(uint8_t*)0x7fff001fee0f = v18294;
    *(uint8_t*)0x7fff001fee0e = v18295;
    *(uint8_t*)0x7fff001fee0d = v18296;
    *(uint8_t*)0x7fff001fee0c = v18297;
    *(uint8_t*)0x7fff001fee0b = v18298;
    *(uint8_t*)0x7fff001fee0a = v18299;
    *(uint8_t*)0x7fff001fee09 = v18300;
    *(uint128_t*)0x7fff001fee08 = v19965;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t708;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = v2494;
    *(uint8_t*)0x7fff001fee26 = v2495;
    *(uint8_t*)0x7fff001fee25 = v2496;
    *(uint8_t*)0x7fff001fee24 = v2497;
    *(uint8_t*)0x7fff001fee23 = v2498;
    *(uint8_t*)0x7fff001fee22 = v2499;
    *(uint8_t*)0x7fff001fee21 = v2500;
    *(uint8_t*)0x7fff001fee1f = v18307;
    *(uint8_t*)0x7fff001fee1e = v18308;
    *(uint8_t*)0x7fff001fee1d = v18309;
    *(uint8_t*)0x7fff001fee1c = v18310;
    *(uint8_t*)0x7fff001fee1b = v18311;
    *(uint8_t*)0x7fff001fee1a = v18312;
    *(uint8_t*)0x7fff001fee19 = v18313;
    *(uint128_t*)0x7fff001fee18 = v20004;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint128_t*)0x7fff001fee28 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t709;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = v2535;
    *(uint8_t*)0x7fff001fee46 = v2536;
    *(uint8_t*)0x7fff001fee45 = v2537;
    *(uint8_t*)0x7fff001fee44 = v2538;
    *(uint8_t*)0x7fff001fee43 = v2539;
    *(uint8_t*)0x7fff001fee42 = v2540;
    *(uint8_t*)0x7fff001fee41 = v2541;
    *(uint8_t*)0x7fff001fee3f = v18457;
    *(uint8_t*)0x7fff001fee3e = v18458;
    *(uint8_t*)0x7fff001fee3d = v18459;
    *(uint8_t*)0x7fff001fee3c = v18460;
    *(uint8_t*)0x7fff001fee3b = v18461;
    *(uint8_t*)0x7fff001fee3a = v18462;
    *(uint8_t*)0x7fff001fee39 = v18463;
    *(uint128_t*)0x7fff001fee38 = v20081;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t710;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = v2595;
    *(uint8_t*)0x7fff001fee76 = v2596;
    *(uint8_t*)0x7fff001fee75 = v2597;
    *(uint8_t*)0x7fff001fee74 = v2598;
    *(uint8_t*)0x7fff001fee73 = v2599;
    *(uint8_t*)0x7fff001fee72 = v2600;
    *(uint8_t*)0x7fff001fee71 = v2601;
    *(uint8_t*)0x7fff001fee6f = v2584;
    *(uint8_t*)0x7fff001fee6e = v2585;
    *(uint8_t*)0x7fff001fee6d = v2586;
    *(uint8_t*)0x7fff001fee6c = v2587;
    *(uint8_t*)0x7fff001fee6b = v2588;
    *(uint8_t*)0x7fff001fee6a = v2589;
    *(uint8_t*)0x7fff001fee69 = v2590;
    *(uint128_t*)0x7fff001fee68 = v20196;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t711;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = v18980;
    *(uint8_t*)0x7fff001fee86 = v18981;
    *(uint8_t*)0x7fff001fee85 = v18982;
    *(uint8_t*)0x7fff001fee84 = v18983;
    *(uint8_t*)0x7fff001fee83 = v18984;
    *(uint8_t*)0x7fff001fee82 = v18985;
    *(uint8_t*)0x7fff001fee81 = v18986;
    *(uint8_t*)0x7fff001fee80 = v18987;
    *(uint8_t*)0x7fff001fee7f = v18867;
    *(uint8_t*)0x7fff001fee7e = v18868;
    *(uint8_t*)0x7fff001fee7d = v18869;
    *(uint8_t*)0x7fff001fee7c = v18870;
    *(uint8_t*)0x7fff001fee7b = v18871;
    *(uint8_t*)0x7fff001fee7a = v18872;
    *(uint8_t*)0x7fff001fee79 = v18873;
    *(uint128_t*)0x7fff001fee78 = v20235;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t712;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = v18991;
    *(uint8_t*)0x7fff001fee96 = v18992;
    *(uint8_t*)0x7fff001fee95 = v18993;
    *(uint8_t*)0x7fff001fee94 = v18994;
    *(uint8_t*)0x7fff001fee93 = v18995;
    *(uint8_t*)0x7fff001fee92 = v18996;
    *(uint8_t*)0x7fff001fee91 = v18997;
    *(uint8_t*)0x7fff001fee8f = v2625;
    *(uint8_t*)0x7fff001fee8e = v2626;
    *(uint8_t*)0x7fff001fee8d = v2627;
    *(uint8_t*)0x7fff001fee8c = v2628;
    *(uint8_t*)0x7fff001fee8b = v2629;
    *(uint8_t*)0x7fff001fee8a = v2630;
    *(uint8_t*)0x7fff001fee89 = v2631;
    *(uint128_t*)0x7fff001fee88 = v20274;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t713;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = v19150;
    *(uint8_t*)0x7fff001feeb6 = v19151;
    *(uint8_t*)0x7fff001feeb5 = v19152;
    *(uint8_t*)0x7fff001feeb4 = v19153;
    *(uint8_t*)0x7fff001feeb3 = v19154;
    *(uint8_t*)0x7fff001feeb2 = v19155;
    *(uint8_t*)0x7fff001feeb1 = v19156;
    *(uint8_t*)0x7fff001feeaf = v2655;
    *(uint8_t*)0x7fff001feeae = v2656;
    *(uint8_t*)0x7fff001feead = v2657;
    *(uint8_t*)0x7fff001feeac = v2658;
    *(uint8_t*)0x7fff001feeab = v2659;
    *(uint8_t*)0x7fff001feeaa = v2660;
    *(uint8_t*)0x7fff001feea9 = v2661;
    *(uint128_t*)0x7fff001feea8 = v20351;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280a140: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fed1f = t714;
    *(uint8_t*)0x7fff001fed1e = t715;
    *(uint8_t*)0x7fff001fed1d = t716;
    *(uint8_t*)0x7fff001fed1c = t717;
    *(uint8_t*)0x7fff001fed1b = t718;
    *(uint8_t*)0x7fff001fed1a = t719;
    *(uint8_t*)0x7fff001fed19 = t720;
    *(uint64_t*)0x7fff001fed18 = v20413;

    // 0x14280a151: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001feeb7 = t721;
    *(uint8_t*)0x7fff001feeb6 = t722;
    *(uint8_t*)0x7fff001feeb5 = t723;
    *(uint8_t*)0x7fff001feeb4 = t724;
    *(uint8_t*)0x7fff001feeb3 = t725;
    *(uint8_t*)0x7fff001feeb2 = t726;
    *(uint8_t*)0x7fff001feeb1 = t727;
    *(uint64_t*)0x7fff001feeb0 = v20434;

    // 0x14086c163: push rbp
    *(uint8_t*)0x7fff001fed07 = t728;
    *(uint8_t*)0x7fff001fed06 = t729;
    *(uint8_t*)0x7fff001fed05 = t730;
    *(uint8_t*)0x7fff001fed04 = t731;
    *(uint8_t*)0x7fff001fed03 = t732;
    *(uint8_t*)0x7fff001fed02 = t733;
    *(uint8_t*)0x7fff001fed01 = t734;
    *(uint64_t*)0x7fff001fed00 = v19351;

    // 0x14086c172: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001febc7 = t735;
    *(uint8_t*)0x7fff001febc6 = t736;
    *(uint8_t*)0x7fff001febc5 = t737;
    *(uint8_t*)0x7fff001febc4 = t738;
    *(uint8_t*)0x7fff001febc3 = t739;
    *(uint8_t*)0x7fff001febc2 = t740;
    *(uint8_t*)0x7fff001febc1 = t741;
    *(uint64_t*)0x7fff001febc0 = v20495;

    // 0x14086c17e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001febd7 = t742;
    *(uint8_t*)0x7fff001febd6 = t743;
    *(uint8_t*)0x7fff001febd5 = t744;
    *(uint8_t*)0x7fff001febd4 = t745;
    *(uint8_t*)0x7fff001febd3 = t746;
    *(uint8_t*)0x7fff001febd2 = t747;
    *(uint8_t*)0x7fff001febd1 = t748;
    *(uint64_t*)0x7fff001febd0 = v20508;

    // 0x14086c18a: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001feb8f = t749;
    *(uint8_t*)0x7fff001feb8e = t750;
    *(uint8_t*)0x7fff001feb8d = t751;
    *(uint8_t*)0x7fff001feb8c = t752;
    *(uint8_t*)0x7fff001feb8b = t753;
    *(uint8_t*)0x7fff001feb8a = t754;
    *(uint8_t*)0x7fff001feb89 = t755;
    *(uint64_t*)0x7fff001feb88 = v20521;

    // 0x14086c196: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fec77 = t756;
    *(uint8_t*)0x7fff001fec76 = t757;
    *(uint8_t*)0x7fff001fec75 = t758;
    *(uint8_t*)0x7fff001fec74 = t759;
    *(uint8_t*)0x7fff001fec73 = t760;
    *(uint8_t*)0x7fff001fec72 = t761;
    *(uint8_t*)0x7fff001fec71 = t762;
    *(uint64_t*)0x7fff001fec70 = v20534;

    // 0x14086c1a2: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feb77 = t763;
    *(uint8_t*)0x7fff001feb76 = t764;
    *(uint8_t*)0x7fff001feb75 = t765;
    *(uint8_t*)0x7fff001feb74 = t766;
    *(uint8_t*)0x7fff001feb73 = t767;
    *(uint8_t*)0x7fff001feb72 = t768;
    *(uint8_t*)0x7fff001feb71 = t769;
    *(uint64_t*)0x7fff001feb70 = v20547;

    // 0x14086c1c5: cmp rsi, rax
    *(bytes<0>*)<sym> = t770;

    // 0x14086c1fd: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001feb6f = t771;
    *(uint8_t*)0x7fff001feb6e = t772;
    *(uint8_t*)0x7fff001feb6d = t773;
    *(uint8_t*)0x7fff001feb6c = t774;
    *(uint8_t*)0x7fff001feb6b = t775;
    *(uint8_t*)0x7fff001feb6a = t776;
    *(uint8_t*)0x7fff001feb69 = t777;
    *(uint64_t*)0x7fff001feb68 = v20622;

    // 0x14086c210: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x1;
    *(uint8_t*)0x7fff001febcb = 0x40;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x3d;
    *(uint64_t*)0x7fff001febc8 = v20639;

    // 0x14086c21f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fec27 = t778;
    *(uint8_t*)0x7fff001fec26 = t779;
    *(uint8_t*)0x7fff001fec25 = t780;
    *(uint8_t*)0x7fff001fec24 = t781;
    *(uint8_t*)0x7fff001fec23 = t782;
    *(uint8_t*)0x7fff001fec22 = t783;
    *(uint8_t*)0x7fff001fec21 = t784;
    *(uint64_t*)0x7fff001fec20 = v20652;

    // 0x14086c22e: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v20665;

    // 0x14086c245: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001feb57 = t785;
    *(uint8_t*)0x7fff001feb56 = t786;
    *(uint8_t*)0x7fff001feb55 = t787;
    *(uint8_t*)0x7fff001feb54 = t788;
    *(uint8_t*)0x7fff001feb53 = t789;
    *(uint8_t*)0x7fff001feb52 = t790;
    *(uint8_t*)0x7fff001feb51 = t791;
    *(uint64_t*)0x7fff001feb50 = v20680;

    // 0x14086c254: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001feb47 = t792;
    *(uint8_t*)0x7fff001feb46 = t793;
    *(uint8_t*)0x7fff001feb45 = t794;
    *(uint8_t*)0x7fff001feb44 = t795;
    *(uint8_t*)0x7fff001feb43 = t796;
    *(uint8_t*)0x7fff001feb42 = t797;
    *(uint8_t*)0x7fff001feb41 = t798;
    *(uint64_t*)0x7fff001feb40 = v20693;

    // 0x14086c263: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fec17 = t799;
    *(uint8_t*)0x7fff001fec16 = t800;
    *(uint8_t*)0x7fff001fec15 = t801;
    *(uint8_t*)0x7fff001fec14 = t802;
    *(uint8_t*)0x7fff001fec13 = t803;
    *(uint8_t*)0x7fff001fec12 = t804;
    *(uint8_t*)0x7fff001fec11 = t805;
    *(uint64_t*)0x7fff001fec10 = v20706;

    // 0x14086c272: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fec0f = t806;
    *(uint8_t*)0x7fff001fec0e = t807;
    *(uint8_t*)0x7fff001fec0d = t808;
    *(uint8_t*)0x7fff001fec0c = t809;
    *(uint8_t*)0x7fff001fec0b = t810;
    *(uint8_t*)0x7fff001fec0a = t811;
    *(uint8_t*)0x7fff001fec09 = t812;
    *(uint64_t*)0x7fff001fec08 = v20719;

    // 0x14086c281: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001feb3f = t813;
    *(uint8_t*)0x7fff001feb3e = t814;
    *(uint8_t*)0x7fff001feb3d = t815;
    *(uint8_t*)0x7fff001feb3c = t816;
    *(uint8_t*)0x7fff001feb3b = t817;
    *(uint8_t*)0x7fff001feb3a = t818;
    *(uint8_t*)0x7fff001feb39 = t819;
    *(uint64_t*)0x7fff001feb38 = v20732;

    // 0x14086c290: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fecd7 = t820;
    *(uint8_t*)0x7fff001fecd6 = t821;
    *(uint8_t*)0x7fff001fecd5 = t822;
    *(uint8_t*)0x7fff001fecd4 = t823;
    *(uint8_t*)0x7fff001fecd3 = t824;
    *(uint8_t*)0x7fff001fecd2 = t825;
    *(uint8_t*)0x7fff001fecd1 = t826;
    *(uint64_t*)0x7fff001fecd0 = v20745;

    // 0x14086c29c: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v20758;

    // 0x14086c2ab: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v20771;

    // 0x14086c2b2: mov qword ptr [rdx + r13], rax
    *(uint8_t*)0x7fff001fefff = t827;
    *(uint8_t*)0x7fff001feffe = t828;
    *(uint8_t*)0x7fff001feffd = t829;
    *(uint8_t*)0x7fff001feffc = t830;
    *(uint8_t*)0x7fff001feffb = t831;
    *(uint8_t*)0x7fff001feffa = t832;
    *(uint8_t*)0x7fff001feff9 = t833;
    *(uint64_t*)0x7fff001feff8 = v20678;

    // 0x14086c2d7: mov qword ptr [rdx + r13], r15
    *(uint8_t*)0x7fff001feff7 = t763;
    *(uint8_t*)0x7fff001feff6 = t764;
    *(uint8_t*)0x7fff001feff5 = t765;
    *(uint8_t*)0x7fff001feff4 = t766;
    *(uint8_t*)0x7fff001feff3 = t767;
    *(uint8_t*)0x7fff001feff2 = t768;
    *(uint8_t*)0x7fff001feff1 = t769;
    *(uint64_t*)0x7fff001feff0 = v20547;

    // 0x14086c2fc: mov qword ptr [rdx + r13], r14
    *(uint8_t*)0x7fff001fefef = t771;
    *(uint8_t*)0x7fff001fefee = t772;
    *(uint8_t*)0x7fff001fefed = t773;
    *(uint8_t*)0x7fff001fefec = t774;
    *(uint8_t*)0x7fff001fefeb = t775;
    *(uint8_t*)0x7fff001fefea = t776;
    *(uint8_t*)0x7fff001fefe9 = t777;
    *(uint64_t*)0x7fff001fefe8 = v20622;

    // 0x14086c321: mov qword ptr [rdx + r13], r8
    *(uint8_t*)0x7fff001fefe7 = t799;
    *(uint8_t*)0x7fff001fefe6 = t800;
    *(uint8_t*)0x7fff001fefe5 = t801;
    *(uint8_t*)0x7fff001fefe4 = t802;
    *(uint8_t*)0x7fff001fefe3 = t803;
    *(uint8_t*)0x7fff001fefe2 = t804;
    *(uint8_t*)0x7fff001fefe1 = t805;
    *(uint64_t*)0x7fff001fefe0 = v20706;

    // 0x14086c346: mov qword ptr [rdx + r13], r10
    *(uint8_t*)0x7fff001fefdf = t785;
    *(uint8_t*)0x7fff001fefde = t786;
    *(uint8_t*)0x7fff001fefdd = t787;
    *(uint8_t*)0x7fff001fefdc = t788;
    *(uint8_t*)0x7fff001fefdb = t789;
    *(uint8_t*)0x7fff001fefda = t790;
    *(uint8_t*)0x7fff001fefd9 = t791;
    *(uint64_t*)0x7fff001fefd8 = v20680;

    // 0x14086c36b: mov qword ptr [rcx + r13], r9
    *(uint8_t*)0x7fff001fefd7 = t792;
    *(uint8_t*)0x7fff001fefd6 = t793;
    *(uint8_t*)0x7fff001fefd5 = t794;
    *(uint8_t*)0x7fff001fefd4 = t795;
    *(uint8_t*)0x7fff001fefd3 = t796;
    *(uint8_t*)0x7fff001fefd2 = t797;
    *(uint8_t*)0x7fff001fefd1 = t798;
    *(uint64_t*)0x7fff001fefd0 = v20693;

    // 0x14086c382: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001feb7f = t834;
    *(uint8_t*)0x7fff001feb7e = t835;
    *(uint8_t*)0x7fff001feb7d = t836;
    *(uint8_t*)0x7fff001feb7c = t837;
    *(uint8_t*)0x7fff001feb7b = t838;
    *(uint8_t*)0x7fff001feb7a = t839;
    *(uint8_t*)0x7fff001feb79 = t840;
    *(uint64_t*)0x7fff001feb78 = v20560;

    // 0x14086c3d1: mov ecx, esi
    *(bytes<0>*)<sym> = t841;

    // 0x14086c3d3: and ecx, r14d
    *(bytes<0>*)<sym> = t842;

    // 0x14086c3d8: lea r8d, [rsi + 0x70]
    *(bytes<0>*)<sym> = t843;

    // 0x14086c3dc: and r8d, r14d
    *(bytes<0>*)<sym> = t844;

    // 0x14086c3e6: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fecdf = t845;
    *(uint8_t*)0x7fff001fecde = t846;
    *(uint8_t*)0x7fff001fecdd = t847;
    *(uint8_t*)0x7fff001fecdc = t848;
    *(uint8_t*)0x7fff001fecdb = t849;
    *(uint8_t*)0x7fff001fecda = t850;
    *(uint8_t*)0x7fff001fecd9 = t851;
    *(uint64_t*)0x7fff001fecd8 = v21114;

    // 0x14086c3ea: mov eax, r15d
    *(bytes<0>*)<sym> = t852;

    // 0x14086c3ed: and eax, r14d
    *(bytes<0>*)<sym> = t853;

    // 0x14086c3f3: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fecfb = t854;
    *(uint8_t*)0x7fff001fecfa = t855;
    *(uint8_t*)0x7fff001fecf9 = t856;
    *(uint32_t*)0x7fff001fecf8 = v21135;

    // 0x14086c3fb: cmp r8d, edx
    *(bytes<0>*)<sym> = t857;

    // 0x14086c3fe: mov eax, r15d
    *(bytes<0>*)<sym> = t852;

    // 0x14086c401: adc eax, 0
    *(bytes<0>*)<sym> = t858;

    // 0x14086c40e: and r15d, ecx
    *(bytes<0>*)<sym> = t859;

    // 0x14086c418: mov r14d, eax
    *(bytes<0>*)<sym> = t860;

    // 0x14086c41b: and r14d, ecx
    *(bytes<0>*)<sym> = t861;

    // 0x14086c41e: cmp r15d, r13d
    *(bytes<0>*)<sym> = t862;

    // 0x14086c421: mov r15d, eax
    *(bytes<0>*)<sym> = t860;

    // 0x14086c427: adc r15d, 0
    *(bytes<0>*)<sym> = t863;

    // 0x14086c432: mov qword ptr [r10 + rax], r11
    *(uint8_t*)0x7fff001fef4f = t864;
    *(uint8_t*)0x7fff001fef4e = t865;
    *(uint8_t*)0x7fff001fef4d = t866;
    *(uint8_t*)0x7fff001fef4c = t867;
    *(uint8_t*)0x7fff001fef4b = t868;
    *(uint8_t*)0x7fff001fef4a = t869;
    *(uint8_t*)0x7fff001fef49 = t870;
    *(uint64_t*)0x7fff001fef48 = v21068;

    // 0x14086c44d: and r10d, ecx
    *(bytes<0>*)<sym> = t871;

    // 0x14086c457: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fecef = t872;
    *(uint8_t*)0x7fff001fecee = t873;
    *(uint8_t*)0x7fff001feced = t874;
    *(uint8_t*)0x7fff001fecec = t875;
    *(uint8_t*)0x7fff001feceb = t876;
    *(uint8_t*)0x7fff001fecea = t877;
    *(uint8_t*)0x7fff001fece9 = t878;
    *(uint64_t*)0x7fff001fece8 = v21288;

    // 0x14086c45b: cmp r14d, r10d
    *(bytes<0>*)<sym> = t879;

    // 0x14086c466: movzx eax, al
    *(bytes<0>*)<sym> = t880;
    *(bytes<0>*)<sym> = t881;

    // 0x14086c47f: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001feca7 = t882;
    *(uint8_t*)0x7fff001feca6 = t883;
    *(uint8_t*)0x7fff001feca5 = t884;
    *(uint8_t*)0x7fff001feca4 = t885;
    *(uint8_t*)0x7fff001feca3 = t886;
    *(uint8_t*)0x7fff001feca2 = t887;
    *(uint8_t*)0x7fff001feca1 = t888;
    *(uint64_t*)0x7fff001feca0 = v21014;

    // 0x14086c4d2: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v20581;

    // 0x14086c4d6: mov qword ptr [r10 + r8], rdi
    *(uint8_t*)0x140377d1f = t889;
    *(uint8_t*)0x140377d1e = t890;
    *(uint8_t*)0x140377d1d = t891;
    *(uint8_t*)0x140377d1c = t892;
    *(uint8_t*)0x140377d1b = t893;
    *(uint8_t*)0x140377d1a = t894;
    *(uint8_t*)0x140377d19 = t895;
    *(uint64_t*)0x140377d18 = v21433;

    // 0x14086c4da: lea edi, [rsi + 0xf8]
    *(bytes<0>*)<sym> = t896;

    // 0x14086c4e5: and edi, ecx
    *(bytes<0>*)<sym> = t897;

    // 0x14086c4ea: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fecbb = t898;
    *(uint8_t*)0x7fff001fecba = t899;
    *(uint8_t*)0x7fff001fecb9 = t900;
    *(uint32_t*)0x7fff001fecb8 = v21091;

    // 0x14086c4ed: cmp edi, edx
    *(bytes<0>*)<sym> = t901;

    // 0x14086c4f3: mov eax, r9d
    *(bytes<0>*)<sym> = t902;

    // 0x14086c4f6: adc eax, 0
    *(bytes<0>*)<sym> = t903;

    // 0x14086c503: and r8d, ecx
    *(bytes<0>*)<sym> = t904;

    // 0x14086c50e: cmp r8d, ecx
    *(bytes<0>*)<sym> = t905;

    // 0x14086c511: mov eax, r13d
    *(bytes<0>*)<sym> = t906;

    // 0x14086c514: adc eax, 0
    *(bytes<0>*)<sym> = t907;

    // 0x14086c52e: and r8d, edx
    *(bytes<0>*)<sym> = t908;

    // 0x14086c531: cmp r14d, r8d
    *(bytes<0>*)<sym> = t909;

    // 0x14086c534: mov dword ptr [rbp - 0x40], r14d
    *(uint8_t*)0x7fff001fecc3 = t910;
    *(uint8_t*)0x7fff001fecc2 = t911;
    *(uint8_t*)0x7fff001fecc1 = t912;
    *(uint32_t*)0x7fff001fecc0 = v21210;

    // 0x14086c542: movzx eax, al
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x14086c55f: lea r10d, [rsi + 0x100]
    *(bytes<0>*)<sym> = t915;

    // 0x14086c566: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fec2f = t916;
    *(uint8_t*)0x7fff001fec2e = t917;
    *(uint8_t*)0x7fff001fec2d = t918;
    *(uint8_t*)0x7fff001fec2c = t919;
    *(uint8_t*)0x7fff001fec2b = t920;
    *(uint8_t*)0x7fff001fec2a = t921;
    *(uint8_t*)0x7fff001fec29 = t922;
    *(uint64_t*)0x7fff001fec28 = v21082;

    // 0x14086c56d: and r10d, edx
    *(bytes<0>*)<sym> = t923;

    // 0x14086c575: cmp r10d, r11d
    *(bytes<0>*)<sym> = t924;

    // 0x14086c578: mov eax, r9d
    *(bytes<0>*)<sym> = t902;

    // 0x14086c57e: adc eax, 0
    *(bytes<0>*)<sym> = t925;

    // 0x14086c58b: and r11d, ebx
    *(bytes<0>*)<sym> = t926;

    // 0x14086c58e: cmp r11d, ecx
    *(bytes<0>*)<sym> = t927;

    // 0x14086c591: mov eax, r13d
    *(bytes<0>*)<sym> = t906;

    // 0x14086c597: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fecf7 = t928;
    *(uint8_t*)0x7fff001fecf6 = t929;
    *(uint8_t*)0x7fff001fecf5 = t930;
    *(uint8_t*)0x7fff001fecf4 = t931;
    *(uint8_t*)0x7fff001fecf3 = t932;
    *(uint8_t*)0x7fff001fecf2 = t933;
    *(uint8_t*)0x7fff001fecf1 = t934;
    *(uint64_t*)0x7fff001fecf0 = v21229;

    // 0x14086c59b: adc eax, 0
    *(bytes<0>*)<sym> = t935;

    // 0x14086c5b5: and r11d, ebx
    *(bytes<0>*)<sym> = t936;

    // 0x14086c5b8: cmp r15d, r11d
    *(bytes<0>*)<sym> = t937;

    // 0x14086c5c4: movzx eax, al
    *(bytes<0>*)<sym> = t938;
    *(bytes<0>*)<sym> = t939;

    // 0x14086c5e5: lea r11d, [rsi + 0x108]
    *(bytes<0>*)<sym> = t940;

    // 0x14086c5ec: and r11d, ebx
    *(bytes<0>*)<sym> = t941;

    // 0x14086c5ef: cmp r11d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t942;

    // 0x14086c5f3: adc edx, 0
    *(bytes<0>*)<sym> = t943;

    // 0x14086c600: and r15d, ebx
    *(bytes<0>*)<sym> = t944;

    // 0x14086c603: cmp r15d, ecx
    *(bytes<0>*)<sym> = t945;

    // 0x14086c606: mov ecx, r9d
    *(bytes<0>*)<sym> = t946;

    // 0x14086c609: adc ecx, 0
    *(bytes<0>*)<sym> = t947;

    // 0x14086c622: and edx, ebx
    *(bytes<0>*)<sym> = t948;

    // 0x14086c624: cmp dword ptr [rbp - 0x40], edx
    *(bytes<0>*)<sym> = t949;

    // 0x14086c62b: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v21958;

    // 0x14086c636: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v21971;

    // 0x14086c643: movzx eax, al
    *(bytes<0>*)<sym> = t950;
    *(bytes<0>*)<sym> = t951;

    // 0x14086c667: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v22030;

    // 0x14086c685: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fecff = t952;
    *(uint8_t*)0x7fff001fecfe = t953;
    *(uint8_t*)0x7fff001fecfd = t954;
    *(uint8_t*)0x7fff001fecfc = t955;
    *(uint8_t*)0x7fff001fecfb = t956;
    *(uint8_t*)0x7fff001fecfa = t957;
    *(uint8_t*)0x7fff001fecf9 = t958;
    *(uint64_t*)0x7fff001fecf8 = v22049;

    // 0x14086c697: cmp rax, r8
    *(bytes<0>*)<sym> = t959;

    // 0x14086c69a: mov ecx, r9d
    *(bytes<0>*)<sym> = t960;

    // 0x14086c69d: adc ecx, 0
    *(bytes<0>*)<sym> = t961;

    // 0x14086c6c2: cmp r8, 0x1e
    *(bytes<0>*)<sym> = t962;

    // 0x14086c6c6: mov ecx, r9d
    *(bytes<0>*)<sym> = t960;

    // 0x14086c6c9: adc ecx, 0
    *(bytes<0>*)<sym> = t963;

    // 0x14086c723: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fec1f = t964;
    *(uint8_t*)0x7fff001fec1e = t965;
    *(uint8_t*)0x7fff001fec1d = t966;
    *(uint8_t*)0x7fff001fec1c = t967;
    *(uint8_t*)0x7fff001fec1b = t968;
    *(uint8_t*)0x7fff001fec1a = t969;
    *(uint8_t*)0x7fff001fec19 = t970;
    *(uint64_t*)0x7fff001fec18 = v20390;

    // 0x14086c74e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6fdd347f9c5287f6;

    // 0x14086c757: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x14086c78c: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001fecaf = 0xac;
    *(uint8_t*)0x7fff001fecae = 0xee;
    *(uint8_t*)0x7fff001fecad = 0xd1;
    *(uint8_t*)0x7fff001fecac = 0xee;
    *(uint8_t*)0x7fff001fecab = 0x6b;
    *(uint8_t*)0x7fff001fecaa = 0x68;
    *(uint8_t*)0x7fff001feca9 = 0x34;
    *(uint64_t*)0x7fff001feca8 = v22311;

    // 0x14086c79c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf33b27d8c157ae8e;

    // 0x14086c7a3: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v22438;

    // 0x14086c7e8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x432ea1ee37175c6f;

    // 0x14086c7f3: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x14086c7fe: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v22543;

    // 0x14086c827: cmp rsi, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t971;

    // 0x14086c82b: mov r8d, r9d
    *(bytes<0>*)<sym> = t960;

    // 0x14086c82e: adc r8d, 0
    *(bytes<0>*)<sym> = t972;

    // 0x14086c83b: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x14086c844: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v22455;

    // 0x14086c954: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v22969;

    // 0x14086c967: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t973;

    // 0x14086c970: and r8d, eax
    *(bytes<0>*)<sym> = t974;

    // 0x14086c975: cmp r8d, ecx
    *(bytes<0>*)<sym> = t975;

    // 0x14086c97f: add ecx, eax
    *(bytes<0>*)<sym> = t976;

    // 0x14086c98d: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t977;

    // 0x14086c996: and edx, eax
    *(bytes<0>*)<sym> = t978;

    // 0x14086c99c: add edx, r13d
    *(bytes<0>*)<sym> = t979;

    // 0x14086c99f: or ecx, edx
    *(bytes<0>*)<sym> = t980;

    // 0x14086c9b5: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t981;

    // 0x14086c9c6: movzx eax, al
    *(bytes<0>*)<sym> = t982;
    *(bytes<0>*)<sym> = t983;

    // 0x14086c9e9: cmp rax, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t984;

    // 0x14086c9ed: adc r9d, 0
    *(bytes<0>*)<sym> = t985;

    // 0x14086c9fe: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v23199;

    // 0x14086cb1e: lea edi, [r12 + rsi]
    *(bytes<0>*)<sym> = t986;

    // 0x14086cb27: and edi, eax
    *(bytes<0>*)<sym> = t987;

    // 0x14086cb2b: cmp edi, esi
    *(bytes<0>*)<sym> = t988;
```

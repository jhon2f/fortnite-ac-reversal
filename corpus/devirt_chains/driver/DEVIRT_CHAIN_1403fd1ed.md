# Devirtualized pseudocode — chain driver_1403fd1ed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fd1ed` |
| seed | `0xa3ff372b9558e4db` |
| insns_emulated | `3061` |
| expected_insns | `1220` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403d4558` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2700 |
| raw mem_writes | 3014 |
| stmts after lifting | 5714 |
| constant-only writes before fold | 3389 |
| constant-only writes after fold  | 3389 |
| byte-stores coalesced | 311 |
| stmts killed by DCE | 2521 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff100
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3169 & v3167)
    t2 = (v3171 + v3171)
    t3 = (v3165 + v3167)
    t4 = (v3186 - v3178)
    t5 = (v3232 & v3217)
    t6 = (v3188 & v3217)
    t7 = (v3248 >> 0x27)
    t8 = (v3219 >> 0x26)
    t9 = zext<?>(v3264)
   t10 = zext<?>(v3267)
   t11 = (v3190 & v3217)
   t12 = concat(0x0, (((~(v3291) & ~(v3295)) == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3299)
   t14 = zext<?>(v3514)
   t15 = zext<?>(v3517)
   t16 = zext<?>(v3526)
   t17 = zext<?>(v3535)
   t18 = (v3536 << 0x27)
   t19 = (v3544 | v3275)
   t20 = (v3602 & v3598)
   t21 = (v3604 + v3604)
   t22 = (v3598 + v3600)
   t23 = (v3619 - v3611)
   t24 = (v3627 & v3637)
   t25 = (v3629 & v3637)
   t26 = zext<?>(v3659)
   t27 = concat(0x0, (((~(v3676) & ~(v3680)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v3684)
   t29 = zext<?>(v3700)
   t30 = zext<?>(v3709)
   t31 = zext<?>(v3718)
   t32 = (v3719 << 0x27)
   t33 = (v3727 | v3646)
   t34 = (v6731 - v6733)
   t35 = (v6861 * v6729)
   t36 = (v6863 - v6749)
   t37 = (v6901 - v6869)
   t38 = (v6919 - v6957)
   t39 = (v6735 - v6975)
   t40 = (v6991 - v6953)
   t41 = (v6999 - v7009)
   t42 = (v7065 - v7072)
   t43 = (v7082 + v7074)
   t44 = (v7104 * v7106)
   t45 = (v7114 * v7112)
   t46 = (v7120 * v7106)
   t47 = (v7127 - v7133)
   t48 = (v7182 + v7116)
   t49 = (v7108 + v7133)
   t50 = (v7191 - v7133)
   t51 = (v7199 + v7176)
   t52 = (v7207 - v7176)
   t53 = (v7231 + v7223)
   t54 = (v7927 * v3734)
   t55 = (v7933 - v7907)
   t56 = (v7941 - v7961)
   t57 = (v8038 - v8045)
   t58 = (v8055 + v8047)
   t59 = -(v8092)
   t60 = (v8134 * v8136)
   t61 = (v8148 * v8146)
   t62 = (v8150 + v8138)
   t63 = (v8142 * v8132)
   t64 = (v8166 * v8136)
   t65 = (v8168 * v8146)
   t66 = (v8170 + v8162)
   t67 = (v8174 + v8162)
   t68 = (v8246 - v8239)
   t69 = (v8256 + v8248)
   t70 = (v8272 + v8266)
   t71 = (v8301 - v8308)
   t72 = (v8318 + v8310)
   t73 = (v8348 + v8366)
   t74 = -(v8366)
   t75 = (v8342 * v8308)
   t76 = (v8386 + v8378)
   t77 = (v8370 + v8398)
   t78 = (v8378 - v8398)
   t79 = (v8418 * v8308)
   t80 = (v8420 + v8410)
   t81 = zext<?>(v10277)
   t82 = zext<?>(v10280)
   t83 = zext<?>(v10288)
   t84 = zext<?>(v10311)
   t85 = (v10319 >> 0x1b)
   t86 = zext<?>(v10350)
   t87 = zext<?>(v10353)
   t88 = zext<?>(v10411)
   t89 = zext<?>(v10428)
   t90 = (v10420 << 0x1b)
   t91 = (v10312 | v10436)
   t92 = (v10273 >> 0x36)
   t93 = zext<?>(v10578)
   t94 = (v10595 & v10443)
   t95 = (v10587 << 0x36)
   t96 = (v10597 | v10604)
   t97 = (v10620 ^ v10618)
   t98 = (v10622 * v10618)
   t99 = (v10633 >> 0x3c)
  t100 = (v10642 >> 0x20)
  t101 = (v10644 >> (zext<64>(extract<7:0>(v10635)) & 0x3f))
  t102 = (v10651 ^ v10629)
  t103 = (v10658 * v10618)
  t104 = (v10671 ^ v10669)
  t105 = (v10673 * v10669)
  t106 = (v10684 >> 0x3c)
  t107 = (v10693 >> 0x20)
  t108 = (v10695 >> (zext<64>(extract<7:0>(v10686)) & 0x3f))
  t109 = (v10702 ^ v10680)
  t110 = (v10709 * v10669)
  t111 = (v10716 ^ v10665)
  t112 = (v10727 ^ v10720)
  t113 = (v10738 ^ v10736)
  t114 = (v10740 * v10736)
  t115 = (v10751 >> 0x3c)
  t116 = (v10760 >> 0x20)
  t117 = (v10762 >> (zext<64>(extract<7:0>(v10753)) & 0x3f))
  t118 = (v10769 ^ v10747)
  t119 = (v10776 * v10736)
  t120 = (v10783 ^ v10665)
  t121 = (v10794 ^ v10787)
  t122 = (v10796 | v10729)
  t123 = concat(0x0, ((v10815 == 1) ? 0x1 : 0x0))
  t124 = (v10821 ^ v10819)
  t125 = (v10823 * v10819)
  t126 = (v10834 >> 0x3c)
  t127 = (v10843 >> 0x20)
  t128 = (v10845 >> (zext<64>(extract<7:0>(v10836)) & 0x3f))
  t129 = (v10852 ^ v10830)
  t130 = (v10859 * v10819)
  t131 = (v10866 ^ v10665)
  t132 = concat(0x0, ((v10885 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v10891)
  t134 = (v10240 * v10899)
  t135 = (v10925 + v10933)
  t136 = (v10972 * v10937)
  t137 = (v10990 + v10998)
  t138 = (v11118 * v10937)
  t139 = (v11188 + v11207)
  t140 = (v11255 * v10937)
  t141 = (v11273 + v11281)
  t142 = (v10611 ^ v12365)
  t143 = (v12367 * v12365)
  t144 = (v12378 >> 0x3c)
  t145 = (v12387 >> 0x20)
  t146 = (v12389 >> (zext<64>(extract<7:0>(v12380)) & 0x3f))
  t147 = (v12396 ^ v12374)
  t148 = (v12413 * v12365)
  t149 = (v12420 ^ v10665)
  t150 = (v12514 ^ v12510)
  t151 = (v12516 * v12510)
  t152 = (v12527 >> 0x3c)
  t153 = (v12536 >> 0x20)
  t154 = (v12538 >> (zext<64>(extract<7:0>(v12529)) & 0x3f))
  t155 = (v12552 + v12502)
  t156 = (v12545 ^ v12523)
  t157 = (v12562 * v12510)
  t158 = (v12575 ^ v12573)
  t159 = (v12577 * v12573)
  t160 = (v12588 >> 0x3c)
  t161 = (v12597 >> 0x20)
  t162 = (v12599 >> (zext<64>(extract<7:0>(v12590)) & 0x3f))
  t163 = (v12606 ^ v12584)
  t164 = (v12613 * v12573)
  t165 = (v12620 ^ v12569)
  t166 = (v12633 ^ v12631)
  t167 = (v12635 * v12631)
  t168 = (v12646 >> 0x3c)
  t169 = (v12655 >> 0x20)
  t170 = (v12657 >> (zext<64>(extract<7:0>(v12648)) & 0x3f))
  t171 = (v12671 ^ v12624)
  t172 = (v12664 ^ v12642)
  t173 = (v12680 * v12631)
  t174 = (v12687 ^ v12569)
  t175 = (v12698 ^ v12691)
  t176 = (v12700 | v12673)
  t177 = (v12716 ^ v12714)
  t178 = (v12718 * v12714)
  t179 = (v12729 >> 0x3c)
  t180 = (v12738 >> 0x20)
  t181 = (v12740 >> (zext<64>(extract<7:0>(v12731)) & 0x3f))
  t182 = (v12747 ^ v12725)
  t183 = (v12754 * v12714)
  t184 = (v12761 ^ v12569)
  t185 = (v12772 ^ v12765)
  t186 = (v12774 | v12707)
  t187 = concat(0x0, ((v12817 == 1) ? 0x1 : 0x0))
  t188 = (v12997 ^ v12995)
  t189 = (v12999 * v12995)
  t190 = (v13010 >> 0x3c)
  t191 = (v13019 >> 0x20)
  t192 = (v13021 >> (zext<64>(extract<7:0>(v13012)) & 0x3f))
  t193 = (v13028 ^ v13006)
  t194 = (v13070 * v12995)
  t195 = (v13077 ^ v12569)
  t196 = (v13125 + v13117)
  t197 = (v13200 * v13202)
  t198 = (v13212 * v13210)
  t199 = (v13218 * v13202)
  t200 = (v13229 + v13214)
  t201 = zext<?>(v13291)
  t202 = (v13296 - v13292)
  t203 = (v13339 * v13341)
  t204 = (v13376 * v13378)
  t205 = -(v13310)
  t206 = (v13597 + v12963)
  t207 = (v13742 - v13740)
  t208 = (v13759 + v13740)
  t209 = -(v13991)
  t210 = (v14169 * v14171)
  t211 = (v14270 - v14272)
  t212 = (v14282 + v14272)
  t213 = (v14323 + v12424)
  t214 = (v14325 + v14315)
  t215 = (v13081 + v13516)
  t216 = (v14388 - v14390)
  t217 = (v14400 + v14392)
  t218 = zext<?>(v14704)
  t219 = zext<?>(v14915)
  t220 = zext<?>(v14946)
  t221 = zext<?>(v14977)
  t222 = zext<?>(v15308)
  t223 = zext<?>(v15399)
  t224 = concat(v14958, v14959, v14960, v14961, v14962, v14963, v14964, v14965)
  t225 = (v15764 & v15538)
  t226 = (v15773 >> 0x25)
  t227 = (v15784 * v15782)
  t228 = extract<127:64>((zext<?>(v15784) * 0xd4ef54a000000000))
  t229 = zext<?>(v15793)
  t230 = zext<?>(v15798)
  t231 = zext<?>(v15820)
  t232 = zext<?>(v15828)
  t233 = (v15839 * v15837)
  t234 = extract<127:64>((zext<?>(v15839) * 0x8d5d40be4ea77aa5))
  t235 = zext<?>(v15846)
  t236 = (v15841 + v15791)
  t237 = zext<?>(v15863)
  t238 = zext<?>(v15872)
  t239 = zext<?>(v15882)
  t240 = zext<?>(v15885)
  t241 = zext<?>(v15893)
  t242 = zext<?>(v15902)
  t243 = zext<?>(v15907)
  t244 = zext<?>(v15915)
  t245 = zext<?>(v15924)
  t246 = zext<?>(v15933)
  t247 = zext<?>(v15942)
  t248 = (v15950 >> 0x17)
  t249 = (v15959 >> 0x16)
  t250 = zext<?>(v15968)
  t251 = concat(0x0, ((v15985 == 1) ? 0x1 : 0x0))
  t252 = concat(0x0, (((~(v16002) & ~(v16006)) == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v16010)
  t254 = zext<?>(v16021)
  t255 = zext<?>(v16026)
  t256 = zext<?>(v16034)
  t257 = zext<?>(v16043)
  t258 = zext<?>(v16052)
  t259 = (v16044 << 0x17)
  t260 = (v15943 | v16060)
  t261 = zext<?>(v16074)
  t262 = (v16082 >> 0x2e)
  t263 = zext<?>(v16091)
  t264 = (v15855 >> 0x2d)
  t265 = zext<?>(v16106)
  t266 = concat(0x0, ((v16125 == 1) ? 0x1 : 0x0))
  t267 = concat(0x0, ((v16145 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v16149)
  t269 = zext<?>(v16157)
  t270 = zext<?>(v16165)
  t271 = zext<?>(v16173)
  t272 = concat(0x0, ((v16194 == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v16198)
  t274 = concat(0x0, (((~(v16215) & ~(v16219)) == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v16223)
  t276 = zext<?>(v16231)
  t277 = zext<?>(v16243)
  t278 = zext<?>(v16252)
  t279 = zext<?>(v16261)
  t280 = (v16262 << 0x2e)
  t281 = (v16277 & v16067)
  t282 = (v16290 ^ v16288)
  t283 = (v16292 * v16288)
  t284 = (v16303 >> 0x3c)
  t285 = (v16312 >> 0x20)
  t286 = (v16314 >> (zext<64>(extract<7:0>(v16305)) & 0x3f))
  t287 = (v16286 | v16270)
  t288 = (v16321 ^ v16299)
  t289 = (v16346 * v16288)
  t290 = (v16359 ^ v16357)
  t291 = (v16361 * v16357)
  t292 = (v16372 >> 0x3c)
  t293 = (v16381 >> 0x20)
  t294 = (v16383 >> (zext<64>(extract<7:0>(v16374)) & 0x3f))
  t295 = (v16390 ^ v16368)
  t296 = (v16397 * v16357)
  t297 = (v16404 ^ v16353)
  t298 = (v16415 + v16408)
  t299 = (v16427 ^ v16425)
  t300 = (v16429 * v16425)
  t301 = (v16440 >> 0x3c)
  t302 = (v16449 >> 0x20)
  t303 = (v16451 >> (zext<64>(extract<7:0>(v16442)) & 0x3f))
  t304 = (v16458 ^ v16436)
  t305 = (v16465 * v16425)
  t306 = (v16472 ^ v16353)
  t307 = (v16485 ^ v16483)
  t308 = (v16487 * v16483)
  t309 = (v16498 >> 0x3c)
  t310 = (v16507 >> 0x20)
  t311 = (v16509 >> (zext<64>(extract<7:0>(v16500)) & 0x3f))
  t312 = (v16523 ^ v16476)
  t313 = (v16516 ^ v16494)
  t314 = (v16532 * v16483)
  t315 = (v16539 ^ v16353)
  t316 = (v16550 ^ v16543)
  t317 = (v16552 | v16525)
  t318 = concat(0x0, ((v16571 == 1) ? 0x1 : 0x0))
  t319 = (v16239 ^ v16575)
  t320 = (v16577 * v16575)
  t321 = (v16588 >> 0x3c)
  t322 = (v16597 >> 0x20)
  t323 = (v16599 >> (zext<64>(extract<7:0>(v16590)) & 0x3f))
  t324 = (v16606 ^ v16584)
  t325 = (v16613 * v16575)
  t326 = (v16620 ^ v16353)
  t327 = concat(0x0, ((v16646 == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v16705)
  t329 = (v16706 * v16417)
  t330 = (v16886 - v16713)
  t331 = (v16888 + 0x5543a)
  t332 = (v17076 + v16713)
  t333 = (v16713 + v16904)
  t334 = (v17069 - v17108)
  t335 = (v17128 ^ v17124)
  t336 = (v17130 * v17124)
  t337 = (v17141 >> 0x3c)
  t338 = (v17150 >> 0x20)
  t339 = (v17152 >> (zext<64>(extract<7:0>(v17143)) & 0x3f))
  t340 = (v17166 + v17116)
  t341 = (v17159 ^ v17137)
  t342 = (v17176 * v17124)
  t343 = (v17189 ^ v17187)
  t344 = (v17191 * v17187)
  t345 = (v17202 >> 0x3c)
  t346 = (v17211 >> 0x20)
  t347 = (v17213 >> (zext<64>(extract<7:0>(v17204)) & 0x3f))
  t348 = (v17220 ^ v17198)
  t349 = (v17227 * v17187)
  t350 = (v17234 ^ v17183)
  t351 = (v17245 ^ v17238)
  t352 = (v17269 ^ v17267)
  t353 = (v17271 * v17267)
  t354 = (v17282 >> 0x3c)
  t355 = (v17291 >> 0x20)
  t356 = (v17293 >> (zext<64>(extract<7:0>(v17284)) & 0x3f))
  t357 = (v17300 ^ v17278)
  t358 = (v17307 * v17267)
  t359 = (v17314 ^ v17183)
  t360 = (v17325 ^ v17318)
  t361 = concat(extract<63:8>(v17168), 0x1)
  t362 = zext<?>(v17366)
  t363 = concat(extract<63:8>(v17367), 0x1)
  t364 = (v17384 - v17376)
  t365 = (v17411 | v17334)
  t366 = concat(extract<63:8>(v17334), ((v17418 == 1) ? 0x1 : 0x0))
  t367 = (v17426 ^ v17422)
  t368 = (v17428 * v17422)
  t369 = (v17439 >> 0x3c)
  t370 = (v17448 >> 0x20)
  t371 = (v17450 >> (zext<64>(extract<7:0>(v17441)) & 0x3f))
  t372 = (v17457 ^ v17435)
  t373 = (v17464 * v17422)
  t374 = concat(extract<63:8>(v17334), (((v17418 == 1) ? 0x1 : 0x0) & 0x1))
  t375 = (v17471 ^ v17183)
  t376 = (v17489 ^ v17482)
  t377 = concat(0x0, ((v17496 == 1) ? 0x1 : 0x0))
  t378 = zext<?>(v17514)
  t379 = zext<?>(v17517)
  t380 = (v17540 ^ v17538)
  t381 = (v17542 * v17538)
  t382 = (v17553 >> 0x3c)
  t383 = (v17562 >> 0x20)
  t384 = (v17564 >> (zext<64>(extract<7:0>(v17555)) & 0x3f))
  t385 = (v17571 ^ v17549)
  t386 = (v17578 * v17538)
  t387 = (v17585 ^ v17183)
  t388 = (v17589 - v17376)
  t389 = (v17596 - v17407)
  t390 = (v17623 + v17615)
  t391 = (v17625 * v17525)
  t392 = concat(extract<63:8>(v17424), 0x0)
  t393 = (v17407 + v17633)
  t394 = (v17693 + v17376)
  t395 = (v17714 - v17706)
  t396 = (v18143 - v17376)
  t397 = (v18145 - v17407)
  t398 = (v18153 - v17633)
  t399 = (v18177 + v18169)
  t400 = (v16904 + v17089)
  t401 = (v18195 + v17693)
  t402 = (v18219 + v18211)
  t403 = (v18294 | v18301)
  t404 = (v18261 * v18303)
  t405 = (v18322 - v18324)
  t406 = (v18326 * v18303)
  t407 = (v18334 + v18324)
  t408 = (v18346 | v17327)
  t409 = concat(extract<63:8>(v18021), 0x0)
  t410 = (v18348 | v17247)
  t411 = concat(extract<63:8>(v18314), ((v18381 == 0) ? 0x1 : 0x0))
  t412 = concat(extract<63:8>(v18314), (((v18381 == 0) ? 0x1 : 0x0) & 0x3c))
  t413 = zext<?>(v18435)
  t414 = (v18438 * v18359)
  t415 = (v18574 + v17089)
  t416 = (v18629 | v17394)
  t417 = (v18648 * v18631)
  t418 = (v18638 - v18656)
  t419 = (v18668 + v18660)
  t420 = (v18692 + v18690)
  t421 = (v18714 + v18656)
  t422 = (v18746 + v18738)
  t423 = (v18748 + v18233)
  t424 = extract<63:56>(v2048)
  t425 = extract<55:48>(v2048)
  t426 = extract<47:40>(v2048)
  t427 = extract<39:32>(v2048)
  t428 = extract<31:24>(v2048)
  t429 = extract<23:16>(v2048)
  t430 = extract<15:8>(v2048)
  t431 = extract<63:56>(v2050)
  t432 = extract<55:48>(v2050)
  t433 = extract<47:40>(v2050)
  t434 = extract<39:32>(v2050)
  t435 = extract<31:24>(v2050)
  t436 = extract<23:16>(v2050)
  t437 = extract<15:8>(v2050)
  t438 = extract<63:56>(v2054)
  t439 = extract<55:48>(v2054)
  t440 = extract<47:40>(v2054)
  t441 = extract<39:32>(v2054)
  t442 = extract<31:24>(v2054)
  t443 = extract<23:16>(v2054)
  t444 = extract<15:8>(v2054)
  t445 = extract<63:56>(v2058)
  t446 = extract<55:48>(v2058)
  t447 = extract<47:40>(v2058)
  t448 = extract<39:32>(v2058)
  t449 = extract<31:24>(v2058)
  t450 = extract<23:16>(v2058)
  t451 = extract<15:8>(v2058)
  t452 = extract<63:56>(v2056)
  t453 = extract<55:48>(v2056)
  t454 = extract<47:40>(v2056)
  t455 = extract<39:32>(v2056)
  t456 = extract<31:24>(v2056)
  t457 = extract<23:16>(v2056)
  t458 = extract<15:8>(v2056)
  t459 = extract<63:56>(v2051)
  t460 = extract<55:48>(v2051)
  t461 = extract<47:40>(v2051)
  t462 = extract<39:32>(v2051)
  t463 = extract<31:24>(v2051)
  t464 = extract<23:16>(v2051)
  t465 = extract<15:8>(v2051)
  t466 = extract<63:56>(v2053)
  t467 = extract<55:48>(v2053)
  t468 = extract<47:40>(v2053)
  t469 = extract<39:32>(v2053)
  t470 = extract<31:24>(v2053)
  t471 = extract<23:16>(v2053)
  t472 = extract<15:8>(v2053)
  t473 = extract<63:56>(v2055)
  t474 = extract<55:48>(v2055)
  t475 = extract<47:40>(v2055)
  t476 = extract<39:32>(v2055)
  t477 = extract<31:24>(v2055)
  t478 = extract<23:16>(v2055)
  t479 = extract<15:8>(v2055)
  t480 = extract<63:56>(v2057)
  t481 = extract<55:48>(v2057)
  t482 = extract<47:40>(v2057)
  t483 = extract<39:32>(v2057)
  t484 = extract<31:24>(v2057)
  t485 = extract<23:16>(v2057)
  t486 = extract<15:8>(v2057)
  t487 = extract<63:56>(v2403)
  t488 = extract<55:48>(v2403)
  t489 = extract<47:40>(v2403)
  t490 = extract<39:32>(v2403)
  t491 = extract<31:24>(v2403)
  t492 = extract<23:16>(v2403)
  t493 = extract<15:8>(v2403)
  t494 = extract<63:56>(v2059)
  t495 = extract<55:48>(v2059)
  t496 = extract<47:40>(v2059)
  t497 = extract<39:32>(v2059)
  t498 = extract<31:24>(v2059)
  t499 = extract<23:16>(v2059)
  t500 = extract<15:8>(v2059)
  t501 = extract<63:56>(v2049)
  t502 = extract<55:48>(v2049)
  t503 = extract<47:40>(v2049)
  t504 = extract<39:32>(v2049)
  t505 = extract<31:24>(v2049)
  t506 = extract<23:16>(v2049)
  t507 = extract<15:8>(v2049)
  t508 = extract<63:56>(v3165)
  t509 = extract<55:48>(v3165)
  t510 = extract<47:40>(v3165)
  t511 = extract<39:32>(v3165)
  t512 = extract<31:24>(v3165)
  t513 = extract<23:16>(v3165)
  t514 = extract<15:8>(v3165)
  t515 = extract<31:0>(v3257)
  t516 = (v3264 & 0x1680020)
  t517 = (v3275 - v3241)
  t518 = (extract<31:0>(v3297) | v3267)
  t519 = (v3241 - v3167)
  t520 = extract<63:56>(v3339)
  t521 = extract<55:48>(v3339)
  t522 = extract<47:40>(v3339)
  t523 = extract<39:32>(v3339)
  t524 = extract<31:24>(v3339)
  t525 = extract<23:16>(v3339)
  t526 = extract<15:8>(v3339)
  t527 = extract<63:56>(v3352)
  t528 = extract<55:48>(v3352)
  t529 = extract<47:40>(v3352)
  t530 = extract<39:32>(v3352)
  t531 = extract<31:24>(v3352)
  t532 = extract<23:16>(v3352)
  t533 = extract<15:8>(v3352)
  t534 = extract<63:56>(v3378)
  t535 = extract<55:48>(v3378)
  t536 = extract<47:40>(v3378)
  t537 = extract<39:32>(v3378)
  t538 = extract<31:24>(v3378)
  t539 = extract<23:16>(v3378)
  t540 = extract<15:8>(v3378)
  t541 = extract<63:56>(v3404)
  t542 = extract<55:48>(v3404)
  t543 = extract<47:40>(v3404)
  t544 = extract<39:32>(v3404)
  t545 = extract<31:24>(v3404)
  t546 = extract<23:16>(v3404)
  t547 = extract<15:8>(v3404)
  t548 = extract<63:56>(v3417)
  t549 = extract<55:48>(v3417)
  t550 = extract<47:40>(v3417)
  t551 = extract<39:32>(v3417)
  t552 = extract<31:24>(v3417)
  t553 = extract<23:16>(v3417)
  t554 = extract<15:8>(v3417)
  t555 = extract<63:56>(v3430)
  t556 = extract<55:48>(v3430)
  t557 = extract<47:40>(v3430)
  t558 = extract<39:32>(v3430)
  t559 = extract<31:24>(v3430)
  t560 = extract<23:16>(v3430)
  t561 = extract<15:8>(v3430)
  t562 = extract<63:56>(v3443)
  t563 = extract<55:48>(v3443)
  t564 = extract<47:40>(v3443)
  t565 = extract<39:32>(v3443)
  t566 = extract<31:24>(v3443)
  t567 = extract<23:16>(v3443)
  t568 = extract<15:8>(v3443)
  t569 = extract<63:56>(v3456)
  t570 = extract<55:48>(v3456)
  t571 = extract<47:40>(v3456)
  t572 = extract<39:32>(v3456)
  t573 = extract<31:24>(v3456)
  t574 = extract<23:16>(v3456)
  t575 = extract<15:8>(v3456)
  t576 = extract<63:56>(v3469)
  t577 = extract<55:48>(v3469)
  t578 = extract<47:40>(v3469)
  t579 = extract<39:32>(v3469)
  t580 = extract<31:24>(v3469)
  t581 = extract<23:16>(v3469)
  t582 = extract<15:8>(v3469)
  t583 = extract<63:56>(v3482)
  t584 = extract<55:48>(v3482)
  t585 = extract<47:40>(v3482)
  t586 = extract<39:32>(v3482)
  t587 = extract<31:24>(v3482)
  t588 = extract<23:16>(v3482)
  t589 = extract<15:8>(v3482)
  t590 = extract<31:0>(v3250)
  t591 = (v3514 + zext<?>(v3309))
  t592 = (v3517 - v3299)
  t593 = (v3526 + 0xb40010)
  t594 = extract<63:56>(v3551)
  t595 = extract<55:48>(v3551)
  t596 = extract<47:40>(v3551)
  t597 = extract<39:32>(v3551)
  t598 = extract<31:24>(v3551)
  t599 = extract<23:16>(v3551)
  t600 = extract<15:8>(v3551)
  t601 = (extract<31:0>(v3257) & 0x18c51ec)
  t602 = (v3646 - v3639)
  t603 = (extract<31:0>(v3682) | v3659)
  t604 = (v3639 - v3234)
  t605 = (extract<31:0>(v3250) + zext<?>(v3694))
  t606 = (v3700 - v3684)
  t607 = (v3709 + 0xc628f6)
  t608 = extract<63:56>(v3734)
  t609 = extract<55:48>(v3734)
  t610 = extract<47:40>(v3734)
  t611 = extract<39:32>(v3734)
  t612 = extract<31:24>(v3734)
  t613 = extract<23:16>(v3734)
  t614 = extract<15:8>(v3734)
  t615 = extract<63:56>(v7341)
  t616 = extract<55:48>(v7341)
  t617 = extract<47:40>(v7341)
  t618 = extract<39:32>(v7341)
  t619 = extract<31:24>(v7341)
  t620 = extract<23:16>(v7341)
  t621 = extract<15:8>(v7341)
  t622 = extract<63:56>(v7053)
  t623 = extract<55:48>(v7053)
  t624 = extract<47:40>(v7053)
  t625 = extract<39:32>(v7053)
  t626 = extract<31:24>(v7053)
  t627 = extract<23:16>(v7053)
  t628 = extract<15:8>(v7053)
  t629 = extract<63:56>(v7692)
  t630 = extract<55:48>(v7692)
  t631 = extract<47:40>(v7692)
  t632 = extract<39:32>(v7692)
  t633 = extract<31:24>(v7692)
  t634 = extract<23:16>(v7692)
  t635 = extract<15:8>(v7692)
  t636 = extract<63:56>(v7096)
  t637 = extract<55:48>(v7096)
  t638 = extract<47:40>(v7096)
  t639 = extract<39:32>(v7096)
  t640 = extract<31:24>(v7096)
  t641 = extract<23:16>(v7096)
  t642 = extract<15:8>(v7096)
  t643 = extract<63:56>(v7247)
  t644 = extract<55:48>(v7247)
  t645 = extract<47:40>(v7247)
  t646 = extract<39:32>(v7247)
  t647 = extract<31:24>(v7247)
  t648 = extract<23:16>(v7247)
  t649 = extract<15:8>(v7247)
  t650 = extract<63:56>(v7796)
  t651 = extract<55:48>(v7796)
  t652 = extract<47:40>(v7796)
  t653 = extract<39:32>(v7796)
  t654 = extract<31:24>(v7796)
  t655 = extract<23:16>(v7796)
  t656 = extract<15:8>(v7796)
  t657 = extract<63:56>(v8071)
  t658 = extract<55:48>(v8071)
  t659 = extract<47:40>(v8071)
  t660 = extract<39:32>(v8071)
  t661 = extract<31:24>(v8071)
  t662 = extract<23:16>(v8071)
  t663 = extract<15:8>(v8071)
  t664 = extract<63:56>(v8106)
  t665 = extract<55:48>(v8106)
  t666 = extract<47:40>(v8106)
  t667 = extract<39:32>(v8106)
  t668 = extract<31:24>(v8106)
  t669 = extract<23:16>(v8106)
  t670 = extract<15:8>(v8106)
  t671 = extract<63:56>(v8218)
  t672 = extract<55:48>(v8218)
  t673 = extract<47:40>(v8218)
  t674 = extract<39:32>(v8218)
  t675 = extract<31:24>(v8218)
  t676 = extract<23:16>(v8218)
  t677 = extract<15:8>(v8218)
  t678 = extract<63:56>(v8280)
  t679 = extract<55:48>(v8280)
  t680 = extract<47:40>(v8280)
  t681 = extract<39:32>(v8280)
  t682 = extract<31:24>(v8280)
  t683 = extract<23:16>(v8280)
  t684 = extract<15:8>(v8280)
  t685 = extract<63:56>(v8456)
  t686 = extract<55:48>(v8456)
  t687 = extract<47:40>(v8456)
  t688 = extract<39:32>(v8456)
  t689 = extract<31:24>(v8456)
  t690 = extract<23:16>(v8456)
  t691 = extract<15:8>(v8456)
  t692 = extract<63:56>(v8651)
  t693 = extract<55:48>(v8651)
  t694 = extract<47:40>(v8651)
  t695 = extract<39:32>(v8651)
  t696 = extract<31:24>(v8651)
  t697 = extract<23:16>(v8651)
  t698 = extract<15:8>(v8651)
  t699 = extract<63:56>(v9049)
  t700 = extract<55:48>(v9049)
  t701 = extract<47:40>(v9049)
  t702 = extract<39:32>(v9049)
  t703 = extract<31:24>(v9049)
  t704 = extract<23:16>(v9049)
  t705 = extract<15:8>(v9049)
  t706 = extract<31:0>(v10273)
  t707 = (v10277 & 0x7ffffff)
  t708 = (v10288 & 0x7ffffff)
  t709 = extract<63:56>(v10273)
  t710 = extract<55:48>(v10273)
  t711 = extract<47:40>(v10273)
  t712 = extract<39:32>(v10273)
  t713 = extract<31:24>(v10273)
  t714 = extract<23:16>(v10273)
  t715 = extract<15:8>(v10273)
  t716 = extract<31:0>(v10332)
  t717 = (v10350 & 0x7ffffff)
  t718 = (0x7ffffff & v10411)
  t719 = extract<31:0>(v10460)
  t720 = (v10870 - v10877)
  t721 = (extract<31:0>(v10889) & extract<31:0>(v10817))
  t722 = extract<63:56>(v10937)
  t723 = extract<55:48>(v10937)
  t724 = extract<47:40>(v10937)
  t725 = extract<39:32>(v10937)
  t726 = extract<31:24>(v10891)
  t727 = extract<23:16>(v10891)
  t728 = extract<15:8>(v10891)
  t729 = extract<63:56>(v11714)
  t730 = extract<55:48>(v11714)
  t731 = extract<47:40>(v11714)
  t732 = extract<39:32>(v11714)
  t733 = extract<31:24>(v11714)
  t734 = extract<23:16>(v11714)
  t735 = extract<15:8>(v11714)
  t736 = extract<63:56>(v11727)
  t737 = extract<55:48>(v11727)
  t738 = extract<47:40>(v11727)
  t739 = extract<39:32>(v11727)
  t740 = extract<31:24>(v11727)
  t741 = extract<23:16>(v11727)
  t742 = extract<15:8>(v11727)
  t743 = extract<63:56>(v11753)
  t744 = extract<55:48>(v11753)
  t745 = extract<47:40>(v11753)
  t746 = extract<39:32>(v11753)
  t747 = extract<31:24>(v11753)
  t748 = extract<23:16>(v11753)
  t749 = extract<15:8>(v11753)
  t750 = extract<63:56>(v11766)
  t751 = extract<55:48>(v11766)
  t752 = extract<47:40>(v11766)
  t753 = extract<39:32>(v11766)
  t754 = extract<31:24>(v11766)
  t755 = extract<23:16>(v11766)
  t756 = extract<15:8>(v11766)
  t757 = extract<63:56>(v11779)
  t758 = extract<55:48>(v11779)
  t759 = extract<47:40>(v11779)
  t760 = extract<39:32>(v11779)
  t761 = extract<31:24>(v11779)
  t762 = extract<23:16>(v11779)
  t763 = extract<15:8>(v11779)
  t764 = extract<63:56>(v11792)
  t765 = extract<55:48>(v11792)
  t766 = extract<47:40>(v11792)
  t767 = extract<39:32>(v11792)
  t768 = extract<31:24>(v11792)
  t769 = extract<23:16>(v11792)
  t770 = extract<15:8>(v11792)
  t771 = extract<63:56>(v11805)
  t772 = extract<55:48>(v11805)
  t773 = extract<47:40>(v11805)
  t774 = extract<39:32>(v11805)
  t775 = extract<31:24>(v11805)
  t776 = extract<23:16>(v11805)
  t777 = extract<15:8>(v11805)
  t778 = extract<63:56>(v11818)
  t779 = extract<55:48>(v11818)
  t780 = extract<47:40>(v11818)
  t781 = extract<39:32>(v11818)
  t782 = extract<31:24>(v11818)
  t783 = extract<23:16>(v11818)
  t784 = extract<15:8>(v11818)
  t785 = extract<63:56>(v11831)
  t786 = extract<55:48>(v11831)
  t787 = extract<47:40>(v11831)
  t788 = extract<39:32>(v11831)
  t789 = extract<31:24>(v11831)
  t790 = extract<23:16>(v11831)
  t791 = extract<15:8>(v11831)
  t792 = extract<63:56>(v12424)
  t793 = extract<55:48>(v12424)
  t794 = extract<47:40>(v12424)
  t795 = extract<39:32>(v12424)
  t796 = extract<31:24>(v12424)
  t797 = extract<23:16>(v12424)
  t798 = extract<15:8>(v12424)
  t799 = extract<63:56>(v13081)
  t800 = extract<55:48>(v13081)
  t801 = extract<47:40>(v13081)
  t802 = extract<39:32>(v13081)
  t803 = extract<31:24>(v13081)
  t804 = extract<23:16>(v13081)
  t805 = extract<15:8>(v13081)
  t806 = extract<63:56>(v13245)
  t807 = extract<55:48>(v13245)
  t808 = extract<47:40>(v13245)
  t809 = extract<39:32>(v13245)
  t810 = extract<31:24>(v13245)
  t811 = extract<23:16>(v13245)
  t812 = extract<15:8>(v13245)
  t813 = extract<63:56>(v13272)
  t814 = extract<55:48>(v13272)
  t815 = extract<47:40>(v13272)
  t816 = extract<39:32>(v13272)
  t817 = extract<31:24>(v13272)
  t818 = extract<23:16>(v13272)
  t819 = extract<15:8>(v13272)
  t820 = (extract<31:0>(v11818) * 0x769b6b77)
  t821 = extract<63:56>(v13310)
  t822 = extract<55:48>(v13310)
  t823 = extract<47:40>(v13310)
  t824 = extract<39:32>(v13310)
  t825 = extract<31:24>(v13291)
  t826 = extract<23:16>(v13291)
  t827 = extract<15:8>(v13291)
  t828 = extract<63:56>((v13081 + v13516))
  t829 = extract<55:48>((v13081 + v13516))
  t830 = extract<47:40>((v13081 + v13516))
  t831 = extract<39:32>((v13081 + v13516))
  t832 = extract<31:24>((v13081 + v13516))
  t833 = extract<23:16>((v13081 + v13516))
  t834 = extract<15:8>((v13081 + v13516))
  t835 = extract<63:56>(v13664)
  t836 = extract<55:48>(v13664)
  t837 = extract<47:40>(v13664)
  t838 = extract<39:32>(v13664)
  t839 = extract<31:24>(v13664)
  t840 = extract<23:16>(v13664)
  t841 = extract<15:8>(v13664)
  t842 = extract<63:56>(v13763)
  t843 = extract<55:48>(v13763)
  t844 = extract<47:40>(v13763)
  t845 = extract<39:32>(v13763)
  t846 = extract<31:24>(v13763)
  t847 = extract<23:16>(v13763)
  t848 = extract<15:8>(v13763)
  t849 = extract<63:56>(v13970)
  t850 = extract<55:48>(v13970)
  t851 = extract<47:40>(v13970)
  t852 = extract<39:32>(v13970)
  t853 = extract<31:24>(v13970)
  t854 = extract<23:16>(v13970)
  t855 = extract<15:8>(v13970)
  t856 = extract<63:56>(v14021)
  t857 = extract<55:48>(v14021)
  t858 = extract<47:40>(v14021)
  t859 = extract<39:32>(v14021)
  t860 = extract<63:56>(v14286)
  t861 = extract<55:48>(v14286)
  t862 = extract<47:40>(v14286)
  t863 = extract<39:32>(v14286)
  t864 = extract<31:24>(v14286)
  t865 = extract<23:16>(v14286)
  t866 = extract<15:8>(v14286)
  t867 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v14295, v14296, v14297, v14298, v14299, v14300, v14301, v14302)
  t868 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v8115, v8116, v8117, v8118, v8119, v8120, v8121, v8122)
  t869 = concat(v14065, v14066, v14067, v14068, v14069, v14070, v14071, v14072, v14030, v14031, v14032, v14033, v14034, v14035, v14036, v14037)
  t870 = concat(v13979, v13980, v13981, v13982, v13983, v13984, v13985, v13986, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t871 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v13772, v13773, v13774, v13775, v13776, v13777, v13778, v13779)
  t872 = concat(v13688, v13689, v13690, v13691, v13692, v13693, v13694, v13695, v13677, v13678, v13679, v13680, v13681, v13682, v13683, v13684)
  t873 = extract<63:56>(v14614)
  t874 = extract<55:48>(v14614)
  t875 = extract<47:40>(v14614)
  t876 = extract<39:32>(v14614)
  t877 = extract<31:24>(v14614)
  t878 = extract<23:16>(v14614)
  t879 = extract<15:8>(v14614)
  t880 = (extract<31:0>(v15775) * 0x3c9)
  t881 = (v15793 + extract<95:64>((zext<?>(v15784) * 0xd4ef54a000000000)))
  t882 = (extract<31:0>(v15538) << 0xa)
  t883 = (v15820 - extract<31:0>(v15807))
  t884 = (extract<95:64>((zext<?>(v15839) * 0x8d5d40be4ea77aa5)) + v15828)
  t885 = ((v15846 + v15798) + zext<?>(v15857))
  t886 = (v15863 & 0x3ff)
  t887 = extract<31:0>(v15855)
  t888 = (v15882 & 0x1f5952)
  t889 = (v15885 + v15885)
  t890 = extract<31:0>((v15855 + v15880))
  t891 = (v15902 & 0x7fffff)
  t892 = -(v15893)
  t893 = (v15915 + extract<31:0>(v15855))
  t894 = (v15924 + 0x1f5952)
  t895 = (v15933 & 0x7fffff)
  t896 = (extract<31:0>(v15961) & 0x790908)
  t897 = (v15907 - 0x1f5952)
  t898 = (v15942 - v15907)
  t899 = (extract<31:0>(v15952) + extract<31:0>(v15991))
  t900 = extract<31:0>((v16011 + v16019))
  t901 = (v16021 & 0x7fffff)
  t902 = (v16021 - v15968)
  t903 = (v16034 - extract<31:0>(v16008))
  t904 = (0x7fffff & v16043)
  t905 = (v15872 << 0x12)
  t906 = (extract<31:0>(v16084) | v16074)
  t907 = (extract<31:0>(v16099) & 0x23a4)
  t908 = (v16026 - 0x3c8484)
  t909 = (v16010 & 0x7fffff)
  t910 = (extract<31:0>(v16147) & extract<31:0>(v15991))
  t911 = (v16149 | extract<31:0>(v16131))
  t912 = (v15968 | extract<31:0>(v16008))
  t913 = -(v16165)
  t914 = (v16173 & 0x7fffff)
  t915 = (extract<31:0>(v16196) & extract<31:0>(v16008))
  t916 = (v16052 - v16026)
  t917 = (extract<31:0>(v16221) | v16198)
  t918 = (v16223 | v16106)
  t919 = (v16157 + v16091)
  t920 = (v16243 - v16231)
  t921 = (v16252 + 0x11d2)
  t922 = extract<63:56>(v16328)
  t923 = extract<55:48>(v16328)
  t924 = extract<47:40>(v16328)
  t925 = extract<39:32>(v16328)
  t926 = extract<31:24>(v16328)
  t927 = extract<23:16>(v16328)
  t928 = extract<15:8>(v16328)
  t929 = (v16624 - v16631)
  t930 = (extract<31:0>(v16663) & extract<31:0>(v16573))
  t931 = extract<63:56>(v17089)
  t932 = extract<55:48>(v17089)
  t933 = extract<47:40>(v17089)
  t934 = extract<39:32>(v17089)
  t935 = extract<31:24>(v17089)
  t936 = extract<23:16>(v17089)
  t937 = extract<15:8>(v17089)
  t938 = extract<63:56>(v17247)
  t939 = extract<55:48>(v17247)
  t940 = extract<47:40>(v17247)
  t941 = extract<39:32>(v17247)
  t942 = extract<31:24>(v17247)
  t943 = extract<23:16>(v17247)
  t944 = extract<15:8>(v17247)
  t945 = extract<63:56>(v17327)
  t946 = extract<55:48>(v17327)
  t947 = extract<47:40>(v17327)
  t948 = extract<39:32>(v17327)
  t949 = extract<31:24>(v17327)
  t950 = extract<23:16>(v17327)
  t951 = extract<15:8>(v17327)
  t952 = extract<31:0>(v17364)
  t953 = extract<63:56>(v17491)
  t954 = extract<55:48>(v17491)
  t955 = extract<47:40>(v17491)
  t956 = extract<39:32>(v17491)
  t957 = extract<31:24>(v17491)
  t958 = extract<23:16>(v17491)
  t959 = extract<15:8>(v17491)
  t960 = (((v17418 == 1) ? 0x1 : 0x0) & 0x1)
  t961 = zext<?>(v17513)
  t962 = (extract<31:0>(v17511) & v17514)
  t963 = extract<63:56>(v17518)
  t964 = extract<55:48>(v17518)
  t965 = extract<47:40>(v17518)
  t966 = extract<39:32>(v17518)
  t967 = extract<31:24>(v17517)
  t968 = extract<23:16>(v17517)
  t969 = extract<15:8>(v17517)
  t970 = extract<63:56>(v17407)
  t971 = extract<55:48>(v17407)
  t972 = extract<47:40>(v17407)
  t973 = extract<39:32>(v17407)
  t974 = extract<31:24>(v17407)
  t975 = extract<23:16>(v17407)
  t976 = extract<15:8>(v17407)
  t977 = extract<63:56>(v17693)
  t978 = extract<55:48>(v17693)
  t979 = extract<47:40>(v17693)
  t980 = extract<39:32>(v17693)
  t981 = extract<31:24>(v17693)
  t982 = extract<23:16>(v17693)
  t983 = extract<15:8>(v17693)
  t984 = extract<63:56>(v17932)
  t985 = extract<55:48>(v17932)
  t986 = extract<47:40>(v17932)
  t987 = extract<39:32>(v17932)
  t988 = extract<31:24>(v17932)
  t989 = extract<23:16>(v17932)
  t990 = extract<15:8>(v17932)
  t991 = extract<63:56>(v18021)
  t992 = extract<55:48>(v18021)
  t993 = extract<47:40>(v18021)
  t994 = extract<39:32>(v18021)
  t995 = extract<31:24>(v18021)
  t996 = extract<23:16>(v18021)
  t997 = extract<15:8>(v18021)
  t998 = extract<63:56>(v18233)
  t999 = extract<55:48>(v18233)
  t1000 = extract<47:40>(v18233)
  t1001 = extract<39:32>(v18233)
  t1002 = extract<31:24>(v18233)
  t1003 = extract<23:16>(v18233)
  t1004 = extract<15:8>(v18233)
  t1005 = extract<63:56>(v18314)
  t1006 = extract<55:48>(v18314)
  t1007 = extract<47:40>(v18314)
  t1008 = extract<39:32>(v18314)
  t1009 = extract<31:24>(v18314)
  t1010 = extract<23:16>(v18314)
  t1011 = extract<15:8>(v18314)
  t1012 = extract<63:56>(v18338)
  t1013 = extract<55:48>(v18338)
  t1014 = extract<47:40>(v18338)
  t1015 = extract<39:32>(v18338)
  t1016 = extract<31:24>(v18338)
  t1017 = extract<23:16>(v18338)
  t1018 = extract<15:8>(v18338)
  t1019 = (((v18381 == 0) ? 0x1 : 0x0) & 0x3c)
  t1020 = zext<?>(v18434)
  t1021 = extract<63:56>(v18449)
  t1022 = extract<55:48>(v18449)
  t1023 = extract<47:40>(v18449)
  t1024 = extract<39:32>(v18449)
  t1025 = extract<31:24>(v18449)
  t1026 = extract<23:16>(v18449)
  t1027 = extract<15:8>(v18449)
  t1028 = extract<63:56>(v18582)
  t1029 = extract<55:48>(v18582)
  t1030 = extract<47:40>(v18582)
  t1031 = extract<39:32>(v18582)
  t1032 = extract<31:24>(v18582)
  t1033 = extract<23:16>(v18582)
  t1034 = extract<15:8>(v18582)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14131804f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a1a225: mov rbp, rsp
    rbp = v2770;

    // 0x140a1a22f: mov rbx, r12
    rbx = v2673;

    // 0x140a1a232: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140a1a23a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140a1a246: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140a1a260: mov rsi, rcx
    rsi = v2822;

    // 0x140a1a2b6: mov r9, rsi
    r9 = v2932;

    // 0x140a1a2f3: mov rsi, r9
    rsi = v3000;

    // 0x140a1a2f6: mov r10, r9
    r10 = v3000;

    // 0x140a1a303: sub rax, rcx
    rax = v3025;

    // 0x140a1a30a: imul rax, r8
    rax = v3033;

    // 0x140a1a30e: mov r9, rdx
    r9 = v2794;

    // 0x140a1a31b: add rdi, rcx
    rdi = v3060;

    // 0x140a1a371: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140a1a383: mov rax, rcx
    rax = v3165;

    // 0x140a1a386: and rax, r12
    rax = t1;

    // 0x140a1a389: add rax, rax
    rax = t2;

    // 0x140a1a38c: lea r15, [rcx + r12]
    r15 = t3;

    // 0x140a1a390: mov rdx, r15
    rdx = v3186;

    // 0x140a1a393: sub r15, rax
    r15 = t4;

    // 0x140a1a3ac: mov rsi, rcx
    rsi = v3165;

    // 0x140a1a3b3: mov r14, rcx
    r14 = v3165;

    // 0x140a1a3b6: and r14, rax
    r14 = t5;

    // 0x140a1a3b9: and rdx, rax
    rdx = t6;

    // 0x140a1a3bc: mov r8, rcx
    r8 = v3165;

    // 0x140a1a3bf: shr r8, 0x27
    r8 = t7;

    // 0x140a1a3c3: shr rsi, 0x26
    rsi = t8;

    // 0x140a1a3c7: mov ecx, esi
    rcx = t9;

    // 0x140a1a3c9: and ecx, 0x1680020
    rcx = t10;

    // 0x140a1a3cf: and r15, rax
    r15 = t11;

    // 0x140a1a3d7: seta al
    rax = t12;

    // 0x140a1a3da: or eax, ecx
    rax = t13;

    // 0x140a1a3e6: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x140a1a3f0: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x140a1a3fb: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x140a1a411: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x140a1a41c: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x140a1a427: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x140a1a435: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v2053;

    // 0x140a1a443: mov rcx, qword ptr [rbx + 0x100]
    rcx = v2055;

    // 0x140a1a451: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2057;

    // 0x140a1a45f: mov rcx, qword ptr [rbx + 0x150]
    rcx = v2403;

    // 0x140a1a46d: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x140a1a47b: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x140a1a49d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2796;

    // 0x140a1a4a5: mov ecx, r8d
    rcx = t14;

    // 0x140a1a4a8: adc ecx, 0
    rcx = t15;

    // 0x140a1a4ab: sub ecx, eax
    rcx = t16;

    // 0x140a1a4ad: add ecx, 0xb40010
    rcx = t17;

    // 0x140a1a4b3: shl rcx, 0x27
    rcx = t18;

    // 0x140a1a4b7: or rcx, r15
    rcx = t19;

    // 0x140a1a4be: mov r15, rdx
    r15 = v3499;

    // 0x140a1a4e8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3165;

    // 0x140a1a4ec: mov rax, rcx
    rax = v3600;

    // 0x140a1a4ef: and rax, r10
    rax = t20;

    // 0x140a1a4f2: add rax, rax
    rax = t21;

    // 0x140a1a4f5: add r10, rcx
    r10 = t22;

    // 0x140a1a4f8: mov rcx, r10
    rcx = v3619;

    // 0x140a1a4fb: sub r10, rax
    r10 = t23;

    // 0x140a1a508: and rcx, rax
    rcx = t24;

    // 0x140a1a50b: and r10, rax
    r10 = t25;

    // 0x140a1a50e: mov r11, qword ptr [rbp - 0x28]
    r11 = v3101;

    // 0x140a1a516: and esi, 0x18c51ec
    rsi = t26;

    // 0x140a1a521: seta al
    rax = t27;

    // 0x140a1a524: or eax, esi
    rax = t28;

    // 0x140a1a529: adc r8d, 0
    r8 = t29;

    // 0x140a1a52d: sub r8d, eax
    r8 = t30;

    // 0x140a1a530: add r8d, 0xc628f6
    r8 = t31;

    // 0x140a1a537: shl r8, 0x27
    r8 = t32;

    // 0x140a1a53b: or r8, r10
    r8 = t33;

    // 0x140a1a556: mov rax, qword ptr [rbp - 0x20]
    rax = v2844;

    // 0x140a1a57f: add rax, rdx
    rax = v3802;

    // 0x140a1a582: imul rax, qword ptr [rbp - 0x10]
    rax = v3814;

    // 0x140a1a5be: mov rax, qword ptr [rbp - 0x18]
    rax = v2932;

    // 0x140a1a5c2: imul rsi, rax
    rsi = v3853;

    // 0x140a1a5d9: mov r8, rbx
    r8 = v3501;

    // 0x140a1a5e3: sub r8, rdi
    r8 = v3920;

    // 0x140a1a5ea: mov rax, r12
    rax = v3365;

    // 0x140a1a5ed: sub rax, rdi
    rax = v3945;

    // 0x140a1a5f0: sub rax, r8
    rax = v3947;

    // 0x140a1a5f3: add r8, rdi
    r8 = v3497;

    // 0x140a1a604: mov rdi, rbx
    rdi = v3501;

    // 0x140a1a607: xor rdi, rsi
    rdi = v3975;

    // 0x140a1a60e: mov rcx, rdi
    rcx = v3986;

    // 0x140a1a615: mov r10, rdi
    r10 = v3986;

    // 0x140a1a61f: add rax, r8
    rax = v3963;

    // 0x140a1a633: mov rdi, rbx
    rdi = v3501;

    // 0x140a1a636: mov r14, rbx
    r14 = v3501;

    // 0x140a1a639: xor rdi, rsi
    rdi = v4034;

    // 0x140a1a640: mov rcx, rdi
    rcx = v4047;

    // 0x140a1a647: mov rbx, rdi
    rbx = v4047;

    // 0x140a1a6a9: mov rdi, r14
    rdi = v4038;

    // 0x140a1a6ac: xor rdi, rsi
    rdi = v4156;

    // 0x140a1a6b3: mov rcx, rdi
    rcx = v4167;

    // 0x140a1a6ba: mov rbx, rdi
    rbx = v4167;

    // 0x140a1a6fb: mov rdx, r14
    rdx = v4038;

    // 0x140a1a6fe: xor rdx, rax
    rdx = v4267;

    // 0x140a1a705: mov rcx, rdx
    rcx = v4278;

    // 0x140a1a70c: mov rsi, rdx
    rsi = v4278;

    // 0x140a1a749: mov rcx, r12
    rcx = v4102;

    // 0x140a1a750: imul rax, rbx
    rax = v4381;

    // 0x140a1a754: mov r12, qword ptr [rbp - 0x58]
    r12 = v3391;

    // 0x140a1a765: mov rsi, rdx
    rsi = v4391;

    // 0x140a1a76b: mov rdx, r11
    rdx = v4093;

    // 0x140a1a774: mov rax, qword ptr [rbp - 0xb8]
    rax = v2902;

    // 0x140a1a77b: mov r11, qword ptr [rbp - 0x28]
    r11 = v3101;

    // 0x140a1a77f: or rax, r11
    rax = v4437;

    // 0x140a1a786: add rdx, r8
    rdx = v4427;

    // 0x140a1a7ad: imul rcx, rbx
    rcx = v4488;

    // 0x140a1a7be: add r15, rdx
    r15 = v4528;

    // 0x140a1a7ce: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2844;

    // 0x140a1a7d2: mov rdx, rcx
    rdx = v4553;

    // 0x140a1a802: mov r8, qword ptr [rbp - 0x30]
    r8 = v2822;

    // 0x140a1a80a: add r14, rsi
    r14 = v4594;

    // 0x140a1a81a: mov rsi, rcx
    rsi = v4553;

    // 0x140a1a82d: mov r12, qword ptr [rbp - 0x10]
    r12 = v2964;

    // 0x140a1a831: imul r14, r12
    r14 = v4608;

    // 0x140a1a848: imul rdi, rbx
    rdi = v4637;

    // 0x140a1a84f: mov r10, qword ptr [rbp - 0x18]
    r10 = v2932;

    // 0x140a1a853: imul rdx, r10
    rdx = v4681;

    // 0x140a1a877: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2794;

    // 0x140a1a888: add r14, rsi
    r14 = v4740;

    // 0x140a1a898: mov rdx, rcx
    rdx = v4553;

    // 0x140a1a8cc: add rdx, rsi
    rdx = v4808;

    // 0x140a1a8ec: imul rsi, rbx
    rsi = v4847;

    // 0x140a1a8f0: imul rdx, r12
    rdx = v4820;

    // 0x140a1a90a: imul rcx, r10
    rcx = v4889;

    // 0x140a1a90e: mov rax, qword ptr [rbp - 0x40]
    rax = v3006;

    // 0x140a1a918: mov rsi, rax
    rsi = v4911;

    // 0x140a1a932: add rdx, rax
    rdx = v4939;

    // 0x140a1a95f: imul rsi, r12
    rsi = v4987;

    // 0x140a1a997: imul rdi, r10
    rdi = v5026;

    // 0x140a1a9ac: mov r12, qword ptr [rbp - 0x98]
    r12 = v3365;

    // 0x140a1a9b3: mov rdi, r12
    rdi = v5085;

    // 0x140a1a9bd: mov rcx, rdi
    rcx = v5096;

    // 0x140a1a9c4: mov rax, rdi
    rax = v5096;

    // 0x140a1a9d8: mov r9, r12
    r9 = v5085;

    // 0x140a1a9e2: mov rcx, r9
    rcx = v5136;

    // 0x140a1a9e9: mov rbx, r9
    rbx = v5136;

    // 0x140a1aa0b: mov r8, r12
    r8 = v5085;

    // 0x140a1aa15: mov rcx, r8
    rcx = v5198;

    // 0x140a1aa1c: mov rsi, r8
    rsi = v5198;

    // 0x140a1aa3a: mov r8, r12
    r8 = v5085;

    // 0x140a1aa44: mov rcx, r8
    rcx = v5256;

    // 0x140a1aa4b: mov r9, r8
    r9 = v5256;

    // 0x140a1aaa3: mov r9, r12
    r9 = v5085;

    // 0x140a1aaad: mov rcx, r9
    rcx = v5376;

    // 0x140a1aab4: mov rbx, r9
    rbx = v5376;

    // 0x140a1aadf: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4450;

    // 0x140a1ab23: mov r15, r13
    r15 = v2809;

    // 0x140a1ab29: mov r14, qword ptr [rbp - 0x10]
    r14 = v2964;

    // 0x140a1ab3e: sub rax, rsi
    rax = v5519;

    // 0x140a1ab41: imul rax, rcx
    rax = v5521;

    // 0x140a1ab4f: mov r9, r11
    r9 = v5437;

    // 0x140a1ab52: xor r9, r8
    r9 = v5533;

    // 0x140a1ab59: mov rcx, r9
    rcx = v5544;

    // 0x140a1ab60: mov rdi, r9
    rdi = v5544;

    // 0x140a1ab6a: add rax, rsi
    rax = v5529;

    // 0x140a1ab7e: mov r9, r11
    r9 = v5437;

    // 0x140a1ab81: xor r9, r8
    r9 = v5592;

    // 0x140a1ab88: mov rcx, r9
    rcx = v5603;

    // 0x140a1ab8f: mov rsi, r9
    rsi = v5603;

    // 0x140a1abb0: mov r10, rcx
    r10 = v5652;

    // 0x140a1abc4: mov r9, r11
    r9 = v5437;

    // 0x140a1abce: xor r9, r8
    r9 = v5672;

    // 0x140a1abd5: mov rcx, r9
    rcx = v5694;

    // 0x140a1abdc: mov rdi, r9
    rdi = v5694;

    // 0x140a1abe3: shr rdi, cl
    rdi = v5709;

    // 0x140a1abfa: mov r9, r11
    r9 = v5437;

    // 0x140a1abfd: xor r9, r8
    r9 = v5741;

    // 0x140a1ac04: mov rcx, r9
    rcx = v5752;

    // 0x140a1ac0b: mov r11, r9
    r11 = v5752;

    // 0x140a1ac22: mov rbx, rcx
    rbx = v5783;

    // 0x140a1ac43: mov r9, rcx
    r9 = v5823;

    // 0x140a1ac4d: mov rcx, r14
    rcx = v5499;

    // 0x140a1ac7c: mov r14, qword ptr [rbp - 0x18]
    r14 = v2932;

    // 0x140a1ac83: lea r8, [rax + rdi]
    r8 = v5573;

    // 0x140a1ac8b: mov rsi, r8
    rsi = v5909;

    // 0x140a1aca5: imul r13, rcx
    r13 = v5934;

    // 0x140a1aca9: mov rcx, rbx
    rcx = v5790;

    // 0x140a1acb9: mov rbx, r8
    rbx = v5982;

    // 0x140a1acca: mov r9, qword ptr [rbp - 0x80]
    r9 = v2796;

    // 0x140a1acce: xor r9, r8
    r9 = v5993;

    // 0x140a1acd5: mov rcx, r9
    rcx = v6004;

    // 0x140a1acdc: mov r11, r9
    r11 = v6004;

    // 0x140a1ace6: mov rcx, r14
    rcx = v5986;

    // 0x140a1ad01: mov rcx, r11
    rcx = v6071;

    // 0x140a1ad07: sub rcx, rdi
    rcx = v6091;

    // 0x140a1ad1a: imul r14, rbx
    r14 = v6117;

    // 0x140a1ad1e: mov rdi, rsi
    rdi = v5924;

    // 0x140a1ad31: mov r12, qword ptr [rbp - 0x40]
    r12 = v5456;

    // 0x140a1ad35: mov r9, r12
    r9 = v6149;

    // 0x140a1ad38: xor r9, r8
    r9 = v6147;

    // 0x140a1ad3f: mov rcx, r9
    rcx = v6160;

    // 0x140a1ad46: mov rbx, r9
    rbx = v6160;

    // 0x140a1ad6e: mov r8, r12
    r8 = v6149;

    // 0x140a1ad71: xor r8, rdi
    r8 = v6210;

    // 0x140a1ad78: mov rcx, r8
    rcx = v6221;

    // 0x140a1ad7f: mov r9, r8
    r9 = v6221;

    // 0x140a1adaa: mov r9, r12
    r9 = v6149;

    // 0x140a1adad: xor r9, r8
    r9 = v6277;

    // 0x140a1adb4: mov rcx, r9
    rcx = v6288;

    // 0x140a1adbb: mov r11, r9
    r11 = v6288;

    // 0x140a1addf: mov rax, qword ptr [rbp - 0x28]
    rax = v3101;

    // 0x140a1ae03: mov r9, r12
    r9 = v6149;

    // 0x140a1ae06: xor r9, r8
    r9 = v6381;

    // 0x140a1ae0d: mov rcx, r9
    rcx = v6392;

    // 0x140a1ae14: mov r11, r9
    r11 = v6392;

    // 0x140a1ae28: mov r15, qword ptr [rbp - 0x60]
    r15 = v5064;

    // 0x140a1ae65: mov r9, r12
    r9 = v6149;

    // 0x140a1ae68: mov rdi, r12
    rdi = v6149;

    // 0x140a1ae6b: xor rdi, rdx
    rdi = v6484;

    // 0x140a1ae72: mov rcx, rdi
    rcx = v6497;

    // 0x140a1ae79: mov rax, rdi
    rax = v6497;

    // 0x140a1ae97: sub rsi, r10
    rsi = v6563;

    // 0x140a1aeaa: mov r12, qword ptr [rbp - 0x38]
    r12 = v5909;

    // 0x140a1aebb: add r12, r10
    r12 = v6615;

    // 0x140a1aec6: add r12, rcx
    r12 = v6623;

    // 0x140a1aed7: mov r13, r9
    r13 = v6486;

    // 0x140a1aeda: mov rax, r9
    rax = v6486;

    // 0x140a1aee0: add rax, rax
    rax = v6671;

    // 0x140a1aee3: add rsi, r9
    rsi = v6665;

    // 0x140a1aee6: mov rcx, rsi
    rcx = v6686;

    // 0x140a1aee9: sub rsi, rax
    rsi = v6686;

    // 0x140a1aef6: mov rdx, r9
    rdx = v6486;

    // 0x140a1af02: mov r9, qword ptr [rbp - 0x108]
    r9 = v3339;

    // 0x140a1af09: mov r11, r9
    r11 = v6729;

    // 0x140a1af0c: mov r10, qword ptr [rbp - 0x98]
    r10 = v3365;

    // 0x140a1af13: sub r11, r10
    r11 = t34;

    // 0x140a1af16: mov rax, qword ptr [rbp - 0xb0]
    rax = v5473;

    // 0x140a1af21: add r10, rax
    r10 = v6733;

    // 0x140a1af24: mov rdi, r13
    rdi = v6667;

    // 0x140a1af2b: mov r8, r13
    r8 = v6667;

    // 0x140a1af66: imul rdx, r9
    rdx = t35;

    // 0x140a1af6a: mov r12, qword ptr [rbp - 0x20]
    r12 = v5501;

    // 0x140a1af6e: imul rsi, r12
    rsi = v6853;

    // 0x140a1af72: mov r9, qword ptr [rbp - 0x90]
    r9 = v2809;

    // 0x140a1af82: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5437;

    // 0x140a1af8c: sub rdx, r10
    rdx = t36;

    // 0x140a1af96: sub rdx, rsi
    rdx = t37;

    // 0x140a1af99: mov r8, rdx
    r8 = v6919;

    // 0x140a1af9c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5852;

    // 0x140a1afa7: sub rdi, r8
    rdi = v6935;

    // 0x140a1afaa: mov r14, qword ptr [rbp - 0x78]
    r14 = v5942;

    // 0x140a1afae: imul rdi, r14
    rdi = v6943;

    // 0x140a1afb2: lea r10, [r8 + rdi]
    r10 = v6953;

    // 0x140a1afb9: sub rdx, r10
    rdx = t38;

    // 0x140a1afbc: add rsi, rax
    rsi = v6869;

    // 0x140a1afbf: sub r11, rsi
    r11 = t39;

    // 0x140a1afc2: sub r11, r8
    r11 = v6983;

    // 0x140a1afc5: sub r11, rdi
    r11 = t40;

    // 0x140a1afc8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6042;

    // 0x140a1afcc: imul rdx, rdi
    rdx = v6967;

    // 0x140a1afd0: add rcx, rdx
    rcx = v7009;

    // 0x140a1afd3: sub r11, rdx
    r11 = t41;

    // 0x140a1afd6: or r15, qword ptr [rbp - 0x18]
    r15 = v6355;

    // 0x140a1afde: mov rdx, r15
    rdx = v7029;

    // 0x140a1afe5: add r11, rcx
    r11 = v7013;

    // 0x140a1aff2: mov r8, r9
    r8 = v6873;

    // 0x140a1aff8: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3378;

    // 0x140a1afff: sub rax, rcx
    rax = t42;

    // 0x140a1b00c: add r15, rax
    r15 = t43;

    // 0x140a1b013: add r15, rcx
    r15 = v7072;

    // 0x140a1b020: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3165;

    // 0x140a1b024: imul rax, rsi
    rax = t44;

    // 0x140a1b032: mov rdx, rsi
    rdx = v7106;

    // 0x140a1b035: imul rdx, rcx
    rdx = t45;

    // 0x140a1b03c: imul rcx, rsi
    rcx = t46;

    // 0x140a1b040: lea rsi, [rdx + r13]
    rsi = v7116;

    // 0x140a1b044: imul rsi, r12
    rsi = v7131;

    // 0x140a1b048: sub rcx, rsi
    rcx = t47;

    // 0x140a1b04b: mov r10, rdi
    r10 = v7007;

    // 0x140a1b04e: mov r9, rdi
    r9 = v7007;

    // 0x140a1b058: mov rdi, r10
    rdi = v7149;

    // 0x140a1b05b: or rdi, rbx
    rdi = v7167;

    // 0x140a1b05e: imul rdi, rcx
    rdi = v7137;

    // 0x140a1b06f: mov rbx, r8
    rbx = v7063;

    // 0x140a1b072: add rcx, rdx
    rcx = t48;

    // 0x140a1b075: add rax, rsi
    rax = t49;

    // 0x140a1b078: sub rcx, rsi
    rcx = t50;

    // 0x140a1b07b: add rax, rdi
    rax = t51;

    // 0x140a1b07e: sub rcx, rdi
    rcx = t52;

    // 0x140a1b08b: add r10, rcx
    r10 = t53;

    // 0x140a1b08e: mov r8, qword ptr [rbp - 0x28]
    r8 = v7029;

    // 0x140a1b096: add r10, rax
    r10 = v7215;

    // 0x140a1b099: mov rax, qword ptr [rbp - 0x30]
    rax = v2822;

    // 0x140a1b0a2: mov rcx, rax
    rcx = v7264;

    // 0x140a1b0aa: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4245;

    // 0x140a1b0b1: or rdi, qword ptr [rbp - 0x100]
    rdi = v4136;

    // 0x140a1b0bc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3352;

    // 0x140a1b0c3: sub rsi, r13
    rsi = v7295;

    // 0x140a1b0ce: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2902;

    // 0x140a1b0d5: or r12, rdx
    r12 = v7314;

    // 0x140a1b0d8: or r12, r9
    r12 = v7147;

    // 0x140a1b0db: or r12, r8
    r12 = v7323;

    // 0x140a1b0de: imul rsi, r12
    rsi = v7297;

    // 0x140a1b0e2: add rsi, r13
    rsi = v7337;

    // 0x140a1b0ec: or rdi, qword ptr [rbp - 0xe8]
    rdi = v4341;

    // 0x140a1b0f6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5823;

    // 0x140a1b11a: or rcx, r8
    rcx = v7241;

    // 0x140a1b135: add r9, rax
    r9 = v7425;

    // 0x140a1b146: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5437;

    // 0x140a1b153: mov rdx, r8
    rdx = v7441;

    // 0x140a1b19a: or r8, rbx
    r8 = v7557;

    // 0x140a1b1cf: mov rax, qword ptr [rbp - 0x38]
    rax = v6646;

    // 0x140a1b1df: mov rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x140a1b1ed: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7341;

    // 0x140a1b20a: mov r9, rax
    r9 = v7668;

    // 0x140a1b22b: or rcx, rax
    rcx = v7768;

    // 0x140a1b22e: mov rax, qword ptr [rbp - 0x130]
    rax = v3404;

    // 0x140a1b235: sub rax, rcx
    rax = v7782;

    // 0x140a1b238: imul rax, r12
    rax = v7784;

    // 0x140a1b23c: add rax, rcx
    rax = v7792;

    // 0x140a1b254: mov r10, qword ptr [rbp - 0x80]
    r10 = v2796;

    // 0x140a1b25c: mov rax, qword ptr [rbp - 0x10]
    rax = v5852;

    // 0x140a1b260: or rax, qword ptr [rbp - 0x20]
    rax = v5501;

    // 0x140a1b264: mov rcx, rax
    rcx = v7827;

    // 0x140a1b275: mov rdx, rcx
    rdx = v7836;

    // 0x140a1b27c: add rdx, rdi
    rdx = v7821;

    // 0x140a1b28d: mov r11, qword ptr [rbp - 0x90]
    r11 = v2809;

    // 0x140a1b2b0: add rdi, rcx
    rdi = v7856;

    // 0x140a1b2b3: add rsi, rdi
    rsi = v7873;

    // 0x140a1b2b6: imul rsi, qword ptr [rbp - 0x78]
    rsi = v7899;

    // 0x140a1b2be: add rcx, r10
    rcx = v7911;

    // 0x140a1b2cb: imul r8, qword ptr [rbp - 0x128]
    r8 = t54;

    // 0x140a1b2d3: add r8, rdi
    r8 = v7929;

    // 0x140a1b2d6: sub r8, rsi
    r8 = t55;

    // 0x140a1b2d9: add rsi, rdx
    rsi = v7907;

    // 0x140a1b2dc: mov r10, qword ptr [rbp - 0x48]
    r10 = v6042;

    // 0x140a1b2e0: mov rdx, r10
    rdx = v7957;

    // 0x140a1b2e3: imul rdx, rcx
    rdx = v7919;

    // 0x140a1b2e7: sub r8, rdx
    r8 = t56;

    // 0x140a1b2f0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6355;

    // 0x140a1b2f8: sub rcx, r8
    rcx = v7973;

    // 0x140a1b2fb: add rsi, r8
    rsi = v7991;

    // 0x140a1b2fe: mov r15, qword ptr [rbp - 0x60]
    r15 = v6477;

    // 0x140a1b306: add rsi, rcx
    rsi = v8013;

    // 0x140a1b31d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3417;

    // 0x140a1b324: sub rcx, rsi
    rcx = t57;

    // 0x140a1b331: add rdx, rcx
    rdx = t58;

    // 0x140a1b334: mov r13, qword ptr [rbp - 0x28]
    r13 = v7029;

    // 0x140a1b33c: add rdx, rsi
    rdx = v8045;

    // 0x140a1b346: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5456;

    // 0x140a1b34a: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3430;

    // 0x140a1b351: sub rcx, rdx
    rcx = t59;

    // 0x140a1b358: add rcx, rdx
    rcx = v8092;

    // 0x140a1b374: mov r8, qword ptr [rbp - 0x150]
    r8 = v3443;

    // 0x140a1b37b: imul rsi, r8
    rsi = t60;

    // 0x140a1b37f: imul rax, r8
    rax = v8136;

    // 0x140a1b38d: mov rcx, rax
    rcx = v8142;

    // 0x140a1b390: imul rcx, rdi
    rcx = t61;

    // 0x140a1b394: add rcx, rsi
    rcx = t62;

    // 0x140a1b397: imul rax, rdx
    rax = t63;

    // 0x140a1b3a5: mov rsi, r8
    rsi = v8136;

    // 0x140a1b3a8: imul rdx, r8
    rdx = t64;

    // 0x140a1b3ac: imul rsi, rdi
    rsi = t65;

    // 0x140a1b3b0: add rdx, rax
    rdx = t66;

    // 0x140a1b3b3: add rsi, rax
    rsi = t67;

    // 0x140a1b3ba: add rcx, rdx
    rcx = v8154;

    // 0x140a1b3bd: sub rsi, rdx
    rsi = v8186;

    // 0x140a1b3c4: add rsi, rcx
    rsi = v8198;

    // 0x140a1b3db: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3456;

    // 0x140a1b3e2: sub rdx, rax
    rdx = t68;

    // 0x140a1b3ef: add rcx, rdx
    rcx = t69;

    // 0x140a1b3f2: imul rcx, r12
    rcx = v8258;

    // 0x140a1b403: add rdx, rcx
    rdx = t70;

    // 0x140a1b41a: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3469;

    // 0x140a1b421: sub rax, rdi
    rax = t71;

    // 0x140a1b42e: add rdx, rax
    rdx = t72;

    // 0x140a1b431: mov r8, qword ptr [rbp - 0x10]
    r8 = v5852;

    // 0x140a1b435: mov rax, r8
    rax = v8328;

    // 0x140a1b458: add rax, rdi
    rax = v8308;

    // 0x140a1b45b: add rdx, rcx
    rdx = v8320;

    // 0x140a1b45e: mov r11, qword ptr [rbp - 0x78]
    r11 = v5942;

    // 0x140a1b462: imul rdx, r11
    rdx = v8356;

    // 0x140a1b466: add rax, rdx
    rax = t73;

    // 0x140a1b469: sub rcx, rdx
    rcx = t74;

    // 0x140a1b46c: imul rsi, rdi
    rsi = t75;

    // 0x140a1b470: add rsi, rcx
    rsi = t76;

    // 0x140a1b473: imul rsi, r10
    rsi = v8390;

    // 0x140a1b477: add rax, rsi
    rax = t77;

    // 0x140a1b47a: sub rcx, rsi
    rcx = t78;

    // 0x140a1b487: imul rdx, rdi
    rdx = t79;

    // 0x140a1b48b: add rdx, rcx
    rdx = t80;

    // 0x140a1b492: add rax, rcx
    rax = v8402;

    // 0x140a1b495: sub rdx, rcx
    rdx = v8424;

    // 0x140a1b49c: add rdx, rax
    rdx = v8436;

    // 0x140a1b49f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3497;

    // 0x140a1b4bb: or rsi, rax
    rsi = v8475;

    // 0x140a1b4d1: mov rax, qword ptr [rbp - 0x40]
    rax = v5456;

    // 0x140a1b4d5: sub rsi, rax
    rsi = v8496;

    // 0x140a1b4d8: add rsi, rcx
    rsi = v8531;

    // 0x140a1b4db: mov r12, qword ptr [rbp - 0x20]
    r12 = v5501;

    // 0x140a1b4e3: add rsi, rax
    rsi = v8538;

    // 0x140a1b4e6: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3482;

    // 0x140a1b4ed: sub rcx, rsi
    rcx = v8570;

    // 0x140a1b4f0: mov rax, rcx
    rax = v8572;

    // 0x140a1b4f7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5441;

    // 0x140a1b4fe: sub rdx, rsi
    rdx = v8586;

    // 0x140a1b501: sub rdx, rax
    rdx = v8588;

    // 0x140a1b508: or r13, r10
    r13 = v7957;

    // 0x140a1b50b: sub rcx, rax
    rcx = v8572;

    // 0x140a1b50e: sub rcx, rdx
    rcx = v8615;

    // 0x140a1b511: imul rcx, r13
    rcx = v8623;

    // 0x140a1b515: add rax, rsi
    rax = v8562;

    // 0x140a1b518: add rax, rdx
    rax = v8604;

    // 0x140a1b51b: add rax, rcx
    rax = v8631;

    // 0x140a1b52f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5321;

    // 0x140a1b53d: add rax, rcx
    rax = v8672;

    // 0x140a1b540: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6071;

    // 0x140a1b554: imul rcx, r10
    rcx = v8706;

    // 0x140a1b56c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6537;

    // 0x140a1b576: sub rdx, rsi
    rdx = v8750;

    // 0x140a1b579: mov rdi, rdx
    rdi = v8758;

    // 0x140a1b593: add rax, rsi
    rax = v8786;

    // 0x140a1b5a7: add rcx, rdx
    rcx = v8804;

    // 0x140a1b5b1: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5473;

    // 0x140a1b5b8: mov rax, rdi
    rax = v8835;

    // 0x140a1b5d3: add rdx, rdi
    rdx = v8845;

    // 0x140a1b5d6: imul rdx, r12
    rdx = v8847;

    // 0x140a1b5ef: sub rdi, rsi
    rdi = v8861;

    // 0x140a1b5ff: imul r8, r11
    r8 = v8885;

    // 0x140a1b60d: imul rcx, r10
    rcx = v8909;

    // 0x140a1b61b: sub rdi, r14
    rdi = v8921;

    // 0x140a1b61e: mov r10, rdi
    r10 = v8941;

    // 0x140a1b632: add rax, qword ptr [rbp - 0x58]
    rax = v3391;

    // 0x140a1b639: add rax, rsi
    rax = v8973;

    // 0x140a1b642: add rax, r14
    rax = v8997;

    // 0x140a1b645: add rax, rdi
    rax = v9005;

    // 0x140a1b659: mov r12, r9
    r12 = v7738;

    // 0x140a1b663: pop rbp
    rbp = v2057;

    // 0x141475d67: mov rbp, rsp
    rbp = v9054;

    // 0x141475d71: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v7435;

    // 0x141475d79: mov r9, qword ptr [r12 + 0x198]
    r9 = v8816;

    // 0x141475da0: mov r14, r15
    r14 = v9082;

    // 0x141475db0: mov rdi, r15
    rdi = v9082;

    // 0x141475dca: mov rdi, rcx
    rdi = v9162;

    // 0x141475ddf: mov r13, rcx
    r13 = v9188;

    // 0x141475df5: mov r10, rdi
    r10 = v9169;

    // 0x141475e0d: mov r11, rcx
    r11 = v9240;

    // 0x141475e3d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v8017;

    // 0x141475e4d: mov rcx, rsi
    rcx = v9304;

    // 0x141475e62: mov rax, rcx
    rax = v9332;

    // 0x141475e68: mov rbx, rax
    rbx = v9343;

    // 0x141475e7d: sub rcx, r11
    rcx = v9364;

    // 0x141475e95: mov r8, r9
    r8 = v9078;

    // 0x141475eb2: add rax, rbx
    rax = v9348;

    // 0x141475ec4: add rsi, rsi
    rsi = v9440;

    // 0x141475ed1: lea r11, [rax + rdi]
    r11 = v9455;

    // 0x141475ed5: mov r10, r11
    r10 = v9457;

    // 0x141475ed8: sub r11, rsi
    r11 = v9457;

    // 0x141475edb: mov rsi, rax
    rsi = v9422;

    // 0x141475f1f: mov rax, rdx
    rax = v9569;

    // 0x141475f43: add rax, rdx
    rax = v9617;

    // 0x141475f4a: mov r9, r15
    r9 = v9082;

    // 0x141475f64: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9119;

    // 0x141475f7f: mov rax, r15
    rax = v9698;

    // 0x141475faa: mov rax, r15
    rax = v9698;

    // 0x141475fda: mov rcx, r15
    rcx = v9698;

    // 0x14147600d: mov rcx, r15
    rcx = v9698;

    // 0x14147602d: mov rdi, rsi
    rdi = v9661;

    // 0x141476041: mov rax, r15
    rax = v9698;

    // 0x141476062: mov rsi, rdx
    rsi = v9644;

    // 0x14147607b: mov rcx, r15
    rcx = v9698;

    // 0x141476085: mov rdx, r13
    rdx = v9190;

    // 0x1414760a2: mov r14, rdi
    r14 = v9979;

    // 0x1414760c3: mov r9, r8
    r9 = v9404;

    // 0x1414760e8: mov rax, r15
    rax = v9698;

    // 0x1414760f9: mov rdi, qword ptr [r12 + 0x150]
    rdi = v8280;

    // 0x141476107: mov edx, edi
    rdx = t81;

    // 0x141476109: and edx, r8d
    rdx = t82;

    // 0x14147610c: mov ecx, edi
    rcx = t83;

    // 0x14147610e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9304;

    // 0x141476112: sub ecx, esi
    rcx = t83;

    // 0x14147611a: and ecx, r8d
    rcx = t84;

    // 0x14147611d: mov rax, rdi
    rax = v10273;

    // 0x141476127: shr rax, 0x1b
    rax = t85;

    // 0x141476132: mov r12d, eax
    r12 = t86;

    // 0x141476135: and r12d, r8d
    r12 = t87;

    // 0x141476138: mov r10, rsi
    r10 = v10291;

    // 0x141476157: sub eax, r10d
    rax = t88;

    // 0x14147615a: add eax, r15d
    rax = t88;

    // 0x14147615d: and r8d, eax
    r8 = t89;

    // 0x141476160: shl rax, 0x1b
    rax = t90;

    // 0x141476164: or rcx, rax
    rcx = t91;

    // 0x14147616c: shr rdi, 0x36
    rdi = t92;

    // 0x1414761b1: add r8d, edi
    r8 = t93;

    // 0x1414761b4: sub r8d, r10d
    r8 = t93;

    // 0x1414761c1: and r10, rcx
    r10 = t94;

    // 0x1414761c4: shl r8, 0x36
    r8 = t95;

    // 0x1414761c8: or r10, r8
    r10 = t96;

    // 0x1414761d5: mov rdx, r10
    rdx = v10611;

    // 0x1414761d8: xor rdx, rax
    rdx = t97;

    // 0x1414761db: imul rdx, rax
    rdx = t98;

    // 0x1414761df: mov rcx, rdx
    rcx = v10629;

    // 0x1414761e2: shr rcx, 0x3c
    rcx = t99;

    // 0x1414761e6: mov r12, rdx
    r12 = v10629;

    // 0x1414761e9: shr r12, 0x20
    r12 = t100;

    // 0x1414761ed: shr r12, cl
    r12 = t101;

    // 0x1414761f0: xor r12, rdx
    r12 = t102;

    // 0x1414761f3: imul r12, rax
    r12 = t103;

    // 0x141476201: mov rdx, r10
    rdx = v10611;

    // 0x141476204: xor rdx, rax
    rdx = t104;

    // 0x141476207: imul rdx, rax
    rdx = t105;

    // 0x14147620b: mov rcx, rdx
    rcx = v10680;

    // 0x14147620e: shr rcx, 0x3c
    rcx = t106;

    // 0x141476212: mov rsi, rdx
    rsi = v10680;

    // 0x141476215: shr rsi, 0x20
    rsi = t107;

    // 0x141476219: shr rsi, cl
    rsi = t108;

    // 0x14147621c: xor rsi, rdx
    rsi = t109;

    // 0x14147621f: imul rsi, rax
    rsi = t110;

    // 0x141476223: xor rsi, r12
    rsi = t111;

    // 0x141476230: xor rdx, rsi
    rdx = t112;

    // 0x14147623d: mov rsi, r10
    rsi = v10611;

    // 0x141476240: xor rsi, rax
    rsi = t113;

    // 0x141476243: imul rsi, rax
    rsi = t114;

    // 0x141476247: mov rcx, rsi
    rcx = v10747;

    // 0x14147624a: shr rcx, 0x3c
    rcx = t115;

    // 0x14147624e: mov rdi, rsi
    rdi = v10747;

    // 0x141476251: shr rdi, 0x20
    rdi = t116;

    // 0x141476255: shr rdi, cl
    rdi = t117;

    // 0x141476258: xor rdi, rsi
    rdi = t118;

    // 0x14147625b: imul rdi, rax
    rdi = t119;

    // 0x14147625f: xor rdi, r12
    rdi = t120;

    // 0x14147626c: xor rcx, rdi
    rcx = t121;

    // 0x141476271: or rcx, rdx
    rcx = t122;

    // 0x141476274: sete al
    rax = t123;

    // 0x141476281: mov rsi, r10
    rsi = v10611;

    // 0x141476284: xor rsi, rdx
    rsi = t124;

    // 0x141476287: imul rsi, rdx
    rsi = t125;

    // 0x14147628b: mov rcx, rsi
    rcx = v10830;

    // 0x14147628e: shr rcx, 0x3c
    rcx = t126;

    // 0x141476292: mov rdi, rsi
    rdi = v10830;

    // 0x141476295: shr rdi, 0x20
    rdi = t127;

    // 0x141476299: shr rdi, cl
    rdi = t128;

    // 0x14147629c: xor rdi, rsi
    rdi = t129;

    // 0x14147629f: imul rdi, rdx
    rdi = t130;

    // 0x1414762a3: xor rdi, r12
    rdi = t131;

    // 0x1414762b8: sete cl
    rcx = t132;

    // 0x1414762bb: and ecx, eax
    rcx = t133;

    // 0x1414762bd: mov rdx, rcx
    rdx = v10892;

    // 0x1414762c0: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v9076;

    // 0x1414762c7: mov rcx, rdi
    rcx = v10901;

    // 0x1414762e4: imul r13, rdx
    r13 = t134;

    // 0x1414762e8: mov r15, rdx
    r15 = v10899;

    // 0x1414762eb: add rax, r13
    rax = t135;

    // 0x1414762ee: mov r8, rax
    r8 = v10939;

    // 0x1414762fe: mov r11, qword ptr [rbp - 8]
    r11 = v10211;

    // 0x141476302: mov rdx, r11
    rdx = v10958;

    // 0x141476325: imul rsi, r15
    rsi = t136;

    // 0x141476329: add rdx, rsi
    rdx = t137;

    // 0x14147632c: mov r13, rdx
    r13 = v11002;

    // 0x141476334: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v9640;

    // 0x14147634b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9306;

    // 0x141476365: mov r8, rsi
    r8 = v11033;

    // 0x141476383: mov rdx, r11
    rdx = v10958;

    // 0x141476396: mov rdx, rbx
    rdx = v10905;

    // 0x1414763b2: sub rax, rdx
    rax = v11170;

    // 0x1414763c6: imul rsi, r15
    rsi = t138;

    // 0x1414763ca: add rdx, rsi
    rdx = t139;

    // 0x1414763cd: mov rbx, rdx
    rbx = v11211;

    // 0x1414763da: mov rsi, r9
    rsi = v10207;

    // 0x1414763e7: mov rdi, r11
    rdi = v10958;

    // 0x14147640a: imul rdx, r15
    rdx = t140;

    // 0x14147640e: add rcx, rdx
    rcx = t141;

    // 0x141476411: mov r15, rcx
    r15 = v11285;

    // 0x14147641e: mov r13, qword ptr [rbp - 0x80]
    r13 = v9304;

    // 0x141476422: mov rdx, r13
    rdx = v11297;

    // 0x141476425: xor rdx, rax
    rdx = v11295;

    // 0x14147642c: mov rcx, rdx
    rcx = v11308;

    // 0x141476433: mov r9, rdx
    r9 = v11308;

    // 0x14147644a: mov r14, qword ptr [rbp - 0xf0]
    r14 = v9039;

    // 0x141476451: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2390;

    // 0x141476487: mov rsi, r13
    rsi = v11297;

    // 0x14147648a: xor rsi, rax
    rsi = v11401;

    // 0x141476491: mov rcx, rsi
    rcx = v11412;

    // 0x141476498: mov rdx, rsi
    rdx = v11412;

    // 0x1414764b6: mov r11, r13
    r11 = v11297;

    // 0x1414764b9: xor r11, rdi
    r11 = v11459;

    // 0x1414764c0: mov rcx, r11
    rcx = v11470;

    // 0x1414764c7: mov rax, r11
    rax = v11470;

    // 0x1414764f2: mov r9, r13
    r9 = v11297;

    // 0x1414764f5: xor r9, rdi
    r9 = v11527;

    // 0x1414764fc: mov rcx, r9
    rcx = v11538;

    // 0x141476503: mov r11, r9
    r11 = v11538;

    // 0x141476559: mov rdi, r13
    rdi = v11297;

    // 0x14147655c: xor rdi, rax
    rdi = v11649;

    // 0x141476563: mov rcx, rdi
    rcx = v11660;

    // 0x14147656a: mov r9, rdi
    r9 = v11660;

    // 0x141476574: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9169;

    // 0x141476578: mov r8, qword ptr [rbp - 0x68]
    r8 = v9240;

    // 0x14147657c: add rcx, r8
    rcx = v11689;

    // 0x14147657f: mov r15, qword ptr [r14]
    r15 = v7655;

    // 0x141476586: mov r8, qword ptr [r14 + 8]
    r8 = v7053;

    // 0x141476591: mov r15, qword ptr [r14 + 0x30]
    r15 = v7692;

    // 0x1414765a4: mov r15, qword ptr [r14 + 0x50]
    r15 = v7096;

    // 0x1414765af: mov r8, qword ptr [r14 + 0x88]
    r8 = v7247;

    // 0x1414765ba: mov r15, qword ptr [r14 + 0xe8]
    r15 = v7796;

    // 0x1414765c8: mov r15, qword ptr [r14 + 0xf8]
    r15 = v8071;

    // 0x1414765d6: mov r8, qword ptr [r14 + 0x120]
    r8 = v8218;

    // 0x1414765e4: mov r15, qword ptr [r14 + 0x158]
    r15 = v8456;

    // 0x1414765ef: mov r15, qword ptr [r14 + 0x170]
    r15 = v8651;

    // 0x1414765fd: mov r8, qword ptr [rbp - 0x38]
    r8 = v9380;

    // 0x141476601: mov r11, qword ptr [rbp - 0x60]
    r11 = v9621;

    // 0x141476635: mov rbx, r13
    rbx = v11297;

    // 0x141476638: mov rsi, r13
    rsi = v11297;

    // 0x14147663b: xor rsi, rdi
    rsi = v11907;

    // 0x141476642: mov rcx, rsi
    rcx = v11920;

    // 0x141476649: mov rax, rsi
    rax = v11920;

    // 0x141476660: mov r11, r13
    r11 = v11297;

    // 0x141476663: xor r11, r9
    r11 = v11956;

    // 0x14147666a: mov rcx, r11
    rcx = v11967;

    // 0x141476671: mov rsi, r11
    rsi = v11967;

    // 0x141476693: mov r9, r13
    r9 = v11297;

    // 0x141476696: xor r9, rdi
    r9 = v12018;

    // 0x14147669d: mov rcx, r9
    rcx = v12029;

    // 0x1414766a4: mov r11, r9
    r11 = v12029;

    // 0x1414766d2: mov r14, qword ptr [rbp - 0xe8]
    r14 = v10207;

    // 0x1414766dc: mov r15, qword ptr [rbp - 0x10]
    r15 = v9190;

    // 0x1414766f1: sub r13, rdx
    r13 = v12118;

    // 0x141476710: mov r9, rbx
    r9 = v11909;

    // 0x141476713: xor r9, rdi
    r9 = v12149;

    // 0x14147671a: mov rcx, r9
    rcx = v12160;

    // 0x141476721: mov r11, r9
    r11 = v12160;

    // 0x14147674b: mov r8, rdi
    r8 = v12231;

    // 0x141476758: mov r11, rbx
    r11 = v11909;

    // 0x14147675b: xor r11, rdi
    r11 = v12235;

    // 0x141476762: mov rcx, r11
    rcx = v12246;

    // 0x141476769: mov rax, r11
    rax = v12246;

    // 0x14147677a: mov rbx, r8
    rbx = v12277;

    // 0x141476795: mov rcx, qword ptr [rbp - 8]
    rcx = v11701;

    // 0x141476799: add rcx, rdx
    rcx = v12326;

    // 0x1414767a0: add rdx, r13
    rdx = v12136;

    // 0x1414767a3: mov rsi, rax
    rsi = v12308;

    // 0x1414767a6: sub rsi, rdx
    rsi = v12355;

    // 0x1414767b3: xor r10, r11
    r10 = t142;

    // 0x1414767b6: imul r10, r11
    r10 = t143;

    // 0x1414767ba: mov rcx, r10
    rcx = v12374;

    // 0x1414767bd: shr rcx, 0x3c
    rcx = t144;

    // 0x1414767c1: mov r8, r10
    r8 = v12374;

    // 0x1414767c4: shr r8, 0x20
    r8 = t145;

    // 0x1414767c8: shr r8, cl
    r8 = t146;

    // 0x1414767d8: xor r8, r10
    r8 = t147;

    // 0x1414767db: imul r8, r11
    r8 = t148;

    // 0x1414767df: xor r8, r12
    r8 = t149;

    // 0x1414767e2: mov r11, r8
    r11 = v12424;

    // 0x1414767f0: mov r12, qword ptr [rbp - 0x30]
    r12 = v9306;

    // 0x1414767fa: add rdx, r9
    rdx = v12444;

    // 0x141476807: sub rdi, rdx
    rdi = v12467;

    // 0x141476815: sub r11, rdx
    r11 = v12431;

    // 0x141476818: sub r11, rdi
    r11 = v12494;

    // 0x141476825: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11766;

    // 0x141476829: mov r14, rsi
    r14 = v12512;

    // 0x14147682c: xor r14, rbx
    r14 = t150;

    // 0x14147682f: imul r14, rbx
    r14 = t151;

    // 0x141476833: mov rcx, r14
    rcx = v12523;

    // 0x141476836: shr rcx, 0x3c
    rcx = t152;

    // 0x14147683a: mov r10, r14
    r10 = v12523;

    // 0x14147683d: shr r10, 0x20
    r10 = t153;

    // 0x141476841: shr r10, cl
    r10 = t154;

    // 0x14147684e: add r8, r11
    r8 = t155;

    // 0x141476851: xor r10, r14
    r10 = t156;

    // 0x141476854: imul r10, rbx
    r10 = t157;

    // 0x141476862: mov r14, rsi
    r14 = v12512;

    // 0x141476865: xor r14, rbx
    r14 = t158;

    // 0x141476868: imul r14, rbx
    r14 = t159;

    // 0x14147686c: mov rcx, r14
    rcx = v12584;

    // 0x14147686f: shr rcx, 0x3c
    rcx = t160;

    // 0x141476873: mov r11, r14
    r11 = v12584;

    // 0x141476876: shr r11, 0x20
    r11 = t161;

    // 0x14147687a: shr r11, cl
    r11 = t162;

    // 0x14147687d: xor r11, r14
    r11 = t163;

    // 0x141476880: imul r11, rbx
    r11 = t164;

    // 0x141476884: xor r11, r10
    r11 = t165;

    // 0x141476891: mov r14, rsi
    r14 = v12512;

    // 0x141476894: xor r14, rbx
    r14 = t166;

    // 0x141476897: imul r14, rbx
    r14 = t167;

    // 0x14147689b: mov rcx, r14
    rcx = v12642;

    // 0x14147689e: shr rcx, 0x3c
    rcx = t168;

    // 0x1414768a2: mov r15, r14
    r15 = v12642;

    // 0x1414768a5: shr r15, 0x20
    r15 = t169;

    // 0x1414768a9: shr r15, cl
    r15 = t170;

    // 0x1414768b6: xor rcx, r11
    rcx = t171;

    // 0x1414768b9: xor r15, r14
    r15 = t172;

    // 0x1414768bc: imul r15, rbx
    r15 = t173;

    // 0x1414768c0: xor r15, r10
    r15 = t174;

    // 0x1414768cd: xor r11, r15
    r11 = t175;

    // 0x1414768d0: or r11, rcx
    r11 = t176;

    // 0x1414768dd: mov r14, rsi
    r14 = v12512;

    // 0x1414768e0: xor r14, rbx
    r14 = t177;

    // 0x1414768e3: imul r14, rbx
    r14 = t178;

    // 0x1414768e7: mov rcx, r14
    rcx = v12725;

    // 0x1414768ea: shr rcx, 0x3c
    rcx = t179;

    // 0x1414768ee: mov r15, r14
    r15 = v12725;

    // 0x1414768f1: shr r15, 0x20
    r15 = t180;

    // 0x1414768f5: shr r15, cl
    r15 = t181;

    // 0x1414768f8: xor r15, r14
    r15 = t182;

    // 0x1414768fb: imul r15, rbx
    r15 = t183;

    // 0x1414768ff: xor r15, r10
    r15 = t184;

    // 0x14147690c: xor rcx, r15
    rcx = t185;

    // 0x14147690f: mov rax, qword ptr [rbp - 0x78]
    rax = v10937;

    // 0x141476921: or rcx, r11
    rcx = t186;

    // 0x141476924: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9680;

    // 0x141476928: mov r11, qword ptr [rbp - 0x50]
    r11 = v9710;

    // 0x141476937: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9759;

    // 0x14147693b: mov r11, qword ptr [rbp - 0x40]
    r11 = v9787;

    // 0x141476947: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9838;

    // 0x14147694e: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9866;

    // 0x141476960: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9917;

    // 0x141476967: mov r11, qword ptr [rbp - 0xc0]
    r11 = v9945;

    // 0x141476976: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9996;

    // 0x14147697d: mov r11, qword ptr [rbp - 0x20]
    r11 = v10024;

    // 0x14147698c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10088;

    // 0x141476993: mov r11, qword ptr [rbp - 0xa8]
    r11 = v10116;

    // 0x1414769a5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10180;

    // 0x1414769ac: mov r11, qword ptr [rbp - 0x98]
    r11 = v10258;

    // 0x1414769be: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11090;

    // 0x1414769c2: mov r11, qword ptr [rbp - 0x138]
    r11 = v11147;

    // 0x1414769c9: lea rcx, [r11 + rcx]
    rcx = v12938;

    // 0x1414769d4: mov rbx, qword ptr [rbp - 0x140]
    rbx = v11035;

    // 0x1414769e5: mov rbx, qword ptr [rbp - 0x148]
    rbx = v11050;

    // 0x1414769f3: mov rax, qword ptr [rbp - 0x108]
    rax = v11603;

    // 0x141476a02: sete r15b
    r15 = t187;

    // 0x141476a06: mov rax, r15
    rax = v12991;

    // 0x141476a13: mov rbx, rsi
    rbx = v12512;

    // 0x141476a16: xor rbx, r11
    rbx = t188;

    // 0x141476a19: imul rbx, r11
    rbx = t189;

    // 0x141476a1d: mov rcx, rbx
    rcx = v13006;

    // 0x141476a20: shr rcx, 0x3c
    rcx = t190;

    // 0x141476a24: mov r15, rbx
    r15 = v13006;

    // 0x141476a27: shr r15, 0x20
    r15 = t191;

    // 0x141476a2b: shr r15, cl
    r15 = t192;

    // 0x141476a2e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v11371;

    // 0x141476a35: mov r14, qword ptr [rbp - 0x110]
    r14 = v11618;

    // 0x141476a4e: xor r15, rbx
    r15 = t193;

    // 0x141476a51: imul r15, r11
    r15 = t194;

    // 0x141476a55: xor r15, r10
    r15 = t195;

    // 0x141476a5c: mov rcx, r15
    rcx = v13081;

    // 0x141476a5f: sub rcx, rdx
    rcx = v13099;

    // 0x141476a62: sub rcx, rdi
    rcx = v13101;

    // 0x141476a65: sub rcx, r8
    rcx = v13109;

    // 0x141476a72: add rdx, rcx
    rdx = t196;

    // 0x141476a75: add r13, qword ptr [rbp - 0x60]
    r13 = v12328;

    // 0x141476a79: add r13, r9
    r13 = v13135;

    // 0x141476a7c: add r13, rdi
    r13 = v13143;

    // 0x141476a7f: add r13, r8
    r13 = v13151;

    // 0x141476a93: add rcx, rdx
    rcx = v13169;

    // 0x141476aa4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v11714;

    // 0x141476aab: imul rax, rcx
    rax = t197;

    // 0x141476aaf: mov rdx, rax
    rdx = v13204;

    // 0x141476abc: mov rax, rcx
    rax = v13202;

    // 0x141476abf: imul rax, r13
    rax = t198;

    // 0x141476ac6: imul r13, rcx
    r13 = t199;

    // 0x141476aca: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11740;

    // 0x141476ace: add rcx, rax
    rcx = t200;

    // 0x141476ad1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12100;

    // 0x141476ad9: add rdx, rcx
    rdx = v13208;

    // 0x141476ae3: sub r13, rcx
    r13 = v13225;

    // 0x141476ae6: sub rax, rcx
    rax = v13214;

    // 0x141476af0: imul ecx, dword ptr [rbp - 0x70], 0x769b6b77
    rcx = t201;

    // 0x141476af7: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9569;

    // 0x141476afe: sub rdx, rcx
    rdx = t202;

    // 0x141476b05: add rdx, rcx
    rdx = v13292;

    // 0x141476b2a: mov r10, qword ptr [rbp - 0x28]
    r10 = v11766;

    // 0x141476b2e: imul r8, r10
    r8 = t203;

    // 0x141476b32: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12874;

    // 0x141476b36: sub r10, rsi
    r10 = v13341;

    // 0x141476b39: mov rax, r10
    rax = v13349;

    // 0x141476b3c: mov rcx, rdi
    rcx = v13239;

    // 0x141476b51: mov r9, qword ptr [rbp - 0x158]
    r9 = v11805;

    // 0x141476b58: imul r14, r9
    r14 = t204;

    // 0x141476b5c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v12840;

    // 0x141476b60: sub r9, rbx
    r9 = v13378;

    // 0x141476b63: mov rdx, r9
    rdx = v13386;

    // 0x141476b6a: mov rdi, rdx
    rdi = v13396;

    // 0x141476b74: mov rax, rcx
    rax = v13359;

    // 0x141476b85: mov r15, rcx
    r15 = v13359;

    // 0x141476b9a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12477;

    // 0x141476b9e: or r15, rcx
    r15 = v13440;

    // 0x141476ba1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v12277;

    // 0x141476ba8: or r15, rdx
    r15 = v13449;

    // 0x141476bab: sub r8, rsi
    r8 = v13343;

    // 0x141476bae: sub r8, qword ptr [rbp - 0x28]
    r8 = v13458;

    // 0x141476bc5: sub rsi, qword ptr [rbp - 0x88]
    rsi = t205;

    // 0x141476bd0: sub r14, rbx
    r14 = v13380;

    // 0x141476bd3: sub r14, rdi
    r14 = v13496;

    // 0x141476bda: mov rbx, qword ptr [rbp - 8]
    rbx = v11701;

    // 0x141476be2: sub rbx, qword ptr [rbp - 0x58]
    rbx = v13516;

    // 0x141476bfe: add rdi, rax
    rdi = v13566;

    // 0x141476c0d: mov rax, qword ptr [rbp - 0xa8]
    rax = v13272;

    // 0x141476c14: sub rax, rdx
    rax = v13595;

    // 0x141476c17: add rax, qword ptr [rbp - 0x20]
    rax = t206;

    // 0x141476c1b: mov r12, qword ptr [rbp - 0xb0]
    r12 = v13245;

    // 0x141476c22: add r12, rdx
    r12 = v13613;

    // 0x141476c25: sub r13, rdx
    r13 = v13264;

    // 0x141476c2c: add r12, rax
    r12 = v13615;

    // 0x141476c2f: sub r13, rax
    r13 = v13623;

    // 0x141476c32: mov rax, qword ptr [rbp - 0x78]
    rax = v12783;

    // 0x141476c36: or rax, qword ptr [rbp - 0x30]
    rax = v13052;

    // 0x141476c3e: add r13, r12
    r13 = v13635;

    // 0x141476c41: mov r12, qword ptr [rbp - 0xf0]
    r12 = v9039;

    // 0x141476c48: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13181;

    // 0x141476c5f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10207;

    // 0x141476c79: or r13, qword ptr [rbp - 0x198]
    r13 = v9274;

    // 0x141476c80: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11740;

    // 0x141476c84: mov rdx, qword ptr [rbp - 0x160]
    rdx = v11727;

    // 0x141476c8b: sub rdx, rcx
    rdx = t207;

    // 0x141476c8e: or r13, rax
    r13 = v13733;

    // 0x141476c91: imul rdx, r13
    rdx = v13744;

    // 0x141476c95: add rdx, rcx
    rdx = t208;

    // 0x141476c9d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v12891;

    // 0x141476ca4: sub rcx, rdi
    rcx = v13740;

    // 0x141476ca7: mov rdx, rax
    rdx = v13653;

    // 0x141476caa: or rdx, r15
    rdx = v13451;

    // 0x141476cb1: add rcx, rdi
    rcx = v13782;

    // 0x141476cb9: mov rcx, qword ptr [rbp - 0x168]
    rcx = v11753;

    // 0x141476cc0: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v12925;

    // 0x141476cc7: sub rcx, rdi
    rcx = v13824;

    // 0x141476cce: add rcx, rdi
    rcx = v13826;

    // 0x141476cd6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13361;

    // 0x141476cda: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12874;

    // 0x141476cde: add rcx, rdi
    rcx = v13859;

    // 0x141476ce1: sub r10, rdi
    r10 = v13349;

    // 0x141476ce4: add rcx, r8
    rcx = v13474;

    // 0x141476ce7: sub r10, r8
    r10 = v13871;

    // 0x141476cea: or rax, qword ptr [rbp - 0x10]
    rax = v12477;

    // 0x141476cf2: add r10, rcx
    r10 = v13879;

    // 0x141476d13: add rcx, qword ptr [rbp - 0xf8]
    rcx = v9640;

    // 0x141476d22: mov rcx, qword ptr [rbp - 0x170]
    rcx = v11779;

    // 0x141476d29: mov r8, qword ptr [rbp - 0x58]
    r8 = v12978;

    // 0x141476d2d: sub rcx, r8
    rcx = v13954;

    // 0x141476d30: imul rcx, r13
    rcx = v13958;

    // 0x141476d34: add rcx, r8
    rcx = v13966;

    // 0x141476d3f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9304;

    // 0x141476d43: mov rdi, qword ptr [rbp - 0x88]
    rdi = v13310;

    // 0x141476d4a: sub rcx, rdi
    rcx = t209;

    // 0x141476d4d: sub rcx, rsi
    rcx = v13993;

    // 0x141476d50: add rsi, rdi
    rsi = v13991;

    // 0x141476d57: add rsi, rcx
    rsi = v14009;

    // 0x141476d62: mov rcx, qword ptr [rbp - 0x178]
    rcx = v11792;

    // 0x141476d69: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v12908;

    // 0x141476d70: sub rcx, rsi
    rcx = v14040;

    // 0x141476d77: add rcx, rsi
    rcx = v14042;

    // 0x141476d82: mov rsi, qword ptr [rbp - 0x98]
    rsi = v13396;

    // 0x141476d89: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12840;

    // 0x141476d8d: add rcx, rsi
    rcx = v14075;

    // 0x141476d90: sub r9, rsi
    r9 = v13386;

    // 0x141476d93: add rcx, r14
    rcx = v13512;

    // 0x141476d96: sub r9, r14
    r9 = v14087;

    // 0x141476d9d: add r9, rcx
    r9 = v14095;

    // 0x141476da8: mov rax, qword ptr [rbp - 0x190]
    rax = v10273;

    // 0x141476daf: mov rcx, qword ptr [rbp - 0x120]
    rcx = v12823;

    // 0x141476db6: sub rax, rcx
    rax = v14134;

    // 0x141476dbd: add rax, rcx
    rax = v14136;

    // 0x141476dd2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11818;

    // 0x141476dd6: imul rax, rcx
    rax = t210;

    // 0x141476dda: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v12857;

    // 0x141476de1: sub rcx, rdx
    rcx = v14171;

    // 0x141476de8: sub rax, rdx
    rax = v14173;

    // 0x141476deb: add rdx, r15
    rdx = v14187;

    // 0x141476dee: sub rax, r15
    rax = v14191;

    // 0x141476df1: sub rcx, r15
    rcx = v14179;

    // 0x141476df4: mov rdi, qword ptr [rbp - 0x78]
    rdi = v12783;

    // 0x141476dfc: add rdx, rax
    rdx = v14225;

    // 0x141476dff: sub rcx, rax
    rcx = v14215;

    // 0x141476e02: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13052;

    // 0x141476e0a: add rcx, rdx
    rcx = v14229;

    // 0x141476e15: mov rax, qword ptr [rbp - 0x180]
    rax = v11831;

    // 0x141476e1c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v12948;

    // 0x141476e23: sub rax, rcx
    rax = t211;

    // 0x141476e26: imul rax, r13
    rax = v14274;

    // 0x141476e2a: add rax, rcx
    rax = t212;

    // 0x141476e35: mov rax, qword ptr [rbp - 0xa0]
    rax = v13551;

    // 0x141476e3c: add r8, rax
    r8 = v14305;

    // 0x141476e3f: sub rbx, rax
    rbx = v13535;

    // 0x141476e4c: add rax, qword ptr [rbp - 0x150]
    rax = t213;

    // 0x141476e53: add rax, rbx
    rax = t214;

    // 0x141476e5a: add rax, r8
    rax = v14307;

    // 0x141476e67: sub rcx, rax
    rcx = v14353;

    // 0x141476e6a: mov rdx, rsi
    rdx = v14245;

    // 0x141476e71: add rcx, rax
    rcx = v14345;

    // 0x141476e7c: mov rcx, qword ptr [rbp - 0x50]
    rcx = t215;

    // 0x141476e80: mov rsi, qword ptr [rbp - 0x20]
    rsi = v13702;

    // 0x141476e84: sub rcx, rsi
    rcx = t216;

    // 0x141476e91: add rax, rcx
    rax = t217;

    // 0x141476ea5: mov r8, rdx
    r8 = v14363;

    // 0x141476ea8: add rcx, rax
    rcx = v14412;

    // 0x141476ebd: mov rsi, qword ptr [rbp - 0x188]
    rsi = v11348;

    // 0x141476ed3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13425;

    // 0x141476ed7: mov r9, qword ptr [rbp - 8]
    r9 = v13576;

    // 0x141476edb: sub rdx, r9
    rdx = v14476;

    // 0x141476ee8: add rax, rdx
    rax = v14488;

    // 0x141476ef0: sub rdx, rax
    rdx = v14480;

    // 0x141476efd: add rcx, rdx
    rcx = v14510;

    // 0x141476f04: sub rdx, rcx
    rdx = v14502;

    // 0x141476f07: mov rdi, rdx
    rdi = v14524;

    // 0x141476f14: add rdx, rdi
    rdx = v14534;

    // 0x141476f1b: add r11, rsi
    r11 = v14447;

    // 0x141476f1e: add r11, r9
    r11 = v14548;

    // 0x141476f21: add r11, rax
    r11 = v14556;

    // 0x141476f24: add r11, rcx
    r11 = v14564;

    // 0x141476f27: add r11, rdx
    r11 = v14572;

    // 0x141476f42: pop rbp
    rbp = v9049;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14426;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14457;

    // 0x14038d65a: mov rsp, r12
    rsp = v13672;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t218;
    zmm0 = t219;
    zmm0 = t220;
    zmm0 = t221;
    zmm0 = t222;
    zmm0 = t223;

    // 0x14038d691: mov r12, rsp
    r12 = v15422;

    // 0x14169714b: mov rbp, rsp
    rbp = v15514;

    // 0x14169715d: mov r8, qword ptr [r12 + 0xf0]
    r8 = t224;

    // 0x141697165: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v15475;

    // 0x1416971e2: mov rsi, rdx
    rsi = v15647;

    // 0x1416971f5: imul rdi, rcx
    rdi = v15667;

    // 0x141697220: imul rsi, rcx
    rsi = v15725;

    // 0x14169723b: and rcx, r8
    rcx = t225;

    // 0x14169723e: mov rsi, r8
    rsi = v15538;

    // 0x141697241: shr rsi, 0x25
    rsi = t226;

    // 0x14169724f: mov rax, rsi
    rax = v15775;

    // 0x141697252: mul rdx
    rax = t227;
    rdx = t228;

    // 0x141697255: mov rdi, rax
    rdi = v15786;

    // 0x141697258: imul esi, esi, 0x3c9
    rsi = t229;

    // 0x14169725e: add esi, edx
    rsi = t230;

    // 0x141697260: mov rax, r8
    rax = v15538;

    // 0x141697267: shl r8d, 0xa
    r8 = t231;

    // 0x14169726b: sub r8d, eax
    r8 = t232;

    // 0x141697278: mov rax, rcx
    rax = v15766;

    // 0x14169727b: mul rdx
    rax = t233;
    rdx = t234;

    // 0x14169727e: add edx, r8d
    rdx = t235;

    // 0x141697281: add rax, rdi
    rax = t236;

    // 0x141697284: adc edx, esi
    rdx = t237;

    // 0x141697286: and edx, 0x3ff
    rdx = t238;

    // 0x141697292: mov ecx, eax
    rcx = t239;

    // 0x141697294: and ecx, r8d
    rcx = t240;

    // 0x141697297: add ecx, ecx
    rcx = t241;

    // 0x141697299: lea r11d, [rax + r8]
    r11 = t242;

    // 0x1416972a2: and r11d, esi
    r11 = t243;

    // 0x1416972a5: neg ecx
    rcx = t244;

    // 0x1416972a7: add ecx, eax
    rcx = t245;

    // 0x1416972a9: add ecx, 0x1f5952
    rcx = t246;

    // 0x1416972af: and ecx, esi
    rcx = t247;

    // 0x1416972b1: mov r9, rax
    r9 = v15855;

    // 0x1416972b4: shr r9, 0x17
    r9 = t248;

    // 0x1416972b8: mov rdi, rax
    rdi = v15855;

    // 0x1416972bb: shr rdi, 0x16
    rdi = t249;

    // 0x1416972bf: and edi, 0x790908
    rdi = t250;

    // 0x1416972cb: setb r10b
    r10 = t251;

    // 0x1416972d5: seta r8b
    r8 = t252;

    // 0x1416972d9: add r9d, r10d
    r9 = t253;

    // 0x1416972e2: lea r14d, [r9 + r15]
    r14 = t254;

    // 0x1416972e6: mov r11d, r14d
    r11 = t254;

    // 0x1416972e9: and r11d, esi
    r11 = t255;

    // 0x1416972ec: sub r14d, edi
    r14 = t256;

    // 0x1416972ef: sub r14d, r8d
    r14 = t257;

    // 0x1416972f2: and esi, r14d
    rsi = t258;

    // 0x1416972f5: shl r14, 0x17
    r14 = t259;

    // 0x1416972f9: or rcx, r14
    rcx = t260;

    // 0x1416972fc: shl edx, 0x12
    rdx = t261;

    // 0x1416972ff: mov r14, rax
    r14 = v15855;

    // 0x141697302: shr r14, 0x2e
    r14 = t262;

    // 0x141697306: or r14d, edx
    r14 = t263;

    // 0x141697309: shr rax, 0x2d
    rax = t264;

    // 0x14169730d: and eax, 0x23a4
    rax = t265;

    // 0x141697312: mov r13, r12
    r13 = v15431;

    // 0x14169731b: setb r12b
    r12 = t266;

    // 0x141697328: sete dl
    rdx = t267;

    // 0x14169732b: and edx, r10d
    rdx = t268;

    // 0x14169732e: or edx, r12d
    rdx = t269;

    // 0x141697331: or edi, r8d
    rdi = t270;

    // 0x141697334: neg edi
    rdi = t271;

    // 0x14169733f: sete r9b
    r9 = t272;

    // 0x141697343: and r9d, r8d
    r9 = t273;

    // 0x14169734b: seta dil
    rdi = t274;

    // 0x14169734f: or edi, r9d
    rdi = t275;

    // 0x141697352: or edi, eax
    rdi = t276;

    // 0x141697354: mov rax, qword ptr [r13 + 0xe8]
    rax = v13970;

    // 0x14169735b: mov r11, r13
    r11 = v16114;

    // 0x14169735e: add edx, r14d
    rdx = t277;

    // 0x141697361: sub edx, edi
    rdx = t278;

    // 0x141697363: add edx, 0x11d2
    rdx = t279;

    // 0x141697369: shl rdx, 0x2e
    rdx = t280;

    // 0x141697377: and rsi, rcx
    rsi = t281;

    // 0x14169737a: mov r9, rsi
    r9 = v16279;

    // 0x141697387: mov r8, rax
    r8 = v16239;

    // 0x14169738a: xor r8, rdi
    r8 = t282;

    // 0x14169738d: imul r8, rdi
    r8 = t283;

    // 0x141697391: mov rcx, r8
    rcx = v16299;

    // 0x141697394: shr rcx, 0x3c
    rcx = t284;

    // 0x141697398: mov rsi, r8
    rsi = v16299;

    // 0x14169739b: shr rsi, 0x20
    rsi = t285;

    // 0x14169739f: shr rsi, cl
    rsi = t286;

    // 0x1416973a2: or r9, rdx
    r9 = t287;

    // 0x1416973a9: xor rsi, r8
    rsi = t288;

    // 0x1416973ac: imul rsi, rdi
    rsi = t289;

    // 0x1416973ba: mov rdi, rax
    rdi = v16239;

    // 0x1416973bd: xor rdi, rdx
    rdi = t290;

    // 0x1416973c0: imul rdi, rdx
    rdi = t291;

    // 0x1416973c4: mov rcx, rdi
    rcx = v16368;

    // 0x1416973c7: shr rcx, 0x3c
    rcx = t292;

    // 0x1416973cb: mov r8, rdi
    r8 = v16368;

    // 0x1416973ce: shr r8, 0x20
    r8 = t293;

    // 0x1416973d2: shr r8, cl
    r8 = t294;

    // 0x1416973d5: xor r8, rdi
    r8 = t295;

    // 0x1416973d8: imul r8, rdx
    r8 = t296;

    // 0x1416973dc: xor r8, rsi
    r8 = t297;

    // 0x1416973e9: add rdx, r8
    rdx = t298;

    // 0x1416973f6: mov r9, rax
    r9 = v16239;

    // 0x1416973f9: xor r9, r8
    r9 = t299;

    // 0x1416973fc: imul r9, r8
    r9 = t300;

    // 0x141697400: mov rcx, r9
    rcx = v16436;

    // 0x141697403: shr rcx, 0x3c
    rcx = t301;

    // 0x141697407: mov rdi, r9
    rdi = v16436;

    // 0x14169740a: shr rdi, 0x20
    rdi = t302;

    // 0x14169740e: shr rdi, cl
    rdi = t303;

    // 0x141697411: xor rdi, r9
    rdi = t304;

    // 0x141697414: imul rdi, r8
    rdi = t305;

    // 0x141697418: xor rdi, rsi
    rdi = t306;

    // 0x141697425: mov r9, rax
    r9 = v16239;

    // 0x141697428: xor r9, r8
    r9 = t307;

    // 0x14169742b: imul r9, r8
    r9 = t308;

    // 0x14169742f: mov rcx, r9
    rcx = v16494;

    // 0x141697432: shr rcx, 0x3c
    rcx = t309;

    // 0x141697436: mov r10, r9
    r10 = v16494;

    // 0x141697439: shr r10, 0x20
    r10 = t310;

    // 0x14169743d: shr r10, cl
    r10 = t311;

    // 0x14169744a: xor rcx, rdi
    rcx = t312;

    // 0x14169744d: xor r10, r9
    r10 = t313;

    // 0x141697450: imul r10, r8
    r10 = t314;

    // 0x141697454: xor r10, rsi
    r10 = t315;

    // 0x141697461: xor r8, r10
    r8 = t316;

    // 0x141697466: or r8, rcx
    r8 = t317;

    // 0x141697469: sete dil
    rdi = t318;

    // 0x141697477: xor rax, r8
    rax = t319;

    // 0x14169747a: imul rax, r8
    rax = t320;

    // 0x14169747e: mov rcx, rax
    rcx = v16584;

    // 0x141697481: shr rcx, 0x3c
    rcx = t321;

    // 0x141697485: mov r9, rax
    r9 = v16584;

    // 0x141697488: shr r9, 0x20
    r9 = t322;

    // 0x14169748c: shr r9, cl
    r9 = t323;

    // 0x14169748f: xor r9, rax
    r9 = t324;

    // 0x141697492: imul r9, r8
    r9 = t325;

    // 0x141697496: xor r9, rsi
    r9 = t326;

    // 0x1416974a9: mov r14, r11
    r14 = v16241;

    // 0x1416974b4: sete r13b
    r13 = t327;

    // 0x1416974c2: mov r8, r12
    r8 = v16661;

    // 0x1416974c5: xor r8, rax
    r8 = v16665;

    // 0x1416974cc: mov rcx, r8
    rcx = v16676;

    // 0x1416974d3: mov rsi, r8
    rsi = v16676;

    // 0x1416974dd: and r13d, edi
    r13 = t328;

    // 0x1416974e0: imul r13, rdx
    r13 = t329;

    // 0x1416974f5: mov rdi, r12
    rdi = v16661;

    // 0x1416974f8: xor rdi, rdx
    rdi = v16728;

    // 0x1416974ff: mov rcx, rdi
    rcx = v16739;

    // 0x141697506: mov rax, rdi
    rax = v16739;

    // 0x141697524: mov rdi, r12
    rdi = v16661;

    // 0x141697527: xor rdi, rdx
    rdi = v16786;

    // 0x14169752e: mov rcx, rdi
    rcx = v16797;

    // 0x141697535: mov r8, rdi
    r8 = v16797;

    // 0x141697563: mov r15, qword ptr [rbp - 0x40]
    r15 = v15540;

    // 0x141697581: sub r8, r13
    r8 = t330;

    // 0x141697584: add r8, 0x5543a
    r8 = t331;

    // 0x14169758b: imul r8, rsi
    r8 = v16896;

    // 0x14169759f: mov rdi, r12
    rdi = v16661;

    // 0x1416975a2: xor rdi, rsi
    rdi = v16917;

    // 0x1416975a9: mov rcx, rdi
    rcx = v16928;

    // 0x1416975b0: mov r9, rdi
    r9 = v16928;

    // 0x1416975e0: mov r11, rdx
    r11 = v16998;

    // 0x1416975f1: mov rdi, r12
    rdi = v16661;

    // 0x1416975f4: xor rdi, rsi
    rdi = v17018;

    // 0x1416975fb: mov rcx, rdi
    rcx = v17029;

    // 0x141697602: mov rdx, rdi
    rdx = v17029;

    // 0x141697616: mov rax, qword ptr [r14]
    rax = v15454;

    // 0x141697620: add rax, r13
    rax = t332;

    // 0x141697627: add r13, r8
    r13 = t333;

    // 0x14169762a: sub rdx, r13
    rdx = t334;

    // 0x141697637: mov r9, qword ptr [rbp - 0x48]
    r9 = v15538;

    // 0x14169763b: mov rdi, r9
    rdi = v17126;

    // 0x14169763e: xor rdi, rsi
    rdi = t335;

    // 0x141697641: imul rdi, rsi
    rdi = t336;

    // 0x141697645: mov rcx, rdi
    rcx = v17137;

    // 0x141697648: shr rcx, 0x3c
    rcx = t337;

    // 0x14169764c: mov rax, rdi
    rax = v17137;

    // 0x14169764f: shr rax, 0x20
    rax = t338;

    // 0x141697653: shr rax, cl
    rax = t339;

    // 0x141697660: add rbx, rdx
    rbx = t340;

    // 0x141697663: xor rax, rdi
    rax = t341;

    // 0x141697666: imul rax, rsi
    rax = t342;

    // 0x141697674: mov rsi, r9
    rsi = v17126;

    // 0x141697677: xor rsi, rdx
    rsi = t343;

    // 0x14169767a: imul rsi, rdx
    rsi = t344;

    // 0x14169767e: mov rcx, rsi
    rcx = v17198;

    // 0x141697681: shr rcx, 0x3c
    rcx = t345;

    // 0x141697685: mov rdi, rsi
    rdi = v17198;

    // 0x141697688: shr rdi, 0x20
    rdi = t346;

    // 0x14169768c: shr rdi, cl
    rdi = t347;

    // 0x14169768f: xor rdi, rsi
    rdi = t348;

    // 0x141697692: imul rdi, rdx
    rdi = t349;

    // 0x141697696: xor rdi, rax
    rdi = t350;

    // 0x1416976a3: xor rcx, rdi
    rcx = t351;

    // 0x1416976a6: mov r14, rcx
    r14 = v17247;

    // 0x1416976ba: mov rsi, r9
    rsi = v17126;

    // 0x1416976bd: xor rsi, rdx
    rsi = t352;

    // 0x1416976c0: imul rsi, rdx
    rsi = t353;

    // 0x1416976c4: mov rcx, rsi
    rcx = v17278;

    // 0x1416976c7: shr rcx, 0x3c
    rcx = t354;

    // 0x1416976cb: mov rdi, rsi
    rdi = v17278;

    // 0x1416976ce: shr rdi, 0x20
    rdi = t355;

    // 0x1416976d2: shr rdi, cl
    rdi = t356;

    // 0x1416976d5: xor rdi, rsi
    rdi = t357;

    // 0x1416976d8: imul rdi, rdx
    rdi = t358;

    // 0x1416976dc: xor rdi, rax
    rdi = t359;

    // 0x1416976e9: xor rcx, rdi
    rcx = t360;

    // 0x1416976ec: mov rdx, rcx
    rdx = v17327;

    // 0x1416976f6: mov rsi, rbx
    rsi = v17168;

    // 0x141697704: mov bl, byte ptr [rbp - 0x10]
    rbx = t361;

    // 0x141697707: mov ecx, ebx
    rcx = t362;

    // 0x141697709: and cl, r15b
    rcx = t363;

    // 0x14169770c: add r13, rsi
    r13 = v17108;

    // 0x141697719: sub r10, r13
    r10 = t364;

    // 0x141697723: imul r10, rcx
    r10 = v17386;

    // 0x141697727: mov rcx, r14
    rcx = v17254;

    // 0x14169772a: or rcx, rdx
    rcx = t365;

    // 0x14169772d: sete dl
    rdx = t366;

    // 0x14169773a: mov r14, r9
    r14 = v17126;

    // 0x14169773d: mov rdi, r9
    rdi = v17126;

    // 0x141697740: xor rdi, rsi
    rdi = t367;

    // 0x141697743: imul rdi, rsi
    rdi = t368;

    // 0x141697747: mov rcx, rdi
    rcx = v17435;

    // 0x14169774a: shr rcx, 0x3c
    rcx = t369;

    // 0x14169774e: mov r9, rdi
    r9 = v17435;

    // 0x141697751: shr r9, 0x20
    r9 = t370;

    // 0x141697755: shr r9, cl
    r9 = t371;

    // 0x141697758: xor r9, rdi
    r9 = t372;

    // 0x14169775b: imul r9, rsi
    r9 = t373;

    // 0x14169775f: and dl, bl
    rdx = t374;

    // 0x141697761: xor r9, rax
    r9 = t375;

    // 0x14169776e: xor rcx, r9
    rcx = t376;

    // 0x14169777a: sete sil
    rsi = t377;

    // 0x14169777e: movzx ecx, dl
    rcx = t378;

    // 0x141697781: and esi, ecx
    rsi = t379;

    // 0x141697783: mov r11, rsi
    r11 = v17518;

    // 0x141697797: mov rsi, r14
    rsi = v17424;

    // 0x14169779a: xor rsi, rdx
    rsi = t380;

    // 0x14169779d: imul rsi, rdx
    rsi = t381;

    // 0x1416977a1: mov rcx, rsi
    rcx = v17549;

    // 0x1416977a4: shr rcx, 0x3c
    rcx = t382;

    // 0x1416977a8: mov rdi, rsi
    rdi = v17549;

    // 0x1416977ab: shr rdi, 0x20
    rdi = t383;

    // 0x1416977af: shr rdi, cl
    rdi = t384;

    // 0x1416977b2: xor rdi, rsi
    rdi = t385;

    // 0x1416977b5: imul rdi, rdx
    rdi = t386;

    // 0x1416977b9: xor rdi, rax
    rdi = t387;

    // 0x1416977bc: sub rdi, r13
    rdi = t388;

    // 0x1416977c3: sub rdi, r10
    rdi = t389;

    // 0x1416977d0: add r9, rdi
    r9 = t390;

    // 0x1416977d3: imul r9, r11
    r9 = t391;

    // 0x1416977e4: seta r14b
    r14 = t392;

    // 0x1416977f6: mov r11, r12
    r11 = v16661;

    // 0x1416977f9: xor r11, rdx
    r11 = v17653;

    // 0x141697800: mov rcx, r11
    rcx = v17664;

    // 0x141697807: mov rax, r11
    rax = v17664;

    // 0x141697811: lea rcx, [r10 + r9]
    rcx = t393;

    // 0x141697819: add rcx, r13
    rcx = t394;

    // 0x141697826: sub rdi, rcx
    rdi = t395;

    // 0x14169783a: mov rbx, r12
    rbx = v16661;

    // 0x14169783d: xor rbx, r11
    rbx = v17735;

    // 0x141697844: mov rcx, rbx
    rcx = v17746;

    // 0x14169784b: mov rdx, rbx
    rdx = v17746;

    // 0x141697869: mov r10, r12
    r10 = v16661;

    // 0x14169786c: xor r10, r11
    r10 = v17793;

    // 0x141697873: mov rcx, r10
    rcx = v17804;

    // 0x14169787a: mov rbx, r10
    rbx = v17804;

    // 0x1416978c6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16241;

    // 0x1416978ca: mov rdx, qword ptr [rcx + 8]
    rdx = v13664;

    // 0x1416978d9: mov rsi, qword ptr [rcx + 0x100]
    rsi = v8106;

    // 0x1416978f9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v15687;

    // 0x141697913: mov r15, r12
    r15 = v16661;

    // 0x141697916: xor r15, r10
    r15 = v17977;

    // 0x14169791d: mov rcx, r15
    rcx = v17988;

    // 0x141697924: mov r14, r15
    r14 = v17988;

    // 0x141697938: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v15745;

    // 0x14169793f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v16328;

    // 0x141697978: xor r12, r10
    r12 = v18087;

    // 0x14169797f: mov rcx, r12
    rcx = v18096;

    // 0x141697986: mov r11, r12
    r11 = v18096;

    // 0x14169799a: mov rax, r11
    rax = v18136;

    // 0x14169799d: sub rax, r13
    rax = t396;

    // 0x1416979a0: sub rax, qword ptr [rbp - 0x68]
    rax = t397;

    // 0x1416979a4: sub rax, r9
    rax = t398;

    // 0x1416979a7: sub rax, rdi
    rax = v18161;

    // 0x1416979b4: add r9, rax
    r9 = t399;

    // 0x1416979b7: add r8, qword ptr [rbp - 0x38]
    r8 = t400;

    // 0x1416979bb: add r8, qword ptr [rbp - 0x90]
    r8 = v18187;

    // 0x1416979c2: add r8, qword ptr [rbp - 0x78]
    r8 = t401;

    // 0x1416979c6: add r8, rdi
    r8 = v18203;

    // 0x1416979d3: add r14, r8
    r14 = t402;

    // 0x1416979da: add r14, r9
    r14 = v18221;

    // 0x1416979e8: or r8, qword ptr [rbp - 0xc0]
    r8 = v15623;

    // 0x1416979ef: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17962;

    // 0x1416979f3: sub rdx, rcx
    rdx = v17917;

    // 0x1416979f6: mov rdi, rsi
    rdi = v18080;

    // 0x1416979f9: mov r15, qword ptr [rbp - 0x58]
    r15 = v17891;

    // 0x1416979fd: or rdi, r15
    rdi = v18271;

    // 0x141697a00: or r8, qword ptr [rbp - 0x28]
    r8 = v17394;

    // 0x141697a04: or r8, qword ptr [rbp - 0x30]
    r8 = v18280;

    // 0x141697a08: or r8, rdi
    r8 = v18287;

    // 0x141697a0b: mov r13, qword ptr [rbp - 0x88]
    r13 = v17518;

    // 0x141697a12: or r8, r13
    r8 = t403;

    // 0x141697a15: imul rdx, r8
    rdx = t404;

    // 0x141697a19: add rdx, rcx
    rdx = v18310;

    // 0x141697a1c: mov r9, qword ptr [rbp - 0x48]
    r9 = v15538;

    // 0x141697a20: mov r10, qword ptr [rbp - 0x50]
    r10 = v16328;

    // 0x141697a24: sub r9, r10
    r9 = t405;

    // 0x141697a27: imul r9, r8
    r9 = t406;

    // 0x141697a2b: add r9, r10
    r9 = t407;

    // 0x141697a2e: mov r8, qword ptr [rbp - 0x10]
    r8 = v17491;

    // 0x141697a32: or r8, qword ptr [rbp - 0x98]
    r8 = t408;

    // 0x141697a39: mov r10, qword ptr [rbp - 0x60]
    r10 = v17945;

    // 0x141697a3d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v17932;

    // 0x141697a41: sub rcx, r10
    rcx = v18357;

    // 0x141697a44: mov bl, byte ptr [rbp - 3]
    rbx = t409;

    // 0x141697a49: or r8, qword ptr [rbp - 0xa0]
    r8 = t410;

    // 0x141697a50: mov r12, qword ptr [rbp - 0x20]
    r12 = v16241;

    // 0x141697a65: setne dl
    rdx = t411;

    // 0x141697a68: or dl, bl
    rdx = t411;

    // 0x141697a6a: and dl, al
    rdx = t412;

    // 0x141697a6c: movzx eax, dl
    rax = t413;

    // 0x141697a6f: or rax, rdi
    rax = v18436;

    // 0x141697a72: imul rax, rcx
    rax = t414;

    // 0x141697a76: add rax, r10
    rax = v18445;

    // 0x141697a8f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v17076;

    // 0x141697aad: sub rdi, rdx
    rdi = v18497;

    // 0x141697ab0: mov r8, rdi
    r8 = v18509;

    // 0x141697ac0: add rdx, rax
    rdx = v18470;

    // 0x141697ad4: add rax, rdi
    rax = v18539;

    // 0x141697ae9: mov r11, qword ptr [rbp - 0x80]
    r11 = v17919;

    // 0x141697af0: add rax, qword ptr [rbp - 0x38]
    rax = t415;

    // 0x141697b06: mov r9, qword ptr [rbp - 0xb0]
    r9 = v16873;

    // 0x141697b0d: imul rax, r9
    rax = v18601;

    // 0x141697b1b: imul r9, rdx
    r9 = v18609;

    // 0x141697b31: mov r8, r13
    r8 = v18301;

    // 0x141697b34: or r8, qword ptr [rbp - 0x28]
    r8 = t416;

    // 0x141697b38: sub r9, rdx
    r9 = v18611;

    // 0x141697b48: imul rdi, r8
    rdi = t417;

    // 0x141697b4c: sub r9, rdi
    r9 = t418;

    // 0x141697b59: add r8, r9
    r8 = t419;

    // 0x141697b60: sub r9, r8
    r9 = v18660;

    // 0x141697b63: mov r10, r9
    r10 = v18682;

    // 0x141697b70: add r9, r10
    r9 = t420;

    // 0x141697b7a: add rax, rdx
    rax = v18706;

    // 0x141697b7d: add rax, rdi
    rax = t421;

    // 0x141697b80: add rax, r8
    rax = v18722;

    // 0x141697b83: add rax, r9
    rax = v18730;

    // 0x141697b90: add rdx, rax
    rdx = t422;

    // 0x141697b93: add rdx, r14
    rdx = t423;

    // 0x141697b9d: pop rbp
    rbp = v14614;

    // 0x1403d4548: mov rsp, r12
    rsp = v18383;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v18314;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13763;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13970;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18338;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18449;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14286;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d4558: ret
    rsp = 0x7fff001ff100;

    // 0x1403fd1f5: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x1403fd1fa;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t424;
    *(uint8_t*)0x7fff001fee4e = t425;
    *(uint8_t*)0x7fff001fee4d = t426;
    *(uint8_t*)0x7fff001fee4c = t427;
    *(uint8_t*)0x7fff001fee4b = t428;
    *(uint8_t*)0x7fff001fee4a = t429;
    *(uint8_t*)0x7fff001fee49 = t430;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t431;
    *(uint8_t*)0x7fff001fee76 = t432;
    *(uint8_t*)0x7fff001fee75 = t433;
    *(uint8_t*)0x7fff001fee74 = t434;
    *(uint8_t*)0x7fff001fee73 = t435;
    *(uint8_t*)0x7fff001fee72 = t436;
    *(uint8_t*)0x7fff001fee71 = t437;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t438;
    *(uint8_t*)0x7fff001fee96 = t439;
    *(uint8_t*)0x7fff001fee95 = t440;
    *(uint8_t*)0x7fff001fee94 = t441;
    *(uint8_t*)0x7fff001fee93 = t442;
    *(uint8_t*)0x7fff001fee92 = t443;
    *(uint8_t*)0x7fff001fee91 = t444;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t445;
    *(uint8_t*)0x7fff001feece = t446;
    *(uint8_t*)0x7fff001feecd = t447;
    *(uint8_t*)0x7fff001feecc = t448;
    *(uint8_t*)0x7fff001feecb = t449;
    *(uint8_t*)0x7fff001feeca = t450;
    *(uint8_t*)0x7fff001feec9 = t451;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t452;
    *(uint8_t*)0x7fff001fee26 = t453;
    *(uint8_t*)0x7fff001fee25 = t454;
    *(uint8_t*)0x7fff001fee24 = t455;
    *(uint8_t*)0x7fff001fee23 = t456;
    *(uint8_t*)0x7fff001fee22 = t457;
    *(uint8_t*)0x7fff001fee21 = t458;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t459;
    *(uint8_t*)0x7fff001fef2e = t460;
    *(uint8_t*)0x7fff001fef2d = t461;
    *(uint8_t*)0x7fff001fef2c = t462;
    *(uint8_t*)0x7fff001fef2b = t463;
    *(uint8_t*)0x7fff001fef2a = t464;
    *(uint8_t*)0x7fff001fef29 = t465;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t466;
    *(uint8_t*)0x7fff001fef3e = t467;
    *(uint8_t*)0x7fff001fef3d = t468;
    *(uint8_t*)0x7fff001fef3c = t469;
    *(uint8_t*)0x7fff001fef3b = t470;
    *(uint8_t*)0x7fff001fef3a = t471;
    *(uint8_t*)0x7fff001fef39 = t472;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t473;
    *(uint8_t*)0x7fff001fef46 = t474;
    *(uint8_t*)0x7fff001fef45 = t475;
    *(uint8_t*)0x7fff001fef44 = t476;
    *(uint8_t*)0x7fff001fef43 = t477;
    *(uint8_t*)0x7fff001fef42 = t478;
    *(uint8_t*)0x7fff001fef41 = t479;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t480;
    *(uint8_t*)0x7fff001fef66 = t481;
    *(uint8_t*)0x7fff001fef65 = t482;
    *(uint8_t*)0x7fff001fef64 = t483;
    *(uint8_t*)0x7fff001fef63 = t484;
    *(uint8_t*)0x7fff001fef62 = t485;
    *(uint8_t*)0x7fff001fef61 = t486;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t487;
    *(uint8_t*)0x7fff001fef96 = t488;
    *(uint8_t*)0x7fff001fef95 = t489;
    *(uint8_t*)0x7fff001fef94 = t490;
    *(uint8_t*)0x7fff001fef93 = t491;
    *(uint8_t*)0x7fff001fef92 = t492;
    *(uint8_t*)0x7fff001fef91 = t493;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t494;
    *(uint8_t*)0x7fff001fef9e = t495;
    *(uint8_t*)0x7fff001fef9d = t496;
    *(uint8_t*)0x7fff001fef9c = t497;
    *(uint8_t*)0x7fff001fef9b = t498;
    *(uint8_t*)0x7fff001fef9a = t499;
    *(uint8_t*)0x7fff001fef99 = t500;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t501;
    *(uint8_t*)0x7fff001fefb6 = t502;
    *(uint8_t*)0x7fff001fefb5 = t503;
    *(uint8_t*)0x7fff001fefb4 = t504;
    *(uint8_t*)0x7fff001fefb3 = t505;
    *(uint8_t*)0x7fff001fefb2 = t506;
    *(uint8_t*)0x7fff001fefb1 = t507;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403fd204: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141318060: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141318071: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a1a224: push rbp
    *(uint8_t*)0x7fff001fee37 = t480;
    *(uint8_t*)0x7fff001fee36 = t481;
    *(uint8_t*)0x7fff001fee35 = t482;
    *(uint8_t*)0x7fff001fee34 = t483;
    *(uint8_t*)0x7fff001fee33 = t484;
    *(uint8_t*)0x7fff001fee32 = t485;
    *(uint8_t*)0x7fff001fee31 = t486;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a1a242: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x140a1a263: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x140a1a271: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2844;

    // 0x140a1a295: cmp r13, r8
    *(bytes<0>*)<sym> = 0x36d7c175f875f3d7;

    // 0x140a1a29c: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v2902;

    // 0x140a1a2af: cmp r13, r8
    *(bytes<0>*)<sym> = 0x36d7c175f875f3d8;

    // 0x140a1a2b9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2932;

    // 0x140a1a2c9: cmp r13, r8
    *(bytes<0>*)<sym> = 0x52452f7f80008c5a;

    // 0x140a1a2d0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2964;

    // 0x140a1a2de: cmp r13, r8
    *(bytes<0>*)<sym> = 0x52452f7f80008c59;

    // 0x140a1a2fc: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3006;

    // 0x140a1a311: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x140a1a32d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe5bda3197d5c1f00;

    // 0x140a1a396: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3101;

    // 0x140a1a3af: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t508;
    *(uint8_t*)0x7fff001fede6 = t509;
    *(uint8_t*)0x7fff001fede5 = t510;
    *(uint8_t*)0x7fff001fede4 = t511;
    *(uint8_t*)0x7fff001fede3 = t512;
    *(uint8_t*)0x7fff001fede2 = t513;
    *(uint8_t*)0x7fff001fede1 = t514;
    *(uint64_t*)0x7fff001fede0 = v3165;

    // 0x140a1a3c7: mov ecx, esi
    *(bytes<0>*)<sym> = t515;

    // 0x140a1a3c9: and ecx, 0x1680020
    *(bytes<0>*)<sym> = t516;

    // 0x140a1a3d4: cmp r15, rdx
    *(bytes<0>*)<sym> = t517;

    // 0x140a1a3da: or eax, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x140a1a3dc: cmp rdx, r12
    *(bytes<0>*)<sym> = t519;

    // 0x140a1a3df: mov qword ptr [rbp - 0x120], rbx
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x140a1a3e9: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3326;

    // 0x140a1a3f4: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t520;
    *(uint8_t*)0x7fff001fed2e = t521;
    *(uint8_t*)0x7fff001fed2d = t522;
    *(uint8_t*)0x7fff001fed2c = t523;
    *(uint8_t*)0x7fff001fed2b = t524;
    *(uint8_t*)0x7fff001fed2a = t525;
    *(uint8_t*)0x7fff001fed29 = t526;
    *(uint64_t*)0x7fff001fed28 = v3339;

    // 0x140a1a3ff: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t527;
    *(uint8_t*)0x7fff001fedae = t528;
    *(uint8_t*)0x7fff001fedad = t529;
    *(uint8_t*)0x7fff001fedac = t530;
    *(uint8_t*)0x7fff001fedab = t531;
    *(uint8_t*)0x7fff001fedaa = t532;
    *(uint8_t*)0x7fff001feda9 = t533;
    *(uint64_t*)0x7fff001feda8 = v3352;

    // 0x140a1a40a: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v3365;

    // 0x140a1a415: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t534;
    *(uint8_t*)0x7fff001fed1e = t535;
    *(uint8_t*)0x7fff001fed1d = t536;
    *(uint8_t*)0x7fff001fed1c = t537;
    *(uint8_t*)0x7fff001fed1b = t538;
    *(uint8_t*)0x7fff001fed1a = t539;
    *(uint8_t*)0x7fff001fed19 = t540;
    *(uint64_t*)0x7fff001fed18 = v3378;

    // 0x140a1a423: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3391;

    // 0x140a1a42e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t541;
    *(uint8_t*)0x7fff001fed06 = t542;
    *(uint8_t*)0x7fff001fed05 = t543;
    *(uint8_t*)0x7fff001fed04 = t544;
    *(uint8_t*)0x7fff001fed03 = t545;
    *(uint8_t*)0x7fff001fed02 = t546;
    *(uint8_t*)0x7fff001fed01 = t547;
    *(uint64_t*)0x7fff001fed00 = v3404;

    // 0x140a1a43c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t548;
    *(uint8_t*)0x7fff001fecfe = t549;
    *(uint8_t*)0x7fff001fecfd = t550;
    *(uint8_t*)0x7fff001fecfc = t551;
    *(uint8_t*)0x7fff001fecfb = t552;
    *(uint8_t*)0x7fff001fecfa = t553;
    *(uint8_t*)0x7fff001fecf9 = t554;
    *(uint64_t*)0x7fff001fecf8 = v3417;

    // 0x140a1a44a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t555;
    *(uint8_t*)0x7fff001fecee = t556;
    *(uint8_t*)0x7fff001feced = t557;
    *(uint8_t*)0x7fff001fecec = t558;
    *(uint8_t*)0x7fff001feceb = t559;
    *(uint8_t*)0x7fff001fecea = t560;
    *(uint8_t*)0x7fff001fece9 = t561;
    *(uint64_t*)0x7fff001fece8 = v3430;

    // 0x140a1a458: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t562;
    *(uint8_t*)0x7fff001fece6 = t563;
    *(uint8_t*)0x7fff001fece5 = t564;
    *(uint8_t*)0x7fff001fece4 = t565;
    *(uint8_t*)0x7fff001fece3 = t566;
    *(uint8_t*)0x7fff001fece2 = t567;
    *(uint8_t*)0x7fff001fece1 = t568;
    *(uint64_t*)0x7fff001fece0 = v3443;

    // 0x140a1a466: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t569;
    *(uint8_t*)0x7fff001fecde = t570;
    *(uint8_t*)0x7fff001fecdd = t571;
    *(uint8_t*)0x7fff001fecdc = t572;
    *(uint8_t*)0x7fff001fecdb = t573;
    *(uint8_t*)0x7fff001fecda = t574;
    *(uint8_t*)0x7fff001fecd9 = t575;
    *(uint64_t*)0x7fff001fecd8 = v3456;

    // 0x140a1a474: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t576;
    *(uint8_t*)0x7fff001fecd6 = t577;
    *(uint8_t*)0x7fff001fecd5 = t578;
    *(uint8_t*)0x7fff001fecd4 = t579;
    *(uint8_t*)0x7fff001fecd3 = t580;
    *(uint8_t*)0x7fff001fecd2 = t581;
    *(uint8_t*)0x7fff001fecd1 = t582;
    *(uint64_t*)0x7fff001fecd0 = v3469;

    // 0x140a1a482: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t583;
    *(uint8_t*)0x7fff001fecce = t584;
    *(uint8_t*)0x7fff001feccd = t585;
    *(uint8_t*)0x7fff001feccc = t586;
    *(uint8_t*)0x7fff001feccb = t587;
    *(uint8_t*)0x7fff001fecca = t588;
    *(uint8_t*)0x7fff001fecc9 = t589;
    *(uint64_t*)0x7fff001fecc8 = v3482;

    // 0x140a1a4a1: mov qword ptr [r11 + rdx], rbx
    *(uint64_t*)0x7fff001fed68 = v3501;

    // 0x140a1a4a5: mov ecx, r8d
    *(bytes<0>*)<sym> = t590;

    // 0x140a1a4a8: adc ecx, 0
    *(bytes<0>*)<sym> = t591;

    // 0x140a1a4ab: sub ecx, eax
    *(bytes<0>*)<sym> = t592;

    // 0x140a1a4ad: add ecx, 0xb40010
    *(bytes<0>*)<sym> = t593;

    // 0x140a1a4ba: mov qword ptr [r10 + rdx], rcx
    *(uint8_t*)0x7fff001fed6f = t594;
    *(uint8_t*)0x7fff001fed6e = t595;
    *(uint8_t*)0x7fff001fed6d = t596;
    *(uint8_t*)0x7fff001fed6c = t597;
    *(uint8_t*)0x7fff001fed6b = t598;
    *(uint8_t*)0x7fff001fed6a = t599;
    *(uint8_t*)0x7fff001fed69 = t600;
    *(uint64_t*)0x7fff001fed68 = v3551;

    // 0x140a1a516: and esi, 0x18c51ec
    *(bytes<0>*)<sym> = t601;

    // 0x140a1a51e: cmp r10, rcx
    *(bytes<0>*)<sym> = t602;

    // 0x140a1a524: or eax, esi
    *(bytes<0>*)<sym> = t603;

    // 0x140a1a526: cmp rcx, r14
    *(bytes<0>*)<sym> = t604;

    // 0x140a1a529: adc r8d, 0
    *(bytes<0>*)<sym> = t605;

    // 0x140a1a52d: sub r8d, eax
    *(bytes<0>*)<sym> = t606;

    // 0x140a1a530: add r8d, 0xc628f6
    *(bytes<0>*)<sym> = t607;

    // 0x140a1a53e: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t608;
    *(uint8_t*)0x7fff001fed0e = t609;
    *(uint8_t*)0x7fff001fed0d = t610;
    *(uint8_t*)0x7fff001fed0c = t611;
    *(uint8_t*)0x7fff001fed0b = t612;
    *(uint8_t*)0x7fff001fed0a = t613;
    *(uint8_t*)0x7fff001fed09 = t614;
    *(uint64_t*)0x7fff001fed08 = v3734;

    // 0x140a1a545: mov qword ptr [rdx + r15], r8
    *(uint8_t*)0x7fff001fed6f = t608;
    *(uint8_t*)0x7fff001fed6e = t609;
    *(uint8_t*)0x7fff001fed6d = t610;
    *(uint8_t*)0x7fff001fed6c = t611;
    *(uint8_t*)0x7fff001fed6b = t612;
    *(uint8_t*)0x7fff001fed6a = t613;
    *(uint8_t*)0x7fff001fed69 = t614;
    *(uint64_t*)0x7fff001fed68 = v3734;

    // 0x140a1a5dc: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v3497;

    // 0x140a1a694: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4136;

    // 0x140a1a6c4: mov qword ptr [r15 + rdx], rax
    *(uint64_t*)0x7fff001ff030 = v4015;

    // 0x140a1a6cf: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4030;

    // 0x140a1a6e5: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4245;

    // 0x140a1a719: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x140a1a733: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4341;

    // 0x140a1a742: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x140a1a789: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4450;

    // 0x140a1a99e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5064;

    // 0x140a1aa7c: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v5321;

    // 0x140a1aad2: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc881239ec62ec81b;

    // 0x140a1aaf5: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v5441;

    // 0x140a1ab0a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5456;

    // 0x140a1ab18: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5473;

    // 0x140a1ab30: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5501;

    // 0x140a1abb3: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5652;

    // 0x140a1abc7: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5437;

    // 0x140a1ac25: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5783;

    // 0x140a1ac46: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5823;

    // 0x140a1ac56: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5852;

    // 0x140a1ac75: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v2809;

    // 0x140a1ac87: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5909;

    // 0x140a1aca1: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5942;

    // 0x140a1acee: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v6042;

    // 0x140a1acfd: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v6071;

    // 0x140a1adea: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6355;

    // 0x140a1ae2c: mov qword ptr [rcx + rdx], r15
    *(uint64_t*)0x7fff001fecc0 = v6423;

    // 0x140a1ae47: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x106ea8410192d61b;

    // 0x140a1ae8d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6537;

    // 0x140a1aec2: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v6477;

    // 0x140a1aec9: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v6646;

    // 0x140a1af3b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1af44: cmp rcx, rdx
    *(bytes<0>*)<sym> = v6715;

    // 0x140a1afe1: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v7029;

    // 0x140a1b054: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v7149;

    // 0x140a1b0e5: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t615;
    *(uint8_t*)0x7fff001fedae = t616;
    *(uint8_t*)0x7fff001fedad = t617;
    *(uint8_t*)0x7fff001fedac = t618;
    *(uint8_t*)0x7fff001fedab = t619;
    *(uint8_t*)0x7fff001fedaa = t620;
    *(uint8_t*)0x7fff001feda9 = t621;
    *(uint64_t*)0x7fff001feda8 = v7341;

    // 0x140a1b16e: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1b177: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x140a1b19d: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1b1a3: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1b1b6: test ecx, 0x3ffc0001
    *(bytes<0>*)<sym> = 0x3ffc0001;

    // 0x140a1b1c2: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x140a1b1db: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7655;

    // 0x140a1b1e6: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v7655;

    // 0x140a1b1e9: mov qword ptr [rax + 8], r11
    *(uint8_t*)0x7fff001fee4f = t622;
    *(uint8_t*)0x7fff001fee4e = t623;
    *(uint8_t*)0x7fff001fee4d = t624;
    *(uint8_t*)0x7fff001fee4c = t625;
    *(uint8_t*)0x7fff001fee4b = t626;
    *(uint8_t*)0x7fff001fee4a = t627;
    *(uint8_t*)0x7fff001fee49 = t628;
    *(uint64_t*)0x7fff001fee48 = v7053;

    // 0x140a1b1f4: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t629;
    *(uint8_t*)0x7fff001fee76 = t630;
    *(uint8_t*)0x7fff001fee75 = t631;
    *(uint8_t*)0x7fff001fee74 = t632;
    *(uint8_t*)0x7fff001fee73 = t633;
    *(uint8_t*)0x7fff001fee72 = t634;
    *(uint8_t*)0x7fff001fee71 = t635;
    *(uint64_t*)0x7fff001fee70 = v7692;

    // 0x140a1b1f8: mov qword ptr [rax + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t636;
    *(uint8_t*)0x7fff001fee96 = t637;
    *(uint8_t*)0x7fff001fee95 = t638;
    *(uint8_t*)0x7fff001fee94 = t639;
    *(uint8_t*)0x7fff001fee93 = t640;
    *(uint8_t*)0x7fff001fee92 = t641;
    *(uint8_t*)0x7fff001fee91 = t642;
    *(uint64_t*)0x7fff001fee90 = v7096;

    // 0x140a1b1fc: mov qword ptr [rax + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t643;
    *(uint8_t*)0x7fff001feece = t644;
    *(uint8_t*)0x7fff001feecd = t645;
    *(uint8_t*)0x7fff001feecc = t646;
    *(uint8_t*)0x7fff001feecb = t647;
    *(uint8_t*)0x7fff001feeca = t648;
    *(uint8_t*)0x7fff001feec9 = t649;
    *(uint64_t*)0x7fff001feec8 = v7247;

    // 0x140a1b203: mov qword ptr [rax + 0xa8], r9
    *(uint64_t*)0x7fff001feee8 = v7435;

    // 0x140a1b23f: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t650;
    *(uint8_t*)0x7fff001fef2e = t651;
    *(uint8_t*)0x7fff001fef2d = t652;
    *(uint8_t*)0x7fff001fef2c = t653;
    *(uint8_t*)0x7fff001fef2b = t654;
    *(uint8_t*)0x7fff001fef2a = t655;
    *(uint8_t*)0x7fff001fef29 = t656;
    *(uint64_t*)0x7fff001fef28 = v7796;

    // 0x140a1b309: mov qword ptr [r9 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v8017;

    // 0x140a1b33f: mov qword ptr [r9 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t657;
    *(uint8_t*)0x7fff001fef3e = t658;
    *(uint8_t*)0x7fff001fef3d = t659;
    *(uint8_t*)0x7fff001fef3c = t660;
    *(uint8_t*)0x7fff001fef3b = t661;
    *(uint8_t*)0x7fff001fef3a = t662;
    *(uint8_t*)0x7fff001fef39 = t663;
    *(uint64_t*)0x7fff001fef38 = v8071;

    // 0x140a1b35b: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t664;
    *(uint8_t*)0x7fff001fef46 = t665;
    *(uint8_t*)0x7fff001fef45 = t666;
    *(uint8_t*)0x7fff001fef44 = t667;
    *(uint8_t*)0x7fff001fef43 = t668;
    *(uint8_t*)0x7fff001fef42 = t669;
    *(uint8_t*)0x7fff001fef41 = t670;
    *(uint64_t*)0x7fff001fef40 = v8106;

    // 0x140a1b3c7: mov qword ptr [r9 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t671;
    *(uint8_t*)0x7fff001fef66 = t672;
    *(uint8_t*)0x7fff001fef65 = t673;
    *(uint8_t*)0x7fff001fef64 = t674;
    *(uint8_t*)0x7fff001fef63 = t675;
    *(uint8_t*)0x7fff001fef62 = t676;
    *(uint8_t*)0x7fff001fef61 = t677;
    *(uint64_t*)0x7fff001fef60 = v8218;

    // 0x140a1b406: mov qword ptr [r9 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t678;
    *(uint8_t*)0x7fff001fef96 = t679;
    *(uint8_t*)0x7fff001fef95 = t680;
    *(uint8_t*)0x7fff001fef94 = t681;
    *(uint8_t*)0x7fff001fef93 = t682;
    *(uint8_t*)0x7fff001fef92 = t683;
    *(uint8_t*)0x7fff001fef91 = t684;
    *(uint64_t*)0x7fff001fef90 = v8280;

    // 0x140a1b4c0: cmp rax, rsi
    *(bytes<0>*)<sym> = v8475;

    // 0x140a1b4c6: mov qword ptr [r9 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t685;
    *(uint8_t*)0x7fff001fef9e = t686;
    *(uint8_t*)0x7fff001fef9d = t687;
    *(uint8_t*)0x7fff001fef9c = t688;
    *(uint8_t*)0x7fff001fef9b = t689;
    *(uint8_t*)0x7fff001fef9a = t690;
    *(uint8_t*)0x7fff001fef99 = t691;
    *(uint64_t*)0x7fff001fef98 = v8456;

    // 0x140a1b51e: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t692;
    *(uint8_t*)0x7fff001fefb6 = t693;
    *(uint8_t*)0x7fff001fefb5 = t694;
    *(uint8_t*)0x7fff001fefb4 = t695;
    *(uint8_t*)0x7fff001fefb3 = t696;
    *(uint8_t*)0x7fff001fefb2 = t697;
    *(uint8_t*)0x7fff001fefb1 = t698;
    *(uint64_t*)0x7fff001fefb0 = v8651;

    // 0x140a1b5aa: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8816;

    // 0x141475d66: push rbp
    *(uint8_t*)0x7fff001fee37 = t699;
    *(uint8_t*)0x7fff001fee36 = t700;
    *(uint8_t*)0x7fff001fee35 = t701;
    *(uint8_t*)0x7fff001fee34 = t702;
    *(uint8_t*)0x7fff001fee33 = t703;
    *(uint8_t*)0x7fff001fee32 = t704;
    *(uint8_t*)0x7fff001fee31 = t705;
    *(uint64_t*)0x7fff001fee30 = v9049;

    // 0x141475d8f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x71;
    *(uint8_t*)0x7fff001fed56 = 0x99;
    *(uint8_t*)0x7fff001fed55 = 0xc;
    *(uint8_t*)0x7fff001fed54 = 0x87;
    *(uint8_t*)0x7fff001fed53 = 0xa4;
    *(uint8_t*)0x7fff001fed52 = 0x64;
    *(uint8_t*)0x7fff001fed51 = 0x10;
    *(uint64_t*)0x7fff001fed50 = v9076;

    // 0x141475db7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9119;

    // 0x141475dbb: cmp rax, r14
    *(bytes<0>*)<sym> = 0xb0;

    // 0x141475dd9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd95d3a54749b3e44;

    // 0x141475df8: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v9169;

    // 0x141475e10: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9240;

    // 0x141475e20: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6f17986f5a3a9499;

    // 0x141475e26: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9274;

    // 0x141475e3a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6f17986f5a3a949a;

    // 0x141475e49: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v9306;

    // 0x141475e50: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9304;

    // 0x141475e84: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v9380;

    // 0x141475efd: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141475f06: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141475f18: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v9569;

    // 0x141475f46: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v9621;

    // 0x141475f61: cmp rax, r14
    *(bytes<0>*)<sym> = 0xb8;

    // 0x141475f74: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9680;

    // 0x141475f89: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9710;

    // 0x141475f97: cmp rax, r14
    *(bytes<0>*)<sym> = 0xc0;

    // 0x141475fa6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9759;

    // 0x141475fb4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9787;

    // 0x141475fc4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x141475fd3: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v9838;

    // 0x141475fe4: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v9866;

    // 0x141475ff7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x141476006: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v9917;

    // 0x141476017: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v9945;

    // 0x141476028: cmp rax, r14
    *(bytes<0>*)<sym> = 0xd8;

    // 0x14147603a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v9996;

    // 0x14147604b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10024;

    // 0x141476058: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v9640;

    // 0x141476065: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x141476074: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v10088;

    // 0x141476088: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v9190;

    // 0x14147608c: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10116;

    // 0x14147609d: cmp rax, r14
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1414760af: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v10180;

    // 0x1414760d4: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10211;

    // 0x1414760f2: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v10258;

    // 0x141476107: mov edx, edi
    *(bytes<0>*)<sym> = t706;

    // 0x141476109: and edx, r8d
    *(bytes<0>*)<sym> = t707;

    // 0x14147610c: mov ecx, edi
    *(bytes<0>*)<sym> = t706;

    // 0x14147611a: and ecx, r8d
    *(bytes<0>*)<sym> = t708;

    // 0x141476120: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t709;
    *(uint8_t*)0x7fff001feca6 = t710;
    *(uint8_t*)0x7fff001feca5 = t711;
    *(uint8_t*)0x7fff001feca4 = t712;
    *(uint8_t*)0x7fff001feca3 = t713;
    *(uint8_t*)0x7fff001feca2 = t714;
    *(uint8_t*)0x7fff001feca1 = t715;
    *(uint64_t*)0x7fff001feca0 = v10273;

    // 0x14147612b: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v9039;

    // 0x141476132: mov r12d, eax
    *(bytes<0>*)<sym> = t716;

    // 0x141476135: and r12d, r8d
    *(bytes<0>*)<sym> = t717;

    // 0x141476141: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147614e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141476157: sub eax, r10d
    *(bytes<0>*)<sym> = t716;

    // 0x14147615d: and r8d, eax
    *(bytes<0>*)<sym> = t718;

    // 0x141476176: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141476185: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147619b: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414761b1: add r8d, edi
    *(bytes<0>*)<sym> = t719;

    // 0x1414762b0: cmp rdi, rcx
    *(bytes<0>*)<sym> = t720;

    // 0x1414762bb: and ecx, eax
    *(bytes<0>*)<sym> = t721;

    // 0x141476353: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11035;

    // 0x14147635e: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11050;

    // 0x141476368: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x141476399: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v11090;

    // 0x1414763a5: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v11147;

    // 0x1414763c2: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t722;
    *(uint8_t*)0x7fff001fedbe = t723;
    *(uint8_t*)0x7fff001fedbd = t724;
    *(uint8_t*)0x7fff001fedbc = t725;
    *(uint8_t*)0x7fff001fedbb = t726;
    *(uint8_t*)0x7fff001fedba = t727;
    *(uint8_t*)0x7fff001fedb9 = t728;
    *(uint64_t*)0x7fff001fedb8 = v10937;

    // 0x1414763dd: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x41;
    *(uint8_t*)0x7fff001fed4e = 0xeb;
    *(uint8_t*)0x7fff001fed4d = 0x3b;
    *(uint8_t*)0x7fff001fed4c = 0xe4;
    *(uint8_t*)0x7fff001fed4b = 0x9b;
    *(uint8_t*)0x7fff001fed4a = 0xa7;
    *(uint8_t*)0x7fff001fed49 = 0xdc;
    *(uint64_t*)0x7fff001fed48 = v10207;

    // 0x141476458: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v11348;

    // 0x14147646f: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x5c;
    *(uint8_t*)0x7fff001fed0e = 0x91;
    *(uint8_t*)0x7fff001fed0d = 0x24;
    *(uint8_t*)0x7fff001fed0c = 0xf4;
    *(uint8_t*)0x7fff001fed0b = 0x57;
    *(uint8_t*)0x7fff001fed0a = 0xdc;
    *(uint8_t*)0x7fff001fed09 = 0x20;
    *(uint64_t*)0x7fff001fed08 = v11371;

    // 0x141476535: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11603;

    // 0x141476540: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11618;

    // 0x141476582: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v11701;

    // 0x14147658a: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t729;
    *(uint8_t*)0x7fff001fed1e = t730;
    *(uint8_t*)0x7fff001fed1d = t731;
    *(uint8_t*)0x7fff001fed1c = t732;
    *(uint8_t*)0x7fff001fed1b = t733;
    *(uint8_t*)0x7fff001fed1a = t734;
    *(uint8_t*)0x7fff001fed19 = t735;
    *(uint64_t*)0x7fff001fed18 = v11714;

    // 0x141476595: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = t736;
    *(uint8_t*)0x7fff001fecd6 = t737;
    *(uint8_t*)0x7fff001fecd5 = t738;
    *(uint8_t*)0x7fff001fecd4 = t739;
    *(uint8_t*)0x7fff001fecd3 = t740;
    *(uint8_t*)0x7fff001fecd2 = t741;
    *(uint8_t*)0x7fff001fecd1 = t742;
    *(uint64_t*)0x7fff001fecd0 = v11727;

    // 0x1414765a0: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v11740;

    // 0x1414765a8: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t743;
    *(uint8_t*)0x7fff001fecce = t744;
    *(uint8_t*)0x7fff001feccd = t745;
    *(uint8_t*)0x7fff001feccc = t746;
    *(uint8_t*)0x7fff001feccb = t747;
    *(uint8_t*)0x7fff001fecca = t748;
    *(uint8_t*)0x7fff001fecc9 = t749;
    *(uint64_t*)0x7fff001fecc8 = v11753;

    // 0x1414765b6: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t750;
    *(uint8_t*)0x7fff001fee0e = t751;
    *(uint8_t*)0x7fff001fee0d = t752;
    *(uint8_t*)0x7fff001fee0c = t753;
    *(uint8_t*)0x7fff001fee0b = t754;
    *(uint8_t*)0x7fff001fee0a = t755;
    *(uint8_t*)0x7fff001fee09 = t756;
    *(uint64_t*)0x7fff001fee08 = v11766;

    // 0x1414765c1: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = t757;
    *(uint8_t*)0x7fff001fecc6 = t758;
    *(uint8_t*)0x7fff001fecc5 = t759;
    *(uint8_t*)0x7fff001fecc4 = t760;
    *(uint8_t*)0x7fff001fecc3 = t761;
    *(uint8_t*)0x7fff001fecc2 = t762;
    *(uint8_t*)0x7fff001fecc1 = t763;
    *(uint64_t*)0x7fff001fecc0 = v11779;

    // 0x1414765cf: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = t764;
    *(uint8_t*)0x7fff001fecbe = t765;
    *(uint8_t*)0x7fff001fecbd = t766;
    *(uint8_t*)0x7fff001fecbc = t767;
    *(uint8_t*)0x7fff001fecbb = t768;
    *(uint8_t*)0x7fff001fecba = t769;
    *(uint8_t*)0x7fff001fecb9 = t770;
    *(uint64_t*)0x7fff001fecb8 = v11792;

    // 0x1414765dd: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t771;
    *(uint8_t*)0x7fff001fecde = t772;
    *(uint8_t*)0x7fff001fecdd = t773;
    *(uint8_t*)0x7fff001fecdc = t774;
    *(uint8_t*)0x7fff001fecdb = t775;
    *(uint8_t*)0x7fff001fecda = t776;
    *(uint8_t*)0x7fff001fecd9 = t777;
    *(uint64_t*)0x7fff001fecd8 = v11805;

    // 0x1414765eb: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t778;
    *(uint8_t*)0x7fff001fedc6 = t779;
    *(uint8_t*)0x7fff001fedc5 = t780;
    *(uint8_t*)0x7fff001fedc4 = t781;
    *(uint8_t*)0x7fff001fedc3 = t782;
    *(uint8_t*)0x7fff001fedc2 = t783;
    *(uint8_t*)0x7fff001fedc1 = t784;
    *(uint64_t*)0x7fff001fedc0 = v11818;

    // 0x1414765f6: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = t785;
    *(uint8_t*)0x7fff001fecb6 = t786;
    *(uint8_t*)0x7fff001fecb5 = t787;
    *(uint8_t*)0x7fff001fecb4 = t788;
    *(uint8_t*)0x7fff001fecb3 = t789;
    *(uint8_t*)0x7fff001fecb2 = t790;
    *(uint8_t*)0x7fff001fecb1 = t791;
    *(uint64_t*)0x7fff001fecb0 = v11831;

    // 0x141476605: mov qword ptr [r8 + rcx], r11
    *(uint64_t*)0x7fff001ff0b0 = v11846;

    // 0x14147661f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd06fa93d09429ac5;

    // 0x1414766e3: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v12100;

    // 0x141476744: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x93c42a9b9a7b01d1;

    // 0x14147677d: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12277;

    // 0x14147678e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xa5;
    *(uint8_t*)0x7fff001fed36 = 0x23;
    *(uint8_t*)0x7fff001fed35 = 0x46;
    *(uint8_t*)0x7fff001fed34 = 0xe2;
    *(uint8_t*)0x7fff001fed33 = 0x55;
    *(uint8_t*)0x7fff001fed32 = 0xe3;
    *(uint8_t*)0x7fff001fed31 = 0xd9;
    *(uint64_t*)0x7fff001fed30 = v12308;

    // 0x14147679c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xad;
    *(uint8_t*)0x7fff001fedd6 = 0x2a;
    *(uint8_t*)0x7fff001fedd5 = 0x90;
    *(uint8_t*)0x7fff001fedd4 = 0x70;
    *(uint8_t*)0x7fff001fedd3 = 0x52;
    *(uint8_t*)0x7fff001fedd2 = 0xc8;
    *(uint8_t*)0x7fff001fedd1 = 0x4c;
    *(uint64_t*)0x7fff001fedd0 = v12328;

    // 0x1414767e5: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t792;
    *(uint8_t*)0x7fff001fece6 = t793;
    *(uint8_t*)0x7fff001fece5 = t794;
    *(uint8_t*)0x7fff001fece4 = t795;
    *(uint8_t*)0x7fff001fece3 = t796;
    *(uint8_t*)0x7fff001fece2 = t797;
    *(uint8_t*)0x7fff001fece1 = t798;
    *(uint64_t*)0x7fff001fece0 = v12424;

    // 0x14147680d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12477;

    // 0x141476916: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12783;

    // 0x141476930: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12823;

    // 0x141476943: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12840;

    // 0x141476959: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12857;

    // 0x141476972: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12874;

    // 0x141476985: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12891;

    // 0x14147699e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12908;

    // 0x1414769b7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12925;

    // 0x1414769de: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x1;
    *(uint8_t*)0x7fff001fed5a = 0x23;
    *(uint8_t*)0x7fff001fed59 = 0x2f;
    *(uint64_t*)0x7fff001fed58 = v12948;

    // 0x1414769ef: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12963;

    // 0x1414769fe: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12978;

    // 0x141476a43: mov qword ptr [r14 + rsi], rcx
    *(uint8_t*)0x7fff001feda7 = 0x5c;
    *(uint8_t*)0x7fff001feda6 = 0x91;
    *(uint8_t*)0x7fff001feda5 = 0x24;
    *(uint8_t*)0x7fff001feda4 = 0xf4;
    *(uint8_t*)0x7fff001feda3 = 0x57;
    *(uint8_t*)0x7fff001feda2 = 0xdc;
    *(uint8_t*)0x7fff001feda1 = 0x20;
    *(uint64_t*)0x7fff001feda0 = v13035;

    // 0x141476a4a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13052;

    // 0x141476a58: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t799;
    *(uint8_t*)0x7fff001fede6 = t800;
    *(uint8_t*)0x7fff001fede5 = t801;
    *(uint8_t*)0x7fff001fede4 = t802;
    *(uint8_t*)0x7fff001fede3 = t803;
    *(uint8_t*)0x7fff001fede2 = t804;
    *(uint8_t*)0x7fff001fede1 = t805;
    *(uint64_t*)0x7fff001fede0 = v13081;

    // 0x141476a96: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x1a;
    *(uint8_t*)0x7fff001fee1e = 0x80;
    *(uint8_t*)0x7fff001fee1d = 0x51;
    *(uint8_t*)0x7fff001fee1c = 0xfc;
    *(uint8_t*)0x7fff001fee1b = 0x4b;
    *(uint8_t*)0x7fff001fee1a = 0xe1;
    *(uint8_t*)0x7fff001fee19 = 0xb5;
    *(uint64_t*)0x7fff001fee18 = v13181;

    // 0x141476adc: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t806;
    *(uint8_t*)0x7fff001fed86 = t807;
    *(uint8_t*)0x7fff001fed85 = t808;
    *(uint8_t*)0x7fff001fed84 = t809;
    *(uint8_t*)0x7fff001fed83 = t810;
    *(uint8_t*)0x7fff001fed82 = t811;
    *(uint8_t*)0x7fff001fed81 = t812;
    *(uint64_t*)0x7fff001fed80 = v13245;

    // 0x141476ae9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t813;
    *(uint8_t*)0x7fff001fed8e = t814;
    *(uint8_t*)0x7fff001fed8d = t815;
    *(uint8_t*)0x7fff001fed8c = t816;
    *(uint8_t*)0x7fff001fed8b = t817;
    *(uint8_t*)0x7fff001fed8a = t818;
    *(uint8_t*)0x7fff001fed89 = t819;
    *(uint64_t*)0x7fff001fed88 = v13272;

    // 0x141476af0: imul ecx, dword ptr [rbp - 0x70], 0x769b6b77
    *(bytes<0>*)<sym> = t820;

    // 0x141476b08: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t821;
    *(uint8_t*)0x7fff001fedae = t822;
    *(uint8_t*)0x7fff001fedad = t823;
    *(uint8_t*)0x7fff001fedac = t824;
    *(uint8_t*)0x7fff001fedab = t825;
    *(uint8_t*)0x7fff001fedaa = t826;
    *(uint8_t*)0x7fff001feda9 = t827;
    *(uint64_t*)0x7fff001feda8 = v13310;

    // 0x141476b43: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13361;

    // 0x141476b6d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13396;

    // 0x141476b96: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13425;

    // 0x141476bde: add qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t828;
    *(uint8_t*)0x7fff001fede6 = t829;
    *(uint8_t*)0x7fff001fede5 = t830;
    *(uint8_t*)0x7fff001fede4 = t831;
    *(uint8_t*)0x7fff001fede3 = t832;
    *(uint8_t*)0x7fff001fede2 = t833;
    *(uint8_t*)0x7fff001fede1 = t834;
    *(uint64_t*)0x7fff001fede0 = t215;

    // 0x141476bed: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13551;

    // 0x141476c05: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13576;

    // 0x141476c4c: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x1a;
    *(uint8_t*)0x7fff001fee46 = 0x80;
    *(uint8_t*)0x7fff001fee45 = 0x51;
    *(uint8_t*)0x7fff001fee44 = 0xfc;
    *(uint8_t*)0x7fff001fee43 = 0x4b;
    *(uint8_t*)0x7fff001fee42 = 0xe1;
    *(uint8_t*)0x7fff001fee41 = 0xb5;
    *(uint64_t*)0x7fff001fee40 = v13674;

    // 0x141476c50: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t835;
    *(uint8_t*)0x7fff001fee4e = t836;
    *(uint8_t*)0x7fff001fee4d = t837;
    *(uint8_t*)0x7fff001fee4c = t838;
    *(uint8_t*)0x7fff001fee4b = t839;
    *(uint8_t*)0x7fff001fee4a = t840;
    *(uint8_t*)0x7fff001fee49 = t841;
    *(uint64_t*)0x7fff001fee48 = v13664;

    // 0x141476c69: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x80;
    *(uint8_t*)0x7fff001fee16 = 0x5b;
    *(uint8_t*)0x7fff001fee15 = 0x5b;
    *(uint8_t*)0x7fff001fee14 = 0xc0;
    *(uint8_t*)0x7fff001fee13 = 0x7c;
    *(uint8_t*)0x7fff001fee12 = 0x37;
    *(uint8_t*)0x7fff001fee11 = 0x34;
    *(uint64_t*)0x7fff001fee10 = v13702;

    // 0x141476c98: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t842;
    *(uint8_t*)0x7fff001fee76 = t843;
    *(uint8_t*)0x7fff001fee75 = t844;
    *(uint8_t*)0x7fff001fee74 = t845;
    *(uint8_t*)0x7fff001fee73 = t846;
    *(uint8_t*)0x7fff001fee72 = t847;
    *(uint8_t*)0x7fff001fee71 = t848;
    *(uint64_t*)0x7fff001fee70 = v13763;

    // 0x141476cb4: mov qword ptr [r12 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v13805;

    // 0x141476cd1: mov qword ptr [r12 + 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v13840;

    // 0x141476cf5: mov qword ptr [r12 + 0x88], r10
    *(uint64_t*)0x7fff001feec8 = v13906;

    // 0x141476d1a: mov qword ptr [r12 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v13935;

    // 0x141476d37: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t849;
    *(uint8_t*)0x7fff001fef2e = t850;
    *(uint8_t*)0x7fff001fef2d = t851;
    *(uint8_t*)0x7fff001fef2c = t852;
    *(uint8_t*)0x7fff001fef2b = t853;
    *(uint8_t*)0x7fff001fef2a = t854;
    *(uint8_t*)0x7fff001fef29 = t855;
    *(uint64_t*)0x7fff001fef28 = v13970;

    // 0x141476d5a: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t856;
    *(uint8_t*)0x7fff001fef36 = t857;
    *(uint8_t*)0x7fff001fef35 = t858;
    *(uint8_t*)0x7fff001fef34 = t859;
    *(uint8_t*)0x7fff001fef33 = t825;
    *(uint8_t*)0x7fff001fef32 = t826;
    *(uint8_t*)0x7fff001fef31 = t827;
    *(uint64_t*)0x7fff001fef30 = v14021;

    // 0x141476d7a: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v14056;

    // 0x141476da0: mov qword ptr [r12 + 0x120], r9
    *(uint64_t*)0x7fff001fef60 = v14115;

    // 0x141476dc0: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v14150;

    // 0x141476e0d: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v14251;

    // 0x141476e2d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t860;
    *(uint8_t*)0x7fff001fefb6 = t861;
    *(uint8_t*)0x7fff001fefb5 = t862;
    *(uint8_t*)0x7fff001fefb4 = t863;
    *(uint8_t*)0x7fff001fefb3 = t864;
    *(uint8_t*)0x7fff001fefb2 = t865;
    *(uint8_t*)0x7fff001fefb1 = t866;
    *(uint64_t*)0x7fff001fefb0 = v14286;

    // 0x141476e74: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14369;

    // 0x141476eab: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14426;

    // 0x141476ecb: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14457;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v14618;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t867;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v2644;
    *(uint8_t*)0x7fff001ff0b6 = v2645;
    *(uint8_t*)0x7fff001ff0b5 = v2646;
    *(uint8_t*)0x7fff001ff0b4 = v2647;
    *(uint8_t*)0x7fff001ff0b3 = v2648;
    *(uint8_t*)0x7fff001ff0b2 = v2649;
    *(uint8_t*)0x7fff001ff0b1 = v2650;
    *(uint8_t*)0x7fff001ff0af = v14295;
    *(uint8_t*)0x7fff001ff0ae = v14296;
    *(uint8_t*)0x7fff001ff0ad = v14297;
    *(uint8_t*)0x7fff001ff0ac = v14298;
    *(uint8_t*)0x7fff001ff0ab = v14299;
    *(uint8_t*)0x7fff001ff0aa = v14300;
    *(uint8_t*)0x7fff001ff0a9 = v14301;
    *(uint128_t*)0x7fff001ff0a8 = v14704;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t868;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2494;
    *(uint8_t*)0x7fff001ff046 = v2495;
    *(uint8_t*)0x7fff001ff045 = v2496;
    *(uint8_t*)0x7fff001ff044 = v2497;
    *(uint8_t*)0x7fff001ff043 = v2498;
    *(uint8_t*)0x7fff001ff042 = v2499;
    *(uint8_t*)0x7fff001ff041 = v2500;
    *(uint8_t*)0x7fff001ff040 = v2501;
    *(uint8_t*)0x7fff001ff03f = v8115;
    *(uint8_t*)0x7fff001ff03e = v8116;
    *(uint8_t*)0x7fff001ff03d = v8117;
    *(uint8_t*)0x7fff001ff03c = v8118;
    *(uint8_t*)0x7fff001ff03b = v8119;
    *(uint8_t*)0x7fff001ff03a = v8120;
    *(uint8_t*)0x7fff001ff039 = v8121;
    *(uint128_t*)0x7fff001ff038 = v14915;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t869;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v14065;
    *(uint8_t*)0x7fff001ff036 = v14066;
    *(uint8_t*)0x7fff001ff035 = v14067;
    *(uint8_t*)0x7fff001ff034 = v14068;
    *(uint8_t*)0x7fff001ff033 = v14069;
    *(uint8_t*)0x7fff001ff032 = v14070;
    *(uint8_t*)0x7fff001ff031 = v14071;
    *(uint8_t*)0x7fff001ff02f = v14030;
    *(uint8_t*)0x7fff001ff02e = v14031;
    *(uint8_t*)0x7fff001ff02d = v14032;
    *(uint8_t*)0x7fff001ff02c = v14033;
    *(uint8_t*)0x7fff001ff02b = v14034;
    *(uint8_t*)0x7fff001ff02a = v14035;
    *(uint8_t*)0x7fff001ff029 = v14036;
    *(uint128_t*)0x7fff001ff028 = v14946;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t870;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v13979;
    *(uint8_t*)0x7fff001ff026 = v13980;
    *(uint8_t*)0x7fff001ff025 = v13981;
    *(uint8_t*)0x7fff001ff024 = v13982;
    *(uint8_t*)0x7fff001ff023 = v13983;
    *(uint8_t*)0x7fff001ff022 = v13984;
    *(uint8_t*)0x7fff001ff021 = v13985;
    *(uint8_t*)0x7fff001ff020 = v13986;
    *(uint8_t*)0x7fff001ff01f = v2431;
    *(uint8_t*)0x7fff001ff01e = v2432;
    *(uint8_t*)0x7fff001ff01d = v2433;
    *(uint8_t*)0x7fff001ff01c = v2434;
    *(uint8_t*)0x7fff001ff01b = v2435;
    *(uint8_t*)0x7fff001ff01a = v2436;
    *(uint8_t*)0x7fff001ff019 = v2437;
    *(uint128_t*)0x7fff001ff018 = v14977;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint128_t*)0x7fff001feff8 = 0x140003dc3;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x7f;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xf0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fefc8 = 0x2;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t871;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2143;
    *(uint8_t*)0x7fff001fef76 = v2144;
    *(uint8_t*)0x7fff001fef75 = v2145;
    *(uint8_t*)0x7fff001fef74 = v2146;
    *(uint8_t*)0x7fff001fef73 = v2147;
    *(uint8_t*)0x7fff001fef72 = v2148;
    *(uint8_t*)0x7fff001fef71 = v2149;
    *(uint8_t*)0x7fff001fef6f = v13772;
    *(uint8_t*)0x7fff001fef6e = v13773;
    *(uint8_t*)0x7fff001fef6d = v13774;
    *(uint8_t*)0x7fff001fef6c = v13775;
    *(uint8_t*)0x7fff001fef6b = v13776;
    *(uint8_t*)0x7fff001fef6a = v13777;
    *(uint8_t*)0x7fff001fef69 = v13778;
    *(uint128_t*)0x7fff001fef68 = v15308;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t872;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v13688;
    *(uint8_t*)0x7fff001fef46 = v13689;
    *(uint8_t*)0x7fff001fef45 = v13690;
    *(uint8_t*)0x7fff001fef44 = v13691;
    *(uint8_t*)0x7fff001fef43 = v13692;
    *(uint8_t*)0x7fff001fef42 = v13693;
    *(uint8_t*)0x7fff001fef41 = v13694;
    *(uint8_t*)0x7fff001fef3f = v13677;
    *(uint8_t*)0x7fff001fef3e = v13678;
    *(uint8_t*)0x7fff001fef3d = v13679;
    *(uint8_t*)0x7fff001fef3c = v13680;
    *(uint8_t*)0x7fff001fef3b = v13681;
    *(uint8_t*)0x7fff001fef3a = v13682;
    *(uint8_t*)0x7fff001fef39 = v13683;
    *(uint128_t*)0x7fff001fef38 = v15399;

    // 0x1401940f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef38 = v15454;

    // 0x14019410a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff0d8 = v15475;

    // 0x14169714a: push rbp
    *(uint8_t*)0x7fff001fef27 = t873;
    *(uint8_t*)0x7fff001fef26 = t874;
    *(uint8_t*)0x7fff001fef25 = t875;
    *(uint8_t*)0x7fff001fef24 = t876;
    *(uint8_t*)0x7fff001fef23 = t877;
    *(uint8_t*)0x7fff001fef22 = t878;
    *(uint8_t*)0x7fff001fef21 = t879;
    *(uint64_t*)0x7fff001fef20 = v14614;

    // 0x141697184: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x172aaf8d42b65fb9;

    // 0x141697187: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fef1d = 0x0;

    // 0x141697195: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x172aaf8d42b65fba;

    // 0x1416971ac: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6598c8c9c471e502;

    // 0x1416971bc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6598c8c9c471e501;

    // 0x1416971bf: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001feee7 = 0xc4;
    *(uint8_t*)0x7fff001feee6 = 0xa2;
    *(uint8_t*)0x7fff001feee5 = 0xfb;
    *(uint8_t*)0x7fff001feee4 = 0xa1;
    *(uint8_t*)0x7fff001feee3 = 0xc2;
    *(uint8_t*)0x7fff001feee2 = 0x6f;
    *(uint8_t*)0x7fff001feee1 = 0xb8;
    *(uint64_t*)0x7fff001feee0 = v15540;

    // 0x1416971cb: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v15623;

    // 0x1416971ff: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fef08 = v15687;

    // 0x14169722a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fee6f = 0x23;
    *(uint8_t*)0x7fff001fee6e = 0x57;
    *(uint8_t*)0x7fff001fee6d = 0x54;
    *(uint8_t*)0x7fff001fee6c = 0x89;
    *(uint8_t*)0x7fff001fee6b = 0x7d;
    *(uint8_t*)0x7fff001fee6a = 0x55;
    *(uint8_t*)0x7fff001fee69 = 0xda;
    *(uint64_t*)0x7fff001fee68 = v15745;

    // 0x141697258: imul esi, esi, 0x3c9
    *(bytes<0>*)<sym> = t880;

    // 0x14169725e: add esi, edx
    *(bytes<0>*)<sym> = t881;

    // 0x141697263: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001feedf = v14958;
    *(uint8_t*)0x7fff001feede = v14959;
    *(uint8_t*)0x7fff001feedd = v14960;
    *(uint8_t*)0x7fff001feedc = v14961;
    *(uint8_t*)0x7fff001feedb = v14962;
    *(uint8_t*)0x7fff001feeda = v14963;
    *(uint8_t*)0x7fff001feed9 = v14964;
    *(uint64_t*)0x7fff001feed8 = v15538;

    // 0x141697267: shl r8d, 0xa
    *(bytes<0>*)<sym> = t882;

    // 0x14169726b: sub r8d, eax
    *(bytes<0>*)<sym> = t883;

    // 0x14169727e: add edx, r8d
    *(bytes<0>*)<sym> = t884;

    // 0x141697284: adc edx, esi
    *(bytes<0>*)<sym> = t885;

    // 0x141697286: and edx, 0x3ff
    *(bytes<0>*)<sym> = t886;

    // 0x141697292: mov ecx, eax
    *(bytes<0>*)<sym> = t887;

    // 0x141697294: and ecx, r8d
    *(bytes<0>*)<sym> = t888;

    // 0x141697297: add ecx, ecx
    *(bytes<0>*)<sym> = t889;

    // 0x141697299: lea r11d, [rax + r8]
    *(bytes<0>*)<sym> = t890;

    // 0x1416972a2: and r11d, esi
    *(bytes<0>*)<sym> = t891;

    // 0x1416972a5: neg ecx
    *(bytes<0>*)<sym> = t892;

    // 0x1416972a7: add ecx, eax
    *(bytes<0>*)<sym> = t893;

    // 0x1416972a9: add ecx, 0x1f5952
    *(bytes<0>*)<sym> = t894;

    // 0x1416972af: and ecx, esi
    *(bytes<0>*)<sym> = t895;

    // 0x1416972bf: and edi, 0x790908
    *(bytes<0>*)<sym> = t896;

    // 0x1416972c8: cmp r11d, r8d
    *(bytes<0>*)<sym> = t897;

    // 0x1416972d2: cmp ecx, r11d
    *(bytes<0>*)<sym> = t898;

    // 0x1416972d9: add r9d, r10d
    *(bytes<0>*)<sym> = t899;

    // 0x1416972e2: lea r14d, [r9 + r15]
    *(bytes<0>*)<sym> = t900;

    // 0x1416972e9: and r11d, esi
    *(bytes<0>*)<sym> = t901;

    // 0x1416972ec: sub r14d, edi
    *(bytes<0>*)<sym> = t902;

    // 0x1416972ef: sub r14d, r8d
    *(bytes<0>*)<sym> = t903;

    // 0x1416972f2: and esi, r14d
    *(bytes<0>*)<sym> = t904;

    // 0x1416972fc: shl edx, 0x12
    *(bytes<0>*)<sym> = t905;

    // 0x141697306: or r14d, edx
    *(bytes<0>*)<sym> = t906;

    // 0x14169730d: and eax, 0x23a4
    *(bytes<0>*)<sym> = t907;

    // 0x141697318: cmp r11d, r15d
    *(bytes<0>*)<sym> = t908;

    // 0x141697321: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t909;

    // 0x14169732b: and edx, r10d
    *(bytes<0>*)<sym> = t910;

    // 0x14169732e: or edx, r12d
    *(bytes<0>*)<sym> = t911;

    // 0x141697331: or edi, r8d
    *(bytes<0>*)<sym> = t912;

    // 0x141697334: neg edi
    *(bytes<0>*)<sym> = t913;

    // 0x141697339: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t914;

    // 0x141697343: and r9d, r8d
    *(bytes<0>*)<sym> = t915;

    // 0x141697348: cmp esi, r11d
    *(bytes<0>*)<sym> = t916;

    // 0x14169734f: or edi, r9d
    *(bytes<0>*)<sym> = t917;

    // 0x141697352: or edi, eax
    *(bytes<0>*)<sym> = t918;

    // 0x14169735e: add edx, r14d
    *(bytes<0>*)<sym> = t919;

    // 0x141697361: sub edx, edi
    *(bytes<0>*)<sym> = t920;

    // 0x141697363: add edx, 0x11d2
    *(bytes<0>*)<sym> = t921;

    // 0x1416973a5: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001feed7 = t922;
    *(uint8_t*)0x7fff001feed6 = t923;
    *(uint8_t*)0x7fff001feed5 = t924;
    *(uint8_t*)0x7fff001feed4 = t925;
    *(uint8_t*)0x7fff001feed3 = t926;
    *(uint8_t*)0x7fff001feed2 = t927;
    *(uint8_t*)0x7fff001feed1 = t928;
    *(uint64_t*)0x7fff001feed0 = v16328;

    // 0x1416974a6: cmp r9, rax
    *(bytes<0>*)<sym> = t929;

    // 0x1416974ac: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v16241;

    // 0x1416974dd: and r13d, edi
    *(bytes<0>*)<sym> = t930;

    // 0x141697570: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v16873;

    // 0x1416975d0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe24ef314ec88d527;

    // 0x1416975e3: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v16998;

    // 0x141697619: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fee7f = 0xf4;
    *(uint8_t*)0x7fff001fee7e = 0x67;
    *(uint8_t*)0x7fff001fee7d = 0xaa;
    *(uint8_t*)0x7fff001fee7c = 0x11;
    *(uint8_t*)0x7fff001fee7b = 0x25;
    *(uint8_t*)0x7fff001fee7a = 0xf2;
    *(uint8_t*)0x7fff001fee79 = 0x61;
    *(uint64_t*)0x7fff001fee78 = v17076;

    // 0x141697623: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001feeef = t931;
    *(uint8_t*)0x7fff001feeee = t932;
    *(uint8_t*)0x7fff001feeed = t933;
    *(uint8_t*)0x7fff001feeec = t934;
    *(uint8_t*)0x7fff001feeeb = t935;
    *(uint8_t*)0x7fff001feeea = t936;
    *(uint8_t*)0x7fff001feee9 = t937;
    *(uint64_t*)0x7fff001feee8 = v17089;

    // 0x1416976a9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee87 = t938;
    *(uint8_t*)0x7fff001fee86 = t939;
    *(uint8_t*)0x7fff001fee85 = t940;
    *(uint8_t*)0x7fff001fee84 = t941;
    *(uint8_t*)0x7fff001fee83 = t942;
    *(uint8_t*)0x7fff001fee82 = t943;
    *(uint8_t*)0x7fff001fee81 = t944;
    *(uint64_t*)0x7fff001fee80 = v17247;

    // 0x1416976ef: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee8f = t945;
    *(uint8_t*)0x7fff001fee8e = t946;
    *(uint8_t*)0x7fff001fee8d = t947;
    *(uint8_t*)0x7fff001fee8c = t948;
    *(uint8_t*)0x7fff001fee8b = t949;
    *(uint8_t*)0x7fff001fee8a = t950;
    *(uint8_t*)0x7fff001fee89 = t951;
    *(uint64_t*)0x7fff001fee88 = v17327;

    // 0x1416976fd: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v17349;

    // 0x141697707: mov ecx, ebx
    *(bytes<0>*)<sym> = t952;

    // 0x14169771f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v17394;

    // 0x141697771: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fef17 = t953;
    *(uint8_t*)0x7fff001fef16 = t954;
    *(uint8_t*)0x7fff001fef15 = t955;
    *(uint8_t*)0x7fff001fef14 = t956;
    *(uint8_t*)0x7fff001fef13 = t957;
    *(uint8_t*)0x7fff001fef12 = t958;
    *(uint8_t*)0x7fff001fef11 = t959;
    *(uint64_t*)0x7fff001fef10 = v17491;

    // 0x14169777e: movzx ecx, dl
    *(bytes<0>*)<sym> = t960;
    *(bytes<0>*)<sym> = t961;

    // 0x141697781: and esi, ecx
    *(bytes<0>*)<sym> = t962;

    // 0x141697786: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fee9f = t963;
    *(uint8_t*)0x7fff001fee9e = t964;
    *(uint8_t*)0x7fff001fee9d = t965;
    *(uint8_t*)0x7fff001fee9c = t966;
    *(uint8_t*)0x7fff001fee9b = t967;
    *(uint8_t*)0x7fff001fee9a = t968;
    *(uint8_t*)0x7fff001fee99 = t969;
    *(uint64_t*)0x7fff001fee98 = v17518;

    // 0x1416977bf: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001feebf = t970;
    *(uint8_t*)0x7fff001feebe = t971;
    *(uint8_t*)0x7fff001feebd = t972;
    *(uint8_t*)0x7fff001feebc = t973;
    *(uint8_t*)0x7fff001feebb = t974;
    *(uint8_t*)0x7fff001feeba = t975;
    *(uint8_t*)0x7fff001feeb9 = t976;
    *(uint64_t*)0x7fff001feeb8 = v17407;

    // 0x1416977e1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfdcb3f8265b56d64;

    // 0x1416977e8: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fef1f = 0x0;

    // 0x141697815: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001feeaf = t977;
    *(uint8_t*)0x7fff001feeae = t978;
    *(uint8_t*)0x7fff001feead = t979;
    *(uint8_t*)0x7fff001feeac = t980;
    *(uint8_t*)0x7fff001feeab = t981;
    *(uint8_t*)0x7fff001feeaa = t982;
    *(uint8_t*)0x7fff001feea9 = t983;
    *(uint64_t*)0x7fff001feea8 = v17693;

    // 0x1416978ae: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fef1e = 0x3c;

    // 0x1416978bb: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v17891;

    // 0x1416978d5: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x1;
    *(uint8_t*)0x7fff001feea3 = 0x40;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x3d;
    *(uint64_t*)0x7fff001feea0 = v17919;

    // 0x1416978e0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001feeb7 = t984;
    *(uint8_t*)0x7fff001feeb6 = t985;
    *(uint8_t*)0x7fff001feeb5 = t986;
    *(uint8_t*)0x7fff001feeb4 = t987;
    *(uint8_t*)0x7fff001feeb3 = t988;
    *(uint8_t*)0x7fff001feeb2 = t989;
    *(uint8_t*)0x7fff001feeb1 = t990;
    *(uint64_t*)0x7fff001feeb0 = v17932;

    // 0x1416978eb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v17945;

    // 0x141697901: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v17962;

    // 0x141697943: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001fee5f = t991;
    *(uint8_t*)0x7fff001fee5e = t992;
    *(uint8_t*)0x7fff001fee5d = t993;
    *(uint8_t*)0x7fff001fee5c = t994;
    *(uint8_t*)0x7fff001fee5b = t995;
    *(uint8_t*)0x7fff001fee5a = t996;
    *(uint8_t*)0x7fff001fee59 = t997;
    *(uint64_t*)0x7fff001fee58 = v18021;

    // 0x141697961: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe9f38434af2b32b8;

    // 0x141697a54: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fef3f = t998;
    *(uint8_t*)0x7fff001fef3e = t999;
    *(uint8_t*)0x7fff001fef3d = t1000;
    *(uint8_t*)0x7fff001fef3c = t1001;
    *(uint8_t*)0x7fff001fef3b = t1002;
    *(uint8_t*)0x7fff001fef3a = t1003;
    *(uint8_t*)0x7fff001fef39 = t1004;
    *(uint64_t*)0x7fff001fef38 = v18233;

    // 0x141697a58: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fef47 = t1005;
    *(uint8_t*)0x7fff001fef46 = t1006;
    *(uint8_t*)0x7fff001fef45 = t1007;
    *(uint8_t*)0x7fff001fef44 = t1008;
    *(uint8_t*)0x7fff001fef43 = t1009;
    *(uint8_t*)0x7fff001fef42 = t1010;
    *(uint8_t*)0x7fff001fef41 = t1011;
    *(uint64_t*)0x7fff001fef40 = v18314;

    // 0x141697a5d: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001ff02f = t1012;
    *(uint8_t*)0x7fff001ff02e = t1013;
    *(uint8_t*)0x7fff001ff02d = t1014;
    *(uint8_t*)0x7fff001ff02c = t1015;
    *(uint8_t*)0x7fff001ff02b = t1016;
    *(uint8_t*)0x7fff001ff02a = t1017;
    *(uint8_t*)0x7fff001ff029 = t1018;
    *(uint64_t*)0x7fff001ff028 = v18338;

    // 0x141697a6c: movzx eax, dl
    *(bytes<0>*)<sym> = t1019;
    *(bytes<0>*)<sym> = t1020;

    // 0x141697a79: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001ff03f = t1021;
    *(uint8_t*)0x7fff001ff03e = t1022;
    *(uint8_t*)0x7fff001ff03d = t1023;
    *(uint8_t*)0x7fff001ff03c = t1024;
    *(uint8_t*)0x7fff001ff03b = t1025;
    *(uint8_t*)0x7fff001ff03a = t1026;
    *(uint8_t*)0x7fff001ff039 = t1027;
    *(uint64_t*)0x7fff001ff038 = v18449;

    // 0x141697ad7: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff0d7 = 0xaa;
    *(uint8_t*)0x7fff001ff0d6 = 0x4b;
    *(uint8_t*)0x7fff001ff0d5 = 0x1;
    *(uint8_t*)0x7fff001ff0d4 = 0xe3;
    *(uint8_t*)0x7fff001ff0d3 = 0x83;
    *(uint8_t*)0x7fff001ff0d2 = 0xd2;
    *(uint8_t*)0x7fff001ff0d1 = 0x13;
    *(uint64_t*)0x7fff001ff0d0 = v18551;

    // 0x141697af4: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff0df = t1028;
    *(uint8_t*)0x7fff001ff0de = t1029;
    *(uint8_t*)0x7fff001ff0dd = t1030;
    *(uint8_t*)0x7fff001ff0dc = t1031;
    *(uint8_t*)0x7fff001ff0db = t1032;
    *(uint8_t*)0x7fff001ff0da = t1033;
    *(uint8_t*)0x7fff001ff0d9 = t1034;
    *(uint64_t*)0x7fff001ff0d8 = v18582;

    // 0x1403d454b: call 0x14038d18e
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1;
    *(uint8_t*)0x7fff001fef33 = 0x40;
    *(uint8_t*)0x7fff001fef32 = 0x3d;
    *(uint8_t*)0x7fff001fef31 = 0x45;
    *(uint64_t*)0x7fff001fef30 = 0x1403d4550;
```

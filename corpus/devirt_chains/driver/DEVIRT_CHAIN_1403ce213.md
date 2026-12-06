# Devirtualized pseudocode — chain driver_1403ce213

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ce213` |
| seed | `0x39dd3e4f3657ac40` |
| insns_emulated | `1511` |
| expected_insns | `1416` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x14003ce60)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14003ce60` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1365 |
| raw mem_writes | 1371 |
| stmts after lifting | 2736 |
| constant-only writes before fold | 1502 |
| constant-only writes after fold  | 1502 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 977 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xd2f684e082323304
   rcx = 0x3
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb0
   rip = 0x14003ce60
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3400)
    t2 = (v3413 >> 0x16)
    t3 = zext<?>(v3460)
    t4 = zext<?>(v3470)
    t5 = zext<?>(v3480)
    t6 = zext<?>(v3489)
    t7 = (v3372 >> 0x17)
    t8 = zext<?>(v3529)
    t9 = concat(0x0, (((~(v3547) & ~(v3551)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3555)
   t11 = zext<?>(v3566)
   t12 = concat(0x0, ((v3591 == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3626)
   t14 = zext<?>(v3641)
   t15 = zext<?>(v3652)
   t16 = zext<?>(v3663)
   t17 = (v3653 << 0x17)
   t18 = (v3671 | v3490)
   t19 = (v3708 >> 0x2d)
   t20 = (v3710 >> 0x2e)
   t21 = concat(0x0, (((~(v3749) & ~(v3753)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3757)
   t23 = concat(0x0, ((v3778 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3782)
   t25 = zext<?>(v3790)
   t26 = concat(0x0, ((v3810 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3814)
   t28 = concat(0x0, ((v3833 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3841)
   t30 = zext<?>(v3920)
   t31 = zext<?>(v3929)
   t32 = zext<?>(v3938)
   t33 = (v3955 & v3678)
   t34 = zext<?>(v3964)
   t35 = (v3965 << 0x2e)
   t36 = (v3957 | v3973)
   t37 = (v4009 - v3980)
   t38 = (v4025 + v4017)
   t39 = (v4041 - v3980)
   t40 = (v4448 ^ v4444)
   t41 = (v4450 * v4444)
   t42 = (v4461 >> 0x3c)
   t43 = (v4470 >> 0x20)
   t44 = (v4472 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
   t45 = (v4479 ^ v4457)
   t46 = (v4495 ^ v4493)
   t47 = (v4497 * v4493)
   t48 = (v4508 >> 0x3c)
   t49 = (v4517 >> 0x20)
   t50 = (v4519 >> (zext<64>(extract<7:0>(v4510)) & 0x3f))
   t51 = (v4486 * v4444)
   t52 = (v4526 ^ v4504)
   t53 = (v4537 * v4493)
   t54 = (v4533 ^ v4544)
   t55 = (v4557 ^ v4555)
   t56 = (v4559 * v4555)
   t57 = (v4570 >> 0x3c)
   t58 = (v4579 >> 0x20)
   t59 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
   t60 = (v4595 ^ v4548)
   t61 = (v4588 ^ v4566)
   t62 = (v4604 * v4555)
   t63 = (v4611 ^ v4544)
   t64 = (v4622 ^ v4615)
   t65 = (v4624 | v4597)
   t66 = concat(extract<63:8>(v4671), ((v4676 == 1) ? 0x1 : 0x0))
   t67 = (v4682 ^ v4680)
   t68 = (v4684 * v4680)
   t69 = (v4695 >> 0x3c)
   t70 = (v4704 >> 0x20)
   t71 = (v4706 >> (zext<64>(extract<7:0>(v4697)) & 0x3f))
   t72 = (v4713 ^ v4691)
   t73 = (v4735 * v4680)
   t74 = (v4742 ^ v4544)
   t75 = concat(0x0, ((v4770 == 1) ? 0x1 : 0x0))
   t76 = (v4800 ^ v4798)
   t77 = (v4802 * v4798)
   t78 = (v4813 >> 0x3c)
   t79 = (v4822 >> 0x20)
   t80 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
   t81 = (v4831 ^ v4809)
   t82 = (v4838 * v4798)
   t83 = (v4845 ^ v4544)
   t84 = (v4885 + v4877)
   t85 = (v4903 ^ v4899)
   t86 = (v4905 * v4899)
   t87 = (v4916 >> 0x3c)
   t88 = (v4925 >> 0x20)
   t89 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
   t90 = (v4934 ^ v4912)
   t91 = (v4949 * v4899)
   t92 = (v4962 ^ v4960)
   t93 = (v4964 * v4960)
   t94 = (v4975 >> 0x3c)
   t95 = (v4984 >> 0x20)
   t96 = (v4986 >> (zext<64>(extract<7:0>(v4977)) & 0x3f))
   t97 = (v4993 ^ v4971)
   t98 = (v5000 * v4960)
   t99 = (v5007 ^ v4956)
  t100 = (v5018 ^ v5011)
  t101 = (v5029 ^ v5027)
  t102 = (v5031 * v5027)
  t103 = (v5042 >> 0x3c)
  t104 = (v5051 >> 0x20)
  t105 = (v5053 >> (zext<64>(extract<7:0>(v5044)) & 0x3f))
  t106 = (v5060 ^ v5038)
  t107 = (v5067 * v5027)
  t108 = (v5074 ^ v4956)
  t109 = (v5087 ^ v5085)
  t110 = (v5089 * v5085)
  t111 = (v5100 >> 0x3c)
  t112 = (v5109 >> 0x20)
  t113 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
  t114 = (v5125 ^ v5078)
  t115 = (v5127 | v5020)
  t116 = (v5118 ^ v5096)
  t117 = (v5141 * v5085)
  t118 = (v5148 ^ v4956)
  t119 = (v5159 ^ v5152)
  t120 = (v5161 | v5134)
  t121 = concat(0x0, ((v5220 == 1) ? 0x1 : 0x0))
  t122 = (v5228 ^ v5226)
  t123 = (v5230 * v5226)
  t124 = (v5241 >> 0x3c)
  t125 = (v5250 >> 0x20)
  t126 = (v5252 >> (zext<64>(extract<7:0>(v5243)) & 0x3f))
  t127 = (v5259 ^ v5237)
  t128 = (v5286 * v5226)
  t129 = (v5293 ^ v4956)
  t130 = (v5320 + v5312)
  t131 = (v5334 ^ v5330)
  t132 = (v5336 * v5330)
  t133 = (v5347 >> 0x3c)
  t134 = (v5356 >> 0x20)
  t135 = (v5358 >> (zext<64>(extract<7:0>(v5349)) & 0x3f))
  t136 = (v5374 ^ v5372)
  t137 = (v5376 * v5372)
  t138 = (v5387 >> 0x3c)
  t139 = (v5396 >> 0x20)
  t140 = (v5398 >> (zext<64>(extract<7:0>(v5389)) & 0x3f))
  t141 = (v5365 ^ v5343)
  t142 = (v5412 * v5330)
  t143 = (v5405 ^ v5383)
  t144 = (v5423 * v5372)
  t145 = (v5430 ^ v5419)
  t146 = (v5441 ^ v5434)
  t147 = (v5452 ^ v5450)
  t148 = (v5454 * v5450)
  t149 = (v5465 >> 0x3c)
  t150 = (v5474 >> 0x20)
  t151 = (v5476 >> (zext<64>(extract<7:0>(v5467)) & 0x3f))
  t152 = (v5483 ^ v5461)
  t153 = (v5490 * v5450)
  t154 = (v5497 ^ v5419)
  t155 = (v5508 ^ v5501)
  t156 = (v5510 | v5443)
  t157 = concat(0x0, ((v5576 == 1) ? 0x1 : 0x0))
  t158 = (v5589 ^ v5587)
  t159 = (v5591 * v5587)
  t160 = (v5602 >> 0x3c)
  t161 = (v5611 >> 0x20)
  t162 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
  t163 = (v5620 ^ v5598)
  t164 = (v5627 * v5587)
  t165 = (v5634 ^ v5419)
  t166 = concat(0x0, ((v5653 == 1) ? 0x1 : 0x0))
  t167 = (v5332 ^ v5681)
  t168 = (v5683 * v5681)
  t169 = (v5694 >> 0x3c)
  t170 = (v5703 >> 0x20)
  t171 = (v5705 >> (zext<64>(extract<7:0>(v5696)) & 0x3f))
  t172 = (v5712 ^ v5690)
  t173 = (v5719 * v5681)
  t174 = (v5726 ^ v5419)
  t175 = (v5769 + v5761)
  t176 = (v5954 + v4849)
  t177 = (v5998 * v6000)
  t178 = (v6000 * v6023)
  t179 = (v6025 + v2878)
  t180 = (v6285 - v6287)
  t181 = (v6315 + v6287)
  t182 = (v6353 - v6355)
  t183 = (v6365 + v6357)
  t184 = (v6377 + v6387)
  t185 = (v6486 - v6484)
  t186 = (v6496 + v6484)
  t187 = (v7504 ^ v7502)
  t188 = (v7506 * v7502)
  t189 = (v7517 >> 0x3c)
  t190 = (v7526 >> 0x20)
  t191 = (v7528 >> (zext<64>(extract<7:0>(v7519)) & 0x3f))
  t192 = (v7544 ^ v7542)
  t193 = (v7546 * v7542)
  t194 = (v7557 >> 0x3c)
  t195 = (v7566 >> 0x20)
  t196 = (v7568 >> (zext<64>(extract<7:0>(v7559)) & 0x3f))
  t197 = (v7535 ^ v7513)
  t198 = (v7582 * v7502)
  t199 = (v7575 ^ v7553)
  t200 = (v7593 * v7542)
  t201 = (v7606 ^ v7604)
  t202 = (v7608 * v7604)
  t203 = (v7619 >> 0x3c)
  t204 = (v7628 >> 0x20)
  t205 = (v7630 >> (zext<64>(extract<7:0>(v7621)) & 0x3f))
  t206 = (v7637 ^ v7615)
  t207 = (v7644 * v7604)
  t208 = (v7651 ^ v7589)
  t209 = (v7664 ^ v7662)
  t210 = (v7666 * v7662)
  t211 = (v7677 >> 0x3c)
  t212 = (v7686 >> 0x20)
  t213 = (v7688 >> (zext<64>(extract<7:0>(v7679)) & 0x3f))
  t214 = (v7702 ^ v7655)
  t215 = (v7695 ^ v7673)
  t216 = (v7711 * v7662)
  t217 = (v7718 ^ v7589)
  t218 = (v7729 ^ v7722)
  t219 = (v7600 ^ v7589)
  t220 = (v7756 + v7738)
  t221 = (v7731 | v7704)
  t222 = concat(0x0, ((v7778 == 1) ? 0x1 : 0x0))
  t223 = (v6864 ^ v7782)
  t224 = (v7784 * v7782)
  t225 = (v7795 >> 0x3c)
  t226 = (v7804 >> 0x20)
  t227 = (v7806 >> (zext<64>(extract<7:0>(v7797)) & 0x3f))
  t228 = (v7813 ^ v7791)
  t229 = (v7833 * v7782)
  t230 = (v7840 ^ v7589)
  t231 = concat(0x0, ((v7866 == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v7912)
  t233 = (v7758 * v7913)
  t234 = (v8178 - v8150)
  t235 = (v8277 - v8284)
  t236 = (v8300 + v8292)
  t237 = (v8312 ^ v8310)
  t238 = (v8314 * v8310)
  t239 = (v8325 >> 0x3c)
  t240 = (v8334 >> 0x20)
  t241 = (v8336 >> (zext<64>(extract<7:0>(v8327)) & 0x3f))
  t242 = (v8343 ^ v8321)
  t243 = (v8362 * v8310)
  t244 = (v8375 ^ v8373)
  t245 = (v8377 * v8373)
  t246 = (v8388 >> 0x3c)
  t247 = (v8397 >> 0x20)
  t248 = (v8399 >> (zext<64>(extract<7:0>(v8390)) & 0x3f))
  t249 = (v8406 ^ v8384)
  t250 = (v8413 * v8373)
  t251 = (v8369 ^ v8420)
  t252 = (v8433 ^ v8431)
  t253 = (v8435 * v8431)
  t254 = (v8446 >> 0x3c)
  t255 = (v8455 >> 0x20)
  t256 = (v8457 >> (zext<64>(extract<7:0>(v8448)) & 0x3f))
  t257 = (v8471 ^ v8424)
  t258 = (v8464 ^ v8442)
  t259 = (v8480 * v8431)
  t260 = (v8487 ^ v8420)
  t261 = (v8498 ^ v8491)
  t262 = (v8518 - v8354)
  t263 = (v8500 | v8473)
  t264 = concat(0x0, ((v8550 == 1) ? 0x1 : 0x0))
  t265 = (v8574 ^ v8572)
  t266 = (v8576 * v8572)
  t267 = (v8587 >> 0x3c)
  t268 = (v8596 >> 0x20)
  t269 = (v8598 >> (zext<64>(extract<7:0>(v8589)) & 0x3f))
  t270 = (v8605 ^ v8583)
  t271 = (v8612 * v8572)
  t272 = (v8619 ^ v8420)
  t273 = (v8630 ^ v8623)
  t274 = concat(0x0, ((v8637 == 1) ? 0x1 : 0x0))
  t275 = (v6934 ^ v8676)
  t276 = (v8678 * v8676)
  t277 = (v8689 >> 0x3c)
  t278 = (v8698 >> 0x20)
  t279 = (v8700 >> (zext<64>(extract<7:0>(v8691)) & 0x3f))
  t280 = (v8707 ^ v8685)
  t281 = (v8714 * v8676)
  t282 = (v8721 ^ v8420)
  t283 = (v8725 - v8354)
  t284 = (v8790 + v8740)
  t285 = (v9046 - v9038)
  t286 = (v9152 - v8354)
  t287 = (v9186 + v9178)
  t288 = (v9038 + v6688)
  t289 = (v9212 + v9204)
  t290 = (v9256 - v9249)
  t291 = (v9266 + v9258)
  t292 = (v9421 * v9417)
  t293 = (v9435 * v9419)
  t294 = (v9441 * v9419)
  t295 = (v9509 - v9511)
  t296 = concat(extract<63:8>(v9419), 0x1)
  t297 = (v9534 | v8545)
  t298 = concat(extract<63:8>(v9501), ((v9541 == 0) ? 0x1 : 0x0))
  t299 = concat(extract<63:8>(v9501), (((v9541 == 0) ? 0x1 : 0x0) | 0x1))
  t300 = concat(extract<63:8>(v9501), ((((v9541 == 0) ? 0x1 : 0x0) | 0x1) & 0x29))
  t301 = zext<?>(v9597)
  t302 = (v9600 * v9513)
  t303 = (v9607 + v9511)
  t304 = (v9641 - v9639)
  t305 = (v9643 - v9632)
  t306 = (v9659 + v9651)
  t307 = (v9145 - v9717)
  t308 = (v9727 + v9719)
  t309 = (v9717 + v6688)
  t310 = (v9747 + v9745)
  t311 = (v9780 * v9782)
  t312 = (v9788 * v9782)
  t313 = (v9794 + v9790)
  t314 = (v9816 + v9808)
  t315 = (v9838 + v9830)
  t316 = (v9860 + v9852)
  t317 = (v9882 + v9874)
  t318 = (v9784 + v6895)
  t319 = (v9944 + v9936)
  t320 = (v9946 + v9545)
  t321 = extract<63:56>(v2048)
  t322 = extract<55:48>(v2048)
  t323 = extract<47:40>(v2048)
  t324 = extract<39:32>(v2048)
  t325 = extract<31:24>(v2048)
  t326 = extract<23:16>(v2048)
  t327 = extract<15:8>(v2048)
  t328 = extract<63:56>(v2050)
  t329 = extract<55:48>(v2050)
  t330 = extract<47:40>(v2050)
  t331 = extract<39:32>(v2050)
  t332 = extract<31:24>(v2050)
  t333 = extract<23:16>(v2050)
  t334 = extract<15:8>(v2050)
  t335 = extract<63:56>(v2054)
  t336 = extract<55:48>(v2054)
  t337 = extract<47:40>(v2054)
  t338 = extract<39:32>(v2054)
  t339 = extract<31:24>(v2054)
  t340 = extract<23:16>(v2054)
  t341 = extract<15:8>(v2054)
  t342 = extract<63:56>(v2058)
  t343 = extract<55:48>(v2058)
  t344 = extract<47:40>(v2058)
  t345 = extract<39:32>(v2058)
  t346 = extract<31:24>(v2058)
  t347 = extract<23:16>(v2058)
  t348 = extract<15:8>(v2058)
  t349 = extract<63:56>(v2056)
  t350 = extract<55:48>(v2056)
  t351 = extract<47:40>(v2056)
  t352 = extract<39:32>(v2056)
  t353 = extract<31:24>(v2056)
  t354 = extract<23:16>(v2056)
  t355 = extract<15:8>(v2056)
  t356 = extract<63:56>(v2051)
  t357 = extract<55:48>(v2051)
  t358 = extract<47:40>(v2051)
  t359 = extract<39:32>(v2051)
  t360 = extract<31:24>(v2051)
  t361 = extract<23:16>(v2051)
  t362 = extract<15:8>(v2051)
  t363 = extract<63:56>(v2053)
  t364 = extract<55:48>(v2053)
  t365 = extract<47:40>(v2053)
  t366 = extract<39:32>(v2053)
  t367 = extract<31:24>(v2053)
  t368 = extract<23:16>(v2053)
  t369 = extract<15:8>(v2053)
  t370 = extract<63:56>(v2055)
  t371 = extract<55:48>(v2055)
  t372 = extract<47:40>(v2055)
  t373 = extract<39:32>(v2055)
  t374 = extract<31:24>(v2055)
  t375 = extract<23:16>(v2055)
  t376 = extract<15:8>(v2055)
  t377 = extract<63:56>(v2057)
  t378 = extract<55:48>(v2057)
  t379 = extract<47:40>(v2057)
  t380 = extract<39:32>(v2057)
  t381 = extract<31:24>(v2057)
  t382 = extract<23:16>(v2057)
  t383 = extract<15:8>(v2057)
  t384 = extract<63:56>(v2403)
  t385 = extract<55:48>(v2403)
  t386 = extract<47:40>(v2403)
  t387 = extract<39:32>(v2403)
  t388 = extract<31:24>(v2403)
  t389 = extract<23:16>(v2403)
  t390 = extract<15:8>(v2403)
  t391 = extract<63:56>(v2059)
  t392 = extract<55:48>(v2059)
  t393 = extract<47:40>(v2059)
  t394 = extract<39:32>(v2059)
  t395 = extract<31:24>(v2059)
  t396 = extract<23:16>(v2059)
  t397 = extract<15:8>(v2059)
  t398 = extract<63:56>(v2049)
  t399 = extract<55:48>(v2049)
  t400 = extract<47:40>(v2049)
  t401 = extract<39:32>(v2049)
  t402 = extract<31:24>(v2049)
  t403 = extract<23:16>(v2049)
  t404 = extract<15:8>(v2049)
  t405 = extract<63:56>(v2805)
  t406 = extract<55:48>(v2805)
  t407 = extract<47:40>(v2805)
  t408 = extract<39:32>(v2805)
  t409 = extract<31:24>(v2805)
  t410 = extract<23:16>(v2805)
  t411 = extract<15:8>(v2805)
  t412 = extract<63:56>(v2818)
  t413 = extract<55:48>(v2818)
  t414 = extract<47:40>(v2818)
  t415 = extract<39:32>(v2818)
  t416 = extract<31:24>(v2818)
  t417 = extract<23:16>(v2818)
  t418 = extract<15:8>(v2818)
  t419 = extract<63:56>(v2831)
  t420 = extract<55:48>(v2831)
  t421 = extract<47:40>(v2831)
  t422 = extract<39:32>(v2831)
  t423 = extract<31:24>(v2831)
  t424 = extract<23:16>(v2831)
  t425 = extract<15:8>(v2831)
  t426 = extract<63:56>(v2995)
  t427 = extract<55:48>(v2995)
  t428 = extract<47:40>(v2995)
  t429 = extract<39:32>(v2995)
  t430 = extract<31:24>(v2995)
  t431 = extract<23:16>(v2995)
  t432 = extract<15:8>(v2995)
  t433 = extract<63:56>(v3008)
  t434 = extract<55:48>(v3008)
  t435 = extract<47:40>(v3008)
  t436 = extract<39:32>(v3008)
  t437 = extract<31:24>(v3008)
  t438 = extract<23:16>(v3008)
  t439 = extract<15:8>(v3008)
  t440 = extract<63:56>(v3021)
  t441 = extract<55:48>(v3021)
  t442 = extract<47:40>(v3021)
  t443 = extract<39:32>(v3021)
  t444 = extract<31:24>(v3021)
  t445 = extract<23:16>(v3021)
  t446 = extract<15:8>(v3021)
  t447 = extract<31:0>(v2950)
  t448 = extract<63:56>(v2950)
  t449 = extract<55:48>(v2950)
  t450 = extract<47:40>(v2950)
  t451 = extract<39:32>(v2950)
  t452 = extract<31:24>(v2950)
  t453 = extract<23:16>(v2950)
  t454 = extract<15:8>(v2950)
  t455 = (v3400 & 0x7fffff)
  t456 = (v3400 + 0x1eb665)
  t457 = (v3480 & 0x7fffff)
  t458 = extract<31:0>(v3497)
  t459 = -(v3460)
  t460 = (v3529 + extract<31:0>(v3553))
  t461 = (v3555 & 0x7fffff)
  t462 = (v3489 - 0x1eb665)
  t463 = extract<31:24>(v3626)
  t464 = extract<23:16>(v3626)
  t465 = extract<15:8>(v3626)
  t466 = (v3555 + extract<31:0>(v3597))
  t467 = (0x7f298f + v3641)
  t468 = (v3652 & 0x7fffff)
  t469 = -(v3566)
  t470 = (extract<31:0>(v3497) + extract<31:0>(v3553))
  t471 = (v3757 & 0x7fffff)
  t472 = (extract<31:0>(v3780) & extract<31:0>(v3553))
  t473 = (v3782 | extract<31:0>(v3755))
  t474 = (v3641 & 0x7fffff)
  t475 = (extract<31:0>(v3812) & extract<31:0>(v3597))
  t476 = (v3663 - 0x7f298f)
  t477 = (extract<31:0>(v3839) | v3814)
  t478 = extract<31:0>(v3733)
  t479 = (v3920 + v3790)
  t480 = (v3929 + v3841)
  t481 = (v3938 + 0x2df7e)
  t482 = extract<63:56>(v3980)
  t483 = extract<55:48>(v3980)
  t484 = extract<47:40>(v3980)
  t485 = extract<39:32>(v3980)
  t486 = extract<31:24>(v3980)
  t487 = extract<23:16>(v3980)
  t488 = extract<15:8>(v3980)
  t489 = extract<63:56>(v4071)
  t490 = extract<55:48>(v4071)
  t491 = extract<47:40>(v4071)
  t492 = extract<39:32>(v4071)
  t493 = extract<31:24>(v4071)
  t494 = extract<23:16>(v4071)
  t495 = extract<15:8>(v4071)
  t496 = (v4755 - v4762)
  t497 = extract<63:56>(v4849)
  t498 = extract<55:48>(v4849)
  t499 = extract<47:40>(v4849)
  t500 = extract<39:32>(v4849)
  t501 = extract<31:24>(v4849)
  t502 = extract<23:16>(v4849)
  t503 = extract<15:8>(v4849)
  t504 = (v5638 - v5645)
  t505 = extract<63:56>(v6002)
  t506 = extract<55:48>(v6002)
  t507 = extract<47:40>(v6002)
  t508 = extract<39:32>(v6002)
  t509 = extract<31:24>(v6002)
  t510 = extract<23:16>(v6002)
  t511 = extract<15:8>(v6002)
  t512 = extract<63:56>(v6319)
  t513 = extract<55:48>(v6319)
  t514 = extract<47:40>(v6319)
  t515 = extract<39:32>(v6319)
  t516 = extract<31:24>(v6319)
  t517 = extract<23:16>(v6319)
  t518 = extract<15:8>(v6319)
  t519 = extract<63:56>(v6391)
  t520 = extract<55:48>(v6391)
  t521 = extract<47:40>(v6391)
  t522 = extract<39:32>(v6391)
  t523 = extract<31:24>(v6391)
  t524 = extract<23:16>(v6391)
  t525 = extract<15:8>(v6391)
  t526 = extract<63:56>(v6465)
  t527 = extract<55:48>(v6465)
  t528 = extract<47:40>(v6465)
  t529 = extract<39:32>(v6465)
  t530 = extract<31:24>(v6465)
  t531 = extract<23:16>(v6465)
  t532 = extract<15:8>(v6465)
  t533 = extract<63:56>(v6500)
  t534 = extract<55:48>(v6500)
  t535 = extract<47:40>(v6500)
  t536 = extract<39:32>(v6500)
  t537 = extract<31:24>(v6500)
  t538 = extract<23:16>(v6500)
  t539 = extract<15:8>(v6500)
  t540 = extract<63:56>(v6661)
  t541 = extract<55:48>(v6661)
  t542 = extract<47:40>(v6661)
  t543 = extract<39:32>(v6661)
  t544 = extract<31:24>(v6661)
  t545 = extract<23:16>(v6661)
  t546 = extract<15:8>(v6661)
  t547 = extract<63:56>(v6701)
  t548 = extract<55:48>(v6701)
  t549 = extract<47:40>(v6701)
  t550 = extract<39:32>(v6701)
  t551 = extract<31:24>(v6701)
  t552 = extract<23:16>(v6701)
  t553 = extract<15:8>(v6701)
  t554 = extract<63:56>(v6908)
  t555 = extract<55:48>(v6908)
  t556 = extract<47:40>(v6908)
  t557 = extract<39:32>(v6908)
  t558 = extract<31:24>(v6908)
  t559 = extract<23:16>(v6908)
  t560 = extract<15:8>(v6908)
  t561 = extract<63:56>(v6921)
  t562 = extract<55:48>(v6921)
  t563 = extract<47:40>(v6921)
  t564 = extract<39:32>(v6921)
  t565 = extract<31:24>(v6921)
  t566 = extract<23:16>(v6921)
  t567 = extract<15:8>(v6921)
  t568 = extract<63:56>(v6936)
  t569 = extract<55:48>(v6936)
  t570 = extract<47:40>(v6936)
  t571 = extract<39:32>(v6936)
  t572 = extract<31:24>(v6936)
  t573 = extract<23:16>(v6936)
  t574 = extract<15:8>(v6936)
  t575 = extract<63:56>(v7738)
  t576 = extract<55:48>(v7738)
  t577 = extract<47:40>(v7738)
  t578 = extract<39:32>(v7738)
  t579 = extract<31:24>(v7738)
  t580 = extract<23:16>(v7738)
  t581 = extract<15:8>(v7738)
  t582 = (v7844 - v7851)
  t583 = (extract<31:0>(v7870) & extract<31:0>(v7780))
  t584 = extract<63:56>(v7913)
  t585 = extract<55:48>(v7913)
  t586 = extract<47:40>(v7913)
  t587 = extract<39:32>(v7913)
  t588 = extract<31:24>(v7912)
  t589 = extract<23:16>(v7912)
  t590 = extract<15:8>(v7912)
  t591 = extract<63:56>(v8545)
  t592 = extract<55:48>(v8545)
  t593 = extract<47:40>(v8545)
  t594 = extract<39:32>(v8545)
  t595 = extract<31:24>(v8545)
  t596 = extract<23:16>(v8545)
  t597 = extract<15:8>(v8545)
  t598 = extract<63:56>(v8632)
  t599 = extract<55:48>(v8632)
  t600 = extract<47:40>(v8632)
  t601 = extract<39:32>(v8632)
  t602 = extract<31:24>(v8632)
  t603 = extract<23:16>(v8632)
  t604 = extract<15:8>(v8632)
  t605 = extract<63:56>(v9226)
  t606 = extract<55:48>(v9226)
  t607 = extract<47:40>(v9226)
  t608 = extract<39:32>(v9226)
  t609 = extract<31:24>(v9226)
  t610 = extract<23:16>(v9226)
  t611 = extract<15:8>(v9226)
  t612 = extract<63:56>(v9545)
  t613 = extract<55:48>(v9545)
  t614 = extract<47:40>(v9545)
  t615 = extract<39:32>(v9545)
  t616 = extract<31:24>(v9545)
  t617 = extract<23:16>(v9545)
  t618 = extract<15:8>(v9545)
  t619 = extract<63:56>(v9501)
  t620 = extract<55:48>(v9501)
  t621 = extract<47:40>(v9501)
  t622 = extract<39:32>(v9501)
  t623 = extract<31:24>(v9501)
  t624 = extract<23:16>(v9501)
  t625 = extract<15:8>(v9501)
  t626 = ((((v9541 == 0) ? 0x1 : 0x0) | 0x1) & 0x29)
  t627 = zext<?>(v9596)
  t628 = extract<63:56>(v9611)
  t629 = extract<55:48>(v9611)
  t630 = extract<47:40>(v9611)
  t631 = extract<39:32>(v9611)
  t632 = extract<31:24>(v9611)
  t633 = extract<23:16>(v9611)
  t634 = extract<15:8>(v9611)
  t635 = extract<63:56>(v9761)
  t636 = extract<55:48>(v9761)
  t637 = extract<47:40>(v9761)
  t638 = extract<39:32>(v9761)
  t639 = extract<31:24>(v9761)
  t640 = extract<23:16>(v9761)
  t641 = extract<15:8>(v9761)
  t642 = extract<63:56>(v10000)
  t643 = extract<55:48>(v10000)
  t644 = extract<47:40>(v10000)
  t645 = extract<39:32>(v10000)
  t646 = extract<31:24>(v10000)
  t647 = extract<23:16>(v10000)
  t648 = extract<15:8>(v10000)
  t649 = extract<63:56>(v10008)
  t650 = extract<55:48>(v10008)
  t651 = extract<47:40>(v10008)
  t652 = extract<39:32>(v10008)
  t653 = extract<31:24>(v10008)
  t654 = extract<23:16>(v10008)
  t655 = extract<15:8>(v10008)
  t656 = extract<63:56>(v10040)
  t657 = extract<55:48>(v10040)
  t658 = extract<47:40>(v10040)
  t659 = extract<39:32>(v10040)
  t660 = extract<31:24>(v10040)
  t661 = extract<23:16>(v10040)
  t662 = extract<15:8>(v10040)
  t663 = extract<63:56>(v10038)
  t664 = extract<55:48>(v10038)
  t665 = extract<47:40>(v10038)
  t666 = extract<39:32>(v10038)
  t667 = extract<31:24>(v10038)
  t668 = extract<23:16>(v10038)
  t669 = extract<15:8>(v10038)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410dff8e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14176b00d: mov rbp, rsp
    rbp = v2770;

    // 0x14176b017: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14176b01f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14176b02b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14176b037: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14176b040: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14176b05a: mov rsi, rcx
    rsi = v2863;

    // 0x14176b089: mov r10, rsi
    r10 = v2865;

    // 0x14176b0ac: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x14176b0b8: mov r11, rdi
    r11 = v2952;

    // 0x14176b0bf: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14176b0ce: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14176b0da: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14176b0e2: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x14176b0ee: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14176b0fd: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14176b14c: mov rdi, rdx
    rdi = v3113;

    // 0x14176b167: mov rdx, rsi
    rdx = v2967;

    // 0x14176b170: sub rdx, r8
    rdx = v3158;

    // 0x14176b1a8: sub rdx, r8
    rdx = v3214;

    // 0x14176b1ab: sub rdx, rcx
    rdx = v3226;

    // 0x14176b1bb: add r8, rax
    r8 = v3036;

    // 0x14176b1be: add r8, rcx
    r8 = v3252;

    // 0x14176b1c5: mov rdi, rbx
    rdi = v2993;

    // 0x14176b1cc: mov rcx, rbx
    rcx = v2993;

    // 0x14176b1dd: mov rax, rcx
    rax = v3287;

    // 0x14176b1e3: mov rbx, rax
    rbx = v3298;

    // 0x14176b1e6: add r8, rsi
    r8 = v3260;

    // 0x14176b20f: mov rdi, rax
    rdi = v3347;

    // 0x14176b212: add rdi, rbx
    rdi = v3303;

    // 0x14176b219: mov r9, r14
    r9 = v2950;

    // 0x14176b228: lea r12d, [rdi + r14]
    r12 = t1;

    // 0x14176b22c: mov r11d, r12d
    r11 = t1;

    // 0x14176b22f: sub r12d, eax
    r12 = t1;

    // 0x14176b232: mov rax, r14
    rax = v2950;

    // 0x14176b239: shr rax, 0x16
    rax = t2;

    // 0x14176b23d: mov rsi, rdi
    rsi = v3354;

    // 0x14176b251: and r11d, ebx
    r11 = t3;

    // 0x14176b254: mov ecx, r12d
    rcx = t1;

    // 0x14176b257: and ecx, ebx
    rcx = t4;

    // 0x14176b25f: add r12d, r15d
    r12 = t5;

    // 0x14176b262: and r12d, ebx
    r12 = t6;

    // 0x14176b265: shr r9, 0x17
    r9 = t7;

    // 0x14176b269: mov rax, rdi
    rax = v3354;

    // 0x14176b27a: add eax, r9d
    rax = t8;

    // 0x14176b283: seta r8b
    r8 = t9;

    // 0x14176b287: add eax, r8d
    rax = t10;

    // 0x14176b28a: mov r13d, eax
    r13 = t10;

    // 0x14176b28d: and r13d, ebx
    r13 = t11;

    // 0x14176b290: sub eax, esi
    rax = t10;

    // 0x14176b298: setb r14b
    r14 = t12;

    // 0x14176b2a6: sub eax, r15d
    rax = t10;

    // 0x14176b2a9: mov ecx, eax
    rcx = t10;

    // 0x14176b2ab: and ecx, ebx
    rcx = t13;

    // 0x14176b2b0: add eax, r14d
    rax = t14;

    // 0x14176b2b8: add ecx, eax
    rcx = t15;

    // 0x14176b2ba: mov r10d, ecx
    r10 = t15;

    // 0x14176b2bd: and r10d, ebx
    r10 = t16;

    // 0x14176b2c0: shl rcx, 0x17
    rcx = t17;

    // 0x14176b2c4: or rcx, r12
    rcx = t18;

    // 0x14176b2c7: mov r11, rdi
    r11 = v3354;

    // 0x14176b2d4: mov r11, qword ptr [rbp - 0x10]
    r11 = v2950;

    // 0x14176b2d8: mov r12, r11
    r12 = v3708;

    // 0x14176b2db: shr r11, 0x2d
    r11 = t19;

    // 0x14176b2e6: shr r12, 0x2e
    r12 = t20;

    // 0x14176b2f1: seta r11b
    r11 = t21;

    // 0x14176b2f5: add r9d, r8d
    r9 = t22;

    // 0x14176b301: sete bl
    rbx = t23;

    // 0x14176b304: and ebx, r8d
    rbx = t24;

    // 0x14176b307: or ebx, r11d
    rbx = t25;

    // 0x14176b312: sete r8b
    r8 = t26;

    // 0x14176b316: and r8d, r14d
    r8 = t27;

    // 0x14176b324: setb al
    rax = t28;

    // 0x14176b327: or eax, r8d
    rax = t29;

    // 0x14176b350: add edx, r12d
    rdx = t30;

    // 0x14176b353: add edx, ebx
    rdx = t31;

    // 0x14176b355: add edx, eax
    rdx = t32;

    // 0x14176b357: sub edx, r9d
    rdx = t32;

    // 0x14176b364: and rsi, rcx
    rsi = t33;

    // 0x14176b367: add edx, 0x2df7e
    rdx = t34;

    // 0x14176b36d: shl rdx, 0x2e
    rdx = t35;

    // 0x14176b371: or rsi, rdx
    rsi = t36;

    // 0x14176b382: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2844;

    // 0x14176b390: sub rax, rsi
    rax = t37;

    // 0x14176b39d: add rcx, rax
    rcx = t38;

    // 0x14176b3a0: mov r13, qword ptr [rbp - 0x38]
    r13 = v3113;

    // 0x14176b3a8: mov rax, qword ptr [rbp - 0x30]
    rax = v2878;

    // 0x14176b3ac: sub rax, rsi
    rax = t39;

    // 0x14176b3af: sub rax, rcx
    rax = v4043;

    // 0x14176b3b2: add rcx, rsi
    rcx = v3980;

    // 0x14176b3ba: add rax, rcx
    rax = v4059;

    // 0x14176b3c7: mov r10, qword ptr [rbp - 0x70]
    r10 = v2993;

    // 0x14176b3cb: mov rsi, r10
    rsi = v4081;

    // 0x14176b3ce: xor rsi, rdx
    rsi = v4079;

    // 0x14176b3d5: mov rcx, rsi
    rcx = v4092;

    // 0x14176b3dc: mov rdi, rsi
    rdi = v4092;

    // 0x14176b3f3: mov r9, r10
    r9 = v4081;

    // 0x14176b3f6: xor r9, r8
    r9 = v4128;

    // 0x14176b3fd: mov rcx, r9
    rcx = v4139;

    // 0x14176b404: mov rsi, r9
    rsi = v4139;

    // 0x14176b426: mov r9, r10
    r9 = v4081;

    // 0x14176b429: mov r11, r10
    r11 = v4081;

    // 0x14176b42c: xor r9, r8
    r9 = v4190;

    // 0x14176b433: mov rcx, r9
    rcx = v4203;

    // 0x14176b43a: mov r10, r9
    r10 = v4203;

    // 0x14176b472: mov r9, r11
    r9 = v4194;

    // 0x14176b475: xor r9, rdi
    r9 = v4269;

    // 0x14176b47c: mov rcx, r9
    rcx = v4280;

    // 0x14176b483: mov r10, r9
    r10 = v4280;

    // 0x14176b4b7: mov r9, r11
    r9 = v4194;

    // 0x14176b4ba: xor r9, r8
    r9 = v4352;

    // 0x14176b4c1: mov rcx, r9
    rcx = v4363;

    // 0x14176b4c8: mov r10, r9
    r10 = v4363;

    // 0x14176b4f3: mov rbx, rcx
    rbx = v4424;

    // 0x14176b504: mov r11, qword ptr [rbp - 0x60]
    r11 = v3021;

    // 0x14176b508: mov rsi, r11
    rsi = v4446;

    // 0x14176b50b: xor rsi, r8
    rsi = t40;

    // 0x14176b50e: imul rsi, r8
    rsi = t41;

    // 0x14176b512: mov rcx, rsi
    rcx = v4457;

    // 0x14176b515: shr rcx, 0x3c
    rcx = t42;

    // 0x14176b519: mov rdi, rsi
    rdi = v4457;

    // 0x14176b51c: shr rdi, 0x20
    rdi = t43;

    // 0x14176b520: shr rdi, cl
    rdi = t44;

    // 0x14176b523: xor rdi, rsi
    rdi = t45;

    // 0x14176b530: mov r10, r11
    r10 = v4446;

    // 0x14176b533: xor r10, r9
    r10 = t46;

    // 0x14176b536: imul r10, r9
    r10 = t47;

    // 0x14176b53a: mov rcx, r10
    rcx = v4504;

    // 0x14176b53d: shr rcx, 0x3c
    rcx = t48;

    // 0x14176b541: mov rsi, r10
    rsi = v4504;

    // 0x14176b544: shr rsi, 0x20
    rsi = t49;

    // 0x14176b548: shr rsi, cl
    rsi = t50;

    // 0x14176b54b: imul rdi, r8
    rdi = t51;

    // 0x14176b54f: xor rsi, r10
    rsi = t52;

    // 0x14176b552: imul rsi, r9
    rsi = t53;

    // 0x14176b556: xor rdi, rsi
    rdi = t54;

    // 0x14176b563: mov r9, r11
    r9 = v4446;

    // 0x14176b566: xor r9, r8
    r9 = t55;

    // 0x14176b569: imul r9, r8
    r9 = t56;

    // 0x14176b56d: mov rcx, r9
    rcx = v4566;

    // 0x14176b570: shr rcx, 0x3c
    rcx = t57;

    // 0x14176b574: mov r10, r9
    r10 = v4566;

    // 0x14176b577: shr r10, 0x20
    r10 = t58;

    // 0x14176b57b: shr r10, cl
    r10 = t59;

    // 0x14176b588: xor rcx, rdi
    rcx = t60;

    // 0x14176b58b: xor r10, r9
    r10 = t61;

    // 0x14176b58e: imul r10, r8
    r10 = t62;

    // 0x14176b592: xor r10, rsi
    r10 = t63;

    // 0x14176b59f: xor rdi, r10
    rdi = t64;

    // 0x14176b5a9: mov r15, qword ptr [rbp - 0x18]
    r15 = v2952;

    // 0x14176b5be: sub rbx, rdx
    rbx = v4657;

    // 0x14176b5c5: or rdi, rcx
    rdi = t65;

    // 0x14176b5c8: sete dil
    rdi = t66;

    // 0x14176b5d6: mov r9, r11
    r9 = v4446;

    // 0x14176b5d9: xor r9, r8
    r9 = t67;

    // 0x14176b5dc: imul r9, r8
    r9 = t68;

    // 0x14176b5e0: mov rcx, r9
    rcx = v4691;

    // 0x14176b5e3: shr rcx, 0x3c
    rcx = t69;

    // 0x14176b5e7: mov r10, r9
    r10 = v4691;

    // 0x14176b5ea: shr r10, 0x20
    r10 = t70;

    // 0x14176b5ee: shr r10, cl
    r10 = t71;

    // 0x14176b5fb: mov r12, qword ptr [rbp - 0x40]
    r12 = v3305;

    // 0x14176b603: xor r10, r9
    r10 = t72;

    // 0x14176b606: imul r10, r8
    r10 = t73;

    // 0x14176b60a: mov rcx, r15
    rcx = v4637;

    // 0x14176b610: xor r10, rsi
    r10 = t74;

    // 0x14176b625: sete dil
    rdi = t75;

    // 0x14176b62e: mov r8, rdi
    r8 = v4778;

    // 0x14176b63f: mov rdi, r11
    rdi = v4446;

    // 0x14176b642: xor rdi, rax
    rdi = t76;

    // 0x14176b645: imul rdi, rax
    rdi = t77;

    // 0x14176b649: mov rcx, rdi
    rcx = v4809;

    // 0x14176b64c: shr rcx, 0x3c
    rcx = t78;

    // 0x14176b650: mov r9, rdi
    r9 = v4809;

    // 0x14176b653: shr r9, 0x20
    r9 = t79;

    // 0x14176b657: shr r9, cl
    r9 = t80;

    // 0x14176b65a: xor r9, rdi
    r9 = t81;

    // 0x14176b65d: imul r9, rax
    r9 = t82;

    // 0x14176b661: xor r9, rsi
    r9 = t83;

    // 0x14176b668: add rbx, rdx
    rbx = v4631;

    // 0x14176b66b: mov rax, r9
    rax = v4849;

    // 0x14176b66e: sub rax, rbx
    rax = v4875;

    // 0x14176b67b: add r15, rax
    r15 = t84;

    // 0x14176b68c: mov r11, qword ptr [rbp - 0x68]
    r11 = v2831;

    // 0x14176b690: mov rsi, r11
    rsi = v4901;

    // 0x14176b693: xor rsi, rdx
    rsi = t85;

    // 0x14176b696: imul rsi, rdx
    rsi = t86;

    // 0x14176b69a: mov rcx, rsi
    rcx = v4912;

    // 0x14176b69d: shr rcx, 0x3c
    rcx = t87;

    // 0x14176b6a1: mov rax, rsi
    rax = v4912;

    // 0x14176b6a4: shr rax, 0x20
    rax = t88;

    // 0x14176b6a8: shr rax, cl
    rax = t89;

    // 0x14176b6ab: add r15, rbx
    r15 = v4867;

    // 0x14176b6ae: xor rax, rsi
    rax = t90;

    // 0x14176b6b1: imul rax, rdx
    rax = t91;

    // 0x14176b6bf: mov rsi, r11
    rsi = v4901;

    // 0x14176b6c2: xor rsi, rdx
    rsi = t92;

    // 0x14176b6c5: imul rsi, rdx
    rsi = t93;

    // 0x14176b6c9: mov rcx, rsi
    rcx = v4971;

    // 0x14176b6cc: shr rcx, 0x3c
    rcx = t94;

    // 0x14176b6d0: mov r8, rsi
    r8 = v4971;

    // 0x14176b6d3: shr r8, 0x20
    r8 = t95;

    // 0x14176b6d7: shr r8, cl
    r8 = t96;

    // 0x14176b6da: xor r8, rsi
    r8 = t97;

    // 0x14176b6dd: imul r8, rdx
    r8 = t98;

    // 0x14176b6e1: xor r8, rax
    r8 = t99;

    // 0x14176b6ee: xor rdx, r8
    rdx = t100;

    // 0x14176b6fb: mov r9, r11
    r9 = v4901;

    // 0x14176b6fe: xor r9, r8
    r9 = t101;

    // 0x14176b701: imul r9, r8
    r9 = t102;

    // 0x14176b705: mov rcx, r9
    rcx = v5038;

    // 0x14176b708: shr rcx, 0x3c
    rcx = t103;

    // 0x14176b70c: mov rsi, r9
    rsi = v5038;

    // 0x14176b70f: shr rsi, 0x20
    rsi = t104;

    // 0x14176b713: shr rsi, cl
    rsi = t105;

    // 0x14176b716: xor rsi, r9
    rsi = t106;

    // 0x14176b719: imul rsi, r8
    rsi = t107;

    // 0x14176b71d: xor rsi, rax
    rsi = t108;

    // 0x14176b72a: mov r9, r11
    r9 = v4901;

    // 0x14176b72d: xor r9, r8
    r9 = t109;

    // 0x14176b730: imul r9, r8
    r9 = t110;

    // 0x14176b734: mov rcx, r9
    rcx = v5096;

    // 0x14176b737: shr rcx, 0x3c
    rcx = t111;

    // 0x14176b73b: mov r10, r9
    r10 = v5096;

    // 0x14176b73e: shr r10, 0x20
    r10 = t112;

    // 0x14176b742: shr r10, cl
    r10 = t113;

    // 0x14176b74f: xor rcx, rsi
    rcx = t114;

    // 0x14176b752: or rcx, rdx
    rcx = t115;

    // 0x14176b755: xor r10, r9
    r10 = t116;

    // 0x14176b758: imul r10, r8
    r10 = t117;

    // 0x14176b75c: xor r10, rax
    r10 = t118;

    // 0x14176b769: xor rdx, r10
    rdx = t119;

    // 0x14176b76c: mov rdi, r13
    rdi = v4035;

    // 0x14176b774: mov r12, r14
    r12 = v4000;

    // 0x14176b781: sub rsi, r15
    rsi = v5181;

    // 0x14176b796: or rdx, rcx
    rdx = t120;

    // 0x14176b799: sete r8b
    r8 = t121;

    // 0x14176b79d: mov r10, r8
    r10 = v5222;

    // 0x14176b7aa: mov r8, r11
    r8 = v4901;

    // 0x14176b7ad: xor r8, rdx
    r8 = t122;

    // 0x14176b7b0: imul r8, rdx
    r8 = t123;

    // 0x14176b7b4: mov rcx, r8
    rcx = v5237;

    // 0x14176b7b7: shr rcx, 0x3c
    rcx = t124;

    // 0x14176b7bb: mov r9, r8
    r9 = v5237;

    // 0x14176b7be: shr r9, 0x20
    r9 = t125;

    // 0x14176b7c2: shr r9, cl
    r9 = t126;

    // 0x14176b7c8: mov r11, r10
    r11 = v5266;

    // 0x14176b7d2: xor r9, r8
    r9 = t127;

    // 0x14176b7d5: imul r9, rdx
    r9 = t128;

    // 0x14176b7d9: xor r9, rax
    r9 = t129;

    // 0x14176b7dc: sub r9, r15
    r9 = v5297;

    // 0x14176b7df: sub r9, rsi
    r9 = v5304;

    // 0x14176b7ec: add rdx, r9
    rdx = t130;

    // 0x14176b7f9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2995;

    // 0x14176b7fd: mov r9, rdi
    r9 = v5332;

    // 0x14176b800: xor r9, r8
    r9 = t131;

    // 0x14176b803: imul r9, r8
    r9 = t132;

    // 0x14176b807: mov rcx, r9
    rcx = v5343;

    // 0x14176b80a: shr rcx, 0x3c
    rcx = t133;

    // 0x14176b80e: mov rax, r9
    rax = v5343;

    // 0x14176b811: shr rax, 0x20
    rax = t134;

    // 0x14176b815: shr rax, cl
    rax = t135;

    // 0x14176b822: mov rbx, rdi
    rbx = v5332;

    // 0x14176b825: xor rbx, r10
    rbx = t136;

    // 0x14176b828: imul rbx, r10
    rbx = t137;

    // 0x14176b82c: mov rcx, rbx
    rcx = v5383;

    // 0x14176b82f: shr rcx, 0x3c
    rcx = t138;

    // 0x14176b833: mov r14, rbx
    r14 = v5383;

    // 0x14176b836: shr r14, 0x20
    r14 = t139;

    // 0x14176b83a: shr r14, cl
    r14 = t140;

    // 0x14176b83d: xor rax, r9
    rax = t141;

    // 0x14176b840: imul rax, r8
    rax = t142;

    // 0x14176b844: xor r14, rbx
    r14 = t143;

    // 0x14176b847: imul r14, r10
    r14 = t144;

    // 0x14176b84b: xor r14, rax
    r14 = t145;

    // 0x14176b858: xor r8, r14
    r8 = t146;

    // 0x14176b865: mov r10, rdi
    r10 = v5332;

    // 0x14176b868: xor r10, r9
    r10 = t147;

    // 0x14176b86b: imul r10, r9
    r10 = t148;

    // 0x14176b86f: mov rcx, r10
    rcx = v5461;

    // 0x14176b872: shr rcx, 0x3c
    rcx = t149;

    // 0x14176b876: mov rbx, r10
    rbx = v5461;

    // 0x14176b879: shr rbx, 0x20
    rbx = t150;

    // 0x14176b87d: shr rbx, cl
    rbx = t151;

    // 0x14176b880: xor rbx, r10
    rbx = t152;

    // 0x14176b883: imul rbx, r9
    rbx = t153;

    // 0x14176b887: xor rbx, rax
    rbx = t154;

    // 0x14176b894: xor rcx, rbx
    rcx = t155;

    // 0x14176b89e: mov r11, r12
    r11 = v5179;

    // 0x14176b8a1: mov r9, qword ptr [rbp - 8]
    r9 = v2865;

    // 0x14176b8ac: add r12, r15
    r12 = v4941;

    // 0x14176b8b9: sub r10, r12
    r10 = v5544;

    // 0x14176b8c7: or rcx, r8
    rcx = t156;

    // 0x14176b8ca: sete bl
    rbx = t157;

    // 0x14176b8da: mov r9, rdi
    r9 = v5332;

    // 0x14176b8dd: xor r9, r8
    r9 = t158;

    // 0x14176b8e0: imul r9, r8
    r9 = t159;

    // 0x14176b8e4: mov rcx, r9
    rcx = v5598;

    // 0x14176b8e7: shr rcx, 0x3c
    rcx = t160;

    // 0x14176b8eb: mov r14, r9
    r14 = v5598;

    // 0x14176b8ee: shr r14, 0x20
    r14 = t161;

    // 0x14176b8f2: shr r14, cl
    r14 = t162;

    // 0x14176b8f5: xor r14, r9
    r14 = t163;

    // 0x14176b8f8: imul r14, r8
    r14 = t164;

    // 0x14176b8fc: xor r14, rax
    r14 = t165;

    // 0x14176b912: sete r8b
    r8 = t166;

    // 0x14176b91c: mov r14, r8
    r14 = v5661;

    // 0x14176b92d: xor rdi, r8
    rdi = t167;

    // 0x14176b930: imul rdi, r8
    rdi = t168;

    // 0x14176b934: mov rcx, rdi
    rcx = v5690;

    // 0x14176b937: shr rcx, 0x3c
    rcx = t169;

    // 0x14176b93b: mov r9, rdi
    r9 = v5690;

    // 0x14176b93e: shr r9, 0x20
    r9 = t170;

    // 0x14176b942: shr r9, cl
    r9 = t171;

    // 0x14176b945: xor r9, rdi
    r9 = t172;

    // 0x14176b948: imul r9, r8
    r9 = t173;

    // 0x14176b94c: xor r9, rax
    r9 = t174;

    // 0x14176b94f: sub r9, r15
    r9 = v5730;

    // 0x14176b952: sub r9, rsi
    r9 = v5737;

    // 0x14176b955: sub r9, rdx
    r9 = v5745;

    // 0x14176b958: sub r9, r10
    r9 = v5753;

    // 0x14176b965: add rax, r9
    rax = t175;

    // 0x14176b968: add r12, qword ptr [rbp - 0x78]
    r12 = v2792;

    // 0x14176b96c: add r12, r10
    r12 = v5779;

    // 0x14176b980: add rcx, rax
    rcx = v5797;

    // 0x14176b9ba: or rax, qword ptr [rbp - 0x58]
    rax = v3083;

    // 0x14176b9cc: mov rax, qword ptr [rbp - 0x28]
    rax = v2980;

    // 0x14176b9d3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4639;

    // 0x14176b9e9: mov r8, qword ptr [rbp - 0x48]
    r8 = v4424;

    // 0x14176b9f1: add r9, rax
    r9 = v5901;

    // 0x14176b9f4: sub rax, rcx
    rax = v5901;

    // 0x14176ba04: add rsi, qword ptr [rbp - 0x40]
    rsi = t176;

    // 0x14176ba08: mov rax, qword ptr [rbp - 0x18]
    rax = v4778;

    // 0x14176ba14: or rax, rdx
    rax = v5911;

    // 0x14176ba17: mov r11, rax
    r11 = v5987;

    // 0x14176ba28: mov r10, qword ptr [rbp - 0x50]
    r10 = v3980;

    // 0x14176ba2c: imul rdx, r10
    rdx = t177;

    // 0x14176ba34: mov rdx, r10
    rdx = v6000;

    // 0x14176ba45: imul r10, rcx
    r10 = t178;

    // 0x14176ba55: mov r13, qword ptr [rbp - 0x70]
    r13 = v2993;

    // 0x14176ba59: add r13, r10
    r13 = v6025;

    // 0x14176ba5c: add r10, qword ptr [rbp - 0x30]
    r10 = t179;

    // 0x14176ba60: add r13, rdx
    r13 = v6041;

    // 0x14176ba63: add r10, rdx
    r10 = v6049;

    // 0x14176ba7e: add r12, rax
    r12 = v6079;

    // 0x14176ba85: mov rcx, r11
    rcx = v5994;

    // 0x14176ba8c: sub rax, r12
    rax = v6075;

    // 0x14176ba99: add r15, rax
    r15 = v6114;

    // 0x14176ba9c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5191;

    // 0x14176baa7: sub rax, r15
    rax = v6106;

    // 0x14176bab4: add r14, rax
    r14 = v6138;

    // 0x14176bab7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5266;

    // 0x14176bac2: sub rax, r14
    rax = v6130;

    // 0x14176bacf: add rbx, rax
    rbx = v6162;

    // 0x14176bad2: mov r11, qword ptr [rbp - 0x38]
    r11 = v5554;

    // 0x14176bada: sub rax, rbx
    rax = v6154;

    // 0x14176bae7: add r8, rax
    r8 = v6186;

    // 0x14176baea: or rdx, rdi
    rdx = v6148;

    // 0x14176baed: or rdx, rcx
    rdx = v6093;

    // 0x14176baf0: mov rax, r13
    rax = v6057;

    // 0x14176baf7: sub r10, rdx
    r10 = v6065;

    // 0x14176bafe: mov rcx, r11
    rcx = v6172;

    // 0x14176bb01: sub rax, rdx
    rax = v6210;

    // 0x14176bb04: sub rax, r10
    rax = v6230;

    // 0x14176bb07: mov r13, qword ptr [rbp - 0x80]
    r13 = v5661;

    // 0x14176bb0f: mov r11, rax
    r11 = v6248;

    // 0x14176bb1a: or r13, rcx
    r13 = v6228;

    // 0x14176bb1d: mov r8, qword ptr [rbp - 8]
    r8 = v5881;

    // 0x14176bb21: or r8, rdi
    r8 = v6276;

    // 0x14176bb24: mov rax, qword ptr [rbp - 0xc8]
    rax = v2805;

    // 0x14176bb2b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3008;

    // 0x14176bb32: sub rax, rcx
    rax = t180;

    // 0x14176bb35: or r8, r13
    r8 = v6278;

    // 0x14176bb3c: imul rax, r8
    rax = v6289;

    // 0x14176bb40: add rax, rcx
    rax = t181;

    // 0x14176bb43: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2673;

    // 0x14176bb4a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5809;

    // 0x14176bb55: mov rax, qword ptr [rbp - 0xd0]
    rax = v2818;

    // 0x14176bb5c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5830;

    // 0x14176bb63: sub rax, rdi
    rax = t182;

    // 0x14176bb70: add rcx, rax
    rcx = t183;

    // 0x14176bb80: mov rdi, qword ptr [rbp - 8]
    rdi = v6297;

    // 0x14176bb84: imul rcx, rdi
    rcx = v6367;

    // 0x14176bb88: add rax, rcx
    rax = t184;

    // 0x14176bb8f: mov rax, qword ptr [rbp - 0xb8]
    rax = v2967;

    // 0x14176bba8: add rcx, rax
    rcx = v6410;

    // 0x14176bbb2: add rsi, qword ptr [rbp - 0x18]
    rsi = v6002;

    // 0x14176bbb6: add rsi, rdx
    rsi = v6441;

    // 0x14176bbb9: add rsi, r10
    rsi = v6449;

    // 0x14176bbbc: add r11, rsi
    r11 = v6457;

    // 0x14176bbc6: mov rax, qword ptr [rbp - 0x68]
    rax = v2831;

    // 0x14176bbca: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3021;

    // 0x14176bbce: sub rcx, rax
    rcx = t185;

    // 0x14176bbd1: imul rcx, rdi
    rcx = v6488;

    // 0x14176bbd5: add rcx, rax
    rcx = t186;

    // 0x14176bbff: add rcx, rax
    rcx = v6533;

    // 0x14176bc09: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5913;

    // 0x14176bc0d: add rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x14176bc1e: add rax, qword ptr [rbp - 0x28]
    rax = v6566;

    // 0x14176bc29: add r9, r12
    r9 = v5936;

    // 0x14176bc2c: add r9, r15
    r9 = v6593;

    // 0x14176bc2f: add r9, r14
    r9 = v6601;

    // 0x14176bc32: add r9, rbx
    r9 = v6609;

    // 0x14176bc35: add r9, qword ptr [rbp - 0x30]
    r9 = v6617;

    // 0x14176bc4a: mov r12, r8
    r12 = v6327;

    // 0x14176bc54: pop rbp
    rbp = v2057;

    // 0x141940360: mov rbp, rsp
    rbp = v6666;

    // 0x14194036a: mov rax, qword ptr [r12]
    rax = v6329;

    // 0x141940372: mov rax, qword ptr [r12 + 8]
    rax = v6319;

    // 0x14194037e: mov r9, r12
    r9 = v6651;

    // 0x141940386: mov r10, qword ptr [r9 + 0xa8]
    r10 = v6422;

    // 0x14194038d: mov r11, qword ptr [r9 + 0x1a0]
    r11 = v6574;

    // 0x1419403ab: mov rax, rdi
    rax = v6733;

    // 0x1419403e2: mov rbx, rsi
    rbx = v6792;

    // 0x14194040a: mov r13, rbx
    r13 = v6794;

    // 0x141940415: imul r8, rdx
    r8 = v6753;

    // 0x141940420: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x141940427: mov r14, r10
    r14 = v6718;

    // 0x141940434: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v2390;

    // 0x14194043f: mov rdx, qword ptr [r9 + 0xf0]
    rdx = v6465;

    // 0x14194044a: mov rdx, qword ptr [r9 + 0x100]
    rdx = v2055;

    // 0x141940458: mov r15, qword ptr [r9 + 0x120]
    r15 = v2057;

    // 0x14194045f: mov r8, qword ptr [r9 + 0x170]
    r8 = v6500;

    // 0x14194046d: mov r8, qword ptr [r9 + 0x198]
    r8 = v6535;

    // 0x141940485: mov rcx, qword ptr [r8 + rcx]
    rcx = v2967;

    // 0x141940493: mov rdx, r11
    rdx = v6720;

    // 0x1419404ba: mov rbx, rsi
    rbx = v6813;

    // 0x1419404c1: add r8, r9
    r8 = v6970;

    // 0x1419404fb: sub rdi, r9
    rdi = v7079;

    // 0x14194050e: add r8, r9
    r8 = v7105;

    // 0x141940519: add r8, r10
    r8 = v7113;

    // 0x141940574: mov r13, r14
    r13 = v7268;

    // 0x14194057b: or r9, r13
    r9 = v7278;

    // 0x1419405ba: or r11, rcx
    r11 = v7378;

    // 0x1419405c1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6895;

    // 0x1419405c8: mov r9, r11
    r9 = v7385;

    // 0x1419405ef: sub r9, r10
    r9 = v7442;

    // 0x1419405ff: add r10, rcx
    r10 = v7405;

    // 0x141940613: add r9, rdi
    r9 = v7482;

    // 0x141940620: mov r10, rax
    r10 = v6864;

    // 0x141940623: xor r10, rdi
    r10 = t187;

    // 0x141940626: imul r10, rdi
    r10 = t188;

    // 0x14194062a: mov rcx, r10
    rcx = v7513;

    // 0x14194062d: shr rcx, 0x3c
    rcx = t189;

    // 0x141940631: mov r11, r10
    r11 = v7513;

    // 0x141940634: shr r11, 0x20
    r11 = t190;

    // 0x141940638: shr r11, cl
    r11 = t191;

    // 0x141940645: mov r13, rax
    r13 = v6864;

    // 0x141940648: xor r13, r14
    r13 = t192;

    // 0x14194064b: imul r13, r14
    r13 = t193;

    // 0x14194064f: mov rcx, r13
    rcx = v7553;

    // 0x141940652: shr rcx, 0x3c
    rcx = t194;

    // 0x141940656: mov rbx, r13
    rbx = v7553;

    // 0x141940659: shr rbx, 0x20
    rbx = t195;

    // 0x14194065d: shr rbx, cl
    rbx = t196;

    // 0x141940660: xor r11, r10
    r11 = t197;

    // 0x141940663: imul r11, rdi
    r11 = t198;

    // 0x141940667: xor rbx, r13
    rbx = t199;

    // 0x14194066a: imul rbx, r14
    rbx = t200;

    // 0x141940678: mov r14, rax
    r14 = v6864;

    // 0x14194067b: xor r14, r10
    r14 = t201;

    // 0x14194067e: imul r14, r10
    r14 = t202;

    // 0x141940682: mov rcx, r14
    rcx = v7615;

    // 0x141940685: shr rcx, 0x3c
    rcx = t203;

    // 0x141940689: mov rdi, r14
    rdi = v7615;

    // 0x14194068c: shr rdi, 0x20
    rdi = t204;

    // 0x141940690: shr rdi, cl
    rdi = t205;

    // 0x141940693: xor rdi, r14
    rdi = t206;

    // 0x141940696: imul rdi, r10
    rdi = t207;

    // 0x14194069a: xor rdi, r11
    rdi = t208;

    // 0x1419406a7: mov r14, rax
    r14 = v6864;

    // 0x1419406aa: xor r14, r10
    r14 = t209;

    // 0x1419406ad: imul r14, r10
    r14 = t210;

    // 0x1419406b1: mov rcx, r14
    rcx = v7673;

    // 0x1419406b4: shr rcx, 0x3c
    rcx = t211;

    // 0x1419406b8: mov r13, r14
    r13 = v7673;

    // 0x1419406bb: shr r13, 0x20
    r13 = t212;

    // 0x1419406bf: shr r13, cl
    r13 = t213;

    // 0x1419406cc: xor rcx, rdi
    rcx = t214;

    // 0x1419406cf: xor r13, r14
    r13 = t215;

    // 0x1419406d2: imul r13, r10
    r13 = t216;

    // 0x1419406d6: xor r13, r11
    r13 = t217;

    // 0x1419406e3: xor r10, r13
    r10 = t218;

    // 0x1419406e6: xor rbx, r11
    rbx = t219;

    // 0x1419406f7: add rdi, rbx
    rdi = t220;

    // 0x1419406fd: or r10, rcx
    r10 = t221;

    // 0x141940700: sete r14b
    r14 = t222;

    // 0x14194070e: xor rax, r10
    rax = t223;

    // 0x141940711: imul rax, r10
    rax = t224;

    // 0x141940715: mov rcx, rax
    rcx = v7791;

    // 0x141940718: shr rcx, 0x3c
    rcx = t225;

    // 0x14194071c: mov r13, rax
    r13 = v7791;

    // 0x14194071f: shr r13, 0x20
    r13 = t226;

    // 0x141940723: shr r13, cl
    r13 = t227;

    // 0x141940734: xor r13, rax
    r13 = t228;

    // 0x141940737: imul r13, r10
    r13 = t229;

    // 0x14194073b: xor r13, r11
    r13 = t230;

    // 0x14194074d: sete cl
    rcx = t231;

    // 0x141940750: mov rdx, rcx
    rdx = v7868;

    // 0x14194075d: mov r8, r12
    r8 = v6716;

    // 0x141940767: mov rcx, r8
    rcx = v7883;

    // 0x14194076e: mov r9, r8
    r9 = v7883;

    // 0x141940778: and edx, r14d
    rdx = t232;

    // 0x141940790: mov r10, r12
    r10 = v6716;

    // 0x14194079a: mov rcx, r10
    rcx = v7953;

    // 0x1419407a1: mov rax, r10
    rax = v7953;

    // 0x1419407cc: mov r11, r12
    r11 = v6716;

    // 0x1419407d6: mov rcx, r11
    rcx = v8020;

    // 0x1419407dd: mov r9, r11
    r9 = v8020;

    // 0x1419407fb: mov r11, r12
    r11 = v6716;

    // 0x141940805: mov rcx, r11
    rcx = v8078;

    // 0x14194080c: mov r14, r11
    r14 = v8078;

    // 0x14194083d: imul rdi, rdx
    rdi = t233;

    // 0x141940841: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6720;

    // 0x141940847: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6813;

    // 0x14194085b: sub r8, rdi
    r8 = t234;

    // 0x141940874: mov r10, r12
    r10 = v6716;

    // 0x14194087e: mov rcx, r10
    rcx = v8219;

    // 0x141940885: mov r11, r10
    r11 = v8219;

    // 0x14194089f: add r8, rdi
    r8 = v8150;

    // 0x1419408a2: sub r11, r8
    r11 = t235;

    // 0x1419408af: add r10, r11
    r10 = t236;

    // 0x1419408bc: mov rdi, r15
    rdi = v6934;

    // 0x1419408bf: xor rdi, rax
    rdi = t237;

    // 0x1419408c2: imul rdi, rax
    rdi = t238;

    // 0x1419408c6: mov rcx, rdi
    rcx = v8321;

    // 0x1419408c9: shr rcx, 0x3c
    rcx = t239;

    // 0x1419408cd: mov rsi, rdi
    rsi = v8321;

    // 0x1419408d0: shr rsi, 0x20
    rsi = t240;

    // 0x1419408d4: shr rsi, cl
    rsi = t241;

    // 0x1419408db: add r10, r8
    r10 = v8284;

    // 0x1419408de: xor rsi, rdi
    rsi = t242;

    // 0x1419408e1: imul rsi, rax
    rsi = t243;

    // 0x1419408ef: mov r8, r15
    r8 = v6934;

    // 0x1419408f2: xor r8, rdi
    r8 = t244;

    // 0x1419408f5: imul r8, rdi
    r8 = t245;

    // 0x1419408f9: mov rcx, r8
    rcx = v8384;

    // 0x1419408fc: shr rcx, 0x3c
    rcx = t246;

    // 0x141940900: mov rax, r8
    rax = v8384;

    // 0x141940903: shr rax, 0x20
    rax = t247;

    // 0x141940907: shr rax, cl
    rax = t248;

    // 0x14194090a: xor rax, r8
    rax = t249;

    // 0x14194090d: imul rax, rdi
    rax = t250;

    // 0x141940911: xor rsi, rax
    rsi = t251;

    // 0x14194091e: mov r8, r15
    r8 = v6934;

    // 0x141940921: xor r8, rdi
    r8 = t252;

    // 0x141940924: imul r8, rdi
    r8 = t253;

    // 0x141940928: mov rcx, r8
    rcx = v8442;

    // 0x14194092b: shr rcx, 0x3c
    rcx = t254;

    // 0x14194092f: mov r9, r8
    r9 = v8442;

    // 0x141940932: shr r9, 0x20
    r9 = t255;

    // 0x141940936: shr r9, cl
    r9 = t256;

    // 0x141940943: xor rcx, rsi
    rcx = t257;

    // 0x141940946: xor r9, r8
    r9 = t258;

    // 0x141940949: imul r9, rdi
    r9 = t259;

    // 0x14194094d: xor r9, rax
    r9 = t260;

    // 0x14194095a: xor rdi, r9
    rdi = t261;

    // 0x14194095d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6794;

    // 0x141940970: sub r11, r10
    r11 = t262;

    // 0x14194097f: or rdi, rcx
    rdi = t263;

    // 0x141940986: sete sil
    rsi = t264;

    // 0x141940997: mov r9, r15
    r9 = v6934;

    // 0x14194099a: xor r9, rdi
    r9 = t265;

    // 0x14194099d: imul r9, rdi
    r9 = t266;

    // 0x1419409a1: mov rcx, r9
    rcx = v8583;

    // 0x1419409a4: shr rcx, 0x3c
    rcx = t267;

    // 0x1419409a8: mov r14, r9
    r14 = v8583;

    // 0x1419409ab: shr r14, 0x20
    r14 = t268;

    // 0x1419409af: shr r14, cl
    r14 = t269;

    // 0x1419409b2: xor r14, r9
    r14 = t270;

    // 0x1419409b5: imul r14, rdi
    r14 = t271;

    // 0x1419409b9: xor r14, rax
    r14 = t272;

    // 0x1419409c6: xor rcx, r14
    rcx = t273;

    // 0x1419409d2: sete dl
    rdx = t274;

    // 0x1419409db: mov r13, rdx
    r13 = v8656;

    // 0x1419409ec: xor r15, rsi
    r15 = t275;

    // 0x1419409ef: imul r15, rsi
    r15 = t276;

    // 0x1419409f3: mov rcx, r15
    rcx = v8685;

    // 0x1419409f6: shr rcx, 0x3c
    rcx = t277;

    // 0x1419409fa: mov r9, r15
    r9 = v8685;

    // 0x1419409fd: shr r9, 0x20
    r9 = t278;

    // 0x141940a01: shr r9, cl
    r9 = t279;

    // 0x141940a04: xor r9, r15
    r9 = t280;

    // 0x141940a07: imul r9, rsi
    r9 = t281;

    // 0x141940a0b: xor r9, rax
    r9 = t282;

    // 0x141940a0e: sub r9, r10
    r9 = t283;

    // 0x141940a11: sub r9, r11
    r9 = v8732;

    // 0x141940a1e: mov r8, r12
    r8 = v6716;

    // 0x141940a21: mov rdx, r12
    rdx = v6716;

    // 0x141940a2b: mov rcx, rdx
    rcx = v8761;

    // 0x141940a32: mov rsi, rdx
    rsi = v8761;

    // 0x141940a46: add rdi, r9
    rdi = t284;

    // 0x141940a5a: mov r9, r12
    r9 = v6716;

    // 0x141940a64: mov rcx, r9
    rcx = v8822;

    // 0x141940a6b: mov rax, r9
    rax = v8822;

    // 0x141940a89: mov r9, r12
    r9 = v6716;

    // 0x141940a93: mov rcx, r9
    rcx = v8880;

    // 0x141940a9a: mov r14, r9
    r14 = v8880;

    // 0x141940ad5: mov rdx, r12
    rdx = v6716;

    // 0x141940adf: mov rcx, rdx
    rcx = v8963;

    // 0x141940ae6: mov r9, rdx
    r9 = v8963;

    // 0x141940b0b: mov r14, qword ptr [rbp - 0x20]
    r14 = v7068;

    // 0x141940b15: mov r12, rbx
    r12 = v8154;

    // 0x141940b1c: add rax, r10
    rax = v8354;

    // 0x141940b29: sub rdx, rax
    rdx = t285;

    // 0x141940b54: mov rcx, r8
    rcx = v9105;

    // 0x141940b5b: mov r15, r8
    r15 = v9105;

    // 0x141940b6f: mov rcx, r15
    rcx = v9145;

    // 0x141940b72: sub rcx, r10
    rcx = t286;

    // 0x141940b75: sub rcx, r11
    rcx = v9154;

    // 0x141940b78: sub rcx, rdi
    rcx = v9162;

    // 0x141940b7b: sub rcx, rdx
    rcx = v9170;

    // 0x141940b88: add rsi, rcx
    rsi = t287;

    // 0x141940b8b: add rax, qword ptr [rbp - 0x40]
    rax = t288;

    // 0x141940b8f: add rax, rdx
    rax = v9196;

    // 0x141940b9c: add rcx, rax
    rcx = t289;

    // 0x141940ba3: add rcx, rsi
    rcx = v9214;

    // 0x141940bb4: mov r13, r12
    r13 = v9034;

    // 0x141940bba: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6701;

    // 0x141940bc1: sub rcx, rdx
    rcx = t290;

    // 0x141940bce: add rax, rcx
    rax = t291;

    // 0x141940bd1: mov r14, qword ptr [rbp - 0x10]
    r14 = v8656;

    // 0x141940bd5: or r14, qword ptr [rbp - 0x48]
    r14 = v8528;

    // 0x141940bd9: mov r11, r14
    r11 = v9278;

    // 0x141940be0: mov r9, qword ptr [rbp - 0x30]
    r9 = v8160;

    // 0x141940be4: or r11, r9
    r11 = v9298;

    // 0x141940be7: mov rsi, r11
    rsi = v9300;

    // 0x141940bea: mov r12, qword ptr [rbp - 0x18]
    r12 = v8248;

    // 0x141940bee: or rsi, r12
    rsi = v9309;

    // 0x141940c05: sub rdi, rsi
    rdi = v9331;

    // 0x141940c15: sub rax, rsi
    rax = v9268;

    // 0x141940c18: add rsi, rdx
    rsi = v9249;

    // 0x141940c1b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9056;

    // 0x141940c23: sub rax, r10
    rax = v9357;

    // 0x141940c26: add rsi, r10
    rsi = v9365;

    // 0x141940c3a: add r8, rax
    r8 = v9397;

    // 0x141940c47: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6908;

    // 0x141940c4b: mov rsi, rcx
    rsi = v9419;

    // 0x141940c4e: imul rsi, rax
    rsi = t292;

    // 0x141940c52: add rsi, qword ptr [rbp - 0x78]
    rsi = v9423;

    // 0x141940c60: imul r10, rcx
    r10 = t293;

    // 0x141940c67: imul rax, rcx
    rax = t294;

    // 0x141940c6f: add r10, rsi
    r10 = v9437;

    // 0x141940c72: sub rax, rsi
    rax = v9448;

    // 0x141940c75: mov rsi, rdx
    rsi = v9373;

    // 0x141940c78: or rsi, rbx
    rsi = v9089;

    // 0x141940c7b: mov rdi, rsi
    rdi = v9474;

    // 0x141940c7e: or rdi, r12
    rdi = v9309;

    // 0x141940c81: or r14, rdi
    r14 = v9483;

    // 0x141940c88: add rax, r10
    rax = v9456;

    // 0x141940c8b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6921;

    // 0x141940c92: mov r9, qword ptr [rbp - 0x98]
    r9 = v6949;

    // 0x141940c99: sub rdx, r9
    rdx = t295;

    // 0x141940ca2: mov cl, byte ptr [rbp - 1]
    rcx = t296;

    // 0x141940ca8: mov r12, qword ptr [rbp - 0x58]
    r12 = v8632;

    // 0x141940cac: or r12, qword ptr [rbp - 0x60]
    r12 = t297;

    // 0x141940cb0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v6714;

    // 0x141940cb7: mov r14, qword ptr [rbp - 0x20]
    r14 = v9226;

    // 0x141940ccc: setne al
    rax = t298;

    // 0x141940ccf: or al, cl
    rax = t299;

    // 0x141940cd1: and al, r10b
    rax = t300;

    // 0x141940cd4: movzx eax, al
    rax = t301;

    // 0x141940cd7: or rax, rsi
    rax = v9598;

    // 0x141940cda: imul rax, rdx
    rax = t302;

    // 0x141940cde: add rax, r9
    rax = t303;

    // 0x141940cf6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6718;

    // 0x141940cfd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6936;

    // 0x141940d04: sub rcx, rsi
    rcx = t304;

    // 0x141940d07: sub rcx, rax
    rcx = t305;

    // 0x141940d14: add rdx, rcx
    rdx = t306;

    // 0x141940d17: or rdi, r11
    rdi = v9300;

    // 0x141940d2e: add rcx, rdi
    rcx = v9690;

    // 0x141940d39: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7738;

    // 0x141940d3d: sub r15, rcx
    r15 = t307;

    // 0x141940d4a: add rax, r15
    rax = t308;

    // 0x141940d4d: add rcx, qword ptr [rbp - 0x40]
    rcx = t309;

    // 0x141940d51: mov rdx, rcx
    rdx = v9737;

    // 0x141940d5e: add rcx, rdx
    rcx = t310;

    // 0x141940d65: add rcx, rax
    rcx = v9749;

    // 0x141940d7a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7913;

    // 0x141940d7e: imul rax, rcx
    rax = t311;

    // 0x141940d8c: imul rdx, rcx
    rdx = t312;

    // 0x141940d9a: add rcx, rdx
    rcx = t313;

    // 0x141940da2: sub rdx, rcx
    rdx = v9790;

    // 0x141940daf: add rsi, rdx
    rsi = t314;

    // 0x141940db7: sub rdx, rsi
    rdx = v9808;

    // 0x141940dc4: add rdi, rdx
    rdi = t315;

    // 0x141940dcc: sub rdx, rdi
    rdx = v9830;

    // 0x141940dd9: add r10, rdx
    r10 = t316;

    // 0x141940de1: sub rdx, r10
    rdx = v9852;

    // 0x141940dee: add r11, rdx
    r11 = t317;

    // 0x141940df5: add rax, qword ptr [rbp - 0x38]
    rax = t318;

    // 0x141940df9: add rax, rcx
    rax = v9896;

    // 0x141940dfc: add rax, rsi
    rax = v9904;

    // 0x141940dff: add rax, rdi
    rax = v9912;

    // 0x141940e02: add rax, r10
    rax = v9920;

    // 0x141940e05: add rax, r11
    rax = v9928;

    // 0x141940e12: add rcx, rax
    rcx = t319;

    // 0x141940e15: add rcx, r14
    rcx = t320;

    // 0x141940e1f: pop rbp
    rbp = v6661;

    // 0x1404776ab: mov rsp, r12
    rsp = v9543;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9409;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6391;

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
    rax = v9501;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9611;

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
    rdx = v9698;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003cdb2: sub rsp, 0x28
    rsp = 0x7fff001fefb0;

    // 0x14003cdb6: mov rax, rcx
    rax = v9988;

    // 0x14003cdb9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14003cdc3: mov rbx, rcx
    rbx = v9988;

    // 0x14003cdca: mov r9, rbx
    r9 = v10128;

    // 0x14003cdd1: mov rcx, rbx
    rcx = v10128;

    // 0x14003cdd8: shr r9, cl
    r9 = 0x395b2;

    // 0x14003cddb: mov rsi, rdx
    rsi = v10044;

    // 0x14003cdde: mov rdx, qword ptr [rdx]
    rdx = 0x0;

    // 0x14003cded: xor rbx, rax
    rbx = 0x1821086231a09aa;

    // 0x14003ce0b: xor rdi, rcx
    rdi = 0x6a641273efeef4ea;

    // 0x14003ce18: imul rax, rbx
    rax = 0xd2f684e082323304;

    // 0x14003ce23: sub r14, rax
    r14 = 0x1401b0ddb;

    // 0x14003ce5a: xor ecx, 0x886f4a27
    rcx = 0x3;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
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
    *(uint8_t*)0x7fff001fee77 = t328;
    *(uint8_t*)0x7fff001fee76 = t329;
    *(uint8_t*)0x7fff001fee75 = t330;
    *(uint8_t*)0x7fff001fee74 = t331;
    *(uint8_t*)0x7fff001fee73 = t332;
    *(uint8_t*)0x7fff001fee72 = t333;
    *(uint8_t*)0x7fff001fee71 = t334;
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
    *(uint8_t*)0x7fff001fee97 = t335;
    *(uint8_t*)0x7fff001fee96 = t336;
    *(uint8_t*)0x7fff001fee95 = t337;
    *(uint8_t*)0x7fff001fee94 = t338;
    *(uint8_t*)0x7fff001fee93 = t339;
    *(uint8_t*)0x7fff001fee92 = t340;
    *(uint8_t*)0x7fff001fee91 = t341;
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
    *(uint8_t*)0x7fff001feecf = t342;
    *(uint8_t*)0x7fff001feece = t343;
    *(uint8_t*)0x7fff001feecd = t344;
    *(uint8_t*)0x7fff001feecc = t345;
    *(uint8_t*)0x7fff001feecb = t346;
    *(uint8_t*)0x7fff001feeca = t347;
    *(uint8_t*)0x7fff001feec9 = t348;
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
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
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
    *(uint8_t*)0x7fff001fef2f = t356;
    *(uint8_t*)0x7fff001fef2e = t357;
    *(uint8_t*)0x7fff001fef2d = t358;
    *(uint8_t*)0x7fff001fef2c = t359;
    *(uint8_t*)0x7fff001fef2b = t360;
    *(uint8_t*)0x7fff001fef2a = t361;
    *(uint8_t*)0x7fff001fef29 = t362;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t363;
    *(uint8_t*)0x7fff001fef3e = t364;
    *(uint8_t*)0x7fff001fef3d = t365;
    *(uint8_t*)0x7fff001fef3c = t366;
    *(uint8_t*)0x7fff001fef3b = t367;
    *(uint8_t*)0x7fff001fef3a = t368;
    *(uint8_t*)0x7fff001fef39 = t369;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t370;
    *(uint8_t*)0x7fff001fef46 = t371;
    *(uint8_t*)0x7fff001fef45 = t372;
    *(uint8_t*)0x7fff001fef44 = t373;
    *(uint8_t*)0x7fff001fef43 = t374;
    *(uint8_t*)0x7fff001fef42 = t375;
    *(uint8_t*)0x7fff001fef41 = t376;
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
    *(uint8_t*)0x7fff001fef67 = t377;
    *(uint8_t*)0x7fff001fef66 = t378;
    *(uint8_t*)0x7fff001fef65 = t379;
    *(uint8_t*)0x7fff001fef64 = t380;
    *(uint8_t*)0x7fff001fef63 = t381;
    *(uint8_t*)0x7fff001fef62 = t382;
    *(uint8_t*)0x7fff001fef61 = t383;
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
    *(uint8_t*)0x7fff001fef97 = t384;
    *(uint8_t*)0x7fff001fef96 = t385;
    *(uint8_t*)0x7fff001fef95 = t386;
    *(uint8_t*)0x7fff001fef94 = t387;
    *(uint8_t*)0x7fff001fef93 = t388;
    *(uint8_t*)0x7fff001fef92 = t389;
    *(uint8_t*)0x7fff001fef91 = t390;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t391;
    *(uint8_t*)0x7fff001fef9e = t392;
    *(uint8_t*)0x7fff001fef9d = t393;
    *(uint8_t*)0x7fff001fef9c = t394;
    *(uint8_t*)0x7fff001fef9b = t395;
    *(uint8_t*)0x7fff001fef9a = t396;
    *(uint8_t*)0x7fff001fef99 = t397;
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
    *(uint8_t*)0x7fff001fefb7 = t398;
    *(uint8_t*)0x7fff001fefb6 = t399;
    *(uint8_t*)0x7fff001fefb5 = t400;
    *(uint8_t*)0x7fff001fefb4 = t401;
    *(uint8_t*)0x7fff001fefb3 = t402;
    *(uint8_t*)0x7fff001fefb2 = t403;
    *(uint8_t*)0x7fff001fefb1 = t404;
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

    // 0x1403ce22a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410dff9f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410dffb0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14176b00c: push rbp
    *(uint8_t*)0x7fff001fee37 = t377;
    *(uint8_t*)0x7fff001fee36 = t378;
    *(uint8_t*)0x7fff001fee35 = t379;
    *(uint8_t*)0x7fff001fee34 = t380;
    *(uint8_t*)0x7fff001fee33 = t381;
    *(uint8_t*)0x7fff001fee32 = t382;
    *(uint8_t*)0x7fff001fee31 = t383;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14176b01b: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x14176b024: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t405;
    *(uint8_t*)0x7fff001fed6e = t406;
    *(uint8_t*)0x7fff001fed6d = t407;
    *(uint8_t*)0x7fff001fed6c = t408;
    *(uint8_t*)0x7fff001fed6b = t409;
    *(uint8_t*)0x7fff001fed6a = t410;
    *(uint8_t*)0x7fff001fed69 = t411;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x14176b030: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t412;
    *(uint8_t*)0x7fff001fed66 = t413;
    *(uint8_t*)0x7fff001fed65 = t414;
    *(uint8_t*)0x7fff001fed64 = t415;
    *(uint8_t*)0x7fff001fed63 = t416;
    *(uint8_t*)0x7fff001fed62 = t417;
    *(uint8_t*)0x7fff001fed61 = t418;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x14176b03c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t419;
    *(uint8_t*)0x7fff001fedce = t420;
    *(uint8_t*)0x7fff001fedcd = t421;
    *(uint8_t*)0x7fff001fedcc = t422;
    *(uint8_t*)0x7fff001fedcb = t423;
    *(uint8_t*)0x7fff001fedca = t424;
    *(uint8_t*)0x7fff001fedc9 = t425;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x14176b054: cmp r9, rax
    *(bytes<0>*)<sym> = 0x43c46061dd83d6dc;

    // 0x14176b077: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2878;

    // 0x14176b08c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2865;

    // 0x14176b0a9: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xfebdcdf3edb3a652;

    // 0x14176b0bb: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2952;

    // 0x14176b0c7: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2967;

    // 0x14176b0d6: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2980;

    // 0x14176b0ea: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t426;
    *(uint8_t*)0x7fff001fee16 = t427;
    *(uint8_t*)0x7fff001fee15 = t428;
    *(uint8_t*)0x7fff001fee14 = t429;
    *(uint8_t*)0x7fff001fee13 = t430;
    *(uint8_t*)0x7fff001fee12 = t431;
    *(uint8_t*)0x7fff001fee11 = t432;
    *(uint64_t*)0x7fff001fee10 = v2995;

    // 0x14176b0f6: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t433;
    *(uint8_t*)0x7fff001fed76 = t434;
    *(uint8_t*)0x7fff001fed75 = t435;
    *(uint8_t*)0x7fff001fed74 = t436;
    *(uint8_t*)0x7fff001fed73 = t437;
    *(uint8_t*)0x7fff001fed72 = t438;
    *(uint8_t*)0x7fff001fed71 = t439;
    *(uint64_t*)0x7fff001fed70 = v3008;

    // 0x14176b105: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t440;
    *(uint8_t*)0x7fff001fedd6 = t441;
    *(uint8_t*)0x7fff001fedd5 = t442;
    *(uint8_t*)0x7fff001fedd4 = t443;
    *(uint8_t*)0x7fff001fedd3 = t444;
    *(uint8_t*)0x7fff001fedd2 = t445;
    *(uint8_t*)0x7fff001fedd1 = t446;
    *(uint64_t*)0x7fff001fedd0 = v3021;

    // 0x14176b130: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb338f139aa7b2df3;

    // 0x14176b136: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3083;

    // 0x14176b146: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb338f139aa7b2df4;

    // 0x14176b14f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3113;

    // 0x14176b160: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x14176b1c8: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v2993;

    // 0x14176b1e9: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3305;

    // 0x14176b221: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14176b228: lea r12d, [rdi + r14]
    *(bytes<0>*)<sym> = t447;

    // 0x14176b235: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t448;
    *(uint8_t*)0x7fff001fee26 = t449;
    *(uint8_t*)0x7fff001fee25 = t450;
    *(uint8_t*)0x7fff001fee24 = t451;
    *(uint8_t*)0x7fff001fee23 = t452;
    *(uint8_t*)0x7fff001fee22 = t453;
    *(uint8_t*)0x7fff001fee21 = t454;
    *(uint64_t*)0x7fff001fee20 = v2950;

    // 0x14176b251: and r11d, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x14176b257: and ecx, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x14176b25f: add r12d, r15d
    *(bytes<0>*)<sym> = t456;

    // 0x14176b262: and r12d, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x14176b276: mov dword ptr [rbp - 0x48], r8d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14176b27a: add eax, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x14176b280: cmp r10d, r11d
    *(bytes<0>*)<sym> = t459;

    // 0x14176b287: add eax, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x14176b28d: and r13d, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x14176b295: cmp r12d, r15d
    *(bytes<0>*)<sym> = t462;

    // 0x14176b29f: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176b2ab: and ecx, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x14176b2ad: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = t463;
    *(uint8_t*)0x7fff001fede2 = t464;
    *(uint8_t*)0x7fff001fede1 = t465;
    *(uint32_t*)0x7fff001fede0 = v3626;

    // 0x14176b2b0: add eax, r14d
    *(bytes<0>*)<sym> = t466;

    // 0x14176b2b8: add ecx, eax
    *(bytes<0>*)<sym> = t467;

    // 0x14176b2bd: and r10d, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x14176b2ed: cmp dword ptr [rbp - 0x48], r13d
    *(bytes<0>*)<sym> = t469;

    // 0x14176b2f5: add r9d, r8d
    *(bytes<0>*)<sym> = t470;

    // 0x14176b2fa: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t471;

    // 0x14176b304: and ebx, r8d
    *(bytes<0>*)<sym> = t472;

    // 0x14176b307: or ebx, r11d
    *(bytes<0>*)<sym> = t473;

    // 0x14176b30d: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t474;

    // 0x14176b316: and r8d, r14d
    *(bytes<0>*)<sym> = t475;

    // 0x14176b321: cmp r10d, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x14176b327: or eax, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x14176b32d: cmp dword ptr [rbp - 0x50], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176b33d: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176b350: add edx, r12d
    *(bytes<0>*)<sym> = t478;

    // 0x14176b353: add edx, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x14176b355: add edx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x14176b367: add edx, 0x2df7e
    *(bytes<0>*)<sym> = t481;

    // 0x14176b374: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t482;
    *(uint8_t*)0x7fff001fede6 = t483;
    *(uint8_t*)0x7fff001fede5 = t484;
    *(uint8_t*)0x7fff001fede4 = t485;
    *(uint8_t*)0x7fff001fede3 = t486;
    *(uint8_t*)0x7fff001fede2 = t487;
    *(uint8_t*)0x7fff001fede1 = t488;
    *(uint64_t*)0x7fff001fede0 = v3980;

    // 0x14176b4e6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd7caa987fd4d9237;

    // 0x14176b4f6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4424;

    // 0x14176b5b0: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4639;

    // 0x14176b5ff: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x140328e7f = t489;
    *(uint8_t*)0x140328e7e = t490;
    *(uint8_t*)0x140328e7d = t491;
    *(uint8_t*)0x140328e7c = t492;
    *(uint8_t*)0x140328e7b = t493;
    *(uint8_t*)0x140328e7a = t494;
    *(uint8_t*)0x140328e79 = t495;
    *(uint64_t*)0x140328e78 = v4071;

    // 0x14176b61d: cmp r10, rax
    *(bytes<0>*)<sym> = t496;

    // 0x14176b631: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4778;

    // 0x14176b664: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t497;
    *(uint8_t*)0x7fff001fedf6 = t498;
    *(uint8_t*)0x7fff001fedf5 = t499;
    *(uint8_t*)0x7fff001fedf4 = t500;
    *(uint8_t*)0x7fff001fedf3 = t501;
    *(uint8_t*)0x7fff001fedf2 = t502;
    *(uint8_t*)0x7fff001fedf1 = t503;
    *(uint64_t*)0x7fff001fedf0 = v4849;

    // 0x14176b788: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v5191;

    // 0x14176b7cb: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v5266;

    // 0x14176b8bf: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v5554;

    // 0x14176b909: cmp r14, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x14176b91f: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5661;

    // 0x14176b983: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5809;

    // 0x14176b994: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5830;

    // 0x14176b9a8: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5850;

    // 0x14176b9be: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5881;

    // 0x14176b9db: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5913;

    // 0x14176ba10: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5972;

    // 0x14176ba30: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t505;
    *(uint8_t*)0x7fff001fee1e = t506;
    *(uint8_t*)0x7fff001fee1d = t507;
    *(uint8_t*)0x7fff001fee1c = t508;
    *(uint8_t*)0x7fff001fee1b = t509;
    *(uint8_t*)0x7fff001fee1a = t510;
    *(uint8_t*)0x7fff001fee19 = t511;
    *(uint64_t*)0x7fff001fee18 = v6002;

    // 0x14176ba88: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5994;

    // 0x14176bb16: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6254;

    // 0x14176bb38: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6297;

    // 0x14176bb4e: mov qword ptr [r8], rcx
    *(uint64_t*)0x7fff001fee40 = v6329;

    // 0x14176bb51: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t512;
    *(uint8_t*)0x7fff001fee4e = t513;
    *(uint8_t*)0x7fff001fee4d = t514;
    *(uint8_t*)0x7fff001fee4c = t515;
    *(uint8_t*)0x7fff001fee4b = t516;
    *(uint8_t*)0x7fff001fee4a = t517;
    *(uint8_t*)0x7fff001fee49 = t518;
    *(uint64_t*)0x7fff001fee48 = v6319;

    // 0x14176bb8b: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t519;
    *(uint8_t*)0x7fff001fee76 = t520;
    *(uint8_t*)0x7fff001fee75 = t521;
    *(uint8_t*)0x7fff001fee74 = t522;
    *(uint8_t*)0x7fff001fee73 = t523;
    *(uint8_t*)0x7fff001fee72 = t524;
    *(uint8_t*)0x7fff001fee71 = t525;
    *(uint64_t*)0x7fff001fee70 = v6391;

    // 0x14176bbab: mov qword ptr [r8 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6422;

    // 0x14176bbbf: mov qword ptr [r8 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t526;
    *(uint8_t*)0x7fff001fef36 = t527;
    *(uint8_t*)0x7fff001fef35 = t528;
    *(uint8_t*)0x7fff001fef34 = t529;
    *(uint8_t*)0x7fff001fef33 = t530;
    *(uint8_t*)0x7fff001fef32 = t531;
    *(uint8_t*)0x7fff001fef31 = t532;
    *(uint64_t*)0x7fff001fef30 = v6465;

    // 0x14176bbd8: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t533;
    *(uint8_t*)0x7fff001fefb6 = t534;
    *(uint8_t*)0x7fff001fefb5 = t535;
    *(uint8_t*)0x7fff001fefb4 = t536;
    *(uint8_t*)0x7fff001fefb3 = t537;
    *(uint8_t*)0x7fff001fefb2 = t538;
    *(uint8_t*)0x7fff001fefb1 = t539;
    *(uint64_t*)0x7fff001fefb0 = v6500;

    // 0x14176bc02: mov qword ptr [r8 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6535;

    // 0x14176bc22: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6574;

    // 0x14194035f: push rbp
    *(uint8_t*)0x7fff001fee37 = t540;
    *(uint8_t*)0x7fff001fee36 = t541;
    *(uint8_t*)0x7fff001fee35 = t542;
    *(uint8_t*)0x7fff001fee34 = t543;
    *(uint8_t*)0x7fff001fee33 = t544;
    *(uint8_t*)0x7fff001fee32 = t545;
    *(uint8_t*)0x7fff001fee31 = t546;
    *(uint64_t*)0x7fff001fee30 = v6661;

    // 0x14194036e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xd;
    *(uint8_t*)0x7fff001fedf6 = 0xbc;
    *(uint8_t*)0x7fff001fedf5 = 0xba;
    *(uint8_t*)0x7fff001fedf4 = 0xd8;
    *(uint8_t*)0x7fff001fedf3 = 0x4b;
    *(uint8_t*)0x7fff001fedf2 = 0x25;
    *(uint8_t*)0x7fff001fedf1 = 0xd4;
    *(uint64_t*)0x7fff001fedf0 = v6688;

    // 0x141940377: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t547;
    *(uint8_t*)0x7fff001fedae = t548;
    *(uint8_t*)0x7fff001fedad = t549;
    *(uint8_t*)0x7fff001fedac = t550;
    *(uint8_t*)0x7fff001fedab = t551;
    *(uint8_t*)0x7fff001fedaa = t552;
    *(uint8_t*)0x7fff001feda9 = t553;
    *(uint64_t*)0x7fff001feda8 = v6701;

    // 0x1419403c8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8b62646761e5da9d;

    // 0x1419403cb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1419403db: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8b62646761e5da9e;

    // 0x1419403f1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xeb30822fab8908d8;

    // 0x141940402: cmp r11, rax
    *(bytes<0>*)<sym> = 0xeb30822fab8908d7;

    // 0x14194040d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v6794;

    // 0x141940419: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v6714;

    // 0x14194042a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v6718;

    // 0x14194043b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v6895;

    // 0x141940446: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t554;
    *(uint8_t*)0x7fff001fedb6 = t555;
    *(uint8_t*)0x7fff001fedb5 = t556;
    *(uint8_t*)0x7fff001fedb4 = t557;
    *(uint8_t*)0x7fff001fedb3 = t558;
    *(uint8_t*)0x7fff001fedb2 = t559;
    *(uint8_t*)0x7fff001fedb1 = t560;
    *(uint64_t*)0x7fff001fedb0 = v6908;

    // 0x141940451: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t561;
    *(uint8_t*)0x7fff001fed96 = t562;
    *(uint8_t*)0x7fff001fed95 = t563;
    *(uint8_t*)0x7fff001fed94 = t564;
    *(uint8_t*)0x7fff001fed93 = t565;
    *(uint8_t*)0x7fff001fed92 = t566;
    *(uint8_t*)0x7fff001fed91 = t567;
    *(uint64_t*)0x7fff001fed90 = v6921;

    // 0x141940466: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t568;
    *(uint8_t*)0x7fff001fed86 = t569;
    *(uint8_t*)0x7fff001fed85 = t570;
    *(uint8_t*)0x7fff001fed84 = t571;
    *(uint8_t*)0x7fff001fed83 = t572;
    *(uint8_t*)0x7fff001fed82 = t573;
    *(uint8_t*)0x7fff001fed81 = t574;
    *(uint64_t*)0x7fff001fed80 = v6936;

    // 0x141940474: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x2d;
    *(uint8_t*)0x7fff001fed9e = 0x69;
    *(uint8_t*)0x7fff001fed9d = 0x54;
    *(uint8_t*)0x7fff001fed9c = 0xc6;
    *(uint8_t*)0x7fff001fed9b = 0x88;
    *(uint8_t*)0x7fff001fed9a = 0x8f;
    *(uint8_t*)0x7fff001fed99 = 0x4d;
    *(uint64_t*)0x7fff001fed98 = v6949;

    // 0x1419404bd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6813;

    // 0x1419404e4: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x7d49f76f9f525cac;

    // 0x141940515: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7068;

    // 0x141940556: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x32;
    *(uint8_t*)0x7fff001fede6 = 0xa4;
    *(uint8_t*)0x7fff001fede5 = 0x73;
    *(uint8_t*)0x7fff001fede4 = 0x13;
    *(uint8_t*)0x7fff001fede3 = 0x6d;
    *(uint8_t*)0x7fff001fede2 = 0x64;
    *(uint8_t*)0x7fff001fede1 = 0x11;
    *(uint64_t*)0x7fff001fede0 = v6720;

    // 0x14194055d: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x141940567: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141940584: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14194059b: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419405bd: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7385;

    // 0x1419406e9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t575;
    *(uint8_t*)0x7fff001fedc6 = t576;
    *(uint8_t*)0x7fff001fedc5 = t577;
    *(uint8_t*)0x7fff001fedc4 = t578;
    *(uint8_t*)0x7fff001fedc3 = t579;
    *(uint8_t*)0x7fff001fedc2 = t580;
    *(uint8_t*)0x7fff001fedc1 = t581;
    *(uint64_t*)0x7fff001fedc0 = v7738;

    // 0x141940730: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v7494;

    // 0x14194074a: cmp r13, rax
    *(bytes<0>*)<sym> = t582;

    // 0x141940778: and edx, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x14194077b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t584;
    *(uint8_t*)0x7fff001fedce = t585;
    *(uint8_t*)0x7fff001fedcd = t586;
    *(uint8_t*)0x7fff001fedcc = t587;
    *(uint8_t*)0x7fff001fedcb = t588;
    *(uint8_t*)0x7fff001fedca = t589;
    *(uint8_t*)0x7fff001fedc9 = t590;
    *(uint64_t*)0x7fff001fedc8 = v7913;

    // 0x14194084d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8160;

    // 0x141940891: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8248;

    // 0x141940977: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8528;

    // 0x141940982: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t591;
    *(uint8_t*)0x7fff001fedd6 = t592;
    *(uint8_t*)0x7fff001fedd5 = t593;
    *(uint8_t*)0x7fff001fedd4 = t594;
    *(uint8_t*)0x7fff001fedd3 = t595;
    *(uint8_t*)0x7fff001fedd2 = t596;
    *(uint8_t*)0x7fff001fedd1 = t597;
    *(uint64_t*)0x7fff001fedd0 = v8545;

    // 0x1419409c9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t598;
    *(uint8_t*)0x7fff001fedde = t599;
    *(uint8_t*)0x7fff001feddd = t600;
    *(uint8_t*)0x7fff001feddc = t601;
    *(uint8_t*)0x7fff001feddb = t602;
    *(uint8_t*)0x7fff001fedda = t603;
    *(uint8_t*)0x7fff001fedd9 = t604;
    *(uint64_t*)0x7fff001fedd8 = v8632;

    // 0x1419409de: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8656;

    // 0x141940b30: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9056;

    // 0x141940ba6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t605;
    *(uint8_t*)0x7fff001fee16 = t606;
    *(uint8_t*)0x7fff001fee15 = t607;
    *(uint8_t*)0x7fff001fee14 = t608;
    *(uint8_t*)0x7fff001fee13 = t609;
    *(uint8_t*)0x7fff001fee12 = t610;
    *(uint8_t*)0x7fff001fee11 = t611;
    *(uint64_t*)0x7fff001fee10 = v9226;

    // 0x141940bdc: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9278;

    // 0x141940cbb: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t612;
    *(uint8_t*)0x7fff001fee46 = t613;
    *(uint8_t*)0x7fff001fee45 = t614;
    *(uint8_t*)0x7fff001fee44 = t615;
    *(uint8_t*)0x7fff001fee43 = t616;
    *(uint8_t*)0x7fff001fee42 = t617;
    *(uint8_t*)0x7fff001fee41 = t618;
    *(uint64_t*)0x7fff001fee40 = v9545;

    // 0x141940cbf: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x97;
    *(uint8_t*)0x7fff001fee4e = 0x18;
    *(uint8_t*)0x7fff001fee4d = 0xde;
    *(uint8_t*)0x7fff001fee4c = 0x2;
    *(uint8_t*)0x7fff001fee4b = 0x49;
    *(uint8_t*)0x7fff001fee4a = 0x8f;
    *(uint8_t*)0x7fff001fee49 = 0x92;
    *(uint64_t*)0x7fff001fee48 = v9409;

    // 0x141940cc4: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t619;
    *(uint8_t*)0x7fff001fef36 = t620;
    *(uint8_t*)0x7fff001fef35 = t621;
    *(uint8_t*)0x7fff001fef34 = t622;
    *(uint8_t*)0x7fff001fef33 = t623;
    *(uint8_t*)0x7fff001fef32 = t624;
    *(uint8_t*)0x7fff001fef31 = t625;
    *(uint64_t*)0x7fff001fef30 = v9501;

    // 0x141940cd4: movzx eax, al
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x141940ce1: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t628;
    *(uint8_t*)0x7fff001fef46 = t629;
    *(uint8_t*)0x7fff001fef45 = t630;
    *(uint8_t*)0x7fff001fef44 = t631;
    *(uint8_t*)0x7fff001fef43 = t632;
    *(uint8_t*)0x7fff001fef42 = t633;
    *(uint8_t*)0x7fff001fef41 = t634;
    *(uint64_t*)0x7fff001fef40 = v9611;

    // 0x141940d31: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v9698;

    // 0x141940d68: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t635;
    *(uint8_t*)0x7fff001fefde = t636;
    *(uint8_t*)0x7fff001fefdd = t637;
    *(uint8_t*)0x7fff001fefdc = t638;
    *(uint8_t*)0x7fff001fefdb = t639;
    *(uint8_t*)0x7fff001fefda = t640;
    *(uint8_t*)0x7fff001fefd9 = t641;
    *(uint64_t*)0x7fff001fefd8 = v9761;

    // 0x1404776ae: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x1404776b3;

    // 0x1404776bb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x1404776bf;

    // 0x14003cdad: push r14
    *(uint8_t*)0x7fff001feff7 = t642;
    *(uint8_t*)0x7fff001feff6 = t643;
    *(uint8_t*)0x7fff001feff5 = t644;
    *(uint8_t*)0x7fff001feff4 = t645;
    *(uint8_t*)0x7fff001feff3 = t646;
    *(uint8_t*)0x7fff001feff2 = t647;
    *(uint8_t*)0x7fff001feff1 = t648;
    *(uint64_t*)0x7fff001feff0 = v10000;

    // 0x14003cdaf: push rsi
    *(uint8_t*)0x7fff001fefef = t649;
    *(uint8_t*)0x7fff001fefee = t650;
    *(uint8_t*)0x7fff001fefed = t651;
    *(uint8_t*)0x7fff001fefec = t652;
    *(uint8_t*)0x7fff001fefeb = t653;
    *(uint8_t*)0x7fff001fefea = t654;
    *(uint8_t*)0x7fff001fefe9 = t655;
    *(uint64_t*)0x7fff001fefe8 = v10008;

    // 0x14003cdb0: push rdi
    *(uint8_t*)0x7fff001fefe7 = t656;
    *(uint8_t*)0x7fff001fefe6 = t657;
    *(uint8_t*)0x7fff001fefe5 = t658;
    *(uint8_t*)0x7fff001fefe4 = t659;
    *(uint8_t*)0x7fff001fefe3 = t660;
    *(uint8_t*)0x7fff001fefe2 = t661;
    *(uint8_t*)0x7fff001fefe1 = t662;
    *(uint64_t*)0x7fff001fefe0 = v10040;

    // 0x14003cdb1: push rbx
    *(uint8_t*)0x7fff001fefdf = t663;
    *(uint8_t*)0x7fff001fefde = t664;
    *(uint8_t*)0x7fff001fefdd = t665;
    *(uint8_t*)0x7fff001fefdc = t666;
    *(uint8_t*)0x7fff001fefdb = t667;
    *(uint8_t*)0x7fff001fefda = t668;
    *(uint8_t*)0x7fff001fefd9 = t669;
    *(uint64_t*)0x7fff001fefd8 = v10038;

    // 0x14003cde1: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xffff8000ffe00fc0;

    // 0x14003ce26: cmp qword ptr [rdx + 8], rsi
    *(bytes<0>*)<sym> = 0xffff8000ffe00fc0;
```

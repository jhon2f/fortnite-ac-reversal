# Devirtualized pseudocode — chain bdll_1803b408e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b408e` |
| seed | `0x7e614afa1737fe1f` |
| insns_emulated | `5066` |
| expected_insns | `990` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681977` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2378 |
| raw mem_writes | 8219 |
| stmts after lifting | 5913 |
| constant-only writes before fold | 3328 |
| constant-only writes after fold  | 3328 |
| byte-stores coalesced | 353 |
| stmts killed by DCE | 2727 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681979
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = concat(0x0, -(extract<7:0>(v3516)))
    t3 = concat(0x0, zext<16>(-(extract<7:0>(v3516))))
    t4 = concat(extract<63:8>(v3895), (-(extract<7:0>(v3516)) + extract<7:0>(v3516)))
    t5 = (v4180 - v4187)
    t6 = (v4197 + v4189)
    t7 = (v5536 ^ v5532)
    t8 = (v5538 * v5532)
    t9 = (v5549 >> 0x3c)
   t10 = (v5558 >> 0x20)
   t11 = (v5560 >> (zext<64>(extract<7:0>(v5551)) & 0x3f))
   t12 = (v5567 ^ v5545)
   t13 = (v5584 * v5532)
   t14 = (v5597 ^ v5595)
   t15 = (v5599 * v5595)
   t16 = (v5610 >> 0x3c)
   t17 = (v5619 >> 0x20)
   t18 = (v5621 >> (zext<64>(extract<7:0>(v5612)) & 0x3f))
   t19 = (v5628 ^ v5606)
   t20 = (v5635 * v5595)
   t21 = (v5591 ^ v5642)
   t22 = (v5655 ^ v5646)
   t23 = (v5666 ^ v5664)
   t24 = (v5668 * v5664)
   t25 = (v5679 >> 0x3c)
   t26 = (v5688 >> 0x20)
   t27 = (v5690 >> (zext<64>(extract<7:0>(v5681)) & 0x3f))
   t28 = (v5697 ^ v5675)
   t29 = (v5704 * v5664)
   t30 = (v5711 ^ v5653)
   t31 = (v5737 ^ v5735)
   t32 = (v5739 * v5735)
   t33 = (v5750 >> 0x3c)
   t34 = (v5759 >> 0x20)
   t35 = (v5761 >> (zext<64>(extract<7:0>(v5752)) & 0x3f))
   t36 = (v5775 ^ v5715)
   t37 = (v5777 | v5657)
   t38 = (v5768 ^ v5746)
   t39 = (v5791 * v5735)
   t40 = (v5798 ^ v5722)
   t41 = (v5809 ^ v5802)
   t42 = (v5811 | v5784)
   t43 = concat(0x0, ((v5910 == 1) ? 0x1 : 0x0))
   t44 = (v5994 - v5963)
   t45 = (v5996 - v5990)
   t46 = (v6004 + v5976)
   t47 = (v6068 ^ v6076)
   t48 = (v6087 + v6076)
   t49 = (v6094 - v6078)
   t50 = (v6110 + v6102)
   t51 = (v6120 + v6078)
   t52 = zext<?>(v6140)
   t53 = (v6229 * v6231)
   t54 = (v6233 - v6134)
   t55 = (v6251 - v6134)
   t56 = -(v6343)
   t57 = zext<?>(v6391)
   t58 = (v6392 + v6370)
   t59 = (v6576 - v6292)
   t60 = (v6687 - v6689)
   t61 = (v6689 ^ v6722)
   t62 = (v6724 * v6722)
   t63 = (v6735 >> 0x3c)
   t64 = (v6744 >> 0x20)
   t65 = (v6746 >> (zext<64>(extract<7:0>(v6737)) & 0x3f))
   t66 = (v6753 ^ v6731)
   t67 = (v6760 * v6722)
   t68 = (v6767 ^ v5653)
   t69 = (v6782 + v6771)
   t70 = (v6771 - v5117)
   t71 = (v6832 + v6824)
   t72 = (v6883 - v6876)
   t73 = (v6893 + v6885)
   t74 = (v6920 - v6910)
   t75 = (v6936 + v6928)
   t76 = (v6895 - v6910)
   t77 = (v6910 + v6876)
   t78 = (v6984 + v6976)
   t79 = (v7059 - v7061)
   t80 = (v7195 - v7197)
   t81 = (v7223 - v7227)
   t82 = (v7382 + v6370)
   t83 = (v7433 + v7425)
   t84 = (v8019 * v8017)
   t85 = (v8025 >> 0x20)
   t86 = (v8034 >> 0x3c)
   t87 = (v8027 >> (zext<64>(extract<7:0>(v8036)) & 0x3f))
   t88 = concat(extract<63:8>(v8082), 0x0)
   t89 = (v9159 ^ v9157)
   t90 = (v9161 * v9157)
   t91 = (v9172 >> 0x3c)
   t92 = (v9181 >> 0x20)
   t93 = (v9183 >> (zext<64>(extract<7:0>(v9174)) & 0x3f))
   t94 = (v9190 ^ v9168)
   t95 = (v9206 ^ v9204)
   t96 = (v9208 * v9204)
   t97 = (v9219 >> 0x3c)
   t98 = (v9228 >> 0x20)
   t99 = (v9230 >> (zext<64>(extract<7:0>(v9221)) & 0x3f))
  t100 = (v9197 * v9157)
  t101 = (v9237 ^ v9215)
  t102 = (v9248 * v9204)
  t103 = (v9244 ^ v9255)
  t104 = (v9268 ^ v9266)
  t105 = (v9270 * v9266)
  t106 = (v9281 >> 0x3c)
  t107 = (v9290 >> 0x20)
  t108 = (v9292 >> (zext<64>(extract<7:0>(v9283)) & 0x3f))
  t109 = (v9306 + v9259)
  t110 = (v9299 ^ v9277)
  t111 = (v9316 * v9266)
  t112 = (v9323 ^ v9255)
  t113 = (v9334 ^ v9327)
  t114 = (v9345 ^ v9343)
  t115 = (v9358 * v9343)
  t116 = (v9369 >> 0x3c)
  t117 = (v9378 >> 0x20)
  t118 = (v9380 >> (zext<64>(extract<7:0>(v9371)) & 0x3f))
  t119 = (v9387 ^ v9365)
  t120 = (v9394 * v9343)
  t121 = (v9401 ^ v9255)
  t122 = (v9412 ^ v9405)
  t123 = (v9414 | v9336)
  t124 = concat(0x0, ((v9433 == 1) ? 0x1 : 0x0))
  t125 = (v9439 ^ v9437)
  t126 = (v9441 * v9437)
  t127 = (v9452 >> 0x3c)
  t128 = (v9461 >> 0x20)
  t129 = (v9463 >> (zext<64>(extract<7:0>(v9454)) & 0x3f))
  t130 = (v9470 ^ v9448)
  t131 = (v9477 * v9437)
  t132 = (v9484 ^ v9255)
  t133 = concat(0x0, ((v9510 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v9516)
  t135 = (v9526 ^ v9524)
  t136 = (v9528 * v9524)
  t137 = (v9539 >> 0x3c)
  t138 = (v9548 >> 0x20)
  t139 = (v9550 >> (zext<64>(extract<7:0>(v9541)) & 0x3f))
  t140 = (v9517 * v9308)
  t141 = (v9557 ^ v9535)
  t142 = (v9568 * v9524)
  t143 = (v9581 ^ v9579)
  t144 = (v9583 * v9579)
  t145 = (v9594 >> 0x3c)
  t146 = (v9603 >> 0x20)
  t147 = (v9605 >> (zext<64>(extract<7:0>(v9596)) & 0x3f))
  t148 = (v9612 ^ v9590)
  t149 = (v9619 * v9579)
  t150 = (v9626 ^ v9575)
  t151 = (v9637 ^ v9630)
  t152 = (v9661 ^ v9659)
  t153 = (v9663 * v9659)
  t154 = (v9674 >> 0x3c)
  t155 = (v9683 >> 0x20)
  t156 = (v9685 >> (zext<64>(extract<7:0>(v9676)) & 0x3f))
  t157 = (v9692 ^ v9670)
  t158 = (v9699 * v9659)
  t159 = (v9706 ^ v9575)
  t160 = (v9717 ^ v9710)
  t161 = (v9753 - v9564)
  t162 = (v9755 + 0x5ce36)
  t163 = (v9801 | v9719)
  t164 = concat(extract<63:8>(v9719), ((v9808 == 1) ? 0x1 : 0x0))
  t165 = (v9814 ^ v9812)
  t166 = (v9829 * v9812)
  t167 = (v9840 >> 0x3c)
  t168 = (v9849 >> 0x20)
  t169 = (v9851 >> (zext<64>(extract<7:0>(v9842)) & 0x3f))
  t170 = (v9858 ^ v9836)
  t171 = (v9865 * v9812)
  t172 = concat(0x0, (0x1 & ((v9808 == 1) ? 0x1 : 0x0)))
  t173 = (v9872 ^ v9575)
  t174 = (v9890 ^ v9883)
  t175 = concat(0x0, ((v9904 == 1) ? 0x1 : 0x0))
  t176 = (v9923 ^ v9921)
  t177 = (v9925 * v9921)
  t178 = (v9936 >> 0x3c)
  t179 = (v9945 >> 0x20)
  t180 = (v9947 >> (zext<64>(extract<7:0>(v9938)) & 0x3f))
  t181 = zext<?>(v9962)
  t182 = zext<?>(v9965)
  t183 = (v9954 ^ v9932)
  t184 = (v9986 * v9921)
  t185 = (v9993 ^ v9575)
  t186 = (v10015 + v9564)
  t187 = (v9564 + v9788)
  t188 = (v10055 - v10047)
  t189 = (v10109 + v10057)
  t190 = (v10111 * v9973)
  t191 = (v10065 + v10288)
  t192 = (v10333 - v10325)
  t193 = (v10535 - v10343)
  t194 = (v10582 + v10574)
  t195 = (v10611 - v10609)
  t196 = (v11093 - v10343)
  t197 = (v11127 + v11119)
  t198 = (v11137 + v10028)
  t199 = (v11139 + v10288)
  t200 = (v11163 + v11175)
  t201 = (v10908 - v11235)
  t202 = (v11270 | v9639)
  t203 = (v11272 | v9719)
  t204 = concat(0x0, ((v11291 == 0) ? 0x1 : 0x0))
  t205 = zext<?>(v11305)
  t206 = zext<?>(v11308)
  t207 = zext<?>(v11318)
  t208 = (v11237 * v11326)
  t209 = (v11333 + v11235)
  t210 = -(v11369)
  t211 = (v11371 * v11326)
  t212 = (v11379 + v11369)
  t213 = (v11411 - v11409)
  t214 = (v11441 * v11413)
  t215 = (v11409 + v11448)
  t216 = (v11464 - v11448)
  t217 = (v11479 + v11471)
  t218 = (v11512 - v11514)
  t219 = (v11516 * v11326)
  t220 = (v11524 + v11514)
  t221 = (v11568 + v9997)
  t222 = (v11576 * v11430)
  t223 = (v11558 - v11584)
  t224 = (v11598 + v11590)
  t225 = (v11590 + v11086)
  t226 = (v11632 + v11630)
  t227 = (v11584 + v11549)
  t228 = (v11658 + v11650)
  t229 = (v11695 + v10028)
  t230 = (v11738 * v11588)
  t231 = (v11732 - v11746)
  t232 = (v11758 + v11750)
  t233 = (v11780 + v11772)
  t234 = (v11802 + v11794)
  t235 = (v11824 + v11816)
  t236 = (v11826 + 0x116a6)
  t237 = (v11846 + v11746)
  t238 = (v11894 + v11886)
  t239 = (v11896 + v11185)
  t240 = (v12132 * v12130)
  t241 = (v12138 >> 0x20)
  t242 = (v12147 >> 0x3c)
  t243 = (v12140 >> (zext<64>(extract<7:0>(v12149)) & 0x3f))
  t244 = (v13274 - v13220)
  t245 = (v13300 + v13292)
  t246 = (v13312 ^ v13310)
  t247 = (v13314 * v13310)
  t248 = (v13325 >> 0x3c)
  t249 = (v13334 >> 0x20)
  t250 = (v13336 >> (zext<64>(extract<7:0>(v13327)) & 0x3f))
  t251 = (v13350 + v13220)
  t252 = (v13343 ^ v13321)
  t253 = (v13373 * v13310)
  t254 = (v13386 ^ v13384)
  t255 = (v13388 * v13384)
  t256 = (v13399 >> 0x3c)
  t257 = (v13408 >> 0x20)
  t258 = (v13410 >> (zext<64>(extract<7:0>(v13401)) & 0x3f))
  t259 = (v13417 ^ v13395)
  t260 = (v13424 * v13384)
  t261 = (v13431 ^ v13380)
  t262 = (v13444 ^ v13442)
  t263 = (v13446 * v13442)
  t264 = (v13457 >> 0x3c)
  t265 = (v13466 >> 0x20)
  t266 = (v13468 >> (zext<64>(extract<7:0>(v13459)) & 0x3f))
  t267 = (v13482 + v13435)
  t268 = (v13475 ^ v13453)
  t269 = (v13492 * v13442)
  t270 = (v13499 ^ v13380)
  t271 = (v13512 ^ v13510)
  t272 = (v13514 * v13510)
  t273 = (v13525 >> 0x3c)
  t274 = (v13534 >> 0x20)
  t275 = (v13536 >> (zext<64>(extract<7:0>(v13527)) & 0x3f))
  t276 = (v13550 ^ v13503)
  t277 = (v13543 ^ v13521)
  t278 = (v13559 * v13510)
  t279 = (v13566 ^ v13380)
  t280 = (v13622 ^ v13615)
  t281 = (v13624 | v13552)
  t282 = concat(0x0, ((v13643 == 1) ? 0x1 : 0x0))
  t283 = (v13649 ^ v13647)
  t284 = (v13651 * v13647)
  t285 = (v13662 >> 0x3c)
  t286 = (v13671 >> 0x20)
  t287 = (v13673 >> (zext<64>(extract<7:0>(v13664)) & 0x3f))
  t288 = (v13680 ^ v13658)
  t289 = (v13687 * v13647)
  t290 = (v13694 ^ v13380)
  t291 = concat(0x0, ((v13720 == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v13845)
  t293 = (v13846 * v13484)
  t294 = (v14068 - v13853)
  t295 = (v14070 + 0x14046)
  t296 = (v13853 + v13722)
  t297 = (v13853 + v14086)
  t298 = (v14274 - v14294)
  t299 = (v14310 + v14302)
  t300 = (v14322 ^ v14320)
  t301 = (v14324 * v14320)
  t302 = (v14335 >> 0x3c)
  t303 = (v14344 >> 0x20)
  t304 = (v14346 >> (zext<64>(extract<7:0>(v14337)) & 0x3f))
  t305 = (v14353 ^ v14331)
  t306 = (v14369 ^ v14367)
  t307 = (v14371 * v14367)
  t308 = (v14382 >> 0x3c)
  t309 = (v14391 >> 0x20)
  t310 = (v14393 >> (zext<64>(extract<7:0>(v14384)) & 0x3f))
  t311 = (v14360 * v14320)
  t312 = (v14400 ^ v14378)
  t313 = (v14411 * v14367)
  t314 = (v14418 ^ v14407)
  t315 = (v14431 ^ v14429)
  t316 = (v14433 * v14429)
  t317 = (v14444 >> 0x3c)
  t318 = (v14453 >> 0x20)
  t319 = (v14455 >> (zext<64>(extract<7:0>(v14446)) & 0x3f))
  t320 = (v14469 ^ v14422)
  t321 = (v14462 ^ v14440)
  t322 = (v14478 * v14429)
  t323 = (v14485 ^ v14407)
  t324 = (v14496 ^ v14489)
  t325 = concat(extract<63:8>(v14422), 0x1)
  t326 = (v14556 - v14548)
  t327 = (v14505 | v14471)
  t328 = concat(0x0, ((v14588 == 1) ? 0x1 : 0x0))
  t329 = (v14616 ^ v14603)
  t330 = (v14618 * v14603)
  t331 = (v14629 >> 0x3c)
  t332 = (v14649 >> 0x20)
  t333 = (v14651 >> (zext<64>(extract<7:0>(v14631)) & 0x3f))
  t334 = (v14658 ^ v14625)
  t335 = (v14665 * v14603)
  t336 = concat(0x0, (((v14588 == 1) ? 0x1 : 0x0) & 0x1))
  t337 = (v14672 ^ v14407)
  t338 = (v14690 ^ v14683)
  t339 = concat(0x0, ((v14704 == 1) ? 0x1 : 0x0))
  t340 = (v13124 ^ v14721)
  t341 = (v14723 * v14721)
  t342 = (v14734 >> 0x3c)
  t343 = (v14743 >> 0x20)
  t344 = (v14745 >> (zext<64>(extract<7:0>(v14736)) & 0x3f))
  t345 = zext<?>(v14760)
  t346 = zext<?>(v14763)
  t347 = (v14752 ^ v14730)
  t348 = (v14782 * v14721)
  t349 = (v14789 ^ v14407)
  t350 = (v14793 - v14548)
  t351 = (v14800 - v14579)
  t352 = (v14827 + v14819)
  t353 = (v14829 * v14764)
  t354 = (v14579 + v14879)
  t355 = (v14883 + v14548)
  t356 = (v14904 - v14896)
  t357 = (v15274 - v14548)
  t358 = (v15276 - v14579)
  t359 = (v15284 - v14879)
  t360 = (v15292 - v15085)
  t361 = (v15308 + v15300)
  t362 = (v14086 + v14281)
  t363 = (v15326 + v14883)
  t364 = (v15334 + v15085)
  t365 = (v15350 + v15342)
  t366 = (v15409 - v15407)
  t367 = (v15475 | v14583)
  t368 = concat(extract<63:8>(v15477), ((v15482 == 0) ? 0x1 : 0x0))
  t369 = zext<?>(v15494)
  t370 = (v15520 + v15407)
  t371 = (v15560 * v15556)
  t372 = (v15574 * v15558)
  t373 = (v15580 * v15558)
  t374 = (v15576 + v15593)
  t375 = (v15587 - v15593)
  t376 = (v15566 - v15593)
  t377 = (v15684 * v15694)
  t378 = (v15694 | v15668)
  t379 = (v15605 * v15714)
  t380 = (v15597 + v15723)
  t381 = (v15613 - v15723)
  t382 = (v15743 + v15727)
  t383 = (v15772 + v13800)
  t384 = (v15787 - v15779)
  t385 = (v15797 + v15789)
  t386 = (v15807 * v15799)
  t387 = (v15829 - v15779)
  t388 = (v15831 + v15820)
  t389 = (v15839 - v15814)
  t390 = (v15855 + v15847)
  t391 = (v15865 * v15827)
  t392 = (v15867 - v15779)
  t393 = (v15877 - v15814)
  t394 = (v15885 - v15873)
  t395 = (v15901 + v15893)
  t396 = (v15814 + v15779)
  t397 = (v15911 + v15873)
  t398 = (v15927 + v15919)
  t399 = (v15966 * v15962)
  t400 = (v15968 + v13124)
  t401 = (v15980 * v15964)
  t402 = (v15986 * v15964)
  t403 = (v15982 + v15999)
  t404 = (v15993 - v15999)
  t405 = (v15972 - v15999)
  t406 = (v15714 * v16011)
  t407 = (v16003 + v16027)
  t408 = (v16019 - v16027)
  t409 = (v16011 - v16027)
  t410 = (v16031 + v16055)
  t411 = (v16047 - v16055)
  t412 = (v16109 * v15827)
  t413 = (v16115 - v16117)
  t414 = (v16119 + v16102)
  t415 = (v16135 + v16127)
  t416 = (v16111 - v16117)
  t417 = (v16145 + v16117)
  t418 = (v16149 - v16145)
  t419 = (v16167 + v16159)
  t420 = (v16334 + v14281)
  t421 = (v15692 - v15696)
  t422 = (v16363 + v16355)
  t423 = (v16355 - v16373)
  t424 = (v16385 + v16377)
  t425 = (v16407 + v15696)
  t426 = (v16415 + v16373)
  t427 = (v16439 + v16431)
  t428 = (v16441 + v15377)
  t429 = (v16675 * v16673)
  t430 = (v16681 >> 0x20)
  t431 = (v16690 >> 0x3c)
  t432 = (v16683 >> (zext<64>(extract<7:0>(v16692)) & 0x3f))
  t433 = (v16677 ^ v16699)
  t434 = (v16737 * v16673)
  t435 = (v16744 ^ v16511)
  t436 = (v16799 * v16748)
  t437 = (v16805 ^ v16801)
  t438 = zext<?>(v16827)
  t439 = (v16837 * v16748)
  t440 = (v16843 ^ v16839)
  t441 = (((v16871 | v16875) == 1) ? v16789 : v16861)
  t442 = (((~(v16892) & ~(v16896)) == 1) ? v16845 : v16888)
  t443 = (v16900 * v16748)
  t444 = (v16906 ^ v16511)
  t445 = (v16919 ^ v16902)
  t446 = (v16933 * v16748)
  t447 = (v16939 - v16935)
  t448 = extract<63:56>(v2059)
  t449 = extract<55:48>(v2059)
  t450 = extract<47:40>(v2059)
  t451 = extract<39:32>(v2059)
  t452 = extract<31:24>(v2059)
  t453 = extract<23:16>(v2059)
  t454 = extract<15:8>(v2059)
  t455 = extract<63:56>(v2050)
  t456 = extract<55:48>(v2050)
  t457 = extract<47:40>(v2050)
  t458 = extract<39:32>(v2050)
  t459 = extract<31:24>(v2050)
  t460 = extract<23:16>(v2050)
  t461 = extract<15:8>(v2050)
  t462 = extract<63:56>(v2056)
  t463 = extract<55:48>(v2056)
  t464 = extract<47:40>(v2056)
  t465 = extract<39:32>(v2056)
  t466 = extract<31:24>(v2056)
  t467 = extract<23:16>(v2056)
  t468 = extract<15:8>(v2056)
  t469 = extract<63:56>(v2048)
  t470 = extract<55:48>(v2048)
  t471 = extract<47:40>(v2048)
  t472 = extract<39:32>(v2048)
  t473 = extract<31:24>(v2048)
  t474 = extract<23:16>(v2048)
  t475 = extract<15:8>(v2048)
  t476 = extract<63:56>(v2049)
  t477 = extract<55:48>(v2049)
  t478 = extract<47:40>(v2049)
  t479 = extract<39:32>(v2049)
  t480 = extract<31:24>(v2049)
  t481 = extract<23:16>(v2049)
  t482 = extract<15:8>(v2049)
  t483 = extract<63:56>(v2055)
  t484 = extract<55:48>(v2055)
  t485 = extract<47:40>(v2055)
  t486 = extract<39:32>(v2055)
  t487 = extract<31:24>(v2055)
  t488 = extract<23:16>(v2055)
  t489 = extract<15:8>(v2055)
  t490 = extract<63:56>(v2054)
  t491 = extract<55:48>(v2054)
  t492 = extract<47:40>(v2054)
  t493 = extract<39:32>(v2054)
  t494 = extract<31:24>(v2054)
  t495 = extract<23:16>(v2054)
  t496 = extract<15:8>(v2054)
  t497 = extract<63:56>(v2051)
  t498 = extract<55:48>(v2051)
  t499 = extract<47:40>(v2051)
  t500 = extract<39:32>(v2051)
  t501 = extract<31:24>(v2051)
  t502 = extract<23:16>(v2051)
  t503 = extract<15:8>(v2051)
  t504 = extract<63:56>(v2247)
  t505 = extract<55:48>(v2247)
  t506 = extract<47:40>(v2247)
  t507 = extract<39:32>(v2247)
  t508 = extract<31:24>(v2247)
  t509 = extract<23:16>(v2247)
  t510 = extract<15:8>(v2247)
  t511 = extract<63:56>(v2058)
  t512 = extract<55:48>(v2058)
  t513 = extract<47:40>(v2058)
  t514 = extract<39:32>(v2058)
  t515 = extract<31:24>(v2058)
  t516 = extract<23:16>(v2058)
  t517 = extract<15:8>(v2058)
  t518 = extract<63:56>(v2053)
  t519 = extract<55:48>(v2053)
  t520 = extract<47:40>(v2053)
  t521 = extract<39:32>(v2053)
  t522 = extract<31:24>(v2053)
  t523 = extract<23:16>(v2053)
  t524 = extract<15:8>(v2053)
  t525 = extract<63:56>(v2057)
  t526 = extract<55:48>(v2057)
  t527 = extract<47:40>(v2057)
  t528 = extract<39:32>(v2057)
  t529 = extract<31:24>(v2057)
  t530 = extract<23:16>(v2057)
  t531 = extract<15:8>(v2057)
  t532 = extract<63:56>(v3009)
  t533 = extract<55:48>(v3009)
  t534 = extract<47:40>(v3009)
  t535 = extract<39:32>(v3009)
  t536 = extract<31:24>(v3009)
  t537 = extract<23:16>(v3009)
  t538 = extract<15:8>(v3009)
  t539 = extract<63:56>(v3035)
  t540 = extract<55:48>(v3035)
  t541 = extract<47:40>(v3035)
  t542 = extract<39:32>(v3035)
  t543 = extract<31:24>(v3035)
  t544 = extract<23:16>(v3035)
  t545 = extract<15:8>(v3035)
  t546 = extract<63:56>(v3048)
  t547 = extract<55:48>(v3048)
  t548 = extract<47:40>(v3048)
  t549 = extract<39:32>(v3048)
  t550 = extract<31:24>(v3048)
  t551 = extract<23:16>(v3048)
  t552 = extract<15:8>(v3048)
  t553 = extract<63:56>(v3061)
  t554 = extract<55:48>(v3061)
  t555 = extract<47:40>(v3061)
  t556 = extract<39:32>(v3061)
  t557 = extract<31:24>(v3061)
  t558 = extract<23:16>(v3061)
  t559 = extract<15:8>(v3061)
  t560 = extract<63:56>(v3074)
  t561 = extract<55:48>(v3074)
  t562 = extract<47:40>(v3074)
  t563 = extract<39:32>(v3074)
  t564 = extract<31:24>(v3074)
  t565 = extract<23:16>(v3074)
  t566 = extract<15:8>(v3074)
  t567 = extract<63:56>(v3087)
  t568 = extract<55:48>(v3087)
  t569 = extract<47:40>(v3087)
  t570 = extract<39:32>(v3087)
  t571 = extract<31:24>(v3087)
  t572 = extract<23:16>(v3087)
  t573 = extract<15:8>(v3087)
  t574 = extract<63:56>(v3113)
  t575 = extract<55:48>(v3113)
  t576 = extract<47:40>(v3113)
  t577 = extract<39:32>(v3113)
  t578 = extract<31:24>(v3113)
  t579 = extract<23:16>(v3113)
  t580 = extract<15:8>(v3113)
  t581 = extract<63:56>(v3126)
  t582 = extract<55:48>(v3126)
  t583 = extract<47:40>(v3126)
  t584 = extract<39:32>(v3126)
  t585 = extract<31:24>(v3126)
  t586 = extract<23:16>(v3126)
  t587 = extract<15:8>(v3126)
  t588 = extract<63:56>(v3152)
  t589 = extract<55:48>(v3152)
  t590 = extract<47:40>(v3152)
  t591 = extract<39:32>(v3152)
  t592 = extract<31:24>(v3152)
  t593 = extract<23:16>(v3152)
  t594 = extract<15:8>(v3152)
  t595 = extract<63:56>(v2949)
  t596 = extract<55:48>(v2949)
  t597 = extract<47:40>(v2949)
  t598 = extract<39:32>(v2949)
  t599 = extract<31:24>(v2949)
  t600 = extract<23:16>(v2949)
  t601 = extract<15:8>(v2949)
  t602 = extract<63:56>(v4211)
  t603 = extract<55:48>(v4211)
  t604 = extract<47:40>(v4211)
  t605 = extract<39:32>(v4211)
  t606 = extract<31:24>(v4211)
  t607 = extract<23:16>(v4211)
  t608 = extract<15:8>(v4211)
  t609 = extract<63:56>(v5653)
  t610 = extract<55:48>(v5653)
  t611 = extract<47:40>(v5653)
  t612 = extract<39:32>(v5653)
  t613 = extract<31:24>(v5653)
  t614 = extract<23:16>(v5653)
  t615 = extract<15:8>(v5653)
  t616 = extract<63:56>(v6025)
  t617 = extract<55:48>(v6025)
  t618 = extract<47:40>(v6025)
  t619 = extract<39:32>(v6025)
  t620 = extract<31:24>(v6025)
  t621 = extract<23:16>(v6025)
  t622 = extract<15:8>(v6025)
  t623 = -(extract<31:0>(v6136))
  t624 = extract<63:56>(v6134)
  t625 = extract<55:48>(v6134)
  t626 = extract<47:40>(v6134)
  t627 = extract<39:32>(v6134)
  t628 = extract<31:24>(v6134)
  t629 = extract<23:16>(v6134)
  t630 = extract<15:8>(v6134)
  t631 = extract<63:56>(v6370)
  t632 = extract<55:48>(v6370)
  t633 = extract<47:40>(v6370)
  t634 = extract<39:32>(v6370)
  t635 = extract<31:24>(v6370)
  t636 = extract<23:16>(v6370)
  t637 = extract<15:8>(v6370)
  t638 = (v6140 + extract<31:0>(v6136))
  t639 = extract<63:56>(v6703)
  t640 = extract<55:48>(v6703)
  t641 = extract<47:40>(v6703)
  t642 = extract<39:32>(v6703)
  t643 = extract<31:24>(v6703)
  t644 = extract<23:16>(v6703)
  t645 = extract<15:8>(v6703)
  t646 = extract<63:56>(v6998)
  t647 = extract<55:48>(v6998)
  t648 = extract<47:40>(v6998)
  t649 = extract<39:32>(v6998)
  t650 = extract<31:24>(v6998)
  t651 = extract<23:16>(v6998)
  t652 = extract<15:8>(v6998)
  t653 = extract<63:56>(v7075)
  t654 = extract<55:48>(v7075)
  t655 = extract<47:40>(v7075)
  t656 = extract<39:32>(v7075)
  t657 = extract<31:24>(v7075)
  t658 = extract<23:16>(v7075)
  t659 = extract<15:8>(v7075)
  t660 = extract<63:56>(v7321)
  t661 = extract<55:48>(v7321)
  t662 = extract<47:40>(v7321)
  t663 = extract<39:32>(v7321)
  t664 = extract<31:24>(v7321)
  t665 = extract<23:16>(v7321)
  t666 = extract<15:8>(v7321)
  t667 = extract<63:56>(v7340)
  t668 = extract<55:48>(v7340)
  t669 = extract<47:40>(v7340)
  t670 = extract<39:32>(v7340)
  t671 = extract<31:24>(v7340)
  t672 = extract<23:16>(v7340)
  t673 = extract<15:8>(v7340)
  t674 = extract<63:56>(v7447)
  t675 = extract<55:48>(v7447)
  t676 = extract<47:40>(v7447)
  t677 = extract<39:32>(v7447)
  t678 = extract<31:24>(v7447)
  t679 = extract<23:16>(v7447)
  t680 = extract<15:8>(v7447)
  t681 = extract<63:56>(v6790)
  t682 = extract<55:48>(v6790)
  t683 = extract<47:40>(v6790)
  t684 = extract<39:32>(v6790)
  t685 = extract<31:24>(v6790)
  t686 = extract<23:16>(v6790)
  t687 = extract<15:8>(v6790)
  t688 = extract<63:56>(v7849)
  t689 = extract<55:48>(v7849)
  t690 = extract<47:40>(v7849)
  t691 = extract<39:32>(v7849)
  t692 = extract<31:24>(v7849)
  t693 = extract<23:16>(v7849)
  t694 = extract<15:8>(v7849)
  t695 = extract<63:56>(v7853)
  t696 = extract<55:48>(v7853)
  t697 = extract<47:40>(v7853)
  t698 = extract<39:32>(v7853)
  t699 = extract<31:24>(v7853)
  t700 = extract<23:16>(v7853)
  t701 = extract<15:8>(v7853)
  t702 = extract<63:56>(v7873)
  t703 = extract<55:48>(v7873)
  t704 = extract<47:40>(v7873)
  t705 = extract<39:32>(v7873)
  t706 = extract<31:24>(v7873)
  t707 = extract<23:16>(v7873)
  t708 = extract<15:8>(v7873)
  t709 = extract<63:56>(v7869)
  t710 = extract<55:48>(v7869)
  t711 = extract<47:40>(v7869)
  t712 = extract<39:32>(v7869)
  t713 = extract<31:24>(v7869)
  t714 = extract<23:16>(v7869)
  t715 = extract<15:8>(v7869)
  t716 = extract<63:56>(v7827)
  t717 = extract<55:48>(v7827)
  t718 = extract<47:40>(v7827)
  t719 = extract<39:32>(v7827)
  t720 = extract<31:24>(v7827)
  t721 = extract<23:16>(v7827)
  t722 = extract<15:8>(v7827)
  t723 = extract<63:56>(v7883)
  t724 = extract<55:48>(v7883)
  t725 = extract<47:40>(v7883)
  t726 = extract<39:32>(v7883)
  t727 = extract<31:24>(v7883)
  t728 = extract<23:16>(v7883)
  t729 = extract<15:8>(v7883)
  t730 = extract<63:56>(v7861)
  t731 = extract<55:48>(v7861)
  t732 = extract<47:40>(v7861)
  t733 = extract<39:32>(v7861)
  t734 = extract<31:24>(v7861)
  t735 = extract<23:16>(v7861)
  t736 = extract<15:8>(v7861)
  t737 = extract<63:56>(v8073)
  t738 = extract<55:48>(v8073)
  t739 = extract<47:40>(v8073)
  t740 = extract<39:32>(v8073)
  t741 = extract<31:24>(v8073)
  t742 = extract<23:16>(v8073)
  t743 = extract<15:8>(v8073)
  t744 = extract<63:56>(v8043)
  t745 = extract<55:48>(v8043)
  t746 = extract<47:40>(v8043)
  t747 = extract<39:32>(v8043)
  t748 = extract<31:24>(v8043)
  t749 = extract<23:16>(v8043)
  t750 = extract<15:8>(v8043)
  t751 = extract<63:56>(v8067)
  t752 = extract<55:48>(v8067)
  t753 = extract<47:40>(v8067)
  t754 = extract<39:32>(v8067)
  t755 = extract<31:24>(v8067)
  t756 = extract<23:16>(v8067)
  t757 = extract<15:8>(v8067)
  t758 = extract<63:56>(v8036)
  t759 = extract<55:48>(v8036)
  t760 = extract<47:40>(v8036)
  t761 = extract<39:32>(v8036)
  t762 = extract<31:24>(v8036)
  t763 = extract<23:16>(v8036)
  t764 = extract<15:8>(v8036)
  t765 = extract<63:56>(v8088)
  t766 = extract<55:48>(v8088)
  t767 = extract<47:40>(v8088)
  t768 = extract<39:32>(v8088)
  t769 = extract<31:24>(v8088)
  t770 = extract<23:16>(v8088)
  t771 = extract<15:8>(v8088)
  t772 = extract<63:56>(v8085)
  t773 = extract<55:48>(v8085)
  t774 = extract<47:40>(v8085)
  t775 = extract<39:32>(v8085)
  t776 = extract<31:24>(v8085)
  t777 = extract<23:16>(v8085)
  t778 = extract<15:8>(v8085)
  t779 = extract<63:56>(v7855)
  t780 = extract<55:48>(v7855)
  t781 = extract<47:40>(v7855)
  t782 = extract<39:32>(v7855)
  t783 = extract<31:24>(v7855)
  t784 = extract<23:16>(v7855)
  t785 = extract<15:8>(v7855)
  t786 = extract<63:56>(v8280)
  t787 = extract<55:48>(v8280)
  t788 = extract<47:40>(v8280)
  t789 = extract<39:32>(v8280)
  t790 = extract<31:24>(v8280)
  t791 = extract<23:16>(v8280)
  t792 = extract<15:8>(v8280)
  t793 = extract<63:56>(v8076)
  t794 = extract<55:48>(v8076)
  t795 = extract<47:40>(v8076)
  t796 = extract<39:32>(v8076)
  t797 = extract<31:24>(v8076)
  t798 = extract<23:16>(v8076)
  t799 = extract<15:8>(v8076)
  t800 = extract<63:56>(v8082)
  t801 = extract<55:48>(v8082)
  t802 = extract<47:40>(v8082)
  t803 = extract<39:32>(v8082)
  t804 = extract<31:24>(v8082)
  t805 = extract<23:16>(v8082)
  t806 = extract<15:8>(v8082)
  t807 = extract<63:56>(v8070)
  t808 = extract<55:48>(v8070)
  t809 = extract<47:40>(v8070)
  t810 = extract<39:32>(v8070)
  t811 = extract<31:24>(v8070)
  t812 = extract<23:16>(v8070)
  t813 = extract<15:8>(v8070)
  t814 = extract<63:56>(v9007)
  t815 = extract<55:48>(v9007)
  t816 = extract<47:40>(v9007)
  t817 = extract<39:32>(v9007)
  t818 = extract<31:24>(v9007)
  t819 = extract<23:16>(v9007)
  t820 = extract<15:8>(v9007)
  t821 = (v9488 - v9495)
  t822 = (extract<31:0>(v9514) & extract<31:0>(v9435))
  t823 = extract<63:56>(v9639)
  t824 = extract<55:48>(v9639)
  t825 = extract<47:40>(v9639)
  t826 = extract<39:32>(v9639)
  t827 = extract<31:24>(v9639)
  t828 = extract<23:16>(v9639)
  t829 = extract<15:8>(v9639)
  t830 = extract<63:56>(v9719)
  t831 = extract<55:48>(v9719)
  t832 = extract<47:40>(v9719)
  t833 = extract<39:32>(v9719)
  t834 = extract<31:24>(v9719)
  t835 = extract<23:16>(v9719)
  t836 = extract<15:8>(v9719)
  t837 = extract<63:56>(v9784)
  t838 = extract<55:48>(v9784)
  t839 = extract<47:40>(v9784)
  t840 = extract<39:32>(v9784)
  t841 = extract<31:24>(v9784)
  t842 = extract<23:16>(v9784)
  t843 = extract<15:8>(v9784)
  t844 = extract<63:56>(v9512)
  t845 = extract<55:48>(v9512)
  t846 = extract<47:40>(v9512)
  t847 = extract<39:32>(v9512)
  t848 = extract<31:24>(v9512)
  t849 = extract<23:16>(v9512)
  t850 = extract<15:8>(v9512)
  t851 = extract<63:56>(v9899)
  t852 = extract<55:48>(v9899)
  t853 = extract<47:40>(v9899)
  t854 = extract<39:32>(v9899)
  t855 = extract<31:24>(v9899)
  t856 = extract<23:16>(v9899)
  t857 = extract<15:8>(v9899)
  t858 = (0x1 & ((v9808 == 1) ? 0x1 : 0x0))
  t859 = zext<?>(v9961)
  t860 = (extract<31:0>(v9919) & v9962)
  t861 = extract<63:56>(v9966)
  t862 = extract<55:48>(v9966)
  t863 = extract<47:40>(v9966)
  t864 = extract<39:32>(v9966)
  t865 = extract<31:24>(v9965)
  t866 = extract<23:16>(v9965)
  t867 = extract<15:8>(v9965)
  t868 = extract<63:56>(v9997)
  t869 = extract<55:48>(v9997)
  t870 = extract<47:40>(v9997)
  t871 = extract<39:32>(v9997)
  t872 = extract<31:24>(v9997)
  t873 = extract<23:16>(v9997)
  t874 = extract<15:8>(v9997)
  t875 = extract<63:56>(v10028)
  t876 = extract<55:48>(v10028)
  t877 = extract<47:40>(v10028)
  t878 = extract<39:32>(v10028)
  t879 = extract<31:24>(v10028)
  t880 = extract<23:16>(v10028)
  t881 = extract<15:8>(v10028)
  t882 = extract<63:56>(v10288)
  t883 = extract<55:48>(v10288)
  t884 = extract<47:40>(v10288)
  t885 = extract<39:32>(v10288)
  t886 = extract<31:24>(v10288)
  t887 = extract<23:16>(v10288)
  t888 = extract<15:8>(v10288)
  t889 = extract<63:56>(v10343)
  t890 = extract<55:48>(v10343)
  t891 = extract<47:40>(v10343)
  t892 = extract<39:32>(v10343)
  t893 = extract<31:24>(v10343)
  t894 = extract<23:16>(v10343)
  t895 = extract<15:8>(v10343)
  t896 = extract<63:56>(v10854)
  t897 = extract<55:48>(v10854)
  t898 = extract<47:40>(v10854)
  t899 = extract<39:32>(v10854)
  t900 = extract<31:24>(v10854)
  t901 = extract<23:16>(v10854)
  t902 = extract<15:8>(v10854)
  t903 = extract<63:56>(v10880)
  t904 = extract<55:48>(v10880)
  t905 = extract<47:40>(v10880)
  t906 = extract<39:32>(v10880)
  t907 = extract<31:24>(v10880)
  t908 = extract<23:16>(v10880)
  t909 = extract<15:8>(v10880)
  t910 = extract<63:56>(v10893)
  t911 = extract<55:48>(v10893)
  t912 = extract<47:40>(v10893)
  t913 = extract<39:32>(v10893)
  t914 = extract<31:24>(v10893)
  t915 = extract<23:16>(v10893)
  t916 = extract<15:8>(v10893)
  t917 = extract<63:56>(v10906)
  t918 = extract<55:48>(v10906)
  t919 = extract<47:40>(v10906)
  t920 = extract<39:32>(v10906)
  t921 = extract<31:24>(v10906)
  t922 = extract<23:16>(v10906)
  t923 = extract<15:8>(v10906)
  t924 = ((v11291 == 0) ? 0x1 : 0x0)
  t925 = zext<?>(v11304)
  t926 = (v11305 & 0x1)
  t927 = (0x1 & v11308)
  t928 = extract<63:56>(v11185)
  t929 = extract<55:48>(v11185)
  t930 = extract<47:40>(v11185)
  t931 = extract<39:32>(v11185)
  t932 = extract<31:24>(v11185)
  t933 = extract<23:16>(v11185)
  t934 = extract<15:8>(v11185)
  t935 = extract<63:56>(v11337)
  t936 = extract<55:48>(v11337)
  t937 = extract<47:40>(v11337)
  t938 = extract<39:32>(v11337)
  t939 = extract<31:24>(v11337)
  t940 = extract<23:16>(v11337)
  t941 = extract<15:8>(v11337)
  t942 = extract<63:56>(v11383)
  t943 = extract<55:48>(v11383)
  t944 = extract<47:40>(v11383)
  t945 = extract<39:32>(v11383)
  t946 = extract<31:24>(v11383)
  t947 = extract<23:16>(v11383)
  t948 = extract<15:8>(v11383)
  t949 = extract<63:56>(v11493)
  t950 = extract<55:48>(v11493)
  t951 = extract<47:40>(v11493)
  t952 = extract<39:32>(v11493)
  t953 = extract<31:24>(v11493)
  t954 = extract<23:16>(v11493)
  t955 = extract<15:8>(v11493)
  t956 = extract<63:56>(v11528)
  t957 = extract<55:48>(v11528)
  t958 = extract<47:40>(v11528)
  t959 = extract<39:32>(v11528)
  t960 = extract<31:24>(v11528)
  t961 = extract<23:16>(v11528)
  t962 = extract<15:8>(v11528)
  t963 = extract<63:56>(v11672)
  t964 = extract<55:48>(v11672)
  t965 = extract<47:40>(v11672)
  t966 = extract<39:32>(v11672)
  t967 = extract<31:24>(v11672)
  t968 = extract<23:16>(v11672)
  t969 = extract<15:8>(v11672)
  t970 = extract<63:56>(v11703)
  t971 = extract<55:48>(v11703)
  t972 = extract<47:40>(v11703)
  t973 = extract<39:32>(v11703)
  t974 = extract<31:24>(v11703)
  t975 = extract<23:16>(v11703)
  t976 = extract<15:8>(v11703)
  t977 = extract<63:56>(v11962)
  t978 = extract<55:48>(v11962)
  t979 = extract<47:40>(v11962)
  t980 = extract<39:32>(v11962)
  t981 = extract<31:24>(v11962)
  t982 = extract<23:16>(v11962)
  t983 = extract<15:8>(v11962)
  t984 = extract<63:56>(v11966)
  t985 = extract<55:48>(v11966)
  t986 = extract<47:40>(v11966)
  t987 = extract<39:32>(v11966)
  t988 = extract<31:24>(v11966)
  t989 = extract<23:16>(v11966)
  t990 = extract<15:8>(v11966)
  t991 = extract<63:56>(v11986)
  t992 = extract<55:48>(v11986)
  t993 = extract<47:40>(v11986)
  t994 = extract<39:32>(v11986)
  t995 = extract<31:24>(v11986)
  t996 = extract<23:16>(v11986)
  t997 = extract<15:8>(v11986)
  t998 = extract<63:56>(v11982)
  t999 = extract<55:48>(v11982)
  t1000 = extract<47:40>(v11982)
  t1001 = extract<39:32>(v11982)
  t1002 = extract<31:24>(v11982)
  t1003 = extract<23:16>(v11982)
  t1004 = extract<15:8>(v11982)
  t1005 = extract<63:56>(v11940)
  t1006 = extract<55:48>(v11940)
  t1007 = extract<47:40>(v11940)
  t1008 = extract<39:32>(v11940)
  t1009 = extract<31:24>(v11940)
  t1010 = extract<23:16>(v11940)
  t1011 = extract<15:8>(v11940)
  t1012 = extract<63:56>(v11996)
  t1013 = extract<55:48>(v11996)
  t1014 = extract<47:40>(v11996)
  t1015 = extract<39:32>(v11996)
  t1016 = extract<31:24>(v11996)
  t1017 = extract<23:16>(v11996)
  t1018 = extract<15:8>(v11996)
  t1019 = extract<63:56>(v11974)
  t1020 = extract<55:48>(v11974)
  t1021 = extract<47:40>(v11974)
  t1022 = extract<39:32>(v11974)
  t1023 = extract<31:24>(v11974)
  t1024 = extract<23:16>(v11974)
  t1025 = extract<15:8>(v11974)
  t1026 = extract<63:56>(v12186)
  t1027 = extract<55:48>(v12186)
  t1028 = extract<47:40>(v12186)
  t1029 = extract<39:32>(v12186)
  t1030 = extract<31:24>(v12186)
  t1031 = extract<23:16>(v12186)
  t1032 = extract<15:8>(v12186)
  t1033 = extract<63:56>(v12156)
  t1034 = extract<55:48>(v12156)
  t1035 = extract<47:40>(v12156)
  t1036 = extract<39:32>(v12156)
  t1037 = extract<31:24>(v12156)
  t1038 = extract<23:16>(v12156)
  t1039 = extract<15:8>(v12156)
  t1040 = extract<63:56>(v12180)
  t1041 = extract<55:48>(v12180)
  t1042 = extract<47:40>(v12180)
  t1043 = extract<39:32>(v12180)
  t1044 = extract<31:24>(v12180)
  t1045 = extract<23:16>(v12180)
  t1046 = extract<15:8>(v12180)
  t1047 = extract<63:56>(v12149)
  t1048 = extract<55:48>(v12149)
  t1049 = extract<47:40>(v12149)
  t1050 = extract<39:32>(v12149)
  t1051 = extract<31:24>(v12149)
  t1052 = extract<23:16>(v12149)
  t1053 = extract<15:8>(v12149)
  t1054 = extract<63:56>(v12201)
  t1055 = extract<55:48>(v12201)
  t1056 = extract<47:40>(v12201)
  t1057 = extract<39:32>(v12201)
  t1058 = extract<31:24>(v12201)
  t1059 = extract<23:16>(v12201)
  t1060 = extract<15:8>(v12201)
  t1061 = extract<63:56>(v12198)
  t1062 = extract<55:48>(v12198)
  t1063 = extract<47:40>(v12198)
  t1064 = extract<39:32>(v12198)
  t1065 = extract<31:24>(v12198)
  t1066 = extract<23:16>(v12198)
  t1067 = extract<15:8>(v12198)
  t1068 = extract<63:56>(v11968)
  t1069 = extract<55:48>(v11968)
  t1070 = extract<47:40>(v11968)
  t1071 = extract<39:32>(v11968)
  t1072 = extract<31:24>(v11968)
  t1073 = extract<23:16>(v11968)
  t1074 = extract<15:8>(v11968)
  t1075 = extract<63:56>(v12393)
  t1076 = extract<55:48>(v12393)
  t1077 = extract<47:40>(v12393)
  t1078 = extract<39:32>(v12393)
  t1079 = extract<31:24>(v12393)
  t1080 = extract<23:16>(v12393)
  t1081 = extract<15:8>(v12393)
  t1082 = extract<63:56>(v12189)
  t1083 = extract<55:48>(v12189)
  t1084 = extract<47:40>(v12189)
  t1085 = extract<39:32>(v12189)
  t1086 = extract<31:24>(v12189)
  t1087 = extract<23:16>(v12189)
  t1088 = extract<15:8>(v12189)
  t1089 = extract<63:56>(v12195)
  t1090 = extract<55:48>(v12195)
  t1091 = extract<47:40>(v12195)
  t1092 = extract<39:32>(v12195)
  t1093 = extract<31:24>(v12195)
  t1094 = extract<23:16>(v12195)
  t1095 = extract<15:8>(v12195)
  t1096 = extract<63:56>(v12183)
  t1097 = extract<55:48>(v12183)
  t1098 = extract<47:40>(v12183)
  t1099 = extract<39:32>(v12183)
  t1100 = extract<31:24>(v12183)
  t1101 = extract<23:16>(v12183)
  t1102 = extract<15:8>(v12183)
  t1103 = extract<63:56>(v13354)
  t1104 = extract<55:48>(v13354)
  t1105 = extract<47:40>(v13354)
  t1106 = extract<39:32>(v13354)
  t1107 = extract<31:24>(v13354)
  t1108 = extract<23:16>(v13354)
  t1109 = extract<15:8>(v13354)
  t1110 = (v13698 - v13705)
  t1111 = extract<63:56>(v13735)
  t1112 = extract<55:48>(v13735)
  t1113 = extract<47:40>(v13735)
  t1114 = extract<39:32>(v13735)
  t1115 = extract<31:24>(v13735)
  t1116 = extract<23:16>(v13735)
  t1117 = extract<15:8>(v13735)
  t1118 = extract<63:56>(v13748)
  t1119 = extract<55:48>(v13748)
  t1120 = extract<47:40>(v13748)
  t1121 = extract<39:32>(v13748)
  t1122 = extract<31:24>(v13748)
  t1123 = extract<23:16>(v13748)
  t1124 = extract<15:8>(v13748)
  t1125 = extract<63:56>(v13774)
  t1126 = extract<55:48>(v13774)
  t1127 = extract<47:40>(v13774)
  t1128 = extract<39:32>(v13774)
  t1129 = extract<31:24>(v13774)
  t1130 = extract<23:16>(v13774)
  t1131 = extract<15:8>(v13774)
  t1132 = extract<63:56>(v13787)
  t1133 = extract<55:48>(v13787)
  t1134 = extract<47:40>(v13787)
  t1135 = extract<39:32>(v13787)
  t1136 = extract<31:24>(v13787)
  t1137 = extract<23:16>(v13787)
  t1138 = extract<15:8>(v13787)
  t1139 = extract<63:56>(v13800)
  t1140 = extract<55:48>(v13800)
  t1141 = extract<47:40>(v13800)
  t1142 = extract<39:32>(v13800)
  t1143 = extract<31:24>(v13800)
  t1144 = extract<23:16>(v13800)
  t1145 = extract<15:8>(v13800)
  t1146 = extract<63:56>(v13826)
  t1147 = extract<55:48>(v13826)
  t1148 = extract<47:40>(v13826)
  t1149 = extract<39:32>(v13826)
  t1150 = extract<31:24>(v13826)
  t1151 = extract<23:16>(v13826)
  t1152 = extract<15:8>(v13826)
  t1153 = (extract<31:0>(v13843) & extract<31:0>(v13645))
  t1154 = extract<63:56>(v14281)
  t1155 = extract<55:48>(v14281)
  t1156 = extract<47:40>(v14281)
  t1157 = extract<39:32>(v14281)
  t1158 = extract<31:24>(v14281)
  t1159 = extract<23:16>(v14281)
  t1160 = extract<15:8>(v14281)
  t1161 = extract<63:56>(v14583)
  t1162 = extract<55:48>(v14583)
  t1163 = extract<47:40>(v14583)
  t1164 = extract<39:32>(v14583)
  t1165 = extract<31:24>(v14583)
  t1166 = extract<23:16>(v14583)
  t1167 = extract<15:8>(v14583)
  t1168 = extract<63:56>(v13124)
  t1169 = extract<55:48>(v13124)
  t1170 = extract<47:40>(v13124)
  t1171 = extract<39:32>(v13124)
  t1172 = extract<31:24>(v13124)
  t1173 = extract<23:16>(v13124)
  t1174 = extract<15:8>(v13124)
  t1175 = extract<63:56>(v14699)
  t1176 = extract<55:48>(v14699)
  t1177 = extract<47:40>(v14699)
  t1178 = extract<39:32>(v14699)
  t1179 = extract<31:24>(v14699)
  t1180 = extract<23:16>(v14699)
  t1181 = extract<15:8>(v14699)
  t1182 = (((v14588 == 1) ? 0x1 : 0x0) & 0x1)
  t1183 = zext<?>(v14759)
  t1184 = (extract<31:0>(v14719) & v14760)
  t1185 = extract<63:56>(v14764)
  t1186 = extract<55:48>(v14764)
  t1187 = extract<47:40>(v14764)
  t1188 = extract<39:32>(v14764)
  t1189 = extract<31:24>(v14763)
  t1190 = extract<23:16>(v14763)
  t1191 = extract<15:8>(v14763)
  t1192 = extract<63:56>(v14579)
  t1193 = extract<55:48>(v14579)
  t1194 = extract<47:40>(v14579)
  t1195 = extract<39:32>(v14579)
  t1196 = extract<31:24>(v14579)
  t1197 = extract<23:16>(v14579)
  t1198 = extract<15:8>(v14579)
  t1199 = extract<63:56>(v14883)
  t1200 = extract<55:48>(v14883)
  t1201 = extract<47:40>(v14883)
  t1202 = extract<39:32>(v14883)
  t1203 = extract<31:24>(v14883)
  t1204 = extract<23:16>(v14883)
  t1205 = extract<15:8>(v14883)
  t1206 = extract<63:56>(v15142)
  t1207 = extract<55:48>(v15142)
  t1208 = extract<47:40>(v15142)
  t1209 = extract<39:32>(v15142)
  t1210 = extract<31:24>(v15142)
  t1211 = extract<23:16>(v15142)
  t1212 = extract<15:8>(v15142)
  t1213 = extract<63:56>(v15377)
  t1214 = extract<55:48>(v15377)
  t1215 = extract<47:40>(v15377)
  t1216 = extract<39:32>(v15377)
  t1217 = extract<31:24>(v15377)
  t1218 = extract<23:16>(v15377)
  t1219 = extract<15:8>(v15377)
  t1220 = ((v15482 == 0) ? 0x1 : 0x0)
  t1221 = zext<?>(v15493)
  t1222 = extract<63:56>(v15385)
  t1223 = extract<55:48>(v15385)
  t1224 = extract<47:40>(v15385)
  t1225 = extract<39:32>(v15385)
  t1226 = extract<31:24>(v15385)
  t1227 = extract<23:16>(v15385)
  t1228 = extract<15:8>(v15385)
  t1229 = extract<63:56>(v15524)
  t1230 = extract<55:48>(v15524)
  t1231 = extract<47:40>(v15524)
  t1232 = extract<39:32>(v15524)
  t1233 = extract<31:24>(v15524)
  t1234 = extract<23:16>(v15524)
  t1235 = extract<15:8>(v15524)
  t1236 = extract<63:56>(v15747)
  t1237 = extract<55:48>(v15747)
  t1238 = extract<47:40>(v15747)
  t1239 = extract<39:32>(v15747)
  t1240 = extract<31:24>(v15747)
  t1241 = extract<23:16>(v15747)
  t1242 = extract<15:8>(v15747)
  t1243 = extract<63:56>(v15943)
  t1244 = extract<55:48>(v15943)
  t1245 = extract<47:40>(v15943)
  t1246 = extract<39:32>(v15943)
  t1247 = extract<31:24>(v15943)
  t1248 = extract<23:16>(v15943)
  t1249 = extract<15:8>(v15943)
  t1250 = extract<63:56>(v16081)
  t1251 = extract<55:48>(v16081)
  t1252 = extract<47:40>(v16081)
  t1253 = extract<39:32>(v16081)
  t1254 = extract<31:24>(v16081)
  t1255 = extract<23:16>(v16081)
  t1256 = extract<15:8>(v16081)
  t1257 = extract<63:56>(v16181)
  t1258 = extract<55:48>(v16181)
  t1259 = extract<47:40>(v16181)
  t1260 = extract<39:32>(v16181)
  t1261 = extract<31:24>(v16181)
  t1262 = extract<23:16>(v16181)
  t1263 = extract<15:8>(v16181)
  t1264 = extract<63:56>(v16336)
  t1265 = extract<55:48>(v16336)
  t1266 = extract<47:40>(v16336)
  t1267 = extract<39:32>(v16336)
  t1268 = extract<31:24>(v16336)
  t1269 = extract<23:16>(v16336)
  t1270 = extract<15:8>(v16336)
  t1271 = extract<63:56>(v16505)
  t1272 = extract<55:48>(v16505)
  t1273 = extract<47:40>(v16505)
  t1274 = extract<39:32>(v16505)
  t1275 = extract<31:24>(v16505)
  t1276 = extract<23:16>(v16505)
  t1277 = extract<15:8>(v16505)
  t1278 = extract<63:56>(v16509)
  t1279 = extract<55:48>(v16509)
  t1280 = extract<47:40>(v16509)
  t1281 = extract<39:32>(v16509)
  t1282 = extract<31:24>(v16509)
  t1283 = extract<23:16>(v16509)
  t1284 = extract<15:8>(v16509)
  t1285 = extract<63:56>(v16529)
  t1286 = extract<55:48>(v16529)
  t1287 = extract<47:40>(v16529)
  t1288 = extract<39:32>(v16529)
  t1289 = extract<31:24>(v16529)
  t1290 = extract<23:16>(v16529)
  t1291 = extract<15:8>(v16529)
  t1292 = extract<63:56>(v16525)
  t1293 = extract<55:48>(v16525)
  t1294 = extract<47:40>(v16525)
  t1295 = extract<39:32>(v16525)
  t1296 = extract<31:24>(v16525)
  t1297 = extract<23:16>(v16525)
  t1298 = extract<15:8>(v16525)
  t1299 = extract<63:56>(v16483)
  t1300 = extract<55:48>(v16483)
  t1301 = extract<47:40>(v16483)
  t1302 = extract<39:32>(v16483)
  t1303 = extract<31:24>(v16483)
  t1304 = extract<23:16>(v16483)
  t1305 = extract<15:8>(v16483)
  t1306 = extract<63:56>(v16539)
  t1307 = extract<55:48>(v16539)
  t1308 = extract<47:40>(v16539)
  t1309 = extract<39:32>(v16539)
  t1310 = extract<31:24>(v16539)
  t1311 = extract<23:16>(v16539)
  t1312 = extract<15:8>(v16539)
  t1313 = extract<63:56>(v16517)
  t1314 = extract<55:48>(v16517)
  t1315 = extract<47:40>(v16517)
  t1316 = extract<39:32>(v16517)
  t1317 = extract<31:24>(v16517)
  t1318 = extract<23:16>(v16517)
  t1319 = extract<15:8>(v16517)
  t1320 = extract<63:56>(v16665)
  t1321 = extract<55:48>(v16665)
  t1322 = extract<47:40>(v16665)
  t1323 = extract<39:32>(v16665)
  t1324 = extract<31:24>(v16665)
  t1325 = extract<23:16>(v16665)
  t1326 = extract<15:8>(v16665)
  t1327 = extract<63:56>(v16667)
  t1328 = extract<55:48>(v16667)
  t1329 = extract<47:40>(v16667)
  t1330 = extract<39:32>(v16667)
  t1331 = extract<31:24>(v16667)
  t1332 = extract<23:16>(v16667)
  t1333 = extract<15:8>(v16667)
  t1334 = extract<31:0>(v16807)
  t1335 = -(v16789)
  t1336 = extract<63:56>(v16789)
  t1337 = extract<55:48>(v16789)
  t1338 = extract<47:40>(v16789)
  t1339 = extract<39:32>(v16789)
  t1340 = extract<31:24>(v16789)
  t1341 = extract<23:16>(v16789)
  t1342 = extract<15:8>(v16789)
  t1343 = -(v16854)
  t1344 = extract<63:56>(v16511)
  t1345 = extract<55:48>(v16511)
  t1346 = extract<47:40>(v16511)
  t1347 = extract<39:32>(v16511)
  t1348 = extract<31:24>(v16511)
  t1349 = extract<23:16>(v16511)
  t1350 = extract<15:8>(v16511)
  t1351 = extract<7:0>(v16935)
  t1352 = (0x2 * extract<7:0>(v16935))
  t1353 = (0x3 * extract<7:0>(v16935))
  t1354 = (0x4 * extract<7:0>(v16935))
  t1355 = (0x5 * extract<7:0>(v16935))
  t1356 = (0x6 * extract<7:0>(v16935))
  t1357 = (0x7 * extract<7:0>(v16935))
  t1358 = (0x8 * extract<7:0>(v16935))
  t1359 = (0x9 * extract<7:0>(v16935))
  t1360 = (0xa * extract<7:0>(v16935))
  t1361 = (0xb * extract<7:0>(v16935))
  t1362 = (0xc * extract<7:0>(v16935))
  t1363 = (0xd * extract<7:0>(v16935))
  t1364 = (0xe * extract<7:0>(v16935))
  t1365 = (0xf * extract<7:0>(v16935))
  t1366 = (0x10 * extract<7:0>(v16935))
  t1367 = (0x11 * extract<7:0>(v16935))
  t1368 = (0x12 * extract<7:0>(v16935))
  t1369 = (0x13 * extract<7:0>(v16935))
  t1370 = (0x14 * extract<7:0>(v16935))
  t1371 = (0x15 * extract<7:0>(v16935))
  t1372 = (0x16 * extract<7:0>(v16935))
  t1373 = (0x17 * extract<7:0>(v16935))
  t1374 = (0x18 * extract<7:0>(v16935))
  t1375 = (0x19 * extract<7:0>(v16935))
  t1376 = (0x1a * extract<7:0>(v16935))
  t1377 = (0x1b * extract<7:0>(v16935))
  t1378 = (0x1c * extract<7:0>(v16935))
  t1379 = (0x1d * extract<7:0>(v16935))
  t1380 = (0x1e * extract<7:0>(v16935))
  t1381 = (0x1f * extract<7:0>(v16935))
  t1382 = (0x20 * extract<7:0>(v16935))
  t1383 = (0x21 * extract<7:0>(v16935))
  t1384 = (0x22 * extract<7:0>(v16935))
  t1385 = (0x23 * extract<7:0>(v16935))
  t1386 = (0x24 * extract<7:0>(v16935))
  t1387 = (0x25 * extract<7:0>(v16935))
  t1388 = (0x26 * extract<7:0>(v16935))
  t1389 = (0x27 * extract<7:0>(v16935))
  t1390 = (0x28 * extract<7:0>(v16935))
  t1391 = (0x29 * extract<7:0>(v16935))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18092300d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180520e58: mov rbp, rsp
    rbp = v2809;

    // 0x180520e62: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180520e6d: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180520e75: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x180520e94: mov rsi, rax
    rsi = v2859;

    // 0x180520eba: mov r9, rdi
    r9 = v2904;

    // 0x180520ed8: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180520eea: setb bl
    rbx = t1;

    // 0x180520ef0: or bl, r9b
    rbx = t1;

    // 0x180520ef7: imul r8, r9
    r8 = v2879;

    // 0x180520efb: mov rdi, rdx
    rdi = v2844;

    // 0x180520f08: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x180520f14: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180520f20: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180520f29: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180520f38: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180520f44: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180520f53: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180520f6b: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180520f7a: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180520f86: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180520f92: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180520fa1: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x180520fb0: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2742;

    // 0x180520ff9: imul rcx, r9
    rcx = v3227;

    // 0x18052100d: mov rax, rdx
    rax = v3206;

    // 0x180521010: xor rax, r10
    rax = v3255;

    // 0x180521017: mov rcx, rax
    rcx = v3266;

    // 0x18052101e: mov r9, rax
    r9 = v3266;

    // 0x180521035: mov rbx, rdx
    rbx = v3206;

    // 0x180521038: xor rbx, r11
    rbx = v3302;

    // 0x18052103f: mov rcx, rbx
    rcx = v3313;

    // 0x180521046: mov rax, rbx
    rax = v3313;

    // 0x180521068: mov r11, rdx
    r11 = v3206;

    // 0x18052106b: xor r11, r10
    r11 = v3364;

    // 0x180521072: mov rcx, r11
    rcx = v3375;

    // 0x180521079: mov rbx, r11
    rbx = v3375;

    // 0x1805210b4: mov r11, rdx
    r11 = v3206;

    // 0x1805210b7: xor r11, r10
    r11 = v3447;

    // 0x1805210be: mov rcx, r11
    rcx = v3458;

    // 0x1805210c5: mov rbx, r11
    rbx = v3458;

    // 0x1805210e6: mov rcx, rdx
    rcx = v3206;

    // 0x1805210e9: mov rsi, r14
    rsi = v2949;

    // 0x1805210f0: sub dl, sil
    rdx = t2;

    // 0x1805210fa: mov rax, rcx
    rax = v3514;

    // 0x180521101: mov r10, rcx
    r10 = v3514;

    // 0x180521108: mov r9, rcx
    r9 = v3514;

    // 0x1805211d3: mul dl
    rax = t3;

    // 0x1805211d5: add al, sil
    rax = t4;

    // 0x180521209: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2844;

    // 0x180521234: imul r8, rax
    r8 = v3977;

    // 0x180521272: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2936;

    // 0x18052127a: add rdi, r10
    rdi = v4035;

    // 0x18052127d: sub r9, r10
    r9 = v4060;

    // 0x1805212ba: imul r10, rax
    r10 = v4119;

    // 0x1805212d2: add r9, r10
    r9 = v4144;

    // 0x1805212e2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3126;

    // 0x1805212e6: sub rcx, rsi
    rcx = t5;

    // 0x1805212f3: add r10, rcx
    r10 = t6;

    // 0x1805212fa: add r10, rsi
    r10 = v4187;

    // 0x180521307: mov rax, qword ptr [rbp - 0x70]
    rax = v3139;

    // 0x18052130b: mov r11, rax
    r11 = v4221;

    // 0x18052130e: xor r11, rsi
    r11 = v4219;

    // 0x180521315: mov rcx, r11
    rcx = v4232;

    // 0x18052131c: mov rbx, r11
    rbx = v4232;

    // 0x180521333: mov r15, rax
    r15 = v4221;

    // 0x180521336: xor r15, r14
    r15 = v4268;

    // 0x18052133d: mov rcx, r15
    rcx = v4279;

    // 0x180521344: mov r11, r15
    r11 = v4279;

    // 0x180521366: mov r15, rax
    r15 = v4221;

    // 0x180521369: xor r15, r14
    r15 = v4330;

    // 0x180521370: mov rcx, r15
    rcx = v4341;

    // 0x18052137e: mov r12, r15
    r12 = v4341;

    // 0x1805213b6: mov r15, rax
    r15 = v4221;

    // 0x1805213b9: xor r15, rbx
    r15 = v4418;

    // 0x1805213c0: mov rcx, r15
    rcx = v4429;

    // 0x1805213c7: mov r12, r15
    r12 = v4429;

    // 0x1805213e8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2904;

    // 0x180521418: xor rax, rdx
    rax = v4531;

    // 0x18052141f: mov rcx, rax
    rcx = v4540;

    // 0x180521426: mov r14, rax
    r14 = v4540;

    // 0x180521450: mov rdi, rdx
    rdi = v4615;

    // 0x18052145d: mov r9, r12
    r9 = v4527;

    // 0x180521460: xor r9, r8
    r9 = v4619;

    // 0x180521467: mov rcx, r9
    rcx = v4630;

    // 0x18052146e: mov rdx, r9
    rdx = v4630;

    // 0x18052148f: mov r9, r12
    r9 = v4527;

    // 0x180521492: xor r9, r8
    r9 = v4688;

    // 0x180521499: mov rcx, r9
    rcx = v4699;

    // 0x1805214a0: mov r10, r9
    r10 = v4699;

    // 0x1805214cb: mov r10, r12
    r10 = v4527;

    // 0x1805214ce: xor r10, r8
    r10 = v4755;

    // 0x1805214d5: mov rcx, r10
    rcx = v4766;

    // 0x1805214dc: mov r11, r10
    r11 = v4766;

    // 0x180521501: mov rax, qword ptr [rbp - 0x28]
    rax = v3944;

    // 0x180521514: sub r8, rsi
    r8 = v4837;

    // 0x180521521: imul r8, rdi
    r8 = v4839;

    // 0x180521537: mov r9, r12
    r9 = v4527;

    // 0x18052153a: xor r9, rax
    r9 = v4880;

    // 0x180521541: mov rcx, r9
    rcx = v4891;

    // 0x180521548: mov r10, r9
    r10 = v4891;

    // 0x180521576: mov r10, rcx
    r10 = v4954;

    // 0x180521587: mov r9, r12
    r9 = v4527;

    // 0x18052158a: xor r9, rax
    r9 = v4974;

    // 0x180521591: mov rcx, r9
    rcx = v4985;

    // 0x180521598: mov rdi, r9
    rdi = v4985;

    // 0x1805215b3: add r8, rsi
    r8 = v4860;

    // 0x1805215b6: mov rax, rdi
    rax = v5025;

    // 0x1805215d3: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3139;

    // 0x1805215d7: mov rsi, rdi
    rsi = v5073;

    // 0x1805215da: xor rsi, rdx
    rsi = v5071;

    // 0x1805215e1: mov rcx, rsi
    rcx = v5084;

    // 0x1805215e8: mov rax, rsi
    rax = v5084;

    // 0x1805215f6: add r14, r8
    r14 = v5043;

    // 0x18052160a: mov r8, rdi
    r8 = v5073;

    // 0x18052160d: xor r8, rsi
    r8 = v5136;

    // 0x180521614: mov rcx, r8
    rcx = v5147;

    // 0x18052161b: mov rdx, r8
    rdx = v5147;

    // 0x180521639: mov r8, rdi
    r8 = v5073;

    // 0x18052163c: xor r8, rsi
    r8 = v5194;

    // 0x180521643: mov rcx, r8
    rcx = v5205;

    // 0x18052164a: mov r9, r8
    r9 = v5205;

    // 0x180521651: shr r9, cl
    r9 = v5220;

    // 0x180521684: mov r11, qword ptr [rbp - 0x18]
    r11 = v2936;

    // 0x1805216a7: mov r9, rsi
    r9 = v5317;

    // 0x1805216ba: mov rsi, rdi
    rsi = v5073;

    // 0x1805216bd: xor rsi, rdx
    rsi = v5332;

    // 0x1805216c4: mov rcx, rsi
    rcx = v5343;

    // 0x1805216cb: mov r8, rsi
    r8 = v5343;

    // 0x180521700: xor rdi, rsi
    rdi = v5416;

    // 0x180521707: mov rcx, rdi
    rcx = v5425;

    // 0x18052170e: mov rdx, rdi
    rdx = v5425;

    // 0x180521739: sub rdx, r9
    rdx = v5492;

    // 0x18052173c: mov rbx, r9
    rbx = v5321;

    // 0x180521750: mov r10, qword ptr [rbp - 0x90]
    r10 = v3074;

    // 0x180521757: mov rdi, r10
    rdi = v5534;

    // 0x18052175a: xor rdi, rax
    rdi = t7;

    // 0x18052175d: imul rdi, rax
    rdi = t8;

    // 0x180521761: mov rcx, rdi
    rcx = v5545;

    // 0x180521764: shr rcx, 0x3c
    rcx = t9;

    // 0x180521768: mov rsi, rdi
    rsi = v5545;

    // 0x18052176b: shr rsi, 0x20
    rsi = t10;

    // 0x18052176f: shr rsi, cl
    rsi = t11;

    // 0x18052177f: xor rsi, rdi
    rsi = t12;

    // 0x180521782: imul rsi, rax
    rsi = t13;

    // 0x180521790: mov rdx, r10
    rdx = v5534;

    // 0x180521793: xor rdx, rax
    rdx = t14;

    // 0x180521796: imul rdx, rax
    rdx = t15;

    // 0x18052179a: mov rcx, rdx
    rcx = v5606;

    // 0x18052179d: shr rcx, 0x3c
    rcx = t16;

    // 0x1805217a1: mov rdi, rdx
    rdi = v5606;

    // 0x1805217a4: shr rdi, 0x20
    rdi = t17;

    // 0x1805217a8: shr rdi, cl
    rdi = t18;

    // 0x1805217ab: xor rdi, rdx
    rdi = t19;

    // 0x1805217ae: imul rdi, rax
    rdi = t20;

    // 0x1805217b2: xor rsi, rdi
    rsi = t21;

    // 0x1805217b5: mov r8, rdi
    r8 = v5642;

    // 0x1805217c2: xor rax, rsi
    rax = t22;

    // 0x1805217cf: mov rdi, r10
    rdi = v5534;

    // 0x1805217d2: xor rdi, rsi
    rdi = t23;

    // 0x1805217d5: imul rdi, rsi
    rdi = t24;

    // 0x1805217d9: mov rcx, rdi
    rcx = v5675;

    // 0x1805217dc: shr rcx, 0x3c
    rcx = t25;

    // 0x1805217e0: mov rdx, rdi
    rdx = v5675;

    // 0x1805217e3: shr rdx, 0x20
    rdx = t26;

    // 0x1805217e7: shr rdx, cl
    rdx = t27;

    // 0x1805217ea: xor rdx, rdi
    rdx = t28;

    // 0x1805217ed: imul rdx, rsi
    rdx = t29;

    // 0x1805217f1: xor rdx, r8
    rdx = t30;

    // 0x1805217f4: mov rsi, r8
    rsi = v5653;

    // 0x180521808: mov rdi, r10
    rdi = v5534;

    // 0x18052180b: xor rdi, r9
    rdi = t31;

    // 0x18052180e: imul rdi, r9
    rdi = t32;

    // 0x180521812: mov rcx, rdi
    rcx = v5746;

    // 0x180521815: shr rcx, 0x3c
    rcx = t33;

    // 0x180521819: mov r8, rdi
    r8 = v5746;

    // 0x18052181c: shr r8, 0x20
    r8 = t34;

    // 0x180521820: shr r8, cl
    r8 = t35;

    // 0x18052182d: xor rcx, rdx
    rcx = t36;

    // 0x180521830: or rcx, rax
    rcx = t37;

    // 0x180521833: xor r8, rdi
    r8 = t38;

    // 0x180521836: imul r8, r9
    r8 = t39;

    // 0x18052183a: xor r8, rsi
    r8 = t40;

    // 0x180521847: xor rax, r8
    rax = t41;

    // 0x180521858: mov r8, qword ptr [rbp - 0x20]
    r8 = v2904;

    // 0x180521863: add rsi, r14
    rsi = v5117;

    // 0x180521885: mov rdi, rdx
    rdi = v5875;

    // 0x18052188f: or rax, rcx
    rax = t42;

    // 0x180521897: sete al
    rax = t43;

    // 0x18052189d: mov r8, rax
    r8 = v5916;

    // 0x1805218b8: mov r9, r12
    r9 = v4527;

    // 0x1805218be: mov rdx, rax
    rdx = v5945;

    // 0x1805218d2: mov rsi, r9
    rsi = v5978;

    // 0x1805218d5: mov r15, qword ptr [rbp - 0x120]
    r15 = v4847;

    // 0x1805218dc: imul rsi, r15
    rsi = v5986;

    // 0x1805218e0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3035;

    // 0x1805218e4: sub rcx, rdx
    rcx = t44;

    // 0x1805218e7: sub rcx, rsi
    rcx = t45;

    // 0x1805218ea: mov r10, rsi
    r10 = v5990;

    // 0x1805218f4: add rcx, rax
    rcx = t46;

    // 0x1805218f7: mov r11, rcx
    r11 = v6025;

    // 0x18052191f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3061;

    // 0x180521923: xor rcx, rdx
    rcx = t47;

    // 0x180521933: add rax, rdx
    rax = t48;

    // 0x180521936: sub rax, rcx
    rax = t49;

    // 0x180521943: add rdx, rax
    rdx = t50;

    // 0x180521946: imul rdx, r15
    rdx = v6112;

    // 0x18052194a: mov rsi, r15
    rsi = v5988;

    // 0x18052194d: add rdx, rcx
    rdx = t51;

    // 0x180521950: mov r14, rdx
    r14 = v6126;

    // 0x180521953: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2949;

    // 0x180521957: mov rax, qword ptr [rbp - 0x48]
    rax = v3514;

    // 0x18052195b: sub eax, ecx
    rax = t52;

    // 0x180521961: imul edx, eax
    rdx = t52;

    // 0x180521964: mov rax, r8
    rax = v5923;

    // 0x180521967: or rax, rdi
    rax = v5892;

    // 0x18052196a: mov r8, rax
    r8 = v6157;

    // 0x180521971: mov rax, qword ptr [rbp - 0x28]
    rax = v4954;

    // 0x180521975: mov rdi, rax
    rdi = v6177;

    // 0x180521983: sub r9, rdi
    r9 = v6196;

    // 0x180521986: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5304;

    // 0x1805219a2: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3048;

    // 0x1805219a9: imul r9, rbx
    r9 = t53;

    // 0x1805219ad: sub r9, r14
    r9 = t54;

    // 0x1805219b4: mov r11, rax
    r11 = v6177;

    // 0x1805219b7: mov r13, qword ptr [rbp - 0x60]
    r13 = v3100;

    // 0x1805219c2: add r12, r13
    r12 = v6251;

    // 0x1805219c9: sub r13, r14
    r13 = t55;

    // 0x1805219cc: mov r12, r14
    r12 = v6134;

    // 0x1805219d6: sub r13, r9
    r13 = v6284;

    // 0x1805219d9: mov r14, r9
    r14 = v6245;

    // 0x1805219ee: mov r9, rax
    r9 = v6177;

    // 0x1805219f1: mov rax, qword ptr [rbp - 0xa0]
    rax = v3113;

    // 0x180521a0e: mov r9, r8
    r9 = v6362;

    // 0x180521a11: mov r15, r8
    r15 = v6362;

    // 0x180521a14: sub r9, rax
    r9 = t56;

    // 0x180521a1b: mov r10, rdx
    r10 = v6151;

    // 0x180521a1e: add r10d, ecx
    r10 = t57;

    // 0x180521a21: add r10, r9
    r10 = t58;

    // 0x180521a48: add rcx, r8
    rcx = v6429;

    // 0x180521a4b: mov rax, rsi
    rax = v6124;

    // 0x180521a4e: imul rcx, rsi
    rcx = v6431;

    // 0x180521a74: sub r8, rcx
    r8 = v6456;

    // 0x180521a8f: mov rsi, rdi
    rsi = v6212;

    // 0x180521a92: or rsi, rax
    rsi = v6439;

    // 0x180521aad: mov r11, qword ptr [rbp - 0x118]
    r11 = v5456;

    // 0x180521ab4: or rsi, r11
    rsi = v6524;

    // 0x180521ab7: mov rdi, rbx
    rdi = v6231;

    // 0x180521aba: sub rdi, r12
    rdi = t59;

    // 0x180521abd: sub rdi, r14
    rdi = v6578;

    // 0x180521ac0: sub rdi, r13
    rdi = v6586;

    // 0x180521ac3: mov r14, rdi
    r14 = v6594;

    // 0x180521aca: sub r15, r10
    r15 = v6368;

    // 0x180521ad5: sub r8, rdx
    r8 = v6489;

    // 0x180521aed: mov rbx, r11
    rbx = v6567;

    // 0x180521af0: or rbx, qword ptr [rbp - 0x10]
    rbx = v6157;

    // 0x180521af8: or r9, rbx
    r9 = v6666;

    // 0x180521afb: mov rax, qword ptr [rbp - 0x80]
    rax = v3087;

    // 0x180521aff: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3074;

    // 0x180521b06: sub rax, rdx
    rax = t60;

    // 0x180521b0d: add rax, rdx
    rax = v6689;

    // 0x180521b1e: xor rdx, r10
    rdx = t61;

    // 0x180521b21: imul rdx, r10
    rdx = t62;

    // 0x180521b25: mov rcx, rdx
    rcx = v6731;

    // 0x180521b28: shr rcx, 0x3c
    rcx = t63;

    // 0x180521b2c: mov rax, rdx
    rax = v6731;

    // 0x180521b2f: shr rax, 0x20
    rax = t64;

    // 0x180521b33: shr rax, cl
    rax = t65;

    // 0x180521b36: xor rax, rdx
    rax = t66;

    // 0x180521b39: imul rax, r10
    rax = t67;

    // 0x180521b3d: xor rax, qword ptr [rbp - 0x148]
    rax = t68;

    // 0x180521b4e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2831;

    // 0x180521b58: add r13, rax
    r13 = t69;

    // 0x180521b5b: sub rax, qword ptr [rbp - 0x138]
    rax = t70;

    // 0x180521b62: sub rax, qword ptr [rbp - 0x140]
    rax = v6798;

    // 0x180521b69: sub rax, qword ptr [rbp - 0x150]
    rax = v6806;

    // 0x180521b70: mov r10, qword ptr [rbp - 0x130]
    r10 = v5877;

    // 0x180521b77: sub rax, r10
    rax = v6814;

    // 0x180521b84: add rdx, rax
    rdx = t71;

    // 0x180521b87: mov r12, qword ptr [rbp - 0x18]
    r12 = v5846;

    // 0x180521b8e: add r12, r10
    r12 = v6844;

    // 0x180521b91: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5916;

    // 0x180521b9c: add r12, rdx
    r12 = v6852;

    // 0x180521bb0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2949;

    // 0x180521bb4: sub rdx, rcx
    rdx = t72;

    // 0x180521bc1: add r10, rdx
    r10 = t73;

    // 0x180521bc4: or rsi, qword ptr [rbp - 0x28]
    rsi = v6569;

    // 0x180521bc8: imul rsi, r10
    rsi = v6895;

    // 0x180521be1: sub rdx, rsi
    rdx = t74;

    // 0x180521bee: add rax, rdx
    rax = t75;

    // 0x180521bf1: sub r10, rsi
    r10 = t76;

    // 0x180521bf4: add rsi, rcx
    rsi = t77;

    // 0x180521bf7: mov r15, qword ptr [rbp - 0x100]
    r15 = v5875;

    // 0x180521c02: sub r10, rax
    r10 = v6946;

    // 0x180521c05: add rsi, rax
    rsi = v6954;

    // 0x180521c12: add rax, rsi
    rax = t78;

    // 0x180521c19: add rax, r10
    rax = v6986;

    // 0x180521c34: mov r10, qword ptr [rbp - 0x160]
    r10 = v2673;

    // 0x180521c42: mov rax, qword ptr [rbp - 0x170]
    rax = v3009;

    // 0x180521c49: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3152;

    // 0x180521c50: sub rax, rcx
    rax = t79;

    // 0x180521c57: add rax, rcx
    rax = v7061;

    // 0x180521c5e: mov rax, qword ptr [rbp - 0x78]
    rax = v6025;

    // 0x180521c62: mov r9, qword ptr [rbp - 0x40]
    r9 = v6181;

    // 0x180521c66: sub rax, r9
    rax = v7094;

    // 0x180521c69: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6214;

    // 0x180521c70: sub rax, rsi
    rax = v7098;

    // 0x180521c77: mov rcx, rax
    rcx = v7116;

    // 0x180521c7a: mov rax, qword ptr [rbp - 0x110]
    rax = v5990;

    // 0x180521c85: add rax, r9
    rax = v7124;

    // 0x180521c88: add rax, rsi
    rax = v7132;

    // 0x180521c8b: mov rsi, rax
    rsi = v7140;

    // 0x180521c9b: add rax, rcx
    rax = v7120;

    // 0x180521ca2: mov r9, qword ptr [rbp - 0x178]
    r9 = v3191;

    // 0x180521cb1: mov rax, qword ptr [rbp - 0x98]
    rax = v3048;

    // 0x180521cb8: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3178;

    // 0x180521cbf: sub rax, rcx
    rax = t80;

    // 0x180521cc6: add rax, rcx
    rax = v7197;

    // 0x180521cc9: mov rcx, rax
    rcx = v7211;

    // 0x180521cda: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6134;

    // 0x180521ce1: sub rax, rcx
    rax = t81;

    // 0x180521ce4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6245;

    // 0x180521ceb: add rcx, rsi
    rcx = v7227;

    // 0x180521cee: sub rax, rsi
    rax = v7229;

    // 0x180521cf1: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6326;

    // 0x180521cf8: add rcx, rsi
    rcx = v7239;

    // 0x180521cfb: sub rax, rsi
    rax = v7247;

    // 0x180521cfe: add rcx, r14
    rcx = v7257;

    // 0x180521d01: sub rax, r14
    rax = v7265;

    // 0x180521d04: sub rdi, r14
    rdi = v6594;

    // 0x180521d0b: add rcx, rax
    rcx = v7273;

    // 0x180521d0e: sub rdi, rax
    rdi = v7289;

    // 0x180521d15: add rdi, rcx
    rdi = v7301;

    // 0x180521d1f: mov rax, qword ptr [rbp - 0x80]
    rax = v6703;

    // 0x180521d2a: mov rax, qword ptr [rbp - 0x50]
    rax = v6265;

    // 0x180521d44: add rax, qword ptr [rbp - 0xa0]
    rax = v3113;

    // 0x180521d5c: add rcx, qword ptr [rbp - 0x48]
    rcx = t82;

    // 0x180521d60: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6408;

    // 0x180521d67: add rax, rdx
    rax = v7372;

    // 0x180521d6a: sub rcx, rdx
    rcx = v7389;

    // 0x180521d6d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6616;

    // 0x180521d71: add rax, rdx
    rax = v7399;

    // 0x180521d74: sub rcx, rdx
    rcx = v7407;

    // 0x180521d81: add rdx, rcx
    rdx = t83;

    // 0x180521d89: add rdx, rax
    rdx = v7417;

    // 0x180521d93: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3139;

    // 0x180521d97: mov rax, rdi
    rax = v7466;

    // 0x180521d9a: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3165;

    // 0x180521da8: lea rcx, [rax + rsi]
    rcx = v7470;

    // 0x180521dba: sub rsi, rdi
    rsi = v7470;

    // 0x180521dbd: add rsi, rax
    rsi = v7492;

    // 0x180521dc0: sub rdx, rdi
    rdx = v7488;

    // 0x180521dc7: sub rsi, rdx
    rsi = v7500;

    // 0x180521dce: add rsi, rdx
    rsi = v7516;

    // 0x180521dd1: add rsi, rdi
    rsi = v7466;

    // 0x180521de5: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5025;

    // 0x180521dfa: add rcx, rax
    rcx = v7571;

    // 0x180521e0a: mov rdx, rcx
    rdx = v7583;

    // 0x180521e1e: add rcx, rax
    rcx = v7605;

    // 0x180521e51: mov r12, r10
    r12 = v7035;

    // 0x180521e63: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6649;

    // 0x180521e67: sub r8, rdx
    r8 = v6631;

    // 0x180521e7b: sub r8, rcx
    r8 = v7683;

    // 0x180521e8f: add rax, qword ptr [rbp - 0xb0]
    rax = v3022;

    // 0x180521e9d: add rax, qword ptr [rbp - 0xf0]
    rax = v7735;

    // 0x180521ea4: add rax, qword ptr [rbp - 0xe0]
    rax = v7743;

    // 0x180521eab: add rax, rdx
    rax = v7751;

    // 0x180521eae: add rax, rcx
    rax = v7759;

    // 0x180521eb1: add rax, r8
    rax = v7767;

    // 0x180521ecc: pop rbp
    rbp = v2057;

    // 0x1803a064e: mov rsp, r12
    rsp = v7673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6998;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7075;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7160;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7321;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7340;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7353;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7447;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7540;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180019c50: mov r15, r8
    r15 = v7833;

    // 0x180019c53: mov rbp, rdx
    rbp = v7843;

    // 0x180019c56: mov rsi, rcx
    rsi = v7841;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4211;

    // 0x180019c6b: mov rdi, r9
    rdi = v7855;

    // 0x180019c6e: imul rdi, rdx
    rdi = t84;

    // 0x180019c72: mov r8, rdi
    r8 = v8021;

    // 0x180019c75: shr r8, 0x20
    r8 = t85;

    // 0x180019c79: mov rcx, rdi
    rcx = v8021;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t86;

    // 0x180019c80: shr r8, cl
    r8 = t87;

    // 0x180019e8d: pop rbx
    rbx = v7861;

    // 0x180019e8e: pop rbp
    rbp = v7883;

    // 0x180019e8f: pop rdi
    rdi = v7827;

    // 0x180019e90: pop rsi
    rsi = v7869;

    // 0x180019e91: pop r12
    r12 = v7863;

    // 0x180019e93: pop r13
    r13 = v7873;

    // 0x180019e95: pop r14
    r14 = v7853;

    // 0x180019e97: pop r15
    r15 = v7849;

    // 0x180390143: pop rax
    rax = v7881;

    // 0x18039025e: pop rbx
    rbx = v8067;

    // 0x18039025f: pop rax
    rax = v8156;

    // 0x1803901b4: pop rax
    rax = v8283;

    // 0x180d69c4c: mov rax, qword ptr [r12]
    rax = v8710;

    // 0x180675876: mov rbp, rsp
    rbp = v8803;

    // 0x180675880: mov r10, qword ptr [r12 + 0x198]
    r10 = v8764;

    // 0x1806758b3: seta r13b
    r13 = t88;

    // 0x1806758c9: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v8431;

    // 0x1806758fd: mov rdi, rsi
    rdi = v8919;

    // 0x180675928: mov r14, r9
    r14 = v8968;

    // 0x18067593b: sub rdi, r8
    rdi = v8981;

    // 0x18067594b: mov r11, qword ptr [r12 + 0x38]
    r11 = v8043;

    // 0x180675957: add rbx, r8
    rbx = v9013;

    // 0x18067595a: add rbx, r9
    rbx = v9021;

    // 0x18067598f: mov rbx, r10
    rbx = v8825;

    // 0x180675995: sub rdx, rdi
    rdx = v9090;

    // 0x1806759a9: mov r15, r14
    r15 = v8970;

    // 0x1806759af: add r8, rdi
    r8 = v9122;

    // 0x1806759b2: add r8, rsi
    r8 = v9130;

    // 0x1806759c6: mov rdx, r11
    rdx = v9007;

    // 0x1806759c9: xor rdx, rsi
    rdx = t89;

    // 0x1806759cc: imul rdx, rsi
    rdx = t90;

    // 0x1806759d0: mov rcx, rdx
    rcx = v9168;

    // 0x1806759d3: shr rcx, 0x3c
    rcx = t91;

    // 0x1806759d7: mov rdi, rdx
    rdi = v9168;

    // 0x1806759da: shr rdi, 0x20
    rdi = t92;

    // 0x1806759de: shr rdi, cl
    rdi = t93;

    // 0x1806759e1: xor rdi, rdx
    rdi = t94;

    // 0x1806759ee: mov r9, r11
    r9 = v9007;

    // 0x1806759f1: xor r9, r8
    r9 = t95;

    // 0x1806759f4: imul r9, r8
    r9 = t96;

    // 0x1806759f8: mov rcx, r9
    rcx = v9215;

    // 0x1806759fb: shr rcx, 0x3c
    rcx = t97;

    // 0x1806759ff: mov rdx, r9
    rdx = v9215;

    // 0x180675a02: shr rdx, 0x20
    rdx = t98;

    // 0x180675a06: shr rdx, cl
    rdx = t99;

    // 0x180675a09: imul rdi, rsi
    rdi = t100;

    // 0x180675a0d: xor rdx, r9
    rdx = t101;

    // 0x180675a10: imul rdx, r8
    rdx = t102;

    // 0x180675a14: xor rdi, rdx
    rdi = t103;

    // 0x180675a21: mov r9, r11
    r9 = v9007;

    // 0x180675a24: xor r9, r8
    r9 = t104;

    // 0x180675a27: imul r9, r8
    r9 = t105;

    // 0x180675a2b: mov rcx, r9
    rcx = v9277;

    // 0x180675a2e: shr rcx, 0x3c
    rcx = t106;

    // 0x180675a32: mov r10, r9
    r10 = v9277;

    // 0x180675a35: shr r10, 0x20
    r10 = t107;

    // 0x180675a39: shr r10, cl
    r10 = t108;

    // 0x180675a46: add rsi, rdi
    rsi = t109;

    // 0x180675a49: xor r10, r9
    r10 = t110;

    // 0x180675a4c: imul r10, r8
    r10 = t111;

    // 0x180675a50: xor r10, rdx
    r10 = t112;

    // 0x180675a5d: xor r8, r10
    r8 = t113;

    // 0x180675a6a: mov r9, r11
    r9 = v9007;

    // 0x180675a74: xor r9, rdi
    r9 = t114;

    // 0x180675a77: imul r9, rdi
    r9 = t115;

    // 0x180675a7b: mov rcx, r9
    rcx = v9365;

    // 0x180675a7e: shr rcx, 0x3c
    rcx = t116;

    // 0x180675a82: mov r10, r9
    r10 = v9365;

    // 0x180675a85: shr r10, 0x20
    r10 = t117;

    // 0x180675a89: shr r10, cl
    r10 = t118;

    // 0x180675a8c: xor r10, r9
    r10 = t119;

    // 0x180675a8f: imul r10, rdi
    r10 = t120;

    // 0x180675a93: xor r10, rdx
    r10 = t121;

    // 0x180675aa0: xor rcx, r10
    rcx = t122;

    // 0x180675aa5: or rcx, r8
    rcx = t123;

    // 0x180675aa8: sete dil
    rdi = t124;

    // 0x180675ab6: mov r9, r11
    r9 = v9007;

    // 0x180675ab9: xor r9, r8
    r9 = t125;

    // 0x180675abc: imul r9, r8
    r9 = t126;

    // 0x180675ac0: mov rcx, r9
    rcx = v9448;

    // 0x180675ac3: shr rcx, 0x3c
    rcx = t127;

    // 0x180675ac7: mov r10, r9
    r10 = v9448;

    // 0x180675aca: shr r10, 0x20
    r10 = t128;

    // 0x180675ace: shr r10, cl
    r10 = t129;

    // 0x180675ad1: xor r10, r9
    r10 = t130;

    // 0x180675ad4: imul r10, r8
    r10 = t131;

    // 0x180675ad8: xor r10, rdx
    r10 = t132;

    // 0x180675aeb: mov r9, qword ptr [r12 + 0xb8]
    r9 = v8085;

    // 0x180675af3: sete r11b
    r11 = t133;

    // 0x180675af7: and r11d, edi
    r11 = t134;

    // 0x180675b04: mov r8, r9
    r8 = v9512;

    // 0x180675b07: xor r8, rdi
    r8 = t135;

    // 0x180675b0a: imul r8, rdi
    r8 = t136;

    // 0x180675b0e: mov rcx, r8
    rcx = v9535;

    // 0x180675b11: shr rcx, 0x3c
    rcx = t137;

    // 0x180675b15: mov rdx, r8
    rdx = v9535;

    // 0x180675b18: shr rdx, 0x20
    rdx = t138;

    // 0x180675b1c: shr rdx, cl
    rdx = t139;

    // 0x180675b1f: imul r11, rsi
    r11 = t140;

    // 0x180675b23: xor rdx, r8
    rdx = t141;

    // 0x180675b26: imul rdx, rdi
    rdx = t142;

    // 0x180675b34: mov rdi, r9
    rdi = v9512;

    // 0x180675b37: xor rdi, rsi
    rdi = t143;

    // 0x180675b3a: imul rdi, rsi
    rdi = t144;

    // 0x180675b3e: mov rcx, rdi
    rcx = v9590;

    // 0x180675b41: shr rcx, 0x3c
    rcx = t145;

    // 0x180675b45: mov r8, rdi
    r8 = v9590;

    // 0x180675b48: shr r8, 0x20
    r8 = t146;

    // 0x180675b4c: shr r8, cl
    r8 = t147;

    // 0x180675b4f: xor r8, rdi
    r8 = t148;

    // 0x180675b52: imul r8, rsi
    r8 = t149;

    // 0x180675b56: xor r8, rdx
    r8 = t150;

    // 0x180675b63: xor rcx, r8
    rcx = t151;

    // 0x180675b66: mov r10, rcx
    r10 = v9639;

    // 0x180675b7a: mov rdi, r9
    rdi = v9512;

    // 0x180675b7d: xor rdi, rsi
    rdi = t152;

    // 0x180675b80: imul rdi, rsi
    rdi = t153;

    // 0x180675b84: mov rcx, rdi
    rcx = v9670;

    // 0x180675b87: shr rcx, 0x3c
    rcx = t154;

    // 0x180675b8b: mov r8, rdi
    r8 = v9670;

    // 0x180675b8e: shr r8, 0x20
    r8 = t155;

    // 0x180675b92: shr r8, cl
    r8 = t156;

    // 0x180675b95: xor r8, rdi
    r8 = t157;

    // 0x180675b98: imul r8, rsi
    r8 = t158;

    // 0x180675b9c: xor r8, rdx
    r8 = t159;

    // 0x180675ba9: xor rsi, r8
    rsi = t160;

    // 0x180675bc4: sub r8, r11
    r8 = t161;

    // 0x180675bc7: add r8, 0x5ce36
    r8 = t162;

    // 0x180675bd9: imul r8, rcx
    r8 = v9763;

    // 0x180675bdd: mov r14, r8
    r14 = v9784;

    // 0x180675be7: mov rcx, r10
    rcx = v9646;

    // 0x180675bea: or rcx, rsi
    rcx = t163;

    // 0x180675bed: sete sil
    rsi = t164;

    // 0x180675bfb: mov r8, r9
    r8 = v9512;

    // 0x180675bfe: mov r10, r9
    r10 = v9512;

    // 0x180675c08: xor r8, rdi
    r8 = t165;

    // 0x180675c0b: imul r8, rdi
    r8 = t166;

    // 0x180675c0f: mov rcx, r8
    rcx = v9836;

    // 0x180675c12: shr rcx, 0x3c
    rcx = t167;

    // 0x180675c16: mov r9, r8
    r9 = v9836;

    // 0x180675c19: shr r9, 0x20
    r9 = t168;

    // 0x180675c1d: shr r9, cl
    r9 = t169;

    // 0x180675c20: xor r9, r8
    r9 = t170;

    // 0x180675c23: imul r9, rdi
    r9 = t171;

    // 0x180675c27: and al, sil
    rax = t172;

    // 0x180675c2a: xor r9, rdx
    r9 = t173;

    // 0x180675c39: xor rsi, r9
    rsi = t174;

    // 0x180675c43: sete cl
    rcx = t175;

    // 0x180675c46: mov r8, rcx
    r8 = v9917;

    // 0x180675c53: mov rdi, r10
    rdi = v9816;

    // 0x180675c56: xor rdi, rsi
    rdi = t176;

    // 0x180675c59: imul rdi, rsi
    rdi = t177;

    // 0x180675c5d: mov rcx, rdi
    rcx = v9932;

    // 0x180675c60: shr rcx, 0x3c
    rcx = t178;

    // 0x180675c64: mov r9, rdi
    r9 = v9932;

    // 0x180675c67: shr r9, 0x20
    r9 = t179;

    // 0x180675c6b: shr r9, cl
    r9 = t180;

    // 0x180675c6e: movzx eax, al
    rax = t181;

    // 0x180675c71: and r8d, eax
    r8 = t182;

    // 0x180675c74: mov r10, r8
    r10 = v9966;

    // 0x180675c7e: xor r9, rdi
    r9 = t183;

    // 0x180675c81: imul r9, rsi
    r9 = t184;

    // 0x180675c85: xor r9, rdx
    r9 = t185;

    // 0x180675c8f: mov rax, qword ptr [r12]
    rax = v8743;

    // 0x180675c9a: add rax, r11
    rax = t186;

    // 0x180675ca1: add r11, r14
    r11 = t187;

    // 0x180675ca4: mov rdx, r9
    rdx = v9997;

    // 0x180675ca7: sub rdx, r11
    rdx = t188;

    // 0x180675caa: mov rsi, r11
    rsi = v10047;

    // 0x180675cad: mov r11, qword ptr [r12 + 0x170]
    r11 = v8444;

    // 0x180675cbf: mov r8, r11
    r8 = v10067;

    // 0x180675cc2: xor r8, rdi
    r8 = v10069;

    // 0x180675cc9: mov rcx, r8
    rcx = v10080;

    // 0x180675cd0: mov rax, r8
    rax = v10080;

    // 0x180675ce4: add r14, rdx
    r14 = t189;

    // 0x180675cf8: mov rdi, r11
    rdi = v10067;

    // 0x180675cfb: xor rdi, rdx
    rdi = v10130;

    // 0x180675d02: mov rcx, rdi
    rcx = v10141;

    // 0x180675d09: mov r8, rdi
    r8 = v10141;

    // 0x180675d2a: mov r9, rcx
    r9 = v10190;

    // 0x180675d3e: mov rdi, r11
    rdi = v10067;

    // 0x180675d41: xor rdi, rdx
    rdi = v10210;

    // 0x180675d48: mov rcx, rdi
    rcx = v10221;

    // 0x180675d4f: mov r8, rdi
    r8 = v10221;

    // 0x180675d77: imul r14, r10
    r14 = t190;

    // 0x180675d81: mov r10, rbx
    r10 = v9088;

    // 0x180675d8b: add rsi, r14
    rsi = t191;

    // 0x180675d98: sub rdi, rsi
    rdi = t192;

    // 0x180675d9b: mov r14, rsi
    r14 = v10325;

    // 0x180675dac: mov rbx, rdi
    rbx = v10358;

    // 0x180675daf: mov rcx, r9
    rcx = v10197;

    // 0x180675dc2: mov r8, r11
    r8 = v10067;

    // 0x180675dc5: xor r8, rdi
    r8 = v10375;

    // 0x180675dcc: mov rcx, r8
    rcx = v10386;

    // 0x180675dd3: mov r9, r8
    r9 = v10386;

    // 0x180675e1a: mov rdi, r11
    rdi = v10067;

    // 0x180675e1d: xor rdi, rdx
    rdi = v10484;

    // 0x180675e24: mov rcx, rdi
    rcx = v10495;

    // 0x180675e2b: mov r9, rdi
    r9 = v10495;

    // 0x180675e43: sub r9, r14
    r9 = t193;

    // 0x180675e46: mov rax, rbx
    rax = v10362;

    // 0x180675e4d: sub r9, rbx
    r9 = v10553;

    // 0x180675e5a: add rbx, r9
    rbx = t194;

    // 0x180675e69: lea rax, [r14 + rcx]
    rax = v10343;

    // 0x180675e77: sub r14, rax
    r14 = t195;

    // 0x180675e84: mov r9, r11
    r9 = v10067;

    // 0x180675e87: xor r9, rdi
    r9 = v10621;

    // 0x180675e8e: mov rcx, r9
    rcx = v10632;

    // 0x180675e95: mov rdx, r9
    rdx = v10632;

    // 0x180675ea9: mov rax, r11
    rax = v10067;

    // 0x180675eac: xor rax, r13
    rax = v10661;

    // 0x180675eb3: mov rcx, rax
    rcx = v10672;

    // 0x180675eba: mov rsi, rax
    rsi = v10672;

    // 0x180675eec: mov rdx, r11
    rdx = v10067;

    // 0x180675eef: xor rdx, rax
    rdx = v10739;

    // 0x180675ef6: mov rcx, rdx
    rcx = v10750;

    // 0x180675efd: mov r9, rdx
    r9 = v10750;

    // 0x180675f1e: mov r8, r15
    r8 = v9120;

    // 0x180675f35: mov rax, qword ptr [r12 + 0x50]
    rax = v8267;

    // 0x180675f3e: mov rax, qword ptr [r12 + 0x78]
    rax = v8036;

    // 0x180675f47: mov rax, qword ptr [r12 + 0x80]
    rax = v8017;

    // 0x180675f53: mov rax, qword ptr [r12 + 0xc8]
    rax = v7855;

    // 0x180675f5f: mov rax, qword ptr [r12 + 0x120]
    rax = v8076;

    // 0x180675f6b: mov rax, qword ptr [r12 + 0x138]
    rax = v8082;

    // 0x180675f73: mov rdi, qword ptr [r12 + 0x178]
    rdi = v8070;

    // 0x180675f85: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9029;

    // 0x180675f9e: mov r12, r11
    r12 = v10067;

    // 0x180675fa1: xor r12, r13
    r12 = v10918;

    // 0x180675fa8: mov rcx, r12
    rcx = v10940;

    // 0x180675faf: mov r10, r12
    r10 = v10940;

    // 0x180675fc3: mov r15, qword ptr [rbp - 0xf8]
    r15 = v9138;

    // 0x180675ff9: xor r11, rax
    r11 = v11028;

    // 0x180676000: mov rcx, r11
    rcx = v11037;

    // 0x180676007: mov r13, r11
    r13 = v11037;

    // 0x180676021: mov rax, r13
    rax = v11086;

    // 0x180676024: sub rax, qword ptr [rbp - 0x38]
    rax = t196;

    // 0x180676028: sub rax, qword ptr [rbp - 0x40]
    rax = v11095;

    // 0x18067602c: sub rax, rbx
    rax = v11103;

    // 0x18067602f: sub rax, r14
    rax = v11111;

    // 0x18067603c: add rdx, rax
    rdx = t197;

    // 0x18067603f: mov r15, qword ptr [rbp - 0xb0]
    r15 = v9784;

    // 0x180676046: add r15, qword ptr [rbp - 0x28]
    r15 = t198;

    // 0x18067604a: add r15, qword ptr [rbp - 0x80]
    r15 = t199;

    // 0x18067604e: add r15, qword ptr [rbp - 0x60]
    r15 = v11147;

    // 0x180676052: add r15, r14
    r15 = v11155;

    // 0x180676063: add r15, rax
    r15 = t200;

    // 0x180676066: add r15, rdx
    r15 = v11177;

    // 0x180676069: mov r14, qword ptr [rbp - 0x30]
    r14 = v9088;

    // 0x180676084: mov r10, qword ptr [rbp - 0x70]
    r10 = v10442;

    // 0x18067608f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9007;

    // 0x180676096: sub rdi, rcx
    rdi = t201;

    // 0x180676099: mov rdx, r12
    rdx = v11068;

    // 0x18067609c: or rdx, qword ptr [rbp - 0x20]
    rdx = v10817;

    // 0x1806760ad: mov r10, qword ptr [rbp - 0xb8]
    r10 = v9899;

    // 0x1806760b4: or r10, qword ptr [rbp - 0xc0]
    r10 = t202;

    // 0x1806760be: or r10, qword ptr [rbp - 0xc8]
    r10 = t203;

    // 0x1806760c5: setne r8b
    r8 = t204;

    // 0x1806760c9: mov r11, qword ptr [rbp - 0x100]
    r11 = v8895;

    // 0x1806760d0: or r8b, r11b
    r8 = t204;

    // 0x1806760d3: movzx r10d, r8b
    r10 = t205;

    // 0x1806760d7: and r10d, esi
    r10 = t206;

    // 0x1806760de: and r8d, r10d
    r8 = t207;

    // 0x1806760e1: or r8, rdx
    r8 = v11319;

    // 0x1806760e4: imul rdi, r8
    rdi = t208;

    // 0x1806760e8: add rdi, rcx
    rdi = t209;

    // 0x1806760eb: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8706;

    // 0x1806760f6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10854;

    // 0x1806760fa: sub r9, rcx
    r9 = t210;

    // 0x1806760fd: imul r9, r8
    r9 = t211;

    // 0x180676101: add r9, rcx
    r9 = t212;

    // 0x180676108: or rax, r11
    rax = v11295;

    // 0x18067610b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10893;

    // 0x18067610f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10867;

    // 0x180676113: sub rdi, rsi
    rdi = t213;

    // 0x180676116: mov r9, qword ptr [rbp - 0xa0]
    r9 = v10345;

    // 0x18067611d: or rax, r9
    rax = v11421;

    // 0x180676120: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9966;

    // 0x180676127: or rax, rcx
    rax = v11430;

    // 0x18067612a: mov r11, qword ptr [rbp - 0x88]
    r11 = v10466;

    // 0x180676131: or rax, r11
    rax = v11432;

    // 0x180676134: imul rax, rdi
    rax = t214;

    // 0x180676138: add rsi, rax
    rsi = t215;

    // 0x18067613b: mov r10, rsi
    r10 = v11452;

    // 0x18067614b: sub rsi, rax
    rsi = t216;

    // 0x180676158: add rax, rsi
    rax = t217;

    // 0x18067615f: add rax, r10
    rax = v11460;

    // 0x180676169: mov rax, qword ptr [rbp - 0xe0]
    rax = v9512;

    // 0x180676170: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10880;

    // 0x180676174: sub rax, rdx
    rax = t218;

    // 0x180676177: imul rax, r8
    rax = t219;

    // 0x18067617b: add rax, rdx
    rax = t220;

    // 0x180676192: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v10015;

    // 0x1806761a9: add rdx, qword ptr [rbp - 0xd8]
    rdx = t221;

    // 0x1806761b0: imul rdx, rcx
    rdx = t222;

    // 0x1806761b4: mov r8, rcx
    r8 = v11430;

    // 0x1806761b7: sub rdi, rdx
    rdi = t223;

    // 0x1806761c4: add rsi, rdi
    rsi = t224;

    // 0x1806761c7: add rdi, r13
    rdi = t225;

    // 0x1806761ce: mov r10, r9
    r10 = v11421;

    // 0x1806761d1: sub rdi, rsi
    rdi = v11608;

    // 0x1806761d4: mov rcx, rdi
    rcx = v11622;

    // 0x1806761e1: add rdi, rcx
    rdi = t226;

    // 0x1806761e4: add rdx, rax
    rdx = t227;

    // 0x1806761e7: add rdx, rsi
    rdx = v11642;

    // 0x1806761f4: add rax, rdx
    rax = t228;

    // 0x1806761fb: add rax, rdi
    rax = v11660;

    // 0x18067620f: mov r14, qword ptr [rbp - 0x78]
    r14 = v10841;

    // 0x180676216: add rax, qword ptr [rbp - 0x28]
    rax = t229;

    // 0x18067622b: mov r9, qword ptr [rbp - 0xf0]
    r9 = v9771;

    // 0x180676232: imul rax, r9
    rax = v11722;

    // 0x180676240: imul r9, rcx
    r9 = v11730;

    // 0x180676251: imul rdx, r8
    rdx = t230;

    // 0x180676255: sub r9, rdx
    r9 = t231;

    // 0x180676262: add rsi, r9
    rsi = t232;

    // 0x180676269: sub r9, rsi
    r9 = v11750;

    // 0x180676276: add rdi, r9
    rdi = t233;

    // 0x18067627d: sub r9, rdi
    r9 = v11772;

    // 0x18067628a: add r8, r9
    r8 = t234;

    // 0x180676292: sub r9, r8
    r9 = v11794;

    // 0x18067629f: add rcx, r9
    rcx = t235;

    // 0x1806762a2: add rcx, 0x116a6
    rcx = t236;

    // 0x1806762b0: add rax, rdx
    rax = t237;

    // 0x1806762b3: add rax, rsi
    rax = v11854;

    // 0x1806762b6: add rax, rdi
    rax = v11862;

    // 0x1806762b9: add rax, r8
    rax = v11870;

    // 0x1806762bc: add rax, rcx
    rax = v11878;

    // 0x1806762c9: add rcx, rax
    rcx = t238;

    // 0x1806762cc: add rcx, r15
    rcx = t239;

    // 0x1806762cf: mov r12, rbx
    r12 = v11345;

    // 0x1806762d9: pop rbp
    rbp = v8070;

    // 0x1803ed3be: mov rsp, r12
    rsp = v11912;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8073;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11337;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11383;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11493;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7845;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8088;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8085;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11528;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8280;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8079;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8076;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8082;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8444;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8070;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7887;

    // 0x180019c50: mov r15, r8
    r15 = v11946;

    // 0x180019c53: mov rbp, rdx
    rbp = v11956;

    // 0x180019c56: mov rsi, rcx
    rsi = v11954;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v10906;

    // 0x180019c6b: mov rdi, r9
    rdi = v11968;

    // 0x180019c6e: imul rdi, rdx
    rdi = t240;

    // 0x180019c72: mov r8, rdi
    r8 = v12134;

    // 0x180019c75: shr r8, 0x20
    r8 = t241;

    // 0x180019c79: mov rcx, rdi
    rcx = v12134;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t242;

    // 0x180019c80: shr r8, cl
    r8 = t243;

    // 0x180019e8d: pop rbx
    rbx = v11974;

    // 0x180019e8e: pop rbp
    rbp = v11996;

    // 0x180019e8f: pop rdi
    rdi = v11940;

    // 0x180019e90: pop rsi
    rsi = v11982;

    // 0x180019e91: pop r12
    r12 = v11976;

    // 0x180019e93: pop r13
    r13 = v11986;

    // 0x180019e95: pop r14
    r14 = v11966;

    // 0x180019e97: pop r15
    r15 = v11962;

    // 0x180390143: pop rax
    rax = v11994;

    // 0x18039025e: pop rbx
    rbx = v12180;

    // 0x18039025f: pop rax
    rax = v12269;

    // 0x1803901b4: pop rax
    rax = v12396;

    // 0x18097897c: mov rax, qword ptr [r12]
    rax = v12823;

    // 0x180c0d7a2: mov rbp, rsp
    rbp = v12916;

    // 0x180c0d7ac: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v12544;

    // 0x180c0d7b4: mov r14, qword ptr [r12 + 0x198]
    r14 = v12877;

    // 0x180c0d7d3: mov rax, rdx
    rax = v12953;

    // 0x180c0d844: imul r8, rdi
    r8 = v12973;

    // 0x180c0d87a: mov r13, qword ptr [r12 + 0xb8]
    r13 = v12198;

    // 0x180c0d882: imul r11, rax
    r11 = v13116;

    // 0x180c0d8ac: imul r8, rdi
    r8 = v13173;

    // 0x180c0d8d0: mov rdi, qword ptr [r12 + 0x138]
    rdi = v12195;

    // 0x180c0d8dc: imul r9, rax
    r9 = v13212;

    // 0x180c0d8fe: sub rcx, rdi
    rcx = t244;

    // 0x180c0d90b: add r11, rcx
    r11 = t245;

    // 0x180c0d918: mov r9, r13
    r9 = v13124;

    // 0x180c0d91b: xor r9, r8
    r9 = t246;

    // 0x180c0d91e: imul r9, r8
    r9 = t247;

    // 0x180c0d922: mov rcx, r9
    rcx = v13321;

    // 0x180c0d925: shr rcx, 0x3c
    rcx = t248;

    // 0x180c0d929: mov rdx, r9
    rdx = v13321;

    // 0x180c0d92c: shr rdx, 0x20
    rdx = t249;

    // 0x180c0d930: shr rdx, cl
    rdx = t250;

    // 0x180c0d933: imul r11, rax
    r11 = v13302;

    // 0x180c0d937: add r11, rdi
    r11 = t251;

    // 0x180c0d93e: xor rdx, r9
    rdx = t252;

    // 0x180c0d941: imul rdx, r8
    rdx = t253;

    // 0x180c0d94f: mov r8, r13
    r8 = v13124;

    // 0x180c0d952: xor r8, rdi
    r8 = t254;

    // 0x180c0d955: imul r8, rdi
    r8 = t255;

    // 0x180c0d959: mov rcx, r8
    rcx = v13395;

    // 0x180c0d95c: shr rcx, 0x3c
    rcx = t256;

    // 0x180c0d960: mov r9, r8
    r9 = v13395;

    // 0x180c0d963: shr r9, 0x20
    r9 = t257;

    // 0x180c0d967: shr r9, cl
    r9 = t258;

    // 0x180c0d96a: xor r9, r8
    r9 = t259;

    // 0x180c0d96d: imul r9, rdi
    r9 = t260;

    // 0x180c0d971: xor r9, rdx
    r9 = t261;

    // 0x180c0d97e: mov rbx, r13
    rbx = v13124;

    // 0x180c0d981: xor rbx, r11
    rbx = t262;

    // 0x180c0d984: imul rbx, r11
    rbx = t263;

    // 0x180c0d988: mov rcx, rbx
    rcx = v13453;

    // 0x180c0d98b: shr rcx, 0x3c
    rcx = t264;

    // 0x180c0d98f: mov rdi, rbx
    rdi = v13453;

    // 0x180c0d992: shr rdi, 0x20
    rdi = t265;

    // 0x180c0d996: shr rdi, cl
    rdi = t266;

    // 0x180c0d9a3: add r8, r9
    r8 = t267;

    // 0x180c0d9a6: xor rdi, rbx
    rdi = t268;

    // 0x180c0d9a9: imul rdi, r11
    rdi = t269;

    // 0x180c0d9ad: xor rdi, rdx
    rdi = t270;

    // 0x180c0d9ba: mov r11, r13
    r11 = v13124;

    // 0x180c0d9bd: xor r11, r9
    r11 = t271;

    // 0x180c0d9c0: imul r11, r9
    r11 = t272;

    // 0x180c0d9c4: mov rcx, r11
    rcx = v13521;

    // 0x180c0d9c7: shr rcx, 0x3c
    rcx = t273;

    // 0x180c0d9cb: mov rbx, r11
    rbx = v13521;

    // 0x180c0d9ce: shr rbx, 0x20
    rbx = t274;

    // 0x180c0d9d2: shr rbx, cl
    rbx = t275;

    // 0x180c0d9df: xor rcx, rdi
    rcx = t276;

    // 0x180c0d9e2: xor rbx, r11
    rbx = t277;

    // 0x180c0d9e5: imul rbx, r9
    rbx = t278;

    // 0x180c0d9f9: imul rdi, rax
    rdi = v13579;

    // 0x180c0da0d: xor rbx, rdx
    rbx = t279;

    // 0x180c0da1a: xor rdi, rbx
    rdi = t280;

    // 0x180c0da1f: or rdi, rcx
    rdi = t281;

    // 0x180c0da22: sete bl
    rbx = t282;

    // 0x180c0da2f: mov r9, r13
    r9 = v13124;

    // 0x180c0da32: xor r9, rdi
    r9 = t283;

    // 0x180c0da35: imul r9, rdi
    r9 = t284;

    // 0x180c0da39: mov rcx, r9
    rcx = v13658;

    // 0x180c0da3c: shr rcx, 0x3c
    rcx = t285;

    // 0x180c0da40: mov r11, r9
    r11 = v13658;

    // 0x180c0da43: shr r11, 0x20
    r11 = t286;

    // 0x180c0da47: shr r11, cl
    r11 = t287;

    // 0x180c0da4a: xor r11, r9
    r11 = t288;

    // 0x180c0da4d: imul r11, rdi
    r11 = t289;

    // 0x180c0da51: xor r11, rdx
    r11 = t290;

    // 0x180c0da64: mov rdi, qword ptr [r12]
    rdi = v12856;

    // 0x180c0da6f: mov rcx, qword ptr [r12 + 0x38]
    rcx = v12156;

    // 0x180c0da7b: mov rcx, qword ptr [r12 + 0x78]
    rcx = v12149;

    // 0x180c0da87: mov rcx, qword ptr [r12 + 0x80]
    rcx = v12130;

    // 0x180c0da96: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v12201;

    // 0x180c0daa5: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v11968;

    // 0x180c0dab4: mov rcx, qword ptr [r12 + 0x120]
    rcx = v12189;

    // 0x180c0dac0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v12557;

    // 0x180c0dacc: mov rcx, qword ptr [r12 + 0x178]
    rcx = v12183;

    // 0x180c0dae9: sete r14b
    r14 = t291;

    // 0x180c0daed: and r14d, ebx
    r14 = t292;

    // 0x180c0daf0: imul r14, r8
    r14 = t293;

    // 0x180c0dafe: mov r8, r15
    r8 = v13841;

    // 0x180c0db01: xor r8, rsi
    r8 = v13857;

    // 0x180c0db08: mov rcx, r8
    rcx = v13868;

    // 0x180c0db0f: mov rdx, r8
    rdx = v13868;

    // 0x180c0db23: mov r11, r15
    r11 = v13841;

    // 0x180c0db26: xor r11, r9
    r11 = v13897;

    // 0x180c0db2d: mov rcx, r11
    rcx = v13908;

    // 0x180c0db34: mov rbx, r11
    rbx = v13908;

    // 0x180c0db5c: mov rbx, rcx
    rbx = v13968;

    // 0x180c0db70: mov r11, r15
    r11 = v13841;

    // 0x180c0db73: mov r8, r15
    r8 = v13841;

    // 0x180c0db76: xor r8, rsi
    r8 = v13988;

    // 0x180c0db7d: mov rcx, r8
    rcx = v14001;

    // 0x180c0db84: mov r9, r8
    r9 = v14001;

    // 0x180c0dbb6: sub r15, r14
    r15 = t294;

    // 0x180c0dbb9: add r15, 0x14046
    r15 = t295;

    // 0x180c0dbc0: imul r15, rax
    r15 = v14078;

    // 0x180c0dbc4: mov rcx, rbx
    rcx = v13975;

    // 0x180c0dbd7: mov r8, r11
    r8 = v13990;

    // 0x180c0dbe1: xor r8, rsi
    r8 = v14101;

    // 0x180c0dbe8: mov rcx, r8
    rcx = v14123;

    // 0x180c0dbef: mov r9, r8
    r9 = v14123;

    // 0x180c0dc29: mov r9, rsi
    r9 = v14203;

    // 0x180c0dc3d: mov r8, r11
    r8 = v13990;

    // 0x180c0dc40: xor r8, rsi
    r8 = v14223;

    // 0x180c0dc47: mov rcx, r8
    rcx = v14234;

    // 0x180c0dc4e: mov r10, r8
    r10 = v14234;

    // 0x180c0dc62: lea rcx, [r14 + rdi]
    rcx = t296;

    // 0x180c0dc6a: add r14, r15
    r14 = t297;

    // 0x180c0dc6d: sub r10, r14
    r10 = t298;

    // 0x180c0dc7a: add rdi, r10
    rdi = t299;

    // 0x180c0dc87: mov r8, r13
    r8 = v13124;

    // 0x180c0dc8a: xor r8, rsi
    r8 = t300;

    // 0x180c0dc8d: imul r8, rsi
    r8 = t301;

    // 0x180c0dc91: mov rcx, r8
    rcx = v14331;

    // 0x180c0dc94: shr rcx, 0x3c
    rcx = t302;

    // 0x180c0dc98: mov rdx, r8
    rdx = v14331;

    // 0x180c0dc9b: shr rdx, 0x20
    rdx = t303;

    // 0x180c0dc9f: shr rdx, cl
    rdx = t304;

    // 0x180c0dca2: xor rdx, r8
    rdx = t305;

    // 0x180c0dcaf: mov r11, r13
    r11 = v13124;

    // 0x180c0dcb2: xor r11, r10
    r11 = t306;

    // 0x180c0dcb5: imul r11, r10
    r11 = t307;

    // 0x180c0dcb9: mov rcx, r11
    rcx = v14378;

    // 0x180c0dcbc: shr rcx, 0x3c
    rcx = t308;

    // 0x180c0dcc0: mov r8, r11
    r8 = v14378;

    // 0x180c0dcc3: shr r8, 0x20
    r8 = t309;

    // 0x180c0dcc7: shr r8, cl
    r8 = t310;

    // 0x180c0dcca: imul rdx, rsi
    rdx = t311;

    // 0x180c0dcce: xor r8, r11
    r8 = t312;

    // 0x180c0dcd1: imul r8, r10
    r8 = t313;

    // 0x180c0dcd5: xor r8, rdx
    r8 = t314;

    // 0x180c0dce2: mov r10, r13
    r10 = v13124;

    // 0x180c0dce5: xor r10, rsi
    r10 = t315;

    // 0x180c0dce8: imul r10, rsi
    r10 = t316;

    // 0x180c0dcec: mov rcx, r10
    rcx = v14440;

    // 0x180c0dcef: shr rcx, 0x3c
    rcx = t317;

    // 0x180c0dcf3: mov r11, r10
    r11 = v14440;

    // 0x180c0dcf6: shr r11, 0x20
    r11 = t318;

    // 0x180c0dcfa: shr r11, cl
    r11 = t319;

    // 0x180c0dd07: xor rcx, r8
    rcx = t320;

    // 0x180c0dd0a: xor r11, r10
    r11 = t321;

    // 0x180c0dd0d: imul r11, rsi
    r11 = t322;

    // 0x180c0dd11: xor r11, rdx
    r11 = t323;

    // 0x180c0dd1e: xor rsi, r11
    rsi = t324;

    // 0x180c0dd21: mov r10, rsi
    r10 = v14498;

    // 0x180c0dd2c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12940;

    // 0x180c0dd3a: mov r8b, byte ptr [rbp - 0x10]
    r8 = t325;

    // 0x180c0dd41: add r14, rdi
    r14 = v14294;

    // 0x180c0dd4e: sub rdi, r14
    rdi = t326;

    // 0x180c0dd58: imul rdi, rsi
    rdi = v14558;

    // 0x180c0dd5c: or r10, rcx
    r10 = t327;

    // 0x180c0dd66: sete sil
    rsi = t328;

    // 0x180c0dd7b: mov rbx, r13
    rbx = v13124;

    // 0x180c0dd7e: xor rbx, r11
    rbx = t329;

    // 0x180c0dd81: imul rbx, r11
    rbx = t330;

    // 0x180c0dd85: mov rcx, rbx
    rcx = v14625;

    // 0x180c0dd88: shr rcx, 0x3c
    rcx = t331;

    // 0x180c0dd90: mov r12, rbx
    r12 = v14625;

    // 0x180c0dd93: shr r12, 0x20
    r12 = t332;

    // 0x180c0dd97: shr r12, cl
    r12 = t333;

    // 0x180c0dd9a: xor r12, rbx
    r12 = t334;

    // 0x180c0dd9d: imul r12, r11
    r12 = t335;

    // 0x180c0dda1: and sil, r8b
    rsi = t336;

    // 0x180c0dda4: xor r12, rdx
    r12 = t337;

    // 0x180c0ddb3: xor rcx, r12
    rcx = t338;

    // 0x180c0ddba: sete al
    rax = t339;

    // 0x180c0ddbd: mov r8, rax
    r8 = v14717;

    // 0x180c0ddca: xor r13, rax
    r13 = t340;

    // 0x180c0ddcd: imul r13, rax
    r13 = t341;

    // 0x180c0ddd1: mov rcx, r13
    rcx = v14730;

    // 0x180c0ddd4: shr rcx, 0x3c
    rcx = t342;

    // 0x180c0ddd8: mov r12, r13
    r12 = v14730;

    // 0x180c0dddb: shr r12, 0x20
    r12 = t343;

    // 0x180c0dddf: shr r12, cl
    r12 = t344;

    // 0x180c0dde2: movzx ecx, sil
    rcx = t345;

    // 0x180c0dde6: and r8d, ecx
    r8 = t346;

    // 0x180c0ddf0: xor r12, r13
    r12 = t347;

    // 0x180c0ddf3: imul r12, rax
    r12 = t348;

    // 0x180c0ddf7: xor r12, rdx
    r12 = t349;

    // 0x180c0ddfa: sub r12, r14
    r12 = t350;

    // 0x180c0de01: sub r12, rdi
    r12 = t351;

    // 0x180c0de0e: add r10, r12
    r10 = t352;

    // 0x180c0de1b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13813;

    // 0x180c0de1f: mov r13, rdx
    r13 = v14839;

    // 0x180c0de22: xor r13, rax
    r13 = v14837;

    // 0x180c0de29: mov rcx, r13
    rcx = v14850;

    // 0x180c0de30: mov r12, r13
    r12 = v14850;

    // 0x180c0de3a: imul r10, r8
    r10 = t353;

    // 0x180c0de3e: lea rcx, [rdi + r10]
    rcx = t354;

    // 0x180c0de46: add rcx, r14
    rcx = t355;

    // 0x180c0de53: sub r9, rcx
    r9 = t356;

    // 0x180c0de67: mov rax, rdx
    rax = v14839;

    // 0x180c0de6a: mov r8, rdx
    r8 = v14839;

    // 0x180c0de6d: xor rax, r13
    rax = v14925;

    // 0x180c0de74: mov rcx, rax
    rcx = v14938;

    // 0x180c0de7b: mov rdx, rax
    rdx = v14938;

    // 0x180c0dea6: mov rax, r8
    rax = v14929;

    // 0x180c0dea9: xor rax, rsi
    rax = v14994;

    // 0x180c0deb0: mov rcx, rax
    rcx = v15005;

    // 0x180c0deb7: mov r12, rax
    r12 = v15005;

    // 0x180c0ded8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12940;

    // 0x180c0dedc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13087;

    // 0x180c0deea: imul r9, rcx
    r9 = v14906;

    // 0x180c0deff: mov r12, r8
    r12 = v14929;

    // 0x180c0df02: xor r12, rax
    r12 = v15098;

    // 0x180c0df09: mov rcx, r12
    rcx = v15109;

    // 0x180c0df10: mov rsi, r12
    rsi = v15109;

    // 0x180c0df24: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13253;

    // 0x180c0df28: mov r11, qword ptr [rbp - 0x28]
    r11 = v13354;

    // 0x180c0df58: mov rdi, rcx
    rdi = v15196;

    // 0x180c0df65: mov rsi, r8
    rsi = v14929;

    // 0x180c0df68: xor rsi, rax
    rsi = v15205;

    // 0x180c0df6f: mov rcx, rsi
    rcx = v15216;

    // 0x180c0df76: mov r8, rsi
    r8 = v15216;

    // 0x180c0df8e: mov rax, r8
    rax = v15256;

    // 0x180c0df91: sub rax, r14
    rax = t357;

    // 0x180c0df94: sub rax, qword ptr [rbp - 0x68]
    rax = t358;

    // 0x180c0df98: sub rax, r10
    rax = t359;

    // 0x180c0df9b: sub rax, r9
    rax = t360;

    // 0x180c0dfa8: add rcx, rax
    rcx = t361;

    // 0x180c0dfab: add r15, qword ptr [rbp - 0x58]
    r15 = t362;

    // 0x180c0dfaf: add r15, qword ptr [rbp - 0x78]
    r15 = v15318;

    // 0x180c0dfb3: add r15, qword ptr [rbp - 0x70]
    r15 = t363;

    // 0x180c0dfb7: add r15, r9
    r15 = t364;

    // 0x180c0dfc4: add rax, r15
    rax = t365;

    // 0x180c0dfc7: mov rdx, rdi
    rdx = v15203;

    // 0x180c0dfd2: add rax, rcx
    rax = v15352;

    // 0x180c0dfd5: mov r11, rax
    r11 = v15377;

    // 0x180c0dfdc: mov rax, qword ptr [rbp - 0x90]
    rax = v14179;

    // 0x180c0dfea: mov r9, qword ptr [rbp - 0xc8]
    r9 = v13735;

    // 0x180c0dff1: mov r10, qword ptr [rbp - 0xb8]
    r10 = v13826;

    // 0x180c0dff8: sub r10, r9
    r10 = t366;

    // 0x180c0dffb: or rdx, qword ptr [rbp - 0x10]
    rdx = v15072;

    // 0x180c0e013: mov r14, qword ptr [rbp - 0x48]
    r14 = v13572;

    // 0x180c0e025: mov rax, qword ptr [rbp - 0xe8]
    rax = v13042;

    // 0x180c0e02f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v14699;

    // 0x180c0e033: or rbx, qword ptr [rbp - 0x88]
    rbx = t367;

    // 0x180c0e03a: setne bl
    rbx = t368;

    // 0x180c0e03d: or bl, r8b
    rbx = t368;

    // 0x180c0e040: movzx ebx, bl
    rbx = t369;

    // 0x180c0e04b: or rsi, rdx
    rsi = v15419;

    // 0x180c0e04e: imul rsi, r10
    rsi = v15411;

    // 0x180c0e052: add rsi, r9
    rsi = t370;

    // 0x180c0e055: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12819;

    // 0x180c0e06a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v13748;

    // 0x180c0e071: mov r9, rsi
    r9 = v15558;

    // 0x180c0e074: imul r9, r10
    r9 = t371;

    // 0x180c0e078: add r9, qword ptr [rbp - 0xa0]
    r9 = v15562;

    // 0x180c0e089: imul r11, rsi
    r11 = t372;

    // 0x180c0e090: imul r10, rsi
    r10 = t373;

    // 0x180c0e094: mov rsi, r14
    rsi = v15448;

    // 0x180c0e097: imul rsi, r9
    rsi = v15566;

    // 0x180c0e09b: add r11, rsi
    r11 = t374;

    // 0x180c0e09e: sub r10, rsi
    r10 = t375;

    // 0x180c0e0a1: sub r9, rsi
    r9 = t376;

    // 0x180c0e0a4: or rcx, rax
    rcx = v15466;

    // 0x180c0e0b1: imul rax, r14
    rax = v15628;

    // 0x180c0e0c2: mov r8, qword ptr [rbp - 0xc0]
    r8 = v14203;

    // 0x180c0e0cd: sub rax, rbx
    rax = v15630;

    // 0x180c0e0dd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v14566;

    // 0x180c0e0e1: imul r13, rsi
    r13 = v15660;

    // 0x180c0e0f5: mov r14, rax
    r14 = v15674;

    // 0x180c0e0f8: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v14764;

    // 0x180c0e0ff: imul r15, rdi
    r15 = t377;

    // 0x180c0e103: or rdi, rsi
    rdi = t378;

    // 0x180c0e106: or rcx, rdi
    rcx = v15700;

    // 0x180c0e109: or rdi, r8
    rdi = v15700;

    // 0x180c0e10c: mov rax, r8
    rax = v15644;

    // 0x180c0e10f: imul r10, rdi
    r10 = t379;

    // 0x180c0e113: add r11, r10
    r11 = t380;

    // 0x180c0e116: sub r9, r10
    r9 = t381;

    // 0x180c0e119: imul r9, rdx
    r9 = v15735;

    // 0x180c0e11d: add r9, r11
    r9 = t382;

    // 0x180c0e120: mov r12, qword ptr [rbp - 0x38]
    r12 = v12819;

    // 0x180c0e133: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12940;

    // 0x180c0e13a: add rdx, qword ptr [rbp - 0x60]
    rdx = t383;

    // 0x180c0e13e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v13761;

    // 0x180c0e145: sub r9, rdx
    r9 = t384;

    // 0x180c0e152: add r8, r9
    r8 = t385;

    // 0x180c0e155: or rcx, rax
    rcx = v15707;

    // 0x180c0e158: imul rcx, r8
    rcx = t386;

    // 0x180c0e169: mov r11, qword ptr [rbp - 0xf8]
    r11 = v13774;

    // 0x180c0e170: mov r9, r11
    r9 = v15827;

    // 0x180c0e173: sub r9, rdx
    r9 = t387;

    // 0x180c0e176: add r9, r8
    r9 = t388;

    // 0x180c0e179: sub r9, rcx
    r9 = t389;

    // 0x180c0e186: add r8, r9
    r8 = t390;

    // 0x180c0e193: imul r9, r11
    r9 = t391;

    // 0x180c0e197: mov rsi, qword ptr [rbp - 0x10]
    rsi = v15072;

    // 0x180c0e19b: imul r8, rsi
    r8 = v15857;

    // 0x180c0e19f: sub r9, rdx
    r9 = t392;

    // 0x180c0e1a2: sub r9, rcx
    r9 = t393;

    // 0x180c0e1a5: sub r9, r8
    r9 = t394;

    // 0x180c0e1b2: add r10, r9
    r10 = t395;

    // 0x180c0e1b5: add rcx, rdx
    rcx = t396;

    // 0x180c0e1b8: add rcx, r8
    rcx = t397;

    // 0x180c0e1c5: add rdx, rcx
    rdx = t398;

    // 0x180c0e1c8: mov rax, qword ptr [rbp - 0x20]
    rax = v15203;

    // 0x180c0e1d0: add rdx, r10
    rdx = v15929;

    // 0x180c0e1e5: mov r9, qword ptr [rbp - 0x100]
    r9 = v13787;

    // 0x180c0e1ec: mov rdx, r9
    rdx = v15964;

    // 0x180c0e1ef: imul rdx, rcx
    rdx = t399;

    // 0x180c0e1f3: add rdx, qword ptr [rbp - 0xd0]
    rdx = t400;

    // 0x180c0e204: imul r8, r9
    r8 = t401;

    // 0x180c0e20b: imul rcx, r9
    rcx = t402;

    // 0x180c0e20f: mov r9, qword ptr [rbp - 0x48]
    r9 = v13572;

    // 0x180c0e213: imul r9, rdx
    r9 = v15972;

    // 0x180c0e217: add r8, r9
    r8 = t403;

    // 0x180c0e21a: sub rcx, r9
    rcx = t404;

    // 0x180c0e21d: sub rdx, r9
    rdx = t405;

    // 0x180c0e220: imul rdi, rcx
    rdi = t406;

    // 0x180c0e224: add r8, rdi
    r8 = t407;

    // 0x180c0e227: sub rdx, rdi
    rdx = t408;

    // 0x180c0e22a: sub rcx, rdi
    rcx = t409;

    // 0x180c0e22d: imul rdx, rsi
    rdx = v16039;

    // 0x180c0e231: add r8, rdx
    r8 = t410;

    // 0x180c0e234: sub rcx, rdx
    rcx = t411;

    // 0x180c0e237: mov r10, rax
    r10 = v15937;

    // 0x180c0e23e: add rcx, r8
    rcx = v16059;

    // 0x180c0e261: imul rdx, r11
    rdx = t412;

    // 0x180c0e265: mov rdi, r11
    rdi = v15827;

    // 0x180c0e268: mov r8, qword ptr [rbp - 0x60]
    r8 = v13800;

    // 0x180c0e26c: sub rdi, r8
    rdi = t413;

    // 0x180c0e26f: add rdi, rcx
    rdi = t414;

    // 0x180c0e27c: add rcx, rdi
    rcx = t415;

    // 0x180c0e27f: imul rcx, rsi
    rcx = v16137;

    // 0x180c0e283: sub rdx, r8
    rdx = t416;

    // 0x180c0e286: lea rdi, [rcx + r8]
    rdi = t417;

    // 0x180c0e28a: sub rdx, rcx
    rdx = t418;

    // 0x180c0e297: add rcx, rdx
    rcx = t419;

    // 0x180c0e29e: add rcx, rdi
    rcx = v16157;

    // 0x180c0e2b3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13813;

    // 0x180c0e2bf: add rcx, rdx
    rcx = v16202;

    // 0x180c0e2d4: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v13722;

    // 0x180c0e2de: imul rcx, qword ptr [rbp - 0x50]
    rcx = v16235;

    // 0x180c0e2e6: mov rdi, rdx
    rdi = v16247;

    // 0x180c0e30b: add rdi, rdx
    rdi = v16277;

    // 0x180c0e344: add rcx, qword ptr [rbp - 0x58]
    rcx = t420;

    // 0x180c0e350: sub r14, r15
    r14 = t421;

    // 0x180c0e35d: add rcx, r14
    rcx = t422;

    // 0x180c0e360: imul rcx, rsi
    rcx = v16365;

    // 0x180c0e364: sub r14, rcx
    r14 = t423;

    // 0x180c0e371: add rdx, r14
    rdx = t424;

    // 0x180c0e378: add rbx, qword ptr [rbp - 0x108]
    rbx = v13596;

    // 0x180c0e382: add rbx, r15
    rbx = t425;

    // 0x180c0e385: add rbx, rcx
    rbx = t426;

    // 0x180c0e388: add rbx, rdx
    rbx = v16423;

    // 0x180c0e395: add rcx, rbx
    rcx = t427;

    // 0x180c0e398: add rcx, qword ptr [rbp - 0x30]
    rcx = t428;

    // 0x180c0e3a3: pop rbp
    rbp = v12183;

    // 0x1803cefaa: mov rsp, r12
    rsp = v15755;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12186;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15524;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15747;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15943;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v11958;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12201;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12198;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v16081;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12393;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12192;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v16181;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12195;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16212;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12183;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v12000;

    // 0x180019c50: mov r15, r8
    r15 = v16489;

    // 0x180019c53: mov rbp, rdx
    rbp = v16499;

    // 0x180019c56: mov rsi, rcx
    rsi = v16497;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v15142;

    // 0x180019c6b: mov rdi, r9
    rdi = v16511;

    // 0x180019c6e: imul rdi, rdx
    rdi = t429;

    // 0x180019c72: mov r8, rdi
    r8 = v16677;

    // 0x180019c75: shr r8, 0x20
    r8 = t430;

    // 0x180019c79: mov rcx, rdi
    rcx = v16677;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t431;

    // 0x180019c80: shr r8, cl
    r8 = t432;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v16716;

    // 0x180019c97: sub rcx, r12
    rcx = v16718;

    // 0x180019ca3: xor rdi, r8
    rdi = t433;

    // 0x180019ca6: imul rdi, rdx
    rdi = t434;

    // 0x180019caa: xor rdi, r9
    rdi = t435;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v16714;

    // 0x180019cb8: sub rcx, r13
    rcx = v16768;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v16671;

    // 0x180019cc4: sub rax, r13
    rax = v16716;

    // 0x180019cd1: imul rcx, rdi
    rcx = t436;

    // 0x180019cdf: xor r15, rcx
    r15 = t437;

    // 0x180019ce7: mov rbp, rax
    rbp = v16791;

    // 0x180019cea: mov ecx, r15d
    rcx = t438;

    // 0x180019cfa: imul rcx, rdi
    rcx = t439;

    // 0x180019d08: xor rdx, rcx
    rdx = t440;

    // 0x180019d0b: mov rcx, rdx
    rcx = v16845;

    // 0x180019d0e: xor rcx, rbp
    rcx = v16852;

    // 0x180019d11: add rbp, rax
    rbp = v16791;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t441;

    // 0x180019d23: cmova rbp, rdx
    rbp = t442;

    // 0x180019d31: imul rax, rdi
    rax = t443;

    // 0x180019d44: xor rcx, r9
    rcx = t444;

    // 0x180019d47: xor rcx, rax
    rcx = t445;

    // 0x180019d54: imul rax, rdi
    rax = t446;

    // 0x180019d5f: sub r8, rax
    r8 = t447;

    // 0x180019d62: mov rdx, rbp
    rdx = v16898;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t448;
    *(uint8_t*)0x7fff001fee4e = t449;
    *(uint8_t*)0x7fff001fee4d = t450;
    *(uint8_t*)0x7fff001fee4c = t451;
    *(uint8_t*)0x7fff001fee4b = t452;
    *(uint8_t*)0x7fff001fee4a = t453;
    *(uint8_t*)0x7fff001fee49 = t454;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t455;
    *(uint8_t*)0x7fff001fee7e = t456;
    *(uint8_t*)0x7fff001fee7d = t457;
    *(uint8_t*)0x7fff001fee7c = t458;
    *(uint8_t*)0x7fff001fee7b = t459;
    *(uint8_t*)0x7fff001fee7a = t460;
    *(uint8_t*)0x7fff001fee79 = t461;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t469;
    *(uint8_t*)0x7fff001feebe = t470;
    *(uint8_t*)0x7fff001feebd = t471;
    *(uint8_t*)0x7fff001feebc = t472;
    *(uint8_t*)0x7fff001feebb = t473;
    *(uint8_t*)0x7fff001feeba = t474;
    *(uint8_t*)0x7fff001feeb9 = t475;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t476;
    *(uint8_t*)0x7fff001feec6 = t477;
    *(uint8_t*)0x7fff001feec5 = t478;
    *(uint8_t*)0x7fff001feec4 = t479;
    *(uint8_t*)0x7fff001feec3 = t480;
    *(uint8_t*)0x7fff001feec2 = t481;
    *(uint8_t*)0x7fff001feec1 = t482;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t483;
    *(uint8_t*)0x7fff001feee6 = t484;
    *(uint8_t*)0x7fff001feee5 = t485;
    *(uint8_t*)0x7fff001feee4 = t486;
    *(uint8_t*)0x7fff001feee3 = t487;
    *(uint8_t*)0x7fff001feee2 = t488;
    *(uint8_t*)0x7fff001feee1 = t489;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t490;
    *(uint8_t*)0x7fff001feefe = t491;
    *(uint8_t*)0x7fff001feefd = t492;
    *(uint8_t*)0x7fff001feefc = t493;
    *(uint8_t*)0x7fff001feefb = t494;
    *(uint8_t*)0x7fff001feefa = t495;
    *(uint8_t*)0x7fff001feef9 = t496;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t497;
    *(uint8_t*)0x7fff001fef0e = t498;
    *(uint8_t*)0x7fff001fef0d = t499;
    *(uint8_t*)0x7fff001fef0c = t500;
    *(uint8_t*)0x7fff001fef0b = t501;
    *(uint8_t*)0x7fff001fef0a = t502;
    *(uint8_t*)0x7fff001fef09 = t503;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t504;
    *(uint8_t*)0x7fff001fef36 = t505;
    *(uint8_t*)0x7fff001fef35 = t506;
    *(uint8_t*)0x7fff001fef34 = t507;
    *(uint8_t*)0x7fff001fef33 = t508;
    *(uint8_t*)0x7fff001fef32 = t509;
    *(uint8_t*)0x7fff001fef31 = t510;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t511;
    *(uint8_t*)0x7fff001fef66 = t512;
    *(uint8_t*)0x7fff001fef65 = t513;
    *(uint8_t*)0x7fff001fef64 = t514;
    *(uint8_t*)0x7fff001fef63 = t515;
    *(uint8_t*)0x7fff001fef62 = t516;
    *(uint8_t*)0x7fff001fef61 = t517;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t518;
    *(uint8_t*)0x7fff001fef7e = t519;
    *(uint8_t*)0x7fff001fef7d = t520;
    *(uint8_t*)0x7fff001fef7c = t521;
    *(uint8_t*)0x7fff001fef7b = t522;
    *(uint8_t*)0x7fff001fef7a = t523;
    *(uint8_t*)0x7fff001fef79 = t524;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t525;
    *(uint8_t*)0x7fff001fefbe = t526;
    *(uint8_t*)0x7fff001fefbd = t527;
    *(uint8_t*)0x7fff001fefbc = t528;
    *(uint8_t*)0x7fff001fefbb = t529;
    *(uint8_t*)0x7fff001fefba = t530;
    *(uint8_t*)0x7fff001fefb9 = t531;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803b40a5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18092301e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18092302c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18092303e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180923050: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180923065: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180520e57: push rbp
    *(uint8_t*)0x7fff001fee37 = t525;
    *(uint8_t*)0x7fff001fee36 = t526;
    *(uint8_t*)0x7fff001fee35 = t527;
    *(uint8_t*)0x7fff001fee34 = t528;
    *(uint8_t*)0x7fff001fee33 = t529;
    *(uint8_t*)0x7fff001fee32 = t530;
    *(uint8_t*)0x7fff001fee31 = t531;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180520e66: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x180520eb3: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x9a28b53cb6054880;

    // 0x180520ebd: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x180520ecd: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xd09e21d674f61308;

    // 0x180520ed4: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2936;

    // 0x180520ee7: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xd09e21d674f61307;

    // 0x180520efe: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2844;

    // 0x180520f0d: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t532;
    *(uint8_t*)0x7fff001fecc6 = t533;
    *(uint8_t*)0x7fff001fecc5 = t534;
    *(uint8_t*)0x7fff001fecc4 = t535;
    *(uint8_t*)0x7fff001fecc3 = t536;
    *(uint8_t*)0x7fff001fecc2 = t537;
    *(uint8_t*)0x7fff001fecc1 = t538;
    *(uint64_t*)0x7fff001fecc0 = v3009;

    // 0x180520f19: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3022;

    // 0x180520f25: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t539;
    *(uint8_t*)0x7fff001fedbe = t540;
    *(uint8_t*)0x7fff001fedbd = t541;
    *(uint8_t*)0x7fff001fedbc = t542;
    *(uint8_t*)0x7fff001fedbb = t543;
    *(uint8_t*)0x7fff001fedba = t544;
    *(uint8_t*)0x7fff001fedb9 = t545;
    *(uint64_t*)0x7fff001fedb8 = v3035;

    // 0x180520f31: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t546;
    *(uint8_t*)0x7fff001fed9e = t547;
    *(uint8_t*)0x7fff001fed9d = t548;
    *(uint8_t*)0x7fff001fed9c = t549;
    *(uint8_t*)0x7fff001fed9b = t550;
    *(uint8_t*)0x7fff001fed9a = t551;
    *(uint8_t*)0x7fff001fed99 = t552;
    *(uint64_t*)0x7fff001fed98 = v3048;

    // 0x180520f40: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t553;
    *(uint8_t*)0x7fff001fede6 = t554;
    *(uint8_t*)0x7fff001fede5 = t555;
    *(uint8_t*)0x7fff001fede4 = t556;
    *(uint8_t*)0x7fff001fede3 = t557;
    *(uint8_t*)0x7fff001fede2 = t558;
    *(uint8_t*)0x7fff001fede1 = t559;
    *(uint64_t*)0x7fff001fede0 = v3061;

    // 0x180520f4c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t560;
    *(uint8_t*)0x7fff001feda6 = t561;
    *(uint8_t*)0x7fff001feda5 = t562;
    *(uint8_t*)0x7fff001feda4 = t563;
    *(uint8_t*)0x7fff001feda3 = t564;
    *(uint8_t*)0x7fff001feda2 = t565;
    *(uint8_t*)0x7fff001feda1 = t566;
    *(uint64_t*)0x7fff001feda0 = v3074;

    // 0x180520f5b: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t567;
    *(uint8_t*)0x7fff001fedb6 = t568;
    *(uint8_t*)0x7fff001fedb5 = t569;
    *(uint8_t*)0x7fff001fedb4 = t570;
    *(uint8_t*)0x7fff001fedb3 = t571;
    *(uint8_t*)0x7fff001fedb2 = t572;
    *(uint8_t*)0x7fff001fedb1 = t573;
    *(uint64_t*)0x7fff001fedb0 = v3087;

    // 0x180520f67: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3100;

    // 0x180520f73: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t574;
    *(uint8_t*)0x7fff001fed96 = t575;
    *(uint8_t*)0x7fff001fed95 = t576;
    *(uint8_t*)0x7fff001fed94 = t577;
    *(uint8_t*)0x7fff001fed93 = t578;
    *(uint8_t*)0x7fff001fed92 = t579;
    *(uint8_t*)0x7fff001fed91 = t580;
    *(uint64_t*)0x7fff001fed90 = v3113;

    // 0x180520f82: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t581;
    *(uint8_t*)0x7fff001fee06 = t582;
    *(uint8_t*)0x7fff001fee05 = t583;
    *(uint8_t*)0x7fff001fee04 = t584;
    *(uint8_t*)0x7fff001fee03 = t585;
    *(uint8_t*)0x7fff001fee02 = t586;
    *(uint8_t*)0x7fff001fee01 = t587;
    *(uint64_t*)0x7fff001fee00 = v3126;

    // 0x180520f8e: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3139;

    // 0x180520f9a: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t588;
    *(uint8_t*)0x7fff001fecce = t589;
    *(uint8_t*)0x7fff001feccd = t590;
    *(uint8_t*)0x7fff001feccc = t591;
    *(uint8_t*)0x7fff001feccb = t592;
    *(uint8_t*)0x7fff001fecca = t593;
    *(uint8_t*)0x7fff001fecc9 = t594;
    *(uint64_t*)0x7fff001fecc8 = v3152;

    // 0x180520fa9: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x83;
    *(uint8_t*)0x7fff001fecae = 0x44;
    *(uint8_t*)0x7fff001fecad = 0x87;
    *(uint8_t*)0x7fff001fecac = 0x80;
    *(uint8_t*)0x7fff001fecab = 0xc7;
    *(uint8_t*)0x7fff001fecaa = 0x71;
    *(uint8_t*)0x7fff001feca9 = 0xa3;
    *(uint64_t*)0x7fff001feca8 = v3165;

    // 0x180520fb8: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0xf4;
    *(uint8_t*)0x7fff001fecb6 = 0xda;
    *(uint8_t*)0x7fff001fecb5 = 0x7c;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x8b;
    *(uint8_t*)0x7fff001fecb2 = 0x62;
    *(uint8_t*)0x7fff001fecb1 = 0xaa;
    *(uint64_t*)0x7fff001fecb0 = v3178;

    // 0x180520fc7: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x67;
    *(uint8_t*)0x7fff001fecba = 0x68;
    *(uint8_t*)0x7fff001fecb9 = 0x59;
    *(uint64_t*)0x7fff001fecb8 = v3191;

    // 0x1805210ec: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t595;
    *(uint8_t*)0x7fff001fedfe = t596;
    *(uint8_t*)0x7fff001fedfd = t597;
    *(uint8_t*)0x7fff001fedfc = t598;
    *(uint8_t*)0x7fff001fedfb = t599;
    *(uint8_t*)0x7fff001fedfa = t600;
    *(uint8_t*)0x7fff001fedf9 = t601;
    *(uint64_t*)0x7fff001fedf8 = v2949;

    // 0x180521111: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3514;

    // 0x18052111a: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180521132: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180521158: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180521189: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180521199: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805211ad: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805211cf: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3877;

    // 0x1805211f0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x13a2b0ed82dea1bf;

    // 0x180521203: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x13a2b0ed82dea1c0;

    // 0x180521238: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3944;

    // 0x180521377: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x180521430: mov qword ptr [r9 + r15], r10
    *(uint8_t*)0x7fff001ff027 = t602;
    *(uint8_t*)0x7fff001ff026 = t603;
    *(uint8_t*)0x7fff001ff025 = t604;
    *(uint8_t*)0x7fff001ff024 = t605;
    *(uint8_t*)0x7fff001ff023 = t606;
    *(uint8_t*)0x7fff001ff022 = t607;
    *(uint8_t*)0x7fff001ff021 = t608;
    *(uint64_t*)0x7fff001ff020 = v4211;

    // 0x18052144a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x840fefc49953e6ee;

    // 0x18052147a: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4659;

    // 0x18052151a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4847;

    // 0x180521566: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5b42ca54253c2956;

    // 0x180521579: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4954;

    // 0x1805215ac: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xb2;
    *(uint8_t*)0x7fff001fecde = 0x36;
    *(uint8_t*)0x7fff001fecdd = 0x92;
    *(uint8_t*)0x7fff001fecdc = 0x36;
    *(uint8_t*)0x7fff001fecdb = 0x9e;
    *(uint8_t*)0x7fff001fecda = 0x57;
    *(uint8_t*)0x7fff001fecd9 = 0xca;
    *(uint64_t*)0x7fff001fecd8 = v5025;

    // 0x18052169c: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5304;

    // 0x1805216ef: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2cc5c5d2207a4cec;

    // 0x18052171e: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5456;

    // 0x180521732: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x88;
    *(uint8_t*)0x7fff001fecfe = 0x99;
    *(uint8_t*)0x7fff001fecfd = 0x23;
    *(uint8_t*)0x7fff001fecfc = 0xd4;
    *(uint8_t*)0x7fff001fecfb = 0x6d;
    *(uint8_t*)0x7fff001fecfa = 0x82;
    *(uint8_t*)0x7fff001fecf9 = 0xea;
    *(uint64_t*)0x7fff001fecf8 = v5117;

    // 0x18052173f: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5321;

    // 0x1805217f7: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t609;
    *(uint8_t*)0x7fff001fecee = t610;
    *(uint8_t*)0x7fff001feced = t611;
    *(uint8_t*)0x7fff001fecec = t612;
    *(uint8_t*)0x7fff001feceb = t613;
    *(uint8_t*)0x7fff001fecea = t614;
    *(uint8_t*)0x7fff001fece9 = t615;
    *(uint64_t*)0x7fff001fece8 = v5653;

    // 0x18052184e: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5818;

    // 0x180521866: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5846;

    // 0x18052187e: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5877;

    // 0x180521888: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5875;

    // 0x1805218a0: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v5916;

    // 0x1805218c1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5945;

    // 0x1805218ed: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xa2;
    *(uint8_t*)0x7fff001fed26 = 0x23;
    *(uint8_t*)0x7fff001fed25 = 0x67;
    *(uint8_t*)0x7fff001fed24 = 0x50;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0xd6;
    *(uint8_t*)0x7fff001fed21 = 0x4a;
    *(uint64_t*)0x7fff001fed20 = v5990;

    // 0x1805218fa: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t616;
    *(uint8_t*)0x7fff001fedbe = t617;
    *(uint8_t*)0x7fff001fedbd = t618;
    *(uint8_t*)0x7fff001fedbc = t619;
    *(uint8_t*)0x7fff001fedbb = t620;
    *(uint8_t*)0x7fff001fedba = t621;
    *(uint8_t*)0x7fff001fedb9 = t622;
    *(uint64_t*)0x7fff001fedb8 = v6025;

    // 0x18052190b: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v2846;

    // 0x18052195b: sub eax, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x18052196d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6157;

    // 0x18052197c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6181;

    // 0x180521991: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v6214;

    // 0x1805219c5: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v6265;

    // 0x1805219cf: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t624;
    *(uint8_t*)0x7fff001fed76 = t625;
    *(uint8_t*)0x7fff001fed75 = t626;
    *(uint8_t*)0x7fff001fed74 = t627;
    *(uint8_t*)0x7fff001fed73 = t628;
    *(uint8_t*)0x7fff001fed72 = t629;
    *(uint8_t*)0x7fff001fed71 = t630;
    *(uint64_t*)0x7fff001fed70 = v6134;

    // 0x1805219dc: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v6245;

    // 0x1805219e7: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v6326;

    // 0x1805219fc: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6345;

    // 0x180521a17: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t631;
    *(uint8_t*)0x7fff001fedee = t632;
    *(uint8_t*)0x7fff001feded = t633;
    *(uint8_t*)0x7fff001fedec = t634;
    *(uint8_t*)0x7fff001fedeb = t635;
    *(uint8_t*)0x7fff001fedea = t636;
    *(uint8_t*)0x7fff001fede9 = t637;
    *(uint64_t*)0x7fff001fede8 = v6370;

    // 0x180521a1e: add r10d, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x180521a28: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v6408;

    // 0x180521a52: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v6441;

    // 0x180521a6d: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v6474;

    // 0x180521a88: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v6507;

    // 0x180521ad1: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v6616;

    // 0x180521ae9: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6649;

    // 0x180521b10: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t639;
    *(uint8_t*)0x7fff001fedb6 = t640;
    *(uint8_t*)0x7fff001fedb5 = t641;
    *(uint8_t*)0x7fff001fedb4 = t642;
    *(uint8_t*)0x7fff001fedb3 = t643;
    *(uint8_t*)0x7fff001fedb2 = t644;
    *(uint8_t*)0x7fff001fedb1 = t645;
    *(uint64_t*)0x7fff001fedb0 = v6703;

    // 0x180521c30: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7016;

    // 0x180521c3b: mov qword ptr [r10], rcx
    *(uint64_t*)0x7fff001fee40 = v7016;

    // 0x180521c3e: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t646;
    *(uint8_t*)0x7fff001fee4e = t647;
    *(uint8_t*)0x7fff001fee4d = t648;
    *(uint8_t*)0x7fff001fee4c = t649;
    *(uint8_t*)0x7fff001fee4b = t650;
    *(uint8_t*)0x7fff001fee4a = t651;
    *(uint8_t*)0x7fff001fee49 = t652;
    *(uint64_t*)0x7fff001fee48 = v6998;

    // 0x180521c5a: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t653;
    *(uint8_t*)0x7fff001fee7e = t654;
    *(uint8_t*)0x7fff001fee7d = t655;
    *(uint8_t*)0x7fff001fee7c = t656;
    *(uint8_t*)0x7fff001fee7b = t657;
    *(uint8_t*)0x7fff001fee7a = t658;
    *(uint8_t*)0x7fff001fee79 = t659;
    *(uint64_t*)0x7fff001fee78 = v7075;

    // 0x180521c9e: mov qword ptr [r10 + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v7160;

    // 0x180521d18: mov qword ptr [r10 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t660;
    *(uint8_t*)0x7fff001feec6 = t661;
    *(uint8_t*)0x7fff001feec5 = t662;
    *(uint8_t*)0x7fff001feec4 = t663;
    *(uint8_t*)0x7fff001feec3 = t664;
    *(uint8_t*)0x7fff001feec2 = t665;
    *(uint8_t*)0x7fff001feec1 = t666;
    *(uint64_t*)0x7fff001feec0 = v7321;

    // 0x180521d23: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t667;
    *(uint8_t*)0x7fff001fef0e = t668;
    *(uint8_t*)0x7fff001fef0d = t669;
    *(uint8_t*)0x7fff001fef0c = t670;
    *(uint8_t*)0x7fff001fef0b = t671;
    *(uint8_t*)0x7fff001fef0a = t672;
    *(uint8_t*)0x7fff001fef09 = t673;
    *(uint64_t*)0x7fff001fef08 = v7340;

    // 0x180521d2e: mov qword ptr [r10 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v7353;

    // 0x180521d8c: mov qword ptr [r10 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t674;
    *(uint8_t*)0x7fff001fef66 = t675;
    *(uint8_t*)0x7fff001fef65 = t676;
    *(uint8_t*)0x7fff001fef64 = t677;
    *(uint8_t*)0x7fff001fef63 = t678;
    *(uint8_t*)0x7fff001fef62 = t679;
    *(uint8_t*)0x7fff001fef61 = t680;
    *(uint64_t*)0x7fff001fef60 = v7447;

    // 0x180521dd4: mov qword ptr [r10 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v7540;

    // 0x180521e21: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7617;

    // 0x180521e32: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7636;

    // 0x180521e43: mov qword ptr [r10 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7649;

    // 0x180521e4a: mov qword ptr [r10 + 0x1b0], r13
    *(uint8_t*)0x7fff001feff7 = t681;
    *(uint8_t*)0x7fff001feff6 = t682;
    *(uint8_t*)0x7fff001feff5 = t683;
    *(uint8_t*)0x7fff001feff4 = t684;
    *(uint8_t*)0x7fff001feff3 = t685;
    *(uint8_t*)0x7fff001feff2 = t686;
    *(uint8_t*)0x7fff001feff1 = t687;
    *(uint64_t*)0x7fff001feff0 = v6790;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t688;
    *(uint8_t*)0x7fff001feff6 = t689;
    *(uint8_t*)0x7fff001feff5 = t690;
    *(uint8_t*)0x7fff001feff4 = t691;
    *(uint8_t*)0x7fff001feff3 = t692;
    *(uint8_t*)0x7fff001feff2 = t693;
    *(uint8_t*)0x7fff001feff1 = t694;
    *(uint64_t*)0x7fff001feff0 = v7849;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t695;
    *(uint8_t*)0x7fff001fefee = t696;
    *(uint8_t*)0x7fff001fefed = t697;
    *(uint8_t*)0x7fff001fefec = t698;
    *(uint8_t*)0x7fff001fefeb = t699;
    *(uint8_t*)0x7fff001fefea = t700;
    *(uint8_t*)0x7fff001fefe9 = t701;
    *(uint64_t*)0x7fff001fefe8 = v7853;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t702;
    *(uint8_t*)0x7fff001fefe6 = t703;
    *(uint8_t*)0x7fff001fefe5 = t704;
    *(uint8_t*)0x7fff001fefe4 = t705;
    *(uint8_t*)0x7fff001fefe3 = t706;
    *(uint8_t*)0x7fff001fefe2 = t707;
    *(uint8_t*)0x7fff001fefe1 = t708;
    *(uint64_t*)0x7fff001fefe0 = v7873;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v7863;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t709;
    *(uint8_t*)0x7fff001fefd6 = t710;
    *(uint8_t*)0x7fff001fefd5 = t711;
    *(uint8_t*)0x7fff001fefd4 = t712;
    *(uint8_t*)0x7fff001fefd3 = t713;
    *(uint8_t*)0x7fff001fefd2 = t714;
    *(uint8_t*)0x7fff001fefd1 = t715;
    *(uint64_t*)0x7fff001fefd0 = v7869;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t716;
    *(uint8_t*)0x7fff001fefce = t717;
    *(uint8_t*)0x7fff001fefcd = t718;
    *(uint8_t*)0x7fff001fefcc = t719;
    *(uint8_t*)0x7fff001fefcb = t720;
    *(uint8_t*)0x7fff001fefca = t721;
    *(uint8_t*)0x7fff001fefc9 = t722;
    *(uint64_t*)0x7fff001fefc8 = v7827;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t723;
    *(uint8_t*)0x7fff001fefc6 = t724;
    *(uint8_t*)0x7fff001fefc5 = t725;
    *(uint8_t*)0x7fff001fefc4 = t726;
    *(uint8_t*)0x7fff001fefc3 = t727;
    *(uint8_t*)0x7fff001fefc2 = t728;
    *(uint8_t*)0x7fff001fefc1 = t729;
    *(uint64_t*)0x7fff001fefc0 = v7883;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t730;
    *(uint8_t*)0x7fff001fefbe = t731;
    *(uint8_t*)0x7fff001fefbd = t732;
    *(uint8_t*)0x7fff001fefbc = t733;
    *(uint8_t*)0x7fff001fefbb = t734;
    *(uint8_t*)0x7fff001fefba = t735;
    *(uint8_t*)0x7fff001fefb9 = t736;
    *(uint64_t*)0x7fff001fefb8 = v7861;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8015;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t737;
    *(uint8_t*)0x7fff001fee4e = t738;
    *(uint8_t*)0x7fff001fee4d = t739;
    *(uint8_t*)0x7fff001fee4c = t740;
    *(uint8_t*)0x7fff001fee4b = t741;
    *(uint8_t*)0x7fff001fee4a = t742;
    *(uint8_t*)0x7fff001fee49 = t743;
    *(uint64_t*)0x7fff001fee48 = v8073;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v7881;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v8142;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t744;
    *(uint8_t*)0x7fff001fee7e = t745;
    *(uint8_t*)0x7fff001fee7d = t746;
    *(uint8_t*)0x7fff001fee7c = t747;
    *(uint8_t*)0x7fff001fee7b = t748;
    *(uint8_t*)0x7fff001fee7a = t749;
    *(uint8_t*)0x7fff001fee79 = t750;
    *(uint64_t*)0x7fff001fee78 = v8043;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v8156;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t751;
    *(uint8_t*)0x7fff001fee26 = t752;
    *(uint8_t*)0x7fff001fee25 = t753;
    *(uint8_t*)0x7fff001fee24 = t754;
    *(uint8_t*)0x7fff001fee23 = t755;
    *(uint8_t*)0x7fff001fee22 = t756;
    *(uint8_t*)0x7fff001fee21 = t757;
    *(uint64_t*)0x7fff001fee20 = v8067;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v8267;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t758;
    *(uint8_t*)0x7fff001feebe = t759;
    *(uint8_t*)0x7fff001feebd = t760;
    *(uint8_t*)0x7fff001feebc = t761;
    *(uint8_t*)0x7fff001feebb = t762;
    *(uint8_t*)0x7fff001feeba = t763;
    *(uint8_t*)0x7fff001feeb9 = t764;
    *(uint64_t*)0x7fff001feeb8 = v8036;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8017;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v7845;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t765;
    *(uint8_t*)0x7fff001feee6 = t766;
    *(uint8_t*)0x7fff001feee5 = t767;
    *(uint8_t*)0x7fff001feee4 = t768;
    *(uint8_t*)0x7fff001feee3 = t769;
    *(uint8_t*)0x7fff001feee2 = t770;
    *(uint8_t*)0x7fff001feee1 = t771;
    *(uint64_t*)0x7fff001feee0 = v8088;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t772;
    *(uint8_t*)0x7fff001feefe = t773;
    *(uint8_t*)0x7fff001feefd = t774;
    *(uint8_t*)0x7fff001feefc = t775;
    *(uint8_t*)0x7fff001feefb = t776;
    *(uint8_t*)0x7fff001feefa = t777;
    *(uint8_t*)0x7fff001feef9 = t778;
    *(uint64_t*)0x7fff001feef8 = v8085;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8283;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v8431;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t779;
    *(uint8_t*)0x7fff001fef0e = t780;
    *(uint8_t*)0x7fff001fef0d = t781;
    *(uint8_t*)0x7fff001fef0c = t782;
    *(uint8_t*)0x7fff001fef0b = t783;
    *(uint8_t*)0x7fff001fef0a = t784;
    *(uint8_t*)0x7fff001fef09 = t785;
    *(uint64_t*)0x7fff001fef08 = v7855;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t786;
    *(uint8_t*)0x7fff001fef36 = t787;
    *(uint8_t*)0x7fff001fef35 = t788;
    *(uint8_t*)0x7fff001fef34 = t789;
    *(uint8_t*)0x7fff001fef33 = t790;
    *(uint8_t*)0x7fff001fef32 = t791;
    *(uint8_t*)0x7fff001fef31 = t792;
    *(uint64_t*)0x7fff001fef30 = v8280;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v8079;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t793;
    *(uint8_t*)0x7fff001fef66 = t794;
    *(uint8_t*)0x7fff001fef65 = t795;
    *(uint8_t*)0x7fff001fef64 = t796;
    *(uint8_t*)0x7fff001fef63 = t797;
    *(uint8_t*)0x7fff001fef62 = t798;
    *(uint8_t*)0x7fff001fef61 = t799;
    *(uint64_t*)0x7fff001fef60 = v8076;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t800;
    *(uint8_t*)0x7fff001fef7e = t801;
    *(uint8_t*)0x7fff001fef7d = t802;
    *(uint8_t*)0x7fff001fef7c = t803;
    *(uint8_t*)0x7fff001fef7b = t804;
    *(uint8_t*)0x7fff001fef7a = t805;
    *(uint8_t*)0x7fff001fef79 = t806;
    *(uint64_t*)0x7fff001fef78 = v8082;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v8444;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t807;
    *(uint8_t*)0x7fff001fefbe = t808;
    *(uint8_t*)0x7fff001fefbd = t809;
    *(uint8_t*)0x7fff001fefbc = t810;
    *(uint8_t*)0x7fff001fefbb = t811;
    *(uint8_t*)0x7fff001fefba = t812;
    *(uint8_t*)0x7fff001fefb9 = t813;
    *(uint64_t*)0x7fff001fefb8 = v8070;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7887;

    // 0x1803a067a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8710;

    // 0x180d69c5d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8743;

    // 0x180d69c6e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8764;

    // 0x180675875: push rbp
    *(uint8_t*)0x7fff001fee37 = t807;
    *(uint8_t*)0x7fff001fee36 = t808;
    *(uint8_t*)0x7fff001fee35 = t809;
    *(uint8_t*)0x7fff001fee34 = t810;
    *(uint8_t*)0x7fff001fee33 = t811;
    *(uint8_t*)0x7fff001fee32 = t812;
    *(uint8_t*)0x7fff001fee31 = t813;
    *(uint64_t*)0x7fff001fee30 = v8070;

    // 0x18067589f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf4debeb7fcc3ff2f;

    // 0x1806758b0: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf4debeb7fcc3ff30;

    // 0x1806758c3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x20aa48654aaf51c2;

    // 0x1806758db: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x20aa48654aaf51c1;

    // 0x1806758e6: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v8895;

    // 0x180675921: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xe3bf6775117b3e72;

    // 0x18067595d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v9029;

    // 0x1806759b5: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v9138;

    // 0x180675a6d: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t814;
    *(uint8_t*)0x7fff001fed4e = t815;
    *(uint8_t*)0x7fff001fed4d = t816;
    *(uint8_t*)0x7fff001fed4c = t817;
    *(uint8_t*)0x7fff001fed4b = t818;
    *(uint8_t*)0x7fff001fed4a = t819;
    *(uint8_t*)0x7fff001fed49 = t820;
    *(uint64_t*)0x7fff001fed48 = v9007;

    // 0x180675ae8: cmp r10, rcx
    *(bytes<0>*)<sym> = t821;

    // 0x180675af7: and r11d, edi
    *(bytes<0>*)<sym> = t822;

    // 0x180675b69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t823;
    *(uint8_t*)0x7fff001fed76 = t824;
    *(uint8_t*)0x7fff001fed75 = t825;
    *(uint8_t*)0x7fff001fed74 = t826;
    *(uint8_t*)0x7fff001fed73 = t827;
    *(uint8_t*)0x7fff001fed72 = t828;
    *(uint8_t*)0x7fff001fed71 = t829;
    *(uint64_t*)0x7fff001fed70 = v9639;

    // 0x180675bac: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t830;
    *(uint8_t*)0x7fff001fed6e = t831;
    *(uint8_t*)0x7fff001fed6d = t832;
    *(uint8_t*)0x7fff001fed6c = t833;
    *(uint8_t*)0x7fff001fed6b = t834;
    *(uint8_t*)0x7fff001fed6a = t835;
    *(uint8_t*)0x7fff001fed69 = t836;
    *(uint64_t*)0x7fff001fed68 = v9719;

    // 0x180675bb7: mov dword ptr [rbp - 0x14], edi
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x180675bd2: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v9771;

    // 0x180675be0: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t837;
    *(uint8_t*)0x7fff001fed86 = t838;
    *(uint8_t*)0x7fff001fed85 = t839;
    *(uint8_t*)0x7fff001fed84 = t840;
    *(uint8_t*)0x7fff001fed83 = t841;
    *(uint8_t*)0x7fff001fed82 = t842;
    *(uint8_t*)0x7fff001fed81 = t843;
    *(uint64_t*)0x7fff001fed80 = v9784;

    // 0x180675c01: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t844;
    *(uint8_t*)0x7fff001fed56 = t845;
    *(uint8_t*)0x7fff001fed55 = t846;
    *(uint8_t*)0x7fff001fed54 = t847;
    *(uint8_t*)0x7fff001fed53 = t848;
    *(uint8_t*)0x7fff001fed52 = t849;
    *(uint8_t*)0x7fff001fed51 = t850;
    *(uint64_t*)0x7fff001fed50 = v9512;

    // 0x180675c3c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t851;
    *(uint8_t*)0x7fff001fed7e = t852;
    *(uint8_t*)0x7fff001fed7d = t853;
    *(uint8_t*)0x7fff001fed7c = t854;
    *(uint8_t*)0x7fff001fed7b = t855;
    *(uint8_t*)0x7fff001fed7a = t856;
    *(uint8_t*)0x7fff001fed79 = t857;
    *(uint64_t*)0x7fff001fed78 = v9899;

    // 0x180675c6e: movzx eax, al
    *(bytes<0>*)<sym> = t858;
    *(bytes<0>*)<sym> = t859;

    // 0x180675c71: and r8d, eax
    *(bytes<0>*)<sym> = t860;

    // 0x180675c77: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t861;
    *(uint8_t*)0x7fff001fed8e = t862;
    *(uint8_t*)0x7fff001fed8d = t863;
    *(uint8_t*)0x7fff001fed8c = t864;
    *(uint8_t*)0x7fff001fed8b = t865;
    *(uint8_t*)0x7fff001fed8a = t866;
    *(uint8_t*)0x7fff001fed89 = t867;
    *(uint64_t*)0x7fff001fed88 = v9966;

    // 0x180675c88: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t868;
    *(uint8_t*)0x7fff001fed5e = t869;
    *(uint8_t*)0x7fff001fed5d = t870;
    *(uint8_t*)0x7fff001fed5c = t871;
    *(uint8_t*)0x7fff001fed5b = t872;
    *(uint8_t*)0x7fff001fed5a = t873;
    *(uint8_t*)0x7fff001fed59 = t874;
    *(uint64_t*)0x7fff001fed58 = v9997;

    // 0x180675c93: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v10015;

    // 0x180675c9d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t875;
    *(uint8_t*)0x7fff001fee0e = t876;
    *(uint8_t*)0x7fff001fee0d = t877;
    *(uint8_t*)0x7fff001fee0c = t878;
    *(uint8_t*)0x7fff001fee0b = t879;
    *(uint8_t*)0x7fff001fee0a = t880;
    *(uint8_t*)0x7fff001fee09 = t881;
    *(uint64_t*)0x7fff001fee08 = v10028;

    // 0x180675d2d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v10190;

    // 0x180675d70: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v10270;

    // 0x180675d7b: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t882;
    *(uint8_t*)0x7fff001fedb6 = t883;
    *(uint8_t*)0x7fff001fedb5 = t884;
    *(uint8_t*)0x7fff001fedb4 = t885;
    *(uint8_t*)0x7fff001fedb3 = t886;
    *(uint8_t*)0x7fff001fedb2 = t887;
    *(uint8_t*)0x7fff001fedb1 = t888;
    *(uint64_t*)0x7fff001fedb0 = v10288;

    // 0x180675d84: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v9088;

    // 0x180675da1: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v10345;

    // 0x180675df7: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v10442;

    // 0x180675e09: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v10466;

    // 0x180675e3f: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t889;
    *(uint8_t*)0x7fff001fedfe = t890;
    *(uint8_t*)0x7fff001fedfd = t891;
    *(uint8_t*)0x7fff001fedfc = t892;
    *(uint8_t*)0x7fff001fedfb = t893;
    *(uint8_t*)0x7fff001fedfa = t894;
    *(uint8_t*)0x7fff001fedf9 = t895;
    *(uint64_t*)0x7fff001fedf8 = v10343;

    // 0x180675e49: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v10362;

    // 0x180675e65: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10596;

    // 0x180675f2a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10817;

    // 0x180675f3a: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10841;

    // 0x180675f43: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t896;
    *(uint8_t*)0x7fff001fedee = t897;
    *(uint8_t*)0x7fff001feded = t898;
    *(uint8_t*)0x7fff001fedec = t899;
    *(uint8_t*)0x7fff001fedeb = t900;
    *(uint8_t*)0x7fff001fedea = t901;
    *(uint8_t*)0x7fff001fede9 = t902;
    *(uint64_t*)0x7fff001fede8 = v10854;

    // 0x180675f4f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10867;

    // 0x180675f5b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t903;
    *(uint8_t*)0x7fff001fedce = t904;
    *(uint8_t*)0x7fff001fedcd = t905;
    *(uint8_t*)0x7fff001fedcc = t906;
    *(uint8_t*)0x7fff001fedcb = t907;
    *(uint8_t*)0x7fff001fedca = t908;
    *(uint8_t*)0x7fff001fedc9 = t909;
    *(uint64_t*)0x7fff001fedc8 = v10880;

    // 0x180675f67: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t910;
    *(uint8_t*)0x7fff001fede6 = t911;
    *(uint8_t*)0x7fff001fede5 = t912;
    *(uint8_t*)0x7fff001fede4 = t913;
    *(uint8_t*)0x7fff001fede3 = t914;
    *(uint8_t*)0x7fff001fede2 = t915;
    *(uint8_t*)0x7fff001fede1 = t916;
    *(uint64_t*)0x7fff001fede0 = v10893;

    // 0x180675f9a: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v8706;

    // 0x180675fca: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff027 = t917;
    *(uint8_t*)0x7fff001ff026 = t918;
    *(uint8_t*)0x7fff001ff025 = t919;
    *(uint8_t*)0x7fff001ff024 = t920;
    *(uint8_t*)0x7fff001ff023 = t921;
    *(uint8_t*)0x7fff001ff022 = t922;
    *(uint8_t*)0x7fff001ff021 = t923;
    *(uint64_t*)0x7fff001ff020 = v10906;

    // 0x180675fe8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb3302f17b9ec8f75;

    // 0x1806760d3: movzx r10d, r8b
    *(bytes<0>*)<sym> = t924;
    *(bytes<0>*)<sym> = t925;

    // 0x1806760d7: and r10d, esi
    *(bytes<0>*)<sym> = t926;

    // 0x1806760de: and r8d, r10d
    *(bytes<0>*)<sym> = t927;

    // 0x1806760ef: mov qword ptr [rbx], r15
    *(uint8_t*)0x7fff001fee47 = t928;
    *(uint8_t*)0x7fff001fee46 = t929;
    *(uint8_t*)0x7fff001fee45 = t930;
    *(uint8_t*)0x7fff001fee44 = t931;
    *(uint8_t*)0x7fff001fee43 = t932;
    *(uint8_t*)0x7fff001fee42 = t933;
    *(uint8_t*)0x7fff001fee41 = t934;
    *(uint64_t*)0x7fff001fee40 = v11185;

    // 0x1806760f2: mov qword ptr [rbx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t935;
    *(uint8_t*)0x7fff001fee7e = t936;
    *(uint8_t*)0x7fff001fee7d = t937;
    *(uint8_t*)0x7fff001fee7c = t938;
    *(uint8_t*)0x7fff001fee7b = t939;
    *(uint8_t*)0x7fff001fee7a = t940;
    *(uint8_t*)0x7fff001fee79 = t941;
    *(uint64_t*)0x7fff001fee78 = v11337;

    // 0x180676104: mov qword ptr [rbx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t942;
    *(uint8_t*)0x7fff001feebe = t943;
    *(uint8_t*)0x7fff001feebd = t944;
    *(uint8_t*)0x7fff001feebc = t945;
    *(uint8_t*)0x7fff001feebb = t946;
    *(uint8_t*)0x7fff001feeba = t947;
    *(uint8_t*)0x7fff001feeb9 = t948;
    *(uint64_t*)0x7fff001feeb8 = v11383;

    // 0x180676162: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t949;
    *(uint8_t*)0x7fff001feec6 = t950;
    *(uint8_t*)0x7fff001feec5 = t951;
    *(uint8_t*)0x7fff001feec4 = t952;
    *(uint8_t*)0x7fff001feec3 = t953;
    *(uint8_t*)0x7fff001feec2 = t954;
    *(uint8_t*)0x7fff001feec1 = t955;
    *(uint64_t*)0x7fff001feec0 = v11493;

    // 0x18067617e: mov qword ptr [rbx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t956;
    *(uint8_t*)0x7fff001fef0e = t957;
    *(uint8_t*)0x7fff001fef0d = t958;
    *(uint8_t*)0x7fff001fef0c = t959;
    *(uint8_t*)0x7fff001fef0b = t960;
    *(uint8_t*)0x7fff001fef0a = t961;
    *(uint8_t*)0x7fff001fef09 = t962;
    *(uint64_t*)0x7fff001fef08 = v11528;

    // 0x1806761fe: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t963;
    *(uint8_t*)0x7fff001fefde = t964;
    *(uint8_t*)0x7fff001fefdd = t965;
    *(uint8_t*)0x7fff001fefdc = t966;
    *(uint8_t*)0x7fff001fefdb = t967;
    *(uint8_t*)0x7fff001fefda = t968;
    *(uint8_t*)0x7fff001fefd9 = t969;
    *(uint64_t*)0x7fff001fefd8 = v11672;

    // 0x18067621a: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t970;
    *(uint8_t*)0x7fff001fefe6 = t971;
    *(uint8_t*)0x7fff001fefe5 = t972;
    *(uint8_t*)0x7fff001fefe4 = t973;
    *(uint8_t*)0x7fff001fefe3 = t974;
    *(uint8_t*)0x7fff001fefe2 = t975;
    *(uint8_t*)0x7fff001fefe1 = t976;
    *(uint64_t*)0x7fff001fefe0 = v11703;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t977;
    *(uint8_t*)0x7fff001feff6 = t978;
    *(uint8_t*)0x7fff001feff5 = t979;
    *(uint8_t*)0x7fff001feff4 = t980;
    *(uint8_t*)0x7fff001feff3 = t981;
    *(uint8_t*)0x7fff001feff2 = t982;
    *(uint8_t*)0x7fff001feff1 = t983;
    *(uint64_t*)0x7fff001feff0 = v11962;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t984;
    *(uint8_t*)0x7fff001fefee = t985;
    *(uint8_t*)0x7fff001fefed = t986;
    *(uint8_t*)0x7fff001fefec = t987;
    *(uint8_t*)0x7fff001fefeb = t988;
    *(uint8_t*)0x7fff001fefea = t989;
    *(uint8_t*)0x7fff001fefe9 = t990;
    *(uint64_t*)0x7fff001fefe8 = v11966;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t991;
    *(uint8_t*)0x7fff001fefe6 = t992;
    *(uint8_t*)0x7fff001fefe5 = t993;
    *(uint8_t*)0x7fff001fefe4 = t994;
    *(uint8_t*)0x7fff001fefe3 = t995;
    *(uint8_t*)0x7fff001fefe2 = t996;
    *(uint8_t*)0x7fff001fefe1 = t997;
    *(uint64_t*)0x7fff001fefe0 = v11986;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v11976;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t998;
    *(uint8_t*)0x7fff001fefd6 = t999;
    *(uint8_t*)0x7fff001fefd5 = t1000;
    *(uint8_t*)0x7fff001fefd4 = t1001;
    *(uint8_t*)0x7fff001fefd3 = t1002;
    *(uint8_t*)0x7fff001fefd2 = t1003;
    *(uint8_t*)0x7fff001fefd1 = t1004;
    *(uint64_t*)0x7fff001fefd0 = v11982;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1005;
    *(uint8_t*)0x7fff001fefce = t1006;
    *(uint8_t*)0x7fff001fefcd = t1007;
    *(uint8_t*)0x7fff001fefcc = t1008;
    *(uint8_t*)0x7fff001fefcb = t1009;
    *(uint8_t*)0x7fff001fefca = t1010;
    *(uint8_t*)0x7fff001fefc9 = t1011;
    *(uint64_t*)0x7fff001fefc8 = v11940;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1012;
    *(uint8_t*)0x7fff001fefc6 = t1013;
    *(uint8_t*)0x7fff001fefc5 = t1014;
    *(uint8_t*)0x7fff001fefc4 = t1015;
    *(uint8_t*)0x7fff001fefc3 = t1016;
    *(uint8_t*)0x7fff001fefc2 = t1017;
    *(uint8_t*)0x7fff001fefc1 = t1018;
    *(uint64_t*)0x7fff001fefc0 = v11996;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1019;
    *(uint8_t*)0x7fff001fefbe = t1020;
    *(uint8_t*)0x7fff001fefbd = t1021;
    *(uint8_t*)0x7fff001fefbc = t1022;
    *(uint8_t*)0x7fff001fefbb = t1023;
    *(uint8_t*)0x7fff001fefba = t1024;
    *(uint8_t*)0x7fff001fefb9 = t1025;
    *(uint64_t*)0x7fff001fefb8 = v11974;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v12128;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1026;
    *(uint8_t*)0x7fff001fee4e = t1027;
    *(uint8_t*)0x7fff001fee4d = t1028;
    *(uint8_t*)0x7fff001fee4c = t1029;
    *(uint8_t*)0x7fff001fee4b = t1030;
    *(uint8_t*)0x7fff001fee4a = t1031;
    *(uint8_t*)0x7fff001fee49 = t1032;
    *(uint64_t*)0x7fff001fee48 = v12186;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v11994;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v12255;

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
    *(uint8_t*)0x7fff001fee7f = t1033;
    *(uint8_t*)0x7fff001fee7e = t1034;
    *(uint8_t*)0x7fff001fee7d = t1035;
    *(uint8_t*)0x7fff001fee7c = t1036;
    *(uint8_t*)0x7fff001fee7b = t1037;
    *(uint8_t*)0x7fff001fee7a = t1038;
    *(uint8_t*)0x7fff001fee79 = t1039;
    *(uint64_t*)0x7fff001fee78 = v12156;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12269;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1040;
    *(uint8_t*)0x7fff001fee26 = t1041;
    *(uint8_t*)0x7fff001fee25 = t1042;
    *(uint8_t*)0x7fff001fee24 = t1043;
    *(uint8_t*)0x7fff001fee23 = t1044;
    *(uint8_t*)0x7fff001fee22 = t1045;
    *(uint8_t*)0x7fff001fee21 = t1046;
    *(uint64_t*)0x7fff001fee20 = v12180;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v12380;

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
    *(uint8_t*)0x7fff001feebf = t1047;
    *(uint8_t*)0x7fff001feebe = t1048;
    *(uint8_t*)0x7fff001feebd = t1049;
    *(uint8_t*)0x7fff001feebc = t1050;
    *(uint8_t*)0x7fff001feebb = t1051;
    *(uint8_t*)0x7fff001feeba = t1052;
    *(uint8_t*)0x7fff001feeb9 = t1053;
    *(uint64_t*)0x7fff001feeb8 = v12149;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v12130;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11958;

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
    *(uint8_t*)0x7fff001feee7 = t1054;
    *(uint8_t*)0x7fff001feee6 = t1055;
    *(uint8_t*)0x7fff001feee5 = t1056;
    *(uint8_t*)0x7fff001feee4 = t1057;
    *(uint8_t*)0x7fff001feee3 = t1058;
    *(uint8_t*)0x7fff001feee2 = t1059;
    *(uint8_t*)0x7fff001feee1 = t1060;
    *(uint64_t*)0x7fff001feee0 = v12201;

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
    *(uint8_t*)0x7fff001feeff = t1061;
    *(uint8_t*)0x7fff001feefe = t1062;
    *(uint8_t*)0x7fff001feefd = t1063;
    *(uint8_t*)0x7fff001feefc = t1064;
    *(uint8_t*)0x7fff001feefb = t1065;
    *(uint8_t*)0x7fff001feefa = t1066;
    *(uint8_t*)0x7fff001feef9 = t1067;
    *(uint64_t*)0x7fff001feef8 = v12198;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v12396;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v12544;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t1068;
    *(uint8_t*)0x7fff001fef0e = t1069;
    *(uint8_t*)0x7fff001fef0d = t1070;
    *(uint8_t*)0x7fff001fef0c = t1071;
    *(uint8_t*)0x7fff001fef0b = t1072;
    *(uint8_t*)0x7fff001fef0a = t1073;
    *(uint8_t*)0x7fff001fef09 = t1074;
    *(uint64_t*)0x7fff001fef08 = v11968;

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
    *(uint8_t*)0x7fff001fef37 = t1075;
    *(uint8_t*)0x7fff001fef36 = t1076;
    *(uint8_t*)0x7fff001fef35 = t1077;
    *(uint8_t*)0x7fff001fef34 = t1078;
    *(uint8_t*)0x7fff001fef33 = t1079;
    *(uint8_t*)0x7fff001fef32 = t1080;
    *(uint8_t*)0x7fff001fef31 = t1081;
    *(uint64_t*)0x7fff001fef30 = v12393;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v12192;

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
    *(uint8_t*)0x7fff001fef67 = t1082;
    *(uint8_t*)0x7fff001fef66 = t1083;
    *(uint8_t*)0x7fff001fef65 = t1084;
    *(uint8_t*)0x7fff001fef64 = t1085;
    *(uint8_t*)0x7fff001fef63 = t1086;
    *(uint8_t*)0x7fff001fef62 = t1087;
    *(uint8_t*)0x7fff001fef61 = t1088;
    *(uint64_t*)0x7fff001fef60 = v12189;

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
    *(uint8_t*)0x7fff001fef7f = t1089;
    *(uint8_t*)0x7fff001fef7e = t1090;
    *(uint8_t*)0x7fff001fef7d = t1091;
    *(uint8_t*)0x7fff001fef7c = t1092;
    *(uint8_t*)0x7fff001fef7b = t1093;
    *(uint8_t*)0x7fff001fef7a = t1094;
    *(uint8_t*)0x7fff001fef79 = t1095;
    *(uint64_t*)0x7fff001fef78 = v12195;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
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
    *(uint64_t*)0x7fff001fefb0 = v12557;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1096;
    *(uint8_t*)0x7fff001fefbe = t1097;
    *(uint8_t*)0x7fff001fefbd = t1098;
    *(uint8_t*)0x7fff001fefbc = t1099;
    *(uint8_t*)0x7fff001fefbb = t1100;
    *(uint8_t*)0x7fff001fefba = t1101;
    *(uint8_t*)0x7fff001fefb9 = t1102;
    *(uint64_t*)0x7fff001fefb8 = v12183;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v12000;

    // 0x1803ed3ea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v12823;

    // 0x18097898d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v12856;

    // 0x18097899e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12877;

    // 0x180c0d7a1: push rbp
    *(uint8_t*)0x7fff001fee37 = t1096;
    *(uint8_t*)0x7fff001fee36 = t1097;
    *(uint8_t*)0x7fff001fee35 = t1098;
    *(uint8_t*)0x7fff001fee34 = t1099;
    *(uint8_t*)0x7fff001fee33 = t1100;
    *(uint8_t*)0x7fff001fee32 = t1101;
    *(uint8_t*)0x7fff001fee31 = t1102;
    *(uint64_t*)0x7fff001fee30 = v12183;

    // 0x180c0d7f0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x18a5589017d8a297;

    // 0x180c0d7f3: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180c0d801: cmp r14, rax
    *(bytes<0>*)<sym> = 0x18a5589017d8a298;

    // 0x180c0d819: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa170783f66ef3c4a;

    // 0x180c0d82a: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xa170783f66ef3c49;

    // 0x180c0d835: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v13042;

    // 0x180c0d854: cmp r14, r9
    *(bytes<0>*)<sym> = 0xa4fb6b5f1162b4;

    // 0x180c0d8d8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13087;

    // 0x180c0d8e9: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v13253;

    // 0x180c0d8fa: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0xe4;
    *(uint8_t*)0x7fff001fee1e = 0x24;
    *(uint8_t*)0x7fff001fee1d = 0x8;
    *(uint8_t*)0x7fff001fee1c = 0x46;
    *(uint8_t*)0x7fff001fee1b = 0xe0;
    *(uint8_t*)0x7fff001fee1a = 0xf2;
    *(uint8_t*)0x7fff001fee19 = 0x45;
    *(uint64_t*)0x7fff001fee18 = v12940;

    // 0x180c0d93a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t1103;
    *(uint8_t*)0x7fff001fee0e = t1104;
    *(uint8_t*)0x7fff001fee0d = t1105;
    *(uint8_t*)0x7fff001fee0c = t1106;
    *(uint8_t*)0x7fff001fee0b = t1107;
    *(uint8_t*)0x7fff001fee0a = t1108;
    *(uint8_t*)0x7fff001fee09 = t1109;
    *(uint64_t*)0x7fff001fee08 = v13354;

    // 0x180c0d9fd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13572;

    // 0x180c0da06: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x61;
    *(uint8_t*)0x7fff001fed2e = 0xc8;
    *(uint8_t*)0x7fff001fed2d = 0x84;
    *(uint8_t*)0x7fff001fed2c = 0xb5;
    *(uint8_t*)0x7fff001fed2b = 0x6f;
    *(uint8_t*)0x7fff001fed2a = 0x6b;
    *(uint8_t*)0x7fff001fed29 = 0xbf;
    *(uint64_t*)0x7fff001fed28 = v13596;

    // 0x180c0da61: cmp r11, rcx
    *(bytes<0>*)<sym> = t1110;

    // 0x180c0da68: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xd;
    *(uint8_t*)0x7fff001fed56 = 0x51;
    *(uint8_t*)0x7fff001fed55 = 0x7b;
    *(uint8_t*)0x7fff001fed54 = 0x11;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0x3a;
    *(uint8_t*)0x7fff001fed51 = 0x4d;
    *(uint64_t*)0x7fff001fed50 = v13722;

    // 0x180c0da74: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t1111;
    *(uint8_t*)0x7fff001fed6e = t1112;
    *(uint8_t*)0x7fff001fed6d = t1113;
    *(uint8_t*)0x7fff001fed6c = t1114;
    *(uint8_t*)0x7fff001fed6b = t1115;
    *(uint8_t*)0x7fff001fed6a = t1116;
    *(uint8_t*)0x7fff001fed69 = t1117;
    *(uint64_t*)0x7fff001fed68 = v13735;

    // 0x180c0da80: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t1118;
    *(uint8_t*)0x7fff001fed5e = t1119;
    *(uint8_t*)0x7fff001fed5d = t1120;
    *(uint8_t*)0x7fff001fed5c = t1121;
    *(uint8_t*)0x7fff001fed5b = t1122;
    *(uint8_t*)0x7fff001fed5a = t1123;
    *(uint8_t*)0x7fff001fed59 = t1124;
    *(uint64_t*)0x7fff001fed58 = v13748;

    // 0x180c0da8f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x94;
    *(uint8_t*)0x7fff001fed46 = 0xd0;
    *(uint8_t*)0x7fff001fed45 = 0x49;
    *(uint8_t*)0x7fff001fed44 = 0xbb;
    *(uint8_t*)0x7fff001fed43 = 0x13;
    *(uint8_t*)0x7fff001fed42 = 0x31;
    *(uint8_t*)0x7fff001fed41 = 0x11;
    *(uint64_t*)0x7fff001fed40 = v13761;

    // 0x180c0da9e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t1125;
    *(uint8_t*)0x7fff001fed3e = t1126;
    *(uint8_t*)0x7fff001fed3d = t1127;
    *(uint8_t*)0x7fff001fed3c = t1128;
    *(uint8_t*)0x7fff001fed3b = t1129;
    *(uint8_t*)0x7fff001fed3a = t1130;
    *(uint8_t*)0x7fff001fed39 = t1131;
    *(uint64_t*)0x7fff001fed38 = v13774;

    // 0x180c0daad: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t1132;
    *(uint8_t*)0x7fff001fed36 = t1133;
    *(uint8_t*)0x7fff001fed35 = t1134;
    *(uint8_t*)0x7fff001fed34 = t1135;
    *(uint8_t*)0x7fff001fed33 = t1136;
    *(uint8_t*)0x7fff001fed32 = t1137;
    *(uint8_t*)0x7fff001fed31 = t1138;
    *(uint64_t*)0x7fff001fed30 = v13787;

    // 0x180c0dabc: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t1139;
    *(uint8_t*)0x7fff001fedd6 = t1140;
    *(uint8_t*)0x7fff001fedd5 = t1141;
    *(uint8_t*)0x7fff001fedd4 = t1142;
    *(uint8_t*)0x7fff001fedd3 = t1143;
    *(uint8_t*)0x7fff001fedd2 = t1144;
    *(uint8_t*)0x7fff001fedd1 = t1145;
    *(uint64_t*)0x7fff001fedd0 = v13800;

    // 0x180c0dac8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13813;

    // 0x180c0dad4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t1146;
    *(uint8_t*)0x7fff001fed7e = t1147;
    *(uint8_t*)0x7fff001fed7d = t1148;
    *(uint8_t*)0x7fff001fed7c = t1149;
    *(uint8_t*)0x7fff001fed7b = t1150;
    *(uint8_t*)0x7fff001fed7a = t1151;
    *(uint8_t*)0x7fff001fed79 = t1152;
    *(uint64_t*)0x7fff001fed78 = v13826;

    // 0x180c0daed: and r14d, ebx
    *(bytes<0>*)<sym> = t1153;

    // 0x180c0db5f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xc0;
    *(uint8_t*)0x7fff001fed9e = 0xb4;
    *(uint8_t*)0x7fff001fed9d = 0xa2;
    *(uint8_t*)0x7fff001fed9c = 0x1e;
    *(uint8_t*)0x7fff001fed9b = 0xe5;
    *(uint8_t*)0x7fff001fed9a = 0x8c;
    *(uint8_t*)0x7fff001fed99 = 0x37;
    *(uint64_t*)0x7fff001fed98 = v13968;

    // 0x180c0dba5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x96;
    *(uint8_t*)0x7fff001fed86 = 0x12;
    *(uint8_t*)0x7fff001fed85 = 0x6d;
    *(uint8_t*)0x7fff001fed84 = 0x41;
    *(uint8_t*)0x7fff001fed83 = 0x13;
    *(uint8_t*)0x7fff001fed82 = 0x20;
    *(uint8_t*)0x7fff001fed81 = 0x78;
    *(uint64_t*)0x7fff001fed80 = v14050;

    // 0x180c0dbda: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13990;

    // 0x180c0dc13: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x70;
    *(uint8_t*)0x7fff001feda6 = 0x79;
    *(uint8_t*)0x7fff001feda5 = 0x4c;
    *(uint8_t*)0x7fff001feda4 = 0x9b;
    *(uint8_t*)0x7fff001feda3 = 0xcc;
    *(uint8_t*)0x7fff001feda2 = 0x32;
    *(uint8_t*)0x7fff001feda1 = 0x6b;
    *(uint64_t*)0x7fff001feda0 = v14179;

    // 0x180c0dc2c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14203;

    // 0x180c0dc66: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1154;
    *(uint8_t*)0x7fff001fedde = t1155;
    *(uint8_t*)0x7fff001feddd = t1156;
    *(uint8_t*)0x7fff001feddc = t1157;
    *(uint8_t*)0x7fff001feddb = t1158;
    *(uint8_t*)0x7fff001fedda = t1159;
    *(uint8_t*)0x7fff001fedd9 = t1160;
    *(uint64_t*)0x7fff001fedd8 = v14281;

    // 0x180c0dd28: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14507;

    // 0x180c0dd35: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x74;

    // 0x180c0dd54: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14566;

    // 0x180c0dd5f: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t1161;
    *(uint8_t*)0x7fff001fedae = t1162;
    *(uint8_t*)0x7fff001fedad = t1163;
    *(uint8_t*)0x7fff001fedac = t1164;
    *(uint8_t*)0x7fff001fedab = t1165;
    *(uint8_t*)0x7fff001fedaa = t1166;
    *(uint8_t*)0x7fff001feda9 = t1167;
    *(uint64_t*)0x7fff001feda8 = v14583;

    // 0x180c0dd74: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t1168;
    *(uint8_t*)0x7fff001fed66 = t1169;
    *(uint8_t*)0x7fff001fed65 = t1170;
    *(uint8_t*)0x7fff001fed64 = t1171;
    *(uint8_t*)0x7fff001fed63 = t1172;
    *(uint8_t*)0x7fff001fed62 = t1173;
    *(uint8_t*)0x7fff001fed61 = t1174;
    *(uint64_t*)0x7fff001fed60 = v13124;

    // 0x180c0dd8c: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v12819;

    // 0x180c0ddb6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t1175;
    *(uint8_t*)0x7fff001fedb6 = t1176;
    *(uint8_t*)0x7fff001fedb5 = t1177;
    *(uint8_t*)0x7fff001fedb4 = t1178;
    *(uint8_t*)0x7fff001fedb3 = t1179;
    *(uint8_t*)0x7fff001fedb2 = t1180;
    *(uint8_t*)0x7fff001fedb1 = t1181;
    *(uint64_t*)0x7fff001fedb0 = v14699;

    // 0x180c0dde2: movzx ecx, sil
    *(bytes<0>*)<sym> = t1182;
    *(bytes<0>*)<sym> = t1183;

    // 0x180c0dde6: and r8d, ecx
    *(bytes<0>*)<sym> = t1184;

    // 0x180c0dde9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t1185;
    *(uint8_t*)0x7fff001fed8e = t1186;
    *(uint8_t*)0x7fff001fed8d = t1187;
    *(uint8_t*)0x7fff001fed8c = t1188;
    *(uint8_t*)0x7fff001fed8b = t1189;
    *(uint8_t*)0x7fff001fed8a = t1190;
    *(uint8_t*)0x7fff001fed89 = t1191;
    *(uint64_t*)0x7fff001fed88 = v14764;

    // 0x180c0ddfd: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t1192;
    *(uint8_t*)0x7fff001fedce = t1193;
    *(uint8_t*)0x7fff001fedcd = t1194;
    *(uint8_t*)0x7fff001fedcc = t1195;
    *(uint8_t*)0x7fff001fedcb = t1196;
    *(uint8_t*)0x7fff001fedca = t1197;
    *(uint8_t*)0x7fff001fedc9 = t1198;
    *(uint64_t*)0x7fff001fedc8 = v14579;

    // 0x180c0de42: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1199;
    *(uint8_t*)0x7fff001fedc6 = t1200;
    *(uint8_t*)0x7fff001fedc5 = t1201;
    *(uint8_t*)0x7fff001fedc4 = t1202;
    *(uint8_t*)0x7fff001fedc3 = t1203;
    *(uint8_t*)0x7fff001fedc2 = t1204;
    *(uint8_t*)0x7fff001fedc1 = t1205;
    *(uint64_t*)0x7fff001fedc0 = v14883;

    // 0x180c0dee6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15072;

    // 0x180c0df2c: mov qword ptr [rcx + rbx], r11
    *(uint8_t*)0x7fff001ff027 = t1206;
    *(uint8_t*)0x7fff001ff026 = t1207;
    *(uint8_t*)0x7fff001ff025 = t1208;
    *(uint8_t*)0x7fff001ff024 = t1209;
    *(uint8_t*)0x7fff001ff023 = t1210;
    *(uint8_t*)0x7fff001ff022 = t1211;
    *(uint8_t*)0x7fff001ff021 = t1212;
    *(uint64_t*)0x7fff001ff020 = v15142;

    // 0x180c0df47: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5aab4eb49d444e85;

    // 0x180c0df8a: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0xb3;
    *(uint8_t*)0x7fff001fee0e = 0x6a;
    *(uint8_t*)0x7fff001fee0d = 0x6d;
    *(uint8_t*)0x7fff001fee0c = 0x2d;
    *(uint8_t*)0x7fff001fee0b = 0x8b;
    *(uint8_t*)0x7fff001fee0a = 0x78;
    *(uint8_t*)0x7fff001fee09 = 0xf5;
    *(uint64_t*)0x7fff001fee08 = v15256;

    // 0x180c0dfca: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15203;

    // 0x180c0dfd8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1213;
    *(uint8_t*)0x7fff001fee06 = t1214;
    *(uint8_t*)0x7fff001fee05 = t1215;
    *(uint8_t*)0x7fff001fee04 = t1216;
    *(uint8_t*)0x7fff001fee03 = t1217;
    *(uint8_t*)0x7fff001fee02 = t1218;
    *(uint8_t*)0x7fff001fee01 = t1219;
    *(uint64_t*)0x7fff001fee00 = v15377;

    // 0x180c0e040: movzx ebx, bl
    *(bytes<0>*)<sym> = t1220;
    *(bytes<0>*)<sym> = t1221;

    // 0x180c0e059: mov qword ptr [rdi], r11
    *(uint8_t*)0x7fff001fee47 = t1222;
    *(uint8_t*)0x7fff001fee46 = t1223;
    *(uint8_t*)0x7fff001fee45 = t1224;
    *(uint8_t*)0x7fff001fee44 = t1225;
    *(uint8_t*)0x7fff001fee43 = t1226;
    *(uint8_t*)0x7fff001fee42 = t1227;
    *(uint8_t*)0x7fff001fee41 = t1228;
    *(uint64_t*)0x7fff001fee40 = v15385;

    // 0x180c0e05c: mov qword ptr [rdi + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t1229;
    *(uint8_t*)0x7fff001fee7e = t1230;
    *(uint8_t*)0x7fff001fee7d = t1231;
    *(uint8_t*)0x7fff001fee7c = t1232;
    *(uint8_t*)0x7fff001fee7b = t1233;
    *(uint8_t*)0x7fff001fee7a = t1234;
    *(uint8_t*)0x7fff001fee79 = t1235;
    *(uint64_t*)0x7fff001fee78 = v15524;

    // 0x180c0e124: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t1236;
    *(uint8_t*)0x7fff001feebe = t1237;
    *(uint8_t*)0x7fff001feebd = t1238;
    *(uint8_t*)0x7fff001feebc = t1239;
    *(uint8_t*)0x7fff001feebb = t1240;
    *(uint8_t*)0x7fff001feeba = t1241;
    *(uint8_t*)0x7fff001feeb9 = t1242;
    *(uint64_t*)0x7fff001feeb8 = v15747;

    // 0x180c0e1d3: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t1243;
    *(uint8_t*)0x7fff001feec6 = t1244;
    *(uint8_t*)0x7fff001feec5 = t1245;
    *(uint8_t*)0x7fff001feec4 = t1246;
    *(uint8_t*)0x7fff001feec3 = t1247;
    *(uint8_t*)0x7fff001feec2 = t1248;
    *(uint8_t*)0x7fff001feec1 = t1249;
    *(uint64_t*)0x7fff001feec0 = v15943;

    // 0x180c0e241: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t1250;
    *(uint8_t*)0x7fff001fef0e = t1251;
    *(uint8_t*)0x7fff001fef0d = t1252;
    *(uint8_t*)0x7fff001fef0c = t1253;
    *(uint8_t*)0x7fff001fef0b = t1254;
    *(uint8_t*)0x7fff001fef0a = t1255;
    *(uint8_t*)0x7fff001fef09 = t1256;
    *(uint64_t*)0x7fff001fef08 = v16081;

    // 0x180c0e2a1: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1257;
    *(uint8_t*)0x7fff001fef66 = t1258;
    *(uint8_t*)0x7fff001fef65 = t1259;
    *(uint8_t*)0x7fff001fef64 = t1260;
    *(uint8_t*)0x7fff001fef63 = t1261;
    *(uint8_t*)0x7fff001fef62 = t1262;
    *(uint8_t*)0x7fff001fef61 = t1263;
    *(uint64_t*)0x7fff001fef60 = v16181;

    // 0x180c0e2c2: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v16212;

    // 0x180c0e30e: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v16289;

    // 0x180c0e320: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v16308;

    // 0x180c0e332: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v16321;

    // 0x180c0e348: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t1264;
    *(uint8_t*)0x7fff001feff6 = t1265;
    *(uint8_t*)0x7fff001feff5 = t1266;
    *(uint8_t*)0x7fff001feff4 = t1267;
    *(uint8_t*)0x7fff001feff3 = t1268;
    *(uint8_t*)0x7fff001feff2 = t1269;
    *(uint8_t*)0x7fff001feff1 = t1270;
    *(uint64_t*)0x7fff001feff0 = v16336;

    // 0x1803cefad: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x1803cefb2;

    // 0x1803cefba: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x1803cefbf;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t1271;
    *(uint8_t*)0x7fff001feff6 = t1272;
    *(uint8_t*)0x7fff001feff5 = t1273;
    *(uint8_t*)0x7fff001feff4 = t1274;
    *(uint8_t*)0x7fff001feff3 = t1275;
    *(uint8_t*)0x7fff001feff2 = t1276;
    *(uint8_t*)0x7fff001feff1 = t1277;
    *(uint64_t*)0x7fff001feff0 = v16505;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t1278;
    *(uint8_t*)0x7fff001fefee = t1279;
    *(uint8_t*)0x7fff001fefed = t1280;
    *(uint8_t*)0x7fff001fefec = t1281;
    *(uint8_t*)0x7fff001fefeb = t1282;
    *(uint8_t*)0x7fff001fefea = t1283;
    *(uint8_t*)0x7fff001fefe9 = t1284;
    *(uint64_t*)0x7fff001fefe8 = v16509;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t1285;
    *(uint8_t*)0x7fff001fefe6 = t1286;
    *(uint8_t*)0x7fff001fefe5 = t1287;
    *(uint8_t*)0x7fff001fefe4 = t1288;
    *(uint8_t*)0x7fff001fefe3 = t1289;
    *(uint8_t*)0x7fff001fefe2 = t1290;
    *(uint8_t*)0x7fff001fefe1 = t1291;
    *(uint64_t*)0x7fff001fefe0 = v16529;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v16519;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1292;
    *(uint8_t*)0x7fff001fefd6 = t1293;
    *(uint8_t*)0x7fff001fefd5 = t1294;
    *(uint8_t*)0x7fff001fefd4 = t1295;
    *(uint8_t*)0x7fff001fefd3 = t1296;
    *(uint8_t*)0x7fff001fefd2 = t1297;
    *(uint8_t*)0x7fff001fefd1 = t1298;
    *(uint64_t*)0x7fff001fefd0 = v16525;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1299;
    *(uint8_t*)0x7fff001fefce = t1300;
    *(uint8_t*)0x7fff001fefcd = t1301;
    *(uint8_t*)0x7fff001fefcc = t1302;
    *(uint8_t*)0x7fff001fefcb = t1303;
    *(uint8_t*)0x7fff001fefca = t1304;
    *(uint8_t*)0x7fff001fefc9 = t1305;
    *(uint64_t*)0x7fff001fefc8 = v16483;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1306;
    *(uint8_t*)0x7fff001fefc6 = t1307;
    *(uint8_t*)0x7fff001fefc5 = t1308;
    *(uint8_t*)0x7fff001fefc4 = t1309;
    *(uint8_t*)0x7fff001fefc3 = t1310;
    *(uint8_t*)0x7fff001fefc2 = t1311;
    *(uint8_t*)0x7fff001fefc1 = t1312;
    *(uint64_t*)0x7fff001fefc0 = v16539;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1313;
    *(uint8_t*)0x7fff001fefbe = t1314;
    *(uint8_t*)0x7fff001fefbd = t1315;
    *(uint8_t*)0x7fff001fefbc = t1316;
    *(uint8_t*)0x7fff001fefbb = t1317;
    *(uint8_t*)0x7fff001fefba = t1318;
    *(uint8_t*)0x7fff001fefb9 = t1319;
    *(uint64_t*)0x7fff001fefb8 = v16517;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v16671;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v16671;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t1320;
    *(uint8_t*)0x7fff001fefb6 = t1321;
    *(uint8_t*)0x7fff001fefb5 = t1322;
    *(uint8_t*)0x7fff001fefb4 = t1323;
    *(uint8_t*)0x7fff001fefb3 = t1324;
    *(uint8_t*)0x7fff001fefb2 = t1325;
    *(uint8_t*)0x7fff001fefb1 = t1326;
    *(uint64_t*)0x7fff001fefb0 = v16665;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v16770;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t1327;
    *(uint8_t*)0x7fff001fef86 = t1328;
    *(uint8_t*)0x7fff001fef85 = t1329;
    *(uint8_t*)0x7fff001fef84 = t1330;
    *(uint8_t*)0x7fff001fef83 = t1331;
    *(uint8_t*)0x7fff001fef82 = t1332;
    *(uint8_t*)0x7fff001fef81 = t1333;
    *(uint64_t*)0x7fff001fef80 = v16667;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t1334;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t1335;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t1336;
    *(uint8_t*)0x7fff001fefae = t1337;
    *(uint8_t*)0x7fff001fefad = t1338;
    *(uint8_t*)0x7fff001fefac = t1339;
    *(uint8_t*)0x7fff001fefab = t1340;
    *(uint8_t*)0x7fff001fefaa = t1341;
    *(uint8_t*)0x7fff001fefa9 = t1342;
    *(uint64_t*)0x7fff001fefa8 = v16789;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t1343;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1344;
    *(uint8_t*)0x7fff001fefa6 = t1345;
    *(uint8_t*)0x7fff001fefa5 = t1346;
    *(uint8_t*)0x7fff001fefa4 = t1347;
    *(uint8_t*)0x7fff001fefa3 = t1348;
    *(uint8_t*)0x7fff001fefa2 = t1349;
    *(uint8_t*)0x7fff001fefa1 = t1350;
    *(uint64_t*)0x7fff001fefa0 = v16511;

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
    *(uint8_t*)0x0 = t1351;
    *(uint8_t*)0x0 = t1351;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1352;
    *(uint8_t*)0x0 = t1352;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1353;
    *(uint8_t*)0x0 = t1353;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1354;
    *(uint8_t*)0x0 = t1354;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1355;
    *(uint8_t*)0x0 = t1355;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1356;
    *(uint8_t*)0x0 = t1356;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1357;
    *(uint8_t*)0x0 = t1357;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1358;
    *(uint8_t*)0x0 = t1358;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1359;
    *(uint8_t*)0x0 = t1359;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1360;
    *(uint8_t*)0x0 = t1360;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1361;
    *(uint8_t*)0x0 = t1361;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1362;
    *(uint8_t*)0x0 = t1362;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1363;
    *(uint8_t*)0x0 = t1363;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1364;
    *(uint8_t*)0x0 = t1364;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1365;
    *(uint8_t*)0x0 = t1365;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1366;
    *(uint8_t*)0x0 = t1366;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1367;
    *(uint8_t*)0x0 = t1367;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1368;
    *(uint8_t*)0x0 = t1368;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1369;
    *(uint8_t*)0x0 = t1369;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1370;
    *(uint8_t*)0x0 = t1370;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1371;
    *(uint8_t*)0x0 = t1371;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1372;
    *(uint8_t*)0x0 = t1372;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1373;
    *(uint8_t*)0x0 = t1373;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1374;
    *(uint8_t*)0x0 = t1374;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1375;
    *(uint8_t*)0x0 = t1375;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1376;
    *(uint8_t*)0x0 = t1376;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1377;
    *(uint8_t*)0x0 = t1377;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1378;
    *(uint8_t*)0x0 = t1378;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1379;
    *(uint8_t*)0x0 = t1379;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1380;
    *(uint8_t*)0x0 = t1380;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1381;
    *(uint8_t*)0x0 = t1381;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1382;
    *(uint8_t*)0x0 = t1382;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1383;
    *(uint8_t*)0x0 = t1383;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1384;
    *(uint8_t*)0x0 = t1384;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1385;
    *(uint8_t*)0x0 = t1385;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1386;
    *(uint8_t*)0x0 = t1386;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1387;
    *(uint8_t*)0x0 = t1387;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1388;
    *(uint8_t*)0x0 = t1388;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1389;
    *(uint8_t*)0x0 = t1389;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1390;
    *(uint8_t*)0x0 = t1390;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1391;
    *(uint8_t*)0x0 = t1391;
```

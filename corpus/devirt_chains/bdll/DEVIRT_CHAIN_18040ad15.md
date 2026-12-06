# Devirtualized pseudocode — chain bdll_18040ad15

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040ad15` |
| seed | `0x747dcd4fb452143c` |
| insns_emulated | `2860` |
| expected_insns | `2799` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803a77b3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2558 |
| raw mem_writes | 2645 |
| stmts after lifting | 5203 |
| constant-only writes before fold | 2904 |
| constant-only writes after fold  | 2904 |
| byte-stores coalesced | 254 |
| stmts killed by DCE | 1838 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff2a0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3258 + v3235)
    t2 = (v3309 + v3301)
    t3 = (v3301 + v2247)
    t4 = zext<?>(v5715)
    t5 = zext<?>(v5718)
    t6 = (v5726 >> 0x18)
    t7 = concat(0x0, (((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v5772)
    t9 = zext<?>(v5781)
   t10 = (v5782 << 0x18)
   t11 = (v5719 | v5792)
   t12 = (v5806 >> 0x30)
   t13 = zext<?>(v5822)
   t14 = zext<?>(v5831)
   t15 = concat(0x0, (((~(v5848) & ~(v5852)) == 1) ? 0x1 : 0x0))
   t16 = concat(0x0, ((v5868 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v5872)
   t18 = zext<?>(v5880)
   t19 = zext<?>(v5888)
   t20 = (v5889 << 0x30)
   t21 = (v5799 & v5904)
   t22 = (v5906 | v5897)
   t23 = (v4853 - v5913)
   t24 = (v6038 + v5913)
   t25 = (v6120 + v6105)
   t26 = (v6113 - v6122)
   t27 = (v6142 + v6132)
   t28 = (v6226 ^ v6228)
   t29 = (v6248 + v6230)
   t30 = (v6258 - v6130)
   t31 = (v6282 + v6274)
   t32 = (v6317 - v5913)
   t33 = (v6327 + v5913)
   t34 = (v6315 * v6352)
   t35 = (v6354 - v6331)
   t36 = (v6372 + v6228)
   t37 = (v6352 * v6228)
   t38 = (v6228 + v6419)
   t39 = (v6419 + v6389)
   t40 = (v6450 - v6331)
   t41 = (v6452 - v6366)
   t42 = (v6460 + v6468)
   t43 = (v6397 - v6331)
   t44 = (v6482 - v6366)
   t45 = (v6506 + v6498)
   t46 = (v6525 - v6331)
   t47 = (v6331 + v6366)
   t48 = (v6527 - v6366)
   t49 = (v6579 + v6587)
   t50 = (v6628 - v6624)
   t51 = (v6624 + v3281)
   t52 = (v6650 - v6642)
   t53 = (v6668 + v6660)
   t54 = (v6686 + v6678)
   t55 = (v6518 - v6721)
   t56 = (v6723 + v6587)
   t57 = (v6773 - v6771)
   t58 = (v6775 + v6764)
   t59 = (v6791 + v6783)
   t60 = (v6381 + v6230)
   t61 = (v6824 - v6423)
   t62 = (v6442 + v6468)
   t63 = (v8730 + v8748)
   t64 = (v8750 - v8721)
   t65 = (v8766 + v8758)
   t66 = (v8825 + v8748)
   t67 = (v7824 - v8881)
   t68 = (v8897 + v8889)
   t69 = (v8920 - v8881)
   t70 = (v8913 + v8922)
   t71 = (v8946 + v8938)
   t72 = (v8958 + v8922)
   t73 = (v8993 + v8985)
   t74 = (v9099 ^ v8286)
   t75 = (v9129 & v9069)
   t76 = (v9131 - v9033)
   t77 = (v9165 + v9157)
   t78 = (v9640 ^ v9636)
   t79 = (v9642 * v9636)
   t80 = (v9653 >> 0x3c)
   t81 = (v9662 >> 0x20)
   t82 = (v9664 >> (zext<64>(extract<7:0>(v9655)) & 0x3f))
   t83 = (v9671 ^ v9649)
   t84 = (v9687 ^ v9685)
   t85 = (v9689 * v9685)
   t86 = (v9700 >> 0x3c)
   t87 = (v9709 >> 0x20)
   t88 = (v9711 >> (zext<64>(extract<7:0>(v9702)) & 0x3f))
   t89 = (v9678 * v9636)
   t90 = (v9718 ^ v9696)
   t91 = (v9729 * v9685)
   t92 = (v9725 ^ v9736)
   t93 = (v9749 ^ v9747)
   t94 = (v9751 * v9747)
   t95 = (v9762 >> 0x3c)
   t96 = (v9771 >> 0x20)
   t97 = (v9773 >> (zext<64>(extract<7:0>(v9764)) & 0x3f))
   t98 = (v9787 + v9740)
   t99 = (v9780 ^ v9758)
  t100 = (v9797 * v9747)
  t101 = (v9804 ^ v9736)
  t102 = (v9815 ^ v9808)
  t103 = (v9826 ^ v9824)
  t104 = (v9828 * v9824)
  t105 = (v9839 >> 0x3c)
  t106 = (v9848 >> 0x20)
  t107 = (v9850 >> (zext<64>(extract<7:0>(v9841)) & 0x3f))
  t108 = (v9857 ^ v9835)
  t109 = (v9864 * v9824)
  t110 = (v9871 ^ v9736)
  t111 = (v9882 ^ v9875)
  t112 = (v9884 | v9817)
  t113 = concat(0x0, ((v9903 == 1) ? 0x1 : 0x0))
  t114 = (v9909 ^ v9907)
  t115 = (v9911 * v9907)
  t116 = (v9922 >> 0x3c)
  t117 = (v9931 >> 0x20)
  t118 = (v9933 >> (zext<64>(extract<7:0>(v9924)) & 0x3f))
  t119 = (v9940 ^ v9918)
  t120 = (v9947 * v9907)
  t121 = (v9954 ^ v9736)
  t122 = concat(0x0, ((v9973 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v9979)
  t124 = (v9980 * v9789)
  t125 = (v10215 - v9991)
  t126 = (v10228 + 0x4c6a0)
  t127 = (v10414 - v10421)
  t128 = (v10437 + v10429)
  t129 = (v10451 ^ v10447)
  t130 = (v10453 * v10447)
  t131 = (v10464 >> 0x3c)
  t132 = (v10473 >> 0x20)
  t133 = (v10475 >> (zext<64>(extract<7:0>(v10466)) & 0x3f))
  t134 = (v10482 ^ v10460)
  t135 = (v10501 * v10447)
  t136 = (v10514 ^ v10512)
  t137 = (v10516 * v10512)
  t138 = (v10527 >> 0x3c)
  t139 = (v10536 >> 0x20)
  t140 = (v10538 >> (zext<64>(extract<7:0>(v10529)) & 0x3f))
  t141 = (v10545 ^ v10523)
  t142 = (v10552 * v10512)
  t143 = (v10559 ^ v10508)
  t144 = (v10572 ^ v10570)
  t145 = (v10576 * v10570)
  t146 = (v10587 >> 0x3c)
  t147 = (v10596 >> 0x20)
  t148 = (v10598 >> (zext<64>(extract<7:0>(v10589)) & 0x3f))
  t149 = (v10612 ^ v10563)
  t150 = (v10605 ^ v10583)
  t151 = (v10634 * v10570)
  t152 = (v10641 ^ v10508)
  t153 = (v10654 ^ v10652)
  t154 = (v10658 * v10652)
  t155 = (v10669 >> 0x3c)
  t156 = (v10678 >> 0x20)
  t157 = (v10680 >> (zext<64>(extract<7:0>(v10671)) & 0x3f))
  t158 = (v10694 ^ v10645)
  t159 = (v10687 ^ v10665)
  t160 = (v10716 * v10652)
  t161 = (v10723 ^ v10508)
  t162 = (v10734 ^ v10727)
  t163 = (v10780 - v10493)
  t164 = (v10807 | v10621)
  t165 = (v10809 | v10743)
  t166 = concat(0x0, ((v10821 == 1) ? 0x1 : 0x0))
  t167 = (v10836 ^ v10834)
  t168 = (v10838 * v10834)
  t169 = (v10849 >> 0x3c)
  t170 = (v10858 >> 0x20)
  t171 = (v10860 >> (zext<64>(extract<7:0>(v10851)) & 0x3f))
  t172 = (v10867 ^ v10845)
  t173 = (v10874 * v10834)
  t174 = (v10881 ^ v10508)
  t175 = (v10903 - v10493)
  t176 = (v10921 + v10913)
  t177 = (v11152 - v11144)
  t178 = (v11416 - v10493)
  t179 = (v11455 + v11447)
  t180 = (v11144 + v7700)
  t181 = (v11481 + v11473)
  t182 = (v11527 >> 0x25)
  t183 = (v11637 + v11629)
  t184 = (v11629 + v11611)
  t185 = (v11647 - v11763)
  t186 = (v11763 + v11620)
  t187 = (v11783 + v11775)
  t188 = (v11844 + v11846)
  t189 = (v11848 + v11837)
  t190 = (v11864 * v11866)
  t191 = (v11874 * v11872)
  t192 = (v11846 + v11827)
  t193 = (v11880 + v11876)
  t194 = (v11908 * v11866)
  t195 = (v11876 + v11856)
  t196 = (v12011 + v12003)
  t197 = (v12042 >> 0x1b)
  t198 = (v12044 + v12003)
  t199 = (v12051 - v12021)
  t200 = (v12021 + v12061)
  t201 = zext<?>(v12227)
  t202 = (v12230 | 0x1f)
  t203 = -(v12232)
  t204 = (v12239 + v12228)
  t205 = (v12247 + 0x1f)
  t206 = (v12228 + 0x1f)
  t207 = concat(0x0, ((v12280 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v12296)
  t209 = (v12305 & v12255)
  t210 = (v12297 << 0x26)
  t211 = (v12307 - v12321)
  t212 = (v12323 + v12314)
  t213 = (v11827 + v12357)
  t214 = (v12357 + v8730)
  t215 = (v12441 + v12433)
  t216 = (v12671 + v9131)
  t217 = (v12716 - v12718)
  t218 = (v12720 - v12709)
  t219 = (v12738 + v12736)
  t220 = (v12748 | v10614)
  t221 = (v12750 | v10696)
  t222 = concat(0x0, ((v12773 == 0) ? 0x1 : 0x0))
  t223 = concat(0x0, (((v12773 == 0) ? 0x1 : 0x0) | 0x1))
  t224 = concat(0x0, ((((v12773 == 0) ? 0x1 : 0x0) | 0x1) & 0x81))
  t225 = zext<?>(v12944)
  t226 = (v12947 * v12740)
  t227 = (v12968 + v12954)
  t228 = (v13071 + v13037)
  t229 = (v13073 - v13030)
  t230 = (v13105 + v13103)
  t231 = (v13045 + v9991)
  t232 = (v13345 + v11508)
  t233 = zext<?>(v13461)
  t234 = zext<?>(v13582)
  t235 = zext<?>(v13793)
  t236 = zext<?>(v13914)
  t237 = zext<?>(v13945)
  t238 = zext<?>(v14066)
  t239 = zext<?>(v14157)
  t240 = (v14210 + v14208)
  t241 = (v14231 + v14208)
  t242 = (v14212 + 0x17fffb669)
  t243 = (v14260 + v14252)
  t244 = (v14296 ^ v14294)
  t245 = (v14300 * v14294)
  t246 = (v14311 >> 0x3c)
  t247 = (v14320 >> 0x20)
  t248 = (v14322 >> (zext<64>(extract<7:0>(v14313)) & 0x3f))
  t249 = (v14338 ^ v14336)
  t250 = (v14340 * v14336)
  t251 = (v14351 >> 0x3c)
  t252 = (v14360 >> 0x20)
  t253 = (v14362 >> (zext<64>(extract<7:0>(v14353)) & 0x3f))
  t254 = (v14329 ^ v14307)
  t255 = (v14376 * v14294)
  t256 = (v14369 ^ v14347)
  t257 = (v14387 * v14336)
  t258 = (v14383 ^ v14394)
  t259 = (v14405 + v14398)
  t260 = (v14417 ^ v14415)
  t261 = (v14419 * v14415)
  t262 = (v14430 >> 0x3c)
  t263 = (v14439 >> 0x20)
  t264 = (v14441 >> (zext<64>(extract<7:0>(v14432)) & 0x3f))
  t265 = (v14448 ^ v14426)
  t266 = (v14455 * v14415)
  t267 = (v14462 ^ v14394)
  t268 = (v14473 ^ v14466)
  t269 = (v14484 ^ v14482)
  t270 = (v14497 * v14482)
  t271 = (v14508 >> 0x3c)
  t272 = (v14517 >> 0x20)
  t273 = (v14519 >> (zext<64>(extract<7:0>(v14510)) & 0x3f))
  t274 = (v14526 ^ v14504)
  t275 = (v14533 * v14482)
  t276 = (v14540 ^ v14394)
  t277 = (v14551 ^ v14544)
  t278 = (v14553 | v14475)
  t279 = concat(0x0, ((v14572 == 1) ? 0x1 : 0x0))
  t280 = (v14578 ^ v14576)
  t281 = (v14580 * v14576)
  t282 = (v14591 >> 0x3c)
  t283 = (v14600 >> 0x20)
  t284 = (v14602 >> (zext<64>(extract<7:0>(v14593)) & 0x3f))
  t285 = (v14609 ^ v14587)
  t286 = (v14618 * v14576)
  t287 = (v14625 ^ v14394)
  t288 = concat(0x0, ((v14651 == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v14655)
  t290 = (v14656 * v14407)
  t291 = concat(0x0, (((~(v14680) & ~(v14684)) == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v14690)
  t293 = zext<?>(v14695)
  t294 = zext<?>(v14707)
  t295 = (v14728 - v14663)
  t296 = (v14730 + 0x59ce6)
  t297 = (v14780 * v14715)
  t298 = (v14908 + v14663)
  t299 = (v15136 - v15128)
  t300 = (v15146 + v15138)
  t301 = concat(0x0, (((~(v15171) & ~(v15175)) == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v15443)
  t303 = (v15478 - v15179)
  t304 = (v15480 * v15444)
  t305 = (v15849 - v15179)
  t306 = (v15856 - v15488)
  t307 = (v15883 + v15875)
  t308 = concat(0x7fff001ff0, (((~(v15912) & ~(v15916)) == 1) ? 0x1 : 0x0))
  t309 = (v15924 ^ v15922)
  t310 = (v15926 * v15922)
  t311 = (v15937 >> 0x3c)
  t312 = (v15946 >> 0x20)
  t313 = (v15948 >> (zext<64>(extract<7:0>(v15939)) & 0x3f))
  t314 = (v15955 ^ v15933)
  t315 = (v15962 * v15922)
  t316 = (v15975 ^ v15973)
  t317 = (v15977 * v15973)
  t318 = (v15988 >> 0x3c)
  t319 = (v15997 >> 0x20)
  t320 = (v15999 >> (zext<64>(extract<7:0>(v15990)) & 0x3f))
  t321 = (v16006 ^ v15984)
  t322 = (v16013 * v15973)
  t323 = (v15969 ^ v16020)
  t324 = (v16031 ^ v16024)
  t325 = (v16042 ^ v16040)
  t326 = (v16044 * v16040)
  t327 = (v16055 >> 0x3c)
  t328 = (v16064 >> 0x20)
  t329 = (v16066 >> (zext<64>(extract<7:0>(v16057)) & 0x3f))
  t330 = (v16073 ^ v16051)
  t331 = (v16080 * v16040)
  t332 = (v16087 ^ v16020)
  t333 = (v16098 ^ v16091)
  t334 = zext<?>(v16107)
  t335 = concat(extract<63:8>(v16108), (extract<7:0>(v14693) & (((~(v15912) & ~(v15916)) == 1) ? 0x1 : 0x0)))
  t336 = (v16119 + v15179)
  t337 = (v16135 - v16127)
  t338 = zext<?>(v16146)
  t339 = (v16137 * v16147)
  t340 = (v16100 | v16033)
  t341 = concat(extract<63:8>(v16033), ((v16158 == 1) ? 0x1 : 0x0))
  t342 = (v16175 ^ v16162)
  t343 = (v16177 * v16162)
  t344 = (v16188 >> 0x3c)
  t345 = (v16197 >> 0x20)
  t346 = (v16199 >> (zext<64>(extract<7:0>(v16190)) & 0x3f))
  t347 = (v16206 ^ v16184)
  t348 = (v16213 * v16162)
  t349 = concat(extract<63:8>(v16033), (((v16158 == 1) ? 0x1 : 0x0) & (((~(v15912) & ~(v15916)) == 1) ? 0x1 : 0x0)))
  t350 = (v16220 ^ v16020)
  t351 = concat(0x0, ((v16253 == 1) ? 0x1 : 0x0))
  t352 = (v16259 ^ v16257)
  t353 = (v16261 * v16257)
  t354 = (v16272 >> 0x3c)
  t355 = (v16281 >> 0x20)
  t356 = (v16283 >> (zext<64>(extract<7:0>(v16274)) & 0x3f))
  t357 = zext<?>(v16298)
  t358 = zext<?>(v16301)
  t359 = (v16290 ^ v16268)
  t360 = (v16309 * v16257)
  t361 = (v16316 ^ v16020)
  t362 = (v16327 + v16320)
  t363 = (v16320 - v15179)
  t364 = (v16348 - v15488)
  t365 = (v16364 - v16149)
  t366 = (v16380 + v16372)
  t367 = (v16127 + v16392)
  t368 = (v16405 + v16149)
  t369 = (v16421 + v16413)
  t370 = (v16382 * v16302)
  t371 = (v16423 + v16431)
  t372 = (v16534 | v16147)
  t373 = (v16536 | v16556)
  t374 = (v16558 | v16521)
  t375 = (v16565 | v16549)
  t376 = (v16581 * v16511)
  t377 = (v16667 ^ v16669)
  t378 = (v16680 + v16671)
  t379 = (v16688 + v16690)
  t380 = (v16692 * v16556)
  t381 = (v16680 - v16700)
  t382 = (v16713 + v16721)
  t383 = (v16723 + v16706)
  t384 = -(v16743)
  t385 = (v16759 * v16545)
  t386 = (v16769 + v16751)
  t387 = (v16822 ^ v16669)
  t388 = (v16824 - v16831)
  t389 = (v16841 + v16833)
  t390 = (v16843 * v16549)
  t391 = (v16855 ^ v16669)
  t392 = (v16831 + v16851)
  t393 = (v16857 - v16864)
  t394 = (v16880 + v16872)
  t395 = (v16882 * v16556)
  t396 = (v16864 + v16890)
  t397 = (v16896 - v16903)
  t398 = (v16919 + v16911)
  t399 = (v16890 + v16851)
  t400 = -(v16943)
  t401 = (v16959 * v16767)
  t402 = (v16951 + v16967)
  t403 = (v16990 ^ v16669)
  t404 = (v16509 - v16999)
  t405 = (v16992 + v17001)
  t406 = (v17017 + v17009)
  t407 = (v17019 * v16549)
  t408 = (v16671 + v17001)
  t409 = (v17033 - v17027)
  t410 = (v17041 + v17049)
  t411 = (v17001 + v16706)
  t412 = (v17051 * v16556)
  t413 = (v17059 - v17027)
  t414 = (v17071 - v17067)
  t415 = (v17079 + v17087)
  t416 = (v17067 + v17027)
  t417 = (v17119 + v17111)
  t418 = -(v17111)
  t419 = (v17129 * v16767)
  t420 = (v17137 + v17121)
  t421 = (v17160 ^ v16669)
  t422 = (v17162 - v16796)
  t423 = (v17177 + v17169)
  t424 = (v17179 * v17031)
  t425 = (v17191 ^ v16669)
  t426 = (v16796 + v17187)
  t427 = (v17193 - v17200)
  t428 = (v17216 + v17208)
  t429 = (v17218 * v16556)
  t430 = (v17200 + v17235)
  t431 = (v17228 - v17239)
  t432 = (v17255 + v17247)
  t433 = (v17235 + v17187)
  t434 = -(v17277)
  t435 = (v17293 * v16767)
  t436 = (v17285 + v17301)
  t437 = (v17337 ^ v16669)
  t438 = (v17346 + v17348)
  t439 = (v17339 - v17350)
  t440 = (v17368 + v17358)
  t441 = (v17378 + v17366)
  t442 = (v17370 * v16767)
  t443 = (v17380 + v17388)
  t444 = (v17413 * v16302)
  t445 = (v17348 + v17419)
  t446 = (v17429 + v17421)
  t447 = (v17431 + v17415)
  t448 = (v17458 * v17460)
  t449 = (v17460 * v17466)
  t450 = (v17472 + v17468)
  t451 = (v17501 + v17493)
  t452 = (v17503 * v17486)
  t453 = (v17493 - v17511)
  t454 = (v17525 + v17523)
  t455 = (v17527 * v17392)
  t456 = (v17462 + v17419)
  t457 = (v17547 + v17511)
  t458 = (v17555 + v17535)
  t459 = (v17571 + v17563)
  t460 = (v17573 + v16435)
  t461 = extract<63:56>(v2059)
  t462 = extract<55:48>(v2059)
  t463 = extract<47:40>(v2059)
  t464 = extract<39:32>(v2059)
  t465 = extract<31:24>(v2059)
  t466 = extract<23:16>(v2059)
  t467 = extract<15:8>(v2059)
  t468 = extract<63:56>(v2050)
  t469 = extract<55:48>(v2050)
  t470 = extract<47:40>(v2050)
  t471 = extract<39:32>(v2050)
  t472 = extract<31:24>(v2050)
  t473 = extract<23:16>(v2050)
  t474 = extract<15:8>(v2050)
  t475 = extract<63:56>(v2056)
  t476 = extract<55:48>(v2056)
  t477 = extract<47:40>(v2056)
  t478 = extract<39:32>(v2056)
  t479 = extract<31:24>(v2056)
  t480 = extract<23:16>(v2056)
  t481 = extract<15:8>(v2056)
  t482 = extract<63:56>(v2048)
  t483 = extract<55:48>(v2048)
  t484 = extract<47:40>(v2048)
  t485 = extract<39:32>(v2048)
  t486 = extract<31:24>(v2048)
  t487 = extract<23:16>(v2048)
  t488 = extract<15:8>(v2048)
  t489 = extract<63:56>(v2049)
  t490 = extract<55:48>(v2049)
  t491 = extract<47:40>(v2049)
  t492 = extract<39:32>(v2049)
  t493 = extract<31:24>(v2049)
  t494 = extract<23:16>(v2049)
  t495 = extract<15:8>(v2049)
  t496 = extract<63:56>(v2055)
  t497 = extract<55:48>(v2055)
  t498 = extract<47:40>(v2055)
  t499 = extract<39:32>(v2055)
  t500 = extract<31:24>(v2055)
  t501 = extract<23:16>(v2055)
  t502 = extract<15:8>(v2055)
  t503 = extract<63:56>(v2054)
  t504 = extract<55:48>(v2054)
  t505 = extract<47:40>(v2054)
  t506 = extract<39:32>(v2054)
  t507 = extract<31:24>(v2054)
  t508 = extract<23:16>(v2054)
  t509 = extract<15:8>(v2054)
  t510 = extract<63:56>(v2051)
  t511 = extract<55:48>(v2051)
  t512 = extract<47:40>(v2051)
  t513 = extract<39:32>(v2051)
  t514 = extract<31:24>(v2051)
  t515 = extract<23:16>(v2051)
  t516 = extract<15:8>(v2051)
  t517 = extract<63:56>(v2247)
  t518 = extract<55:48>(v2247)
  t519 = extract<47:40>(v2247)
  t520 = extract<39:32>(v2247)
  t521 = extract<31:24>(v2247)
  t522 = extract<23:16>(v2247)
  t523 = extract<15:8>(v2247)
  t524 = extract<63:56>(v2058)
  t525 = extract<55:48>(v2058)
  t526 = extract<47:40>(v2058)
  t527 = extract<39:32>(v2058)
  t528 = extract<31:24>(v2058)
  t529 = extract<23:16>(v2058)
  t530 = extract<15:8>(v2058)
  t531 = extract<63:56>(v2053)
  t532 = extract<55:48>(v2053)
  t533 = extract<47:40>(v2053)
  t534 = extract<39:32>(v2053)
  t535 = extract<31:24>(v2053)
  t536 = extract<23:16>(v2053)
  t537 = extract<15:8>(v2053)
  t538 = extract<63:56>(v2057)
  t539 = extract<55:48>(v2057)
  t540 = extract<47:40>(v2057)
  t541 = extract<39:32>(v2057)
  t542 = extract<31:24>(v2057)
  t543 = extract<23:16>(v2057)
  t544 = extract<15:8>(v2057)
  t545 = extract<63:56>(v3260)
  t546 = extract<55:48>(v3260)
  t547 = extract<47:40>(v3260)
  t548 = extract<39:32>(v3260)
  t549 = extract<31:24>(v3260)
  t550 = extract<23:16>(v3260)
  t551 = extract<15:8>(v3260)
  t552 = extract<63:56>(v3311)
  t553 = extract<55:48>(v3311)
  t554 = extract<47:40>(v3311)
  t555 = extract<39:32>(v3311)
  t556 = extract<31:24>(v3311)
  t557 = extract<23:16>(v3311)
  t558 = extract<15:8>(v3311)
  t559 = extract<63:56>(v3330)
  t560 = extract<55:48>(v3330)
  t561 = extract<47:40>(v3330)
  t562 = extract<39:32>(v3330)
  t563 = extract<31:24>(v3330)
  t564 = extract<23:16>(v3330)
  t565 = extract<15:8>(v3330)
  t566 = extract<63:56>(v4868)
  t567 = extract<55:48>(v4868)
  t568 = extract<47:40>(v4868)
  t569 = extract<39:32>(v4868)
  t570 = extract<31:24>(v4868)
  t571 = extract<23:16>(v4868)
  t572 = extract<15:8>(v4868)
  t573 = extract<63:56>(v4883)
  t574 = extract<55:48>(v4883)
  t575 = extract<47:40>(v4883)
  t576 = extract<39:32>(v4883)
  t577 = extract<31:24>(v4883)
  t578 = extract<23:16>(v4883)
  t579 = extract<15:8>(v4883)
  t580 = extract<63:56>(v4896)
  t581 = extract<55:48>(v4896)
  t582 = extract<47:40>(v4896)
  t583 = extract<39:32>(v4896)
  t584 = extract<31:24>(v4896)
  t585 = extract<23:16>(v4896)
  t586 = extract<15:8>(v4896)
  t587 = extract<63:56>(v4909)
  t588 = extract<55:48>(v4909)
  t589 = extract<47:40>(v4909)
  t590 = extract<39:32>(v4909)
  t591 = extract<31:24>(v4909)
  t592 = extract<23:16>(v4909)
  t593 = extract<15:8>(v4909)
  t594 = extract<63:56>(v4922)
  t595 = extract<55:48>(v4922)
  t596 = extract<47:40>(v4922)
  t597 = extract<39:32>(v4922)
  t598 = extract<31:24>(v4922)
  t599 = extract<23:16>(v4922)
  t600 = extract<15:8>(v4922)
  t601 = extract<63:56>(v4881)
  t602 = extract<55:48>(v4881)
  t603 = extract<47:40>(v4881)
  t604 = extract<39:32>(v4881)
  t605 = extract<31:24>(v4881)
  t606 = extract<23:16>(v4881)
  t607 = extract<15:8>(v4881)
  t608 = extract<31:0>((v5713 + v5694))
  t609 = (v5715 & 0xffffff)
  t610 = (0x4acc05 - v5718)
  t611 = (extract<31:0>(v5730) + extract<31:0>(v5770))
  t612 = (0xff9e27f5 + v5772)
  t613 = (0x37ff + extract<31:0>(v5808))
  t614 = (v5781 & 0xffffff)
  t615 = (0x9e27f5 - v5831)
  t616 = (v5772 & 0xffffff)
  t617 = (extract<31:0>(v5870) & extract<31:0>(v5770))
  t618 = (v5872 | extract<31:0>(v5854))
  t619 = (v5880 + v5822)
  t620 = extract<63:56>(v6055)
  t621 = extract<55:48>(v6055)
  t622 = extract<47:40>(v6055)
  t623 = extract<39:32>(v6055)
  t624 = extract<31:24>(v6055)
  t625 = extract<23:16>(v6055)
  t626 = extract<15:8>(v6055)
  t627 = extract<63:56>(v6230)
  t628 = extract<55:48>(v6230)
  t629 = extract<47:40>(v6230)
  t630 = extract<39:32>(v6230)
  t631 = extract<31:24>(v6230)
  t632 = extract<23:16>(v6230)
  t633 = extract<15:8>(v6230)
  t634 = extract<63:56>(v6296)
  t635 = extract<55:48>(v6296)
  t636 = extract<47:40>(v6296)
  t637 = extract<39:32>(v6296)
  t638 = extract<31:24>(v6296)
  t639 = extract<23:16>(v6296)
  t640 = extract<15:8>(v6296)
  t641 = extract<63:56>(v6423)
  t642 = extract<55:48>(v6423)
  t643 = extract<47:40>(v6423)
  t644 = extract<39:32>(v6423)
  t645 = extract<31:24>(v6423)
  t646 = extract<23:16>(v6423)
  t647 = extract<15:8>(v6423)
  t648 = extract<63:56>(v6603)
  t649 = extract<55:48>(v6603)
  t650 = extract<47:40>(v6603)
  t651 = extract<39:32>(v6603)
  t652 = extract<31:24>(v6603)
  t653 = extract<23:16>(v6603)
  t654 = extract<15:8>(v6603)
  t655 = extract<63:56>(v6700)
  t656 = extract<55:48>(v6700)
  t657 = extract<47:40>(v6700)
  t658 = extract<39:32>(v6700)
  t659 = extract<31:24>(v6700)
  t660 = extract<23:16>(v6700)
  t661 = extract<15:8>(v6700)
  t662 = extract<63:56>(v6743)
  t663 = extract<55:48>(v6743)
  t664 = extract<47:40>(v6743)
  t665 = extract<39:32>(v6743)
  t666 = extract<31:24>(v6743)
  t667 = extract<23:16>(v6743)
  t668 = extract<15:8>(v6743)
  t669 = extract<63:56>(v6805)
  t670 = extract<55:48>(v6805)
  t671 = extract<47:40>(v6805)
  t672 = extract<39:32>(v6805)
  t673 = extract<31:24>(v6805)
  t674 = extract<23:16>(v6805)
  t675 = extract<15:8>(v6805)
  t676 = extract<63:56>(v6852)
  t677 = extract<55:48>(v6852)
  t678 = extract<47:40>(v6852)
  t679 = extract<39:32>(v6852)
  t680 = extract<31:24>(v6852)
  t681 = extract<23:16>(v6852)
  t682 = extract<15:8>(v6852)
  t683 = extract<63:56>(v7662)
  t684 = extract<55:48>(v7662)
  t685 = extract<47:40>(v7662)
  t686 = extract<39:32>(v7662)
  t687 = extract<31:24>(v7662)
  t688 = extract<23:16>(v7662)
  t689 = extract<15:8>(v7662)
  t690 = extract<63:56>(v7713)
  t691 = extract<55:48>(v7713)
  t692 = extract<47:40>(v7713)
  t693 = extract<39:32>(v7713)
  t694 = extract<31:24>(v7713)
  t695 = extract<23:16>(v7713)
  t696 = extract<15:8>(v7713)
  t697 = extract<63:56>(v7880)
  t698 = extract<55:48>(v7880)
  t699 = extract<47:40>(v7880)
  t700 = extract<39:32>(v7880)
  t701 = extract<31:24>(v7880)
  t702 = extract<23:16>(v7880)
  t703 = extract<15:8>(v7880)
  t704 = extract<63:56>(v7906)
  t705 = extract<55:48>(v7906)
  t706 = extract<47:40>(v7906)
  t707 = extract<39:32>(v7906)
  t708 = extract<31:24>(v7906)
  t709 = extract<23:16>(v7906)
  t710 = extract<15:8>(v7906)
  t711 = extract<63:56>(v7919)
  t712 = extract<55:48>(v7919)
  t713 = extract<47:40>(v7919)
  t714 = extract<39:32>(v7919)
  t715 = extract<31:24>(v7919)
  t716 = extract<23:16>(v7919)
  t717 = extract<15:8>(v7919)
  t718 = extract<63:56>(v7932)
  t719 = extract<55:48>(v7932)
  t720 = extract<47:40>(v7932)
  t721 = extract<39:32>(v7932)
  t722 = extract<31:24>(v7932)
  t723 = extract<23:16>(v7932)
  t724 = extract<15:8>(v7932)
  t725 = extract<63:56>(v7945)
  t726 = extract<55:48>(v7945)
  t727 = extract<47:40>(v7945)
  t728 = extract<39:32>(v7945)
  t729 = extract<31:24>(v7945)
  t730 = extract<23:16>(v7945)
  t731 = extract<15:8>(v7945)
  t732 = extract<63:56>(v7958)
  t733 = extract<55:48>(v7958)
  t734 = extract<47:40>(v7958)
  t735 = extract<39:32>(v7958)
  t736 = extract<31:24>(v7958)
  t737 = extract<23:16>(v7958)
  t738 = extract<15:8>(v7958)
  t739 = extract<63:56>(v7971)
  t740 = extract<55:48>(v7971)
  t741 = extract<47:40>(v7971)
  t742 = extract<39:32>(v7971)
  t743 = extract<31:24>(v7971)
  t744 = extract<23:16>(v7971)
  t745 = extract<15:8>(v7971)
  t746 = extract<63:56>(v8012)
  t747 = extract<55:48>(v8012)
  t748 = extract<47:40>(v8012)
  t749 = extract<39:32>(v8012)
  t750 = extract<31:24>(v8012)
  t751 = extract<23:16>(v8012)
  t752 = extract<15:8>(v8012)
  t753 = extract<63:56>(v7997)
  t754 = extract<55:48>(v7997)
  t755 = extract<47:40>(v7997)
  t756 = extract<39:32>(v7997)
  t757 = extract<31:24>(v7997)
  t758 = extract<23:16>(v7997)
  t759 = extract<15:8>(v7997)
  t760 = extract<63:56>(v8350)
  t761 = extract<55:48>(v8350)
  t762 = extract<47:40>(v8350)
  t763 = extract<39:32>(v8350)
  t764 = extract<31:24>(v8350)
  t765 = extract<23:16>(v8350)
  t766 = extract<15:8>(v8350)
  t767 = extract<63:56>(v9111)
  t768 = extract<55:48>(v9111)
  t769 = extract<47:40>(v9111)
  t770 = extract<39:32>(v9111)
  t771 = extract<31:24>(v9111)
  t772 = extract<23:16>(v9111)
  t773 = extract<15:8>(v9111)
  t774 = extract<63:56>(v9131)
  t775 = extract<55:48>(v9131)
  t776 = extract<47:40>(v9131)
  t777 = extract<39:32>(v9131)
  t778 = extract<31:24>(v9131)
  t779 = extract<23:16>(v9131)
  t780 = extract<15:8>(v9131)
  t781 = (v9958 - v9965)
  t782 = (extract<31:0>(v9977) & extract<31:0>(v9905))
  t783 = extract<63:56>(v9991)
  t784 = extract<55:48>(v9991)
  t785 = extract<47:40>(v9991)
  t786 = extract<39:32>(v9991)
  t787 = extract<31:24>(v9991)
  t788 = extract<23:16>(v9991)
  t789 = extract<15:8>(v9991)
  t790 = extract<63:56>(v10614)
  t791 = extract<55:48>(v10614)
  t792 = extract<47:40>(v10614)
  t793 = extract<39:32>(v10614)
  t794 = extract<31:24>(v10614)
  t795 = extract<23:16>(v10614)
  t796 = extract<15:8>(v10614)
  t797 = extract<63:56>(v10696)
  t798 = extract<55:48>(v10696)
  t799 = extract<47:40>(v10696)
  t800 = extract<39:32>(v10696)
  t801 = extract<31:24>(v10696)
  t802 = extract<23:16>(v10696)
  t803 = extract<15:8>(v10696)
  t804 = extract<63:56>(v10736)
  t805 = extract<55:48>(v10736)
  t806 = extract<47:40>(v10736)
  t807 = extract<39:32>(v10736)
  t808 = extract<31:24>(v10736)
  t809 = extract<23:16>(v10736)
  t810 = extract<15:8>(v10736)
  t811 = extract<63:56>(v10885)
  t812 = extract<55:48>(v10885)
  t813 = extract<47:40>(v10885)
  t814 = extract<39:32>(v10885)
  t815 = extract<31:24>(v10885)
  t816 = extract<23:16>(v10885)
  t817 = extract<15:8>(v10885)
  t818 = extract<63:56>(v11508)
  t819 = extract<55:48>(v11508)
  t820 = extract<47:40>(v11508)
  t821 = extract<39:32>(v11508)
  t822 = extract<31:24>(v11508)
  t823 = extract<23:16>(v11508)
  t824 = extract<15:8>(v11508)
  t825 = extract<63:56>(v11797)
  t826 = extract<55:48>(v11797)
  t827 = extract<47:40>(v11797)
  t828 = extract<39:32>(v11797)
  t829 = extract<31:24>(v11797)
  t830 = extract<23:16>(v11797)
  t831 = extract<15:8>(v11797)
  t832 = extract<63:56>(v12089)
  t833 = extract<55:48>(v12089)
  t834 = extract<47:40>(v12089)
  t835 = extract<39:32>(v12089)
  t836 = extract<31:24>(v12089)
  t837 = extract<23:16>(v12089)
  t838 = extract<15:8>(v12089)
  t839 = extract<31:0>(v7713)
  t840 = (v12263 - 0x1f)
  t841 = (v12263 - v12255)
  t842 = (extract<31:0>(v12286) - zext<?>(v12290))
  t843 = extract<63:56>(v12783)
  t844 = extract<55:48>(v12783)
  t845 = extract<47:40>(v12783)
  t846 = extract<39:32>(v12783)
  t847 = extract<31:24>(v12783)
  t848 = extract<23:16>(v12783)
  t849 = extract<15:8>(v12783)
  t850 = extract<63:56>(v12809)
  t851 = extract<55:48>(v12809)
  t852 = extract<47:40>(v12809)
  t853 = extract<39:32>(v12809)
  t854 = extract<31:24>(v12809)
  t855 = extract<23:16>(v12809)
  t856 = extract<15:8>(v12809)
  t857 = extract<63:56>(v11974)
  t858 = extract<55:48>(v11974)
  t859 = extract<47:40>(v11974)
  t860 = extract<39:32>(v11974)
  t861 = extract<31:24>(v11974)
  t862 = extract<23:16>(v11974)
  t863 = extract<15:8>(v11974)
  t864 = extract<63:56>(v12833)
  t865 = extract<55:48>(v12833)
  t866 = extract<47:40>(v12833)
  t867 = extract<39:32>(v12833)
  t868 = extract<31:24>(v12833)
  t869 = extract<23:16>(v12833)
  t870 = extract<15:8>(v12833)
  t871 = extract<63:56>(v12343)
  t872 = extract<55:48>(v12343)
  t873 = extract<47:40>(v12343)
  t874 = extract<39:32>(v12343)
  t875 = extract<31:24>(v12343)
  t876 = extract<23:16>(v12343)
  t877 = extract<15:8>(v12343)
  t878 = ((((v12773 == 0) ? 0x1 : 0x0) | 0x1) & 0x81)
  t879 = zext<?>(v12943)
  t880 = extract<63:56>(v12976)
  t881 = extract<55:48>(v12976)
  t882 = extract<47:40>(v12976)
  t883 = extract<39:32>(v12976)
  t884 = extract<31:24>(v12976)
  t885 = extract<23:16>(v12976)
  t886 = extract<15:8>(v12976)
  t887 = extract<63:56>(v13158)
  t888 = extract<55:48>(v13158)
  t889 = extract<47:40>(v13158)
  t890 = extract<39:32>(v13158)
  t891 = extract<31:24>(v13158)
  t892 = extract<23:16>(v13158)
  t893 = extract<15:8>(v13158)
  t894 = concat(v12985, v12986, v12987, v12988, v12989, v12990, v12991, v12992, v12917, v12918, v12919, v12920, v12921, v12922, v12923, v12924)
  t895 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t896 = concat(v12871, v12872, v12873, v12874, v12875, v12876, v12877, v12878, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t897 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v12836, v12837, v12838, v12839, v12840, v12841, v12842, v12843)
  t898 = concat(v12823, v12824, v12825, v12826, v12827, v12828, v12829, v12830, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t899 = concat(v12812, v12813, v12814, v12815, v12816, v12817, v12818, v12819, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t900 = concat(v12799, v12800, v12801, v12802, v12803, v12804, v12805, v12806, v12786, v12787, v12788, v12789, v12790, v12791, v12792, v12793)
  t901 = extract<63:56>(v14212)
  t902 = extract<55:48>(v14212)
  t903 = extract<47:40>(v14212)
  t904 = extract<39:32>(v14212)
  t905 = extract<31:24>(v14212)
  t906 = extract<23:16>(v14212)
  t907 = extract<15:8>(v14212)
  t908 = extract<63:56>(v14233)
  t909 = extract<55:48>(v14233)
  t910 = extract<47:40>(v14233)
  t911 = extract<39:32>(v14233)
  t912 = extract<31:24>(v14233)
  t913 = extract<23:16>(v14233)
  t914 = extract<15:8>(v14233)
  t915 = extract<63:56>(v13371)
  t916 = extract<55:48>(v13371)
  t917 = extract<47:40>(v13371)
  t918 = extract<39:32>(v13371)
  t919 = extract<31:24>(v13371)
  t920 = extract<23:16>(v13371)
  t921 = extract<15:8>(v13371)
  t922 = extract<63:56>(v14298)
  t923 = extract<55:48>(v14298)
  t924 = extract<47:40>(v14298)
  t925 = extract<39:32>(v14298)
  t926 = extract<31:24>(v14298)
  t927 = extract<23:16>(v14298)
  t928 = extract<15:8>(v14298)
  t929 = (v14629 - v14636)
  t930 = (extract<31:0>(v14653) & extract<31:0>(v14574))
  t931 = (v14616 - v14667)
  t932 = extract<31:0>(v14676)
  t933 = (v14690 & 0xff)
  t934 = (v14695 & extract<31:0>(v14686))
  t935 = extract<63:56>(v14708)
  t936 = extract<55:48>(v14708)
  t937 = extract<47:40>(v14708)
  t938 = extract<39:32>(v14708)
  t939 = extract<31:24>(v14707)
  t940 = extract<23:16>(v14707)
  t941 = extract<15:8>(v14707)
  t942 = (v14693 - v15160)
  t943 = (v14695 & extract<31:0>(v15177))
  t944 = extract<63:56>(v15444)
  t945 = extract<55:48>(v15444)
  t946 = extract<47:40>(v15444)
  t947 = extract<39:32>(v15444)
  t948 = extract<31:24>(v15443)
  t949 = extract<23:16>(v15443)
  t950 = extract<15:8>(v15443)
  t951 = extract<63:56>(v15488)
  t952 = extract<55:48>(v15488)
  t953 = extract<47:40>(v15488)
  t954 = extract<39:32>(v15488)
  t955 = extract<31:24>(v15488)
  t956 = extract<23:16>(v15488)
  t957 = extract<15:8>(v15488)
  t958 = extract<63:56>(v14693)
  t959 = extract<55:48>(v14693)
  t960 = extract<47:40>(v14693)
  t961 = extract<39:32>(v14693)
  t962 = extract<31:24>(v14693)
  t963 = extract<23:16>(v14693)
  t964 = extract<15:8>(v14693)
  t965 = (v14693 - v15897)
  t966 = extract<31:0>(v14693)
  t967 = (extract<7:0>(v14693) & (((~(v15912) & ~(v15916)) == 1) ? 0x1 : 0x0))
  t968 = zext<?>(v16145)
  t969 = extract<63:56>(v15918)
  t970 = extract<55:48>(v15918)
  t971 = extract<47:40>(v15918)
  t972 = extract<39:32>(v15918)
  t973 = extract<31:24>(v15918)
  t974 = extract<23:16>(v15918)
  t975 = extract<15:8>(v15918)
  t976 = (v16231 - v16238)
  t977 = (((v16158 == 1) ? 0x1 : 0x0) & (((~(v15912) & ~(v15916)) == 1) ? 0x1 : 0x0))
  t978 = zext<?>(v16297)
  t979 = (extract<31:0>(v16255) & v16298)
  t980 = extract<63:56>(v16329)
  t981 = extract<55:48>(v16329)
  t982 = extract<47:40>(v16329)
  t983 = extract<39:32>(v16329)
  t984 = extract<31:24>(v16329)
  t985 = extract<23:16>(v16329)
  t986 = extract<15:8>(v16329)
  t987 = extract<63:56>(v16392)
  t988 = extract<55:48>(v16392)
  t989 = extract<47:40>(v16392)
  t990 = extract<39:32>(v16392)
  t991 = extract<31:24>(v16392)
  t992 = extract<23:16>(v16392)
  t993 = extract<15:8>(v16392)
  t994 = extract<63:56>(v16435)
  t995 = extract<55:48>(v16435)
  t996 = extract<47:40>(v16435)
  t997 = extract<39:32>(v16435)
  t998 = extract<31:24>(v16435)
  t999 = extract<23:16>(v16435)
  t1000 = extract<15:8>(v16435)
  t1001 = extract<63:56>(v16302)
  t1002 = extract<55:48>(v16302)
  t1003 = extract<47:40>(v16302)
  t1004 = extract<39:32>(v16302)
  t1005 = extract<31:24>(v16301)
  t1006 = extract<23:16>(v16301)
  t1007 = extract<15:8>(v16301)
  t1008 = extract<63:56>(v16592)
  t1009 = extract<55:48>(v16592)
  t1010 = extract<47:40>(v16592)
  t1011 = extract<39:32>(v16592)
  t1012 = extract<31:24>(v16592)
  t1013 = extract<23:16>(v16592)
  t1014 = extract<15:8>(v16592)
  t1015 = extract<63:56>(v16798)
  t1016 = extract<55:48>(v16798)
  t1017 = extract<47:40>(v16798)
  t1018 = extract<39:32>(v16798)
  t1019 = extract<31:24>(v16798)
  t1020 = extract<23:16>(v16798)
  t1021 = extract<15:8>(v16798)
  t1022 = extract<63:56>(v16773)
  t1023 = extract<55:48>(v16773)
  t1024 = extract<47:40>(v16773)
  t1025 = extract<39:32>(v16773)
  t1026 = extract<31:24>(v16773)
  t1027 = extract<23:16>(v16773)
  t1028 = extract<15:8>(v16773)
  t1029 = extract<63:56>(v16971)
  t1030 = extract<55:48>(v16971)
  t1031 = extract<47:40>(v16971)
  t1032 = extract<39:32>(v16971)
  t1033 = extract<31:24>(v16971)
  t1034 = extract<23:16>(v16971)
  t1035 = extract<15:8>(v16971)
  t1036 = extract<63:56>(v17141)
  t1037 = extract<55:48>(v17141)
  t1038 = extract<47:40>(v17141)
  t1039 = extract<39:32>(v17141)
  t1040 = extract<31:24>(v17141)
  t1041 = extract<23:16>(v17141)
  t1042 = extract<15:8>(v17141)
  t1043 = extract<63:56>(v17305)
  t1044 = extract<55:48>(v17305)
  t1045 = extract<47:40>(v17305)
  t1046 = extract<39:32>(v17305)
  t1047 = extract<31:24>(v17305)
  t1048 = extract<23:16>(v17305)
  t1049 = extract<15:8>(v17305)
  t1050 = extract<63:56>(v17324)
  t1051 = extract<55:48>(v17324)
  t1052 = extract<47:40>(v17324)
  t1053 = extract<39:32>(v17324)
  t1054 = extract<31:24>(v17324)
  t1055 = extract<23:16>(v17324)
  t1056 = extract<15:8>(v17324)
  t1057 = extract<63:56>(v17394)
  t1058 = extract<55:48>(v17394)
  t1059 = extract<47:40>(v17394)
  t1060 = extract<39:32>(v17394)
  t1061 = extract<31:24>(v17394)
  t1062 = extract<23:16>(v17394)
  t1063 = extract<15:8>(v17394)
  t1064 = extract<63:56>(v17439)
  t1065 = extract<55:48>(v17439)
  t1066 = extract<47:40>(v17439)
  t1067 = extract<39:32>(v17439)
  t1068 = extract<31:24>(v17439)
  t1069 = extract<23:16>(v17439)
  t1070 = extract<15:8>(v17439)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bd36be: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b68fa8: mov rbp, rsp
    rbp = v2809;

    // 0x180b68fb2: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180b68fba: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x180b68fc2: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x180b68fdd: mov r10, rsi
    r10 = v2854;

    // 0x180b69012: mov r8, rax
    r8 = v2833;

    // 0x180b6901c: mov rcx, r8
    rcx = v2909;

    // 0x180b69023: mov rsi, r8
    rsi = v2909;

    // 0x180b69049: mov rdi, rax
    rdi = v2833;

    // 0x180b69053: mov rcx, rdi
    rcx = v2983;

    // 0x180b6905a: mov r8, rdi
    r8 = v2983;

    // 0x180b6906e: mov r10, r8
    r10 = v3023;

    // 0x180b69085: mov rdi, rax
    rdi = v2833;

    // 0x180b6908f: mov rcx, rdi
    rcx = v3045;

    // 0x180b69096: mov rdx, rdi
    rdx = v3045;

    // 0x180b690a3: mov rbx, r10
    rbx = v3030;

    // 0x180b690ad: mov r11, r8
    r11 = v3074;

    // 0x180b690c5: mov rdi, rax
    rdi = v2833;

    // 0x180b690cf: mov rcx, rdi
    rcx = v3129;

    // 0x180b690d6: mov r8, rdi
    r8 = v3129;

    // 0x180b69101: mov r8, rax
    r8 = v2833;

    // 0x180b6910b: mov rcx, r8
    rcx = v3197;

    // 0x180b69112: mov r10, r8
    r10 = v3197;

    // 0x180b69137: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x180b6913c: add rdi, rcx
    rdi = t1;

    // 0x180b69164: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180b6916c: add rdi, rcx
    rdi = t2;

    // 0x180b69176: add rcx, qword ptr [r12 + 0xf0]
    rcx = t3;

    // 0x180b691a8: mov r10, rax
    r10 = v2833;

    // 0x180b691b2: mov rcx, r10
    rcx = v3396;

    // 0x180b691b9: mov r11, r10
    r11 = v3396;

    // 0x180b691fe: mov rcx, rax
    rcx = v3497;

    // 0x180b69205: mov r10, rax
    r10 = v3497;

    // 0x180b69239: mov rbx, rax
    rbx = v3578;

    // 0x180b69243: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x180b69255: mov rdi, rax
    rdi = v3598;

    // 0x180b69258: mov r14, rax
    r14 = v3598;

    // 0x180b69262: mov rcx, rdi
    rcx = v3613;

    // 0x180b69269: mov rax, rdi
    rax = v3613;

    // 0x180b6927d: mov r10, r14
    r10 = v3604;

    // 0x180b69287: mov rcx, r10
    rcx = v3653;

    // 0x180b6928e: mov r11, r10
    r11 = v3653;

    // 0x180b692c0: mov r8, r14
    r8 = v3604;

    // 0x180b692ca: mov rcx, r8
    rcx = v3731;

    // 0x180b692d1: mov r10, r8
    r10 = v3731;

    // 0x180b69308: mov r8, r14
    r8 = v3604;

    // 0x180b69319: mov rcx, r8
    rcx = v3829;

    // 0x180b69320: mov r10, r8
    r10 = v3829;

    // 0x180b69347: mov r11, rdi
    r11 = v3893;

    // 0x180b69354: mov r8, r14
    r8 = v3604;

    // 0x180b6935e: mov rcx, r8
    rcx = v3908;

    // 0x180b69365: mov r10, r8
    r10 = v3908;

    // 0x180b69387: mov rax, r10
    rax = v3966;

    // 0x180b6938a: sub rax, rsi
    rax = v3984;

    // 0x180b693b0: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180b693c2: mov r10, r14
    r10 = v4027;

    // 0x180b693c5: xor r10, rdi
    r10 = v4029;

    // 0x180b693cc: mov rcx, r10
    rcx = v4040;

    // 0x180b693d3: mov rdx, r10
    rdx = v4040;

    // 0x180b693dd: add r8, rsi
    r8 = v3787;

    // 0x180b693f1: mov r10, r14
    r10 = v4027;

    // 0x180b693f4: xor r10, rdi
    r10 = v4088;

    // 0x180b693fb: mov rcx, r10
    rcx = v4099;

    // 0x180b69402: mov rsi, r10
    rsi = v4099;

    // 0x180b6942d: mov r10, r14
    r10 = v4027;

    // 0x180b69430: xor r10, rdx
    r10 = v4155;

    // 0x180b69437: mov rcx, r10
    rcx = v4166;

    // 0x180b6943e: mov r11, r10
    r11 = v4166;

    // 0x180b69475: sub r10, r8
    r10 = v4242;

    // 0x180b69478: imul r10, rdx
    r10 = v4244;

    // 0x180b6947c: mov rbx, r10
    rbx = v4252;

    // 0x180b6948f: mov r10, r14
    r10 = v4027;

    // 0x180b69492: xor r10, rdi
    r10 = v4267;

    // 0x180b69499: mov rcx, r10
    rcx = v4278;

    // 0x180b694a0: mov r11, r10
    r11 = v4278;

    // 0x180b694d0: mov rdi, rcx
    rdi = v4348;

    // 0x180b694e4: mov rdx, r14
    rdx = v4027;

    // 0x180b694e7: xor rdx, rax
    rdx = v4368;

    // 0x180b694ee: mov rcx, rdx
    rcx = v4379;

    // 0x180b694f5: mov r10, rdx
    r10 = v4379;

    // 0x180b69510: mov rax, r10
    rax = v4419;

    // 0x180b69513: sub rax, r8
    rax = v4437;

    // 0x180b69519: mov rsi, rbx
    rsi = v4256;

    // 0x180b69531: mov r13, rcx
    r13 = v4478;

    // 0x180b6956a: mov r11, r14
    r11 = v4027;

    // 0x180b6956d: mov rdi, r14
    rdi = v4027;

    // 0x180b69570: xor rdi, rdx
    rdi = v4532;

    // 0x180b69577: mov rcx, rdi
    rcx = v4545;

    // 0x180b6957e: mov rax, rdi
    rax = v4545;

    // 0x180b69599: mov r10, r14
    r10 = v4027;

    // 0x180b6959c: xor r10, rdi
    r10 = v4585;

    // 0x180b695a3: mov rcx, r10
    rcx = v4596;

    // 0x180b695aa: mov rdx, r10
    rdx = v4596;

    // 0x180b695c8: mov r10, r14
    r10 = v4027;

    // 0x180b695cb: xor r10, rdi
    r10 = v4643;

    // 0x180b695d2: mov rcx, r10
    rcx = v4654;

    // 0x180b695d9: mov r14, r10
    r14 = v4654;

    // 0x180b6960d: lea rdi, [rsi + r13]
    rdi = v4455;

    // 0x180b69618: add rdi, r8
    rdi = v4728;

    // 0x180b69644: mov r14, r12
    r14 = v2673;

    // 0x180b69647: mov r12, r11
    r12 = v4534;

    // 0x180b6964a: xor r12, rsi
    r12 = v4785;

    // 0x180b69651: mov rcx, r12
    rcx = v4798;

    // 0x180b69658: mov r15, r12
    r15 = v4798;

    // 0x180b69662: mov r13, r14
    r13 = v4787;

    // 0x180b69669: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x180b69670: mov r14, qword ptr [r14 + 8]
    r14 = v2059;

    // 0x180b69674: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x180b6967f: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x180b6968a: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v2055;

    // 0x180b69691: mov r9, qword ptr [r13 + 0xb8]
    r9 = v2054;

    // 0x180b6969f: mov r9, qword ptr [r13 + 0xc8]
    r9 = v2051;

    // 0x180b696ad: mov r9, qword ptr [r13 + 0x120]
    r9 = v2058;

    // 0x180b696b8: mov r9, qword ptr [r13 + 0x178]
    r9 = v2057;

    // 0x180b696c3: mov r9, qword ptr [r13 + 0x198]
    r9 = v2729;

    // 0x180b696d8: mov r13, qword ptr [rbp - 0x18]
    r13 = v2946;

    // 0x180b69708: mov r9, rsi
    r9 = v5004;

    // 0x180b69719: mov rsi, r11
    rsi = v4534;

    // 0x180b6971c: xor rsi, rdx
    rsi = v5024;

    // 0x180b69723: mov rcx, rsi
    rcx = v5035;

    // 0x180b6972a: mov r15, rsi
    r15 = v5035;

    // 0x180b69745: mov rax, r15
    rax = v5075;

    // 0x180b69748: sub rax, r8
    rax = v5093;

    // 0x180b6974f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4478;

    // 0x180b69756: sub rax, rbx
    rax = v5103;

    // 0x180b69759: sub rax, r10
    rax = v5113;

    // 0x180b69778: add rdi, rax
    rdi = v4741;

    // 0x180b69785: mov r15, r11
    r15 = v4534;

    // 0x180b69788: xor r15, rax
    r15 = v5164;

    // 0x180b6978f: mov rcx, r15
    rcx = v5175;

    // 0x180b69796: mov r9, r15
    r9 = v5175;

    // 0x180b697be: mov r15, r11
    r15 = v4534;

    // 0x180b697c1: xor r15, rax
    r15 = v5225;

    // 0x180b697c8: mov rcx, r15
    rcx = v5236;

    // 0x180b697cf: mov rdi, r15
    rdi = v5236;

    // 0x180b697ed: mov r15, r11
    r15 = v4534;

    // 0x180b697f0: xor r15, rax
    r15 = v5283;

    // 0x180b697f7: mov rcx, r15
    rcx = v5294;

    // 0x180b697fe: mov r12, r15
    r12 = v5294;

    // 0x180b6982c: mov r9, qword ptr [rbp - 0x70]
    r9 = v2835;

    // 0x180b69830: mov r13, qword ptr [rbp - 0x20]
    r13 = v2854;

    // 0x180b69856: mov r15, r11
    r15 = v4534;

    // 0x180b69860: xor r15, r9
    r15 = v5396;

    // 0x180b69867: mov rcx, r15
    rcx = v5418;

    // 0x180b6986e: mov r12, r15
    r12 = v5418;

    // 0x180b698a3: xor r11, r15
    r11 = v5491;

    // 0x180b698aa: mov rcx, r11
    rcx = v5500;

    // 0x180b698b1: mov r12, r11
    r12 = v5500;

    // 0x180b698cb: sub r12, r8
    r12 = v5549;

    // 0x180b698d2: sub r12, rbx
    r12 = v5564;

    // 0x180b698d5: sub r12, r10
    r12 = v5572;

    // 0x180b698d8: sub r12, rsi
    r12 = v5580;

    // 0x180b698db: sub r12, rdx
    r12 = v5588;

    // 0x180b698eb: add r8, qword ptr [rbp - 0x80]
    r8 = v4840;

    // 0x180b698f6: add r8, qword ptr [rbp - 0xa0]
    r8 = v5622;

    // 0x180b698fd: add r8, rdx
    r8 = v5630;

    // 0x180b69911: mov r12, r9
    r12 = v5531;

    // 0x180b69914: add rcx, rax
    rcx = v5648;

    // 0x180b69917: mov r10, rcx
    r10 = v5662;

    // 0x180b69947: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4922;

    // 0x180b6994b: lea eax, [rsi + rcx]
    rax = t4;

    // 0x180b6994e: and eax, r11d
    rax = t5;

    // 0x180b69951: mov rdx, rsi
    rdx = v5713;

    // 0x180b69954: mov r15, rsi
    r15 = v5713;

    // 0x180b69957: shr rdx, 0x18
    rdx = t6;

    // 0x180b6995b: mov r8, rcx
    r8 = v5694;

    // 0x180b6996c: seta sil
    rsi = t7;

    // 0x180b69970: add edx, esi
    rdx = t8;

    // 0x180b69972: add r8d, edx
    r8 = t9;

    // 0x180b69975: mov ebx, r8d
    rbx = t9;

    // 0x180b69978: shl r8, 0x18
    r8 = t10;

    // 0x180b6997c: or rax, r8
    rax = t11;

    // 0x180b6997f: mov r8, r15
    r8 = v5728;

    // 0x180b69982: shr r8, 0x30
    r8 = t12;

    // 0x180b6998a: add ecx, r8d
    rcx = t13;

    // 0x180b6998d: and ebx, r11d
    rbx = t14;

    // 0x180b69995: seta r8b
    r8 = t15;

    // 0x180b699a1: sete dil
    rdi = t16;

    // 0x180b699a5: and edi, esi
    rdi = t17;

    // 0x180b699a7: or edi, r8d
    rdi = t18;

    // 0x180b699aa: add edi, ecx
    rdi = t19;

    // 0x180b699ac: shl rdi, 0x30
    rdi = t20;

    // 0x180b699ba: and rax, rcx
    rax = t21;

    // 0x180b699bd: or rax, rdi
    rax = t22;

    // 0x180b699c0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4348;

    // 0x180b699c7: or rcx, qword ptr [rbp - 0x90]
    rcx = v4224;

    // 0x180b699ce: mov r11, qword ptr [rbp - 0x60]
    r11 = v4759;

    // 0x180b699d2: mov rdx, r11
    rdx = v5929;

    // 0x180b699d5: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5370;

    // 0x180b699dc: or rdx, r13
    rdx = v5933;

    // 0x180b699df: mov r15, qword ptr [rbp - 0x18]
    r15 = v5004;

    // 0x180b699e3: or rdx, r15
    rdx = v5942;

    // 0x180b699e6: or rdx, rcx
    rdx = v5922;

    // 0x180b699e9: mov rbx, rcx
    rbx = v5922;

    // 0x180b699f0: mov rsi, r9
    rsi = v5531;

    // 0x180b699f3: mov r8, qword ptr [rbp - 0x50]
    r8 = v3372;

    // 0x180b699f7: or rsi, r8
    rsi = v5973;

    // 0x180b699fa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3561;

    // 0x180b69a04: or r8, rcx
    r8 = v5973;

    // 0x180b69a07: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3459;

    // 0x180b69a0e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3937;

    // 0x180b69a12: or rdx, rdi
    rdx = v6005;

    // 0x180b69a18: sub r14, rax
    r14 = t23;

    // 0x180b69a1b: imul r14, rdx
    r14 = v6030;

    // 0x180b69a1f: mov r9, qword ptr [rbp - 0x68]
    r9 = v4787;

    // 0x180b69a26: add r14, rax
    r14 = t24;

    // 0x180b69a2d: mov rcx, r8
    rcx = v6007;

    // 0x180b69a30: or rcx, rdi
    rcx = v6074;

    // 0x180b69a33: mov r8, rbx
    r8 = v5958;

    // 0x180b69a3d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3260;

    // 0x180b69a41: imul rdi, r8
    rdi = v6103;

    // 0x180b69a4f: mov r14, qword ptr [rbp - 0x70]
    r14 = v2835;

    // 0x180b69a56: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3074;

    // 0x180b69a5a: add rdx, rdi
    rdx = t25;

    // 0x180b69a5d: mov rbx, rdi
    rbx = v6105;

    // 0x180b69a60: sub rsi, rdx
    rsi = t26;

    // 0x180b69a63: mov r10, rdx
    r10 = v6122;

    // 0x180b69a70: add rdx, rsi
    rdx = t27;

    // 0x180b69a73: or r12, r13
    r12 = v5933;

    // 0x180b69a98: mov rsi, r15
    rsi = v5942;

    // 0x180b69a9b: or rsi, r11
    rsi = v5929;

    // 0x180b69aa2: mov r13, r11
    r13 = v5929;

    // 0x180b69aa9: mov rsi, rdi
    rsi = v6181;

    // 0x180b69aac: mov r15, qword ptr [rbp - 0x48]
    r15 = v4909;

    // 0x180b69ab0: xor rsi, r15
    rsi = t28;

    // 0x180b69ab7: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3235;

    // 0x180b69abe: add r11, rsi
    r11 = t29;

    // 0x180b69ac1: sub r11, rdx
    r11 = v6250;

    // 0x180b69ac4: sub r11, rbx
    r11 = t30;

    // 0x180b69ac7: add rdx, r10
    rdx = v6140;

    // 0x180b69ad4: add r10, rdx
    r10 = t31;

    // 0x180b69adb: add r10, r11
    r10 = v6284;

    // 0x180b69ae2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4868;

    // 0x180b69ae9: mov r11, rsi
    r11 = v6315;

    // 0x180b69aec: sub r11, rax
    r11 = t32;

    // 0x180b69aef: imul r11, rcx
    r11 = v6319;

    // 0x180b69af3: add r11, rax
    r11 = t33;

    // 0x180b69af9: mov rdi, r14
    rdi = v6111;

    // 0x180b69b0b: imul rsi, rbx
    rsi = t34;

    // 0x180b69b0f: sub rsi, r11
    rsi = t35;

    // 0x180b69b12: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6358;

    // 0x180b69b31: add r10, r15
    r10 = t36;

    // 0x180b69b34: imul rbx, r15
    rbx = t37;

    // 0x180b69b3e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5004;

    // 0x180b69b42: or rax, rcx
    rax = v6403;

    // 0x180b69b45: imul rax, rdx
    rax = v6381;

    // 0x180b69b49: add r15, rax
    r15 = t38;

    // 0x180b69b50: add rax, r10
    rax = t39;

    // 0x180b69b53: mov r15, r10
    r15 = v6389;

    // 0x180b69b56: sub r15, r11
    r15 = t40;

    // 0x180b69b59: sub r15, rsi
    r15 = t41;

    // 0x180b69b66: add r15, r10
    r15 = t42;

    // 0x180b69b6d: sub rbx, r11
    rbx = t43;

    // 0x180b69b70: sub rbx, rsi
    rbx = t44;

    // 0x180b69b73: sub rbx, r15
    rbx = v6490;

    // 0x180b69b80: add r12, rbx
    r12 = t45;

    // 0x180b69b90: mov r13, rbx
    r13 = v6518;

    // 0x180b69b93: sub r13, r11
    r13 = t46;

    // 0x180b69b96: add r11, rsi
    r11 = t47;

    // 0x180b69b99: sub r13, rsi
    r13 = t48;

    // 0x180b69b9c: add r11, r15
    r11 = v6535;

    // 0x180b69b9f: sub r13, r15
    r13 = v6543;

    // 0x180b69ba6: add r11, r12
    r11 = v6551;

    // 0x180b69ba9: sub r13, r12
    r13 = v6559;

    // 0x180b69bb6: add r13, r15
    r13 = t49;

    // 0x180b69bb9: mov r9, qword ptr [rbp - 0x28]
    r9 = v6152;

    // 0x180b69bc1: add r13, r11
    r13 = v6571;

    // 0x180b69bc4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4787;

    // 0x180b69bcc: imul r8, qword ptr [rbp - 0x118]
    r8 = v3311;

    // 0x180b69bd4: mov r12, qword ptr [rbp - 0x110]
    r12 = v3330;

    // 0x180b69bdb: sub r12, r8
    r12 = t50;

    // 0x180b69be3: add r8, qword ptr [rbp - 0x120]
    r8 = t51;

    // 0x180b69bea: mov r11, rbx
    r11 = v6518;

    // 0x180b69bed: sub r11, r8
    r11 = t52;

    // 0x180b69bf0: sub r11, r12
    r11 = v6652;

    // 0x180b69bfd: add r14, r11
    r14 = t53;

    // 0x180b69c00: add r8, r12
    r8 = v6642;

    // 0x180b69c0d: add r11, r8
    r11 = t54;

    // 0x180b69c14: add r11, r14
    r11 = v6688;

    // 0x180b69c17: mov r12, rcx
    r12 = v6611;

    // 0x180b69c21: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4883;

    // 0x180b69c28: sub rbx, r8
    rbx = t55;

    // 0x180b69c2b: add rbx, r15
    rbx = t56;

    // 0x180b69c32: add rbx, r8
    rbx = v6721;

    // 0x180b69c49: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4896;

    // 0x180b69c50: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4922;

    // 0x180b69c54: sub rbx, r11
    rbx = t57;

    // 0x180b69c57: add rbx, r8
    rbx = t58;

    // 0x180b69c64: add r8, rbx
    r8 = t59;

    // 0x180b69c6b: add r8, r11
    r8 = v6771;

    // 0x180b69c75: add rdx, qword ptr [rbp - 0x40]
    rdx = t60;

    // 0x180b69c79: sub rdx, qword ptr [rbp - 0x48]
    rdx = t61;

    // 0x180b69c7d: add rax, r10
    rax = t62;

    // 0x180b69c84: add rax, rdx
    rax = v6840;

    // 0x180b69c96: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4534;

    // 0x180b69c9d: mov rdx, rsi
    rdx = v6886;

    // 0x180b69cab: or rax, rdx
    rax = v6897;

    // 0x180b69cae: mov rdx, rsi
    rdx = v6886;

    // 0x180b69cb1: mov r11, rsi
    r11 = v6886;

    // 0x180b69cb4: mov r10, qword ptr [rbp - 0x108]
    r10 = v3604;

    // 0x180b69cbe: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6076;

    // 0x180b69cc2: imul rcx, rdx
    rcx = v6912;

    // 0x180b69cd0: imul rax, r8
    rax = v6926;

    // 0x180b69cd8: sub rax, rsi
    rax = v6928;

    // 0x180b69cdb: mov r15, qword ptr [rbp - 0x10]
    r15 = v5922;

    // 0x180b69cdf: imul rax, r15
    rax = v6934;

    // 0x180b69ce9: mov rcx, r11
    rcx = v6908;

    // 0x180b69cf0: sub rcx, rsi
    rcx = v6966;

    // 0x180b69cf6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6181;

    // 0x180b69cfa: sub rdi, rsi
    rdi = v6986;

    // 0x180b69d00: add rax, rsi
    rax = v6944;

    // 0x180b69d03: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4759;

    // 0x180b69d0b: sub rcx, rdx
    rcx = v6978;

    // 0x180b69d0e: sub rdi, rdx
    rdi = v6996;

    // 0x180b69d11: add rax, rdx
    rax = v7004;

    // 0x180b69d14: mov r13, qword ptr [rbp - 0x18]
    r13 = v5004;

    // 0x180b69d1c: sub rdi, rcx
    rdi = v7026;

    // 0x180b69d1f: add rax, rcx
    rax = v7034;

    // 0x180b69d26: add rax, rdi
    rax = v7056;

    // 0x180b69d36: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4935;

    // 0x180b69d47: mov rsi, rcx
    rsi = v7089;

    // 0x180b69d58: mov rdx, rsi
    rdx = v7128;

    // 0x180b69d62: mov rdx, rcx
    rdx = v7089;

    // 0x180b69d93: mov r14, qword ptr [rbp - 0x78]
    r14 = v3937;

    // 0x180b69d9b: mov r8, qword ptr [rbp - 0x80]
    r8 = v4840;

    // 0x180b69d9f: mov rdx, r8
    rdx = v7229;

    // 0x180b69da5: mov rsi, rdx
    rsi = v7233;

    // 0x180b69da8: sub rsi, rcx
    rsi = v7241;

    // 0x180b69dab: mov r11, rcx
    r11 = v7225;

    // 0x180b69dbb: imul rdi, qword ptr [rbp - 0x90]
    rdi = v7255;

    // 0x180b69dc3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4419;

    // 0x180b69dcd: sub rcx, r11
    rcx = v7269;

    // 0x180b69def: add rax, r11
    rax = v7208;

    // 0x180b69df2: sub rdx, r11
    rdx = v7307;

    // 0x180b69dfb: add rax, rsi
    rax = v7331;

    // 0x180b69dfe: sub rdx, rsi
    rdx = v7339;

    // 0x180b69e12: add rsi, rax
    rsi = v7347;

    // 0x180b69e2a: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4855;

    // 0x180b69e56: add rdi, rsi
    rdi = v7430;

    // 0x180b69e7a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3578;

    // 0x180b69e9d: add rdx, rdi
    rdx = v7494;

    // 0x180b69ea4: sub rdi, rdx
    rdi = v7490;

    // 0x180b69eb1: lea r8, [rdi + rsi]
    r8 = v7516;

    // 0x180b69eb5: imul r8, r15
    r8 = v7518;

    // 0x180b69ecd: sub rdi, rcx
    rdi = v7524;

    // 0x180b69ed7: sub rdi, rsi
    rdi = v7546;

    // 0x180b69eeb: add rax, r11
    rax = v7406;

    // 0x180b69eee: add rax, rdx
    rax = v7588;

    // 0x180b69ef4: add rax, rcx
    rax = v7604;

    // 0x180b69ef7: add rax, rsi
    rax = v7612;

    // 0x180b69efa: add rax, r10
    rax = v7620;

    // 0x180b69f15: pop rbp
    rbp = v2057;

    // 0x180f1d50d: mov rbp, rsp
    rbp = v7667;

    // 0x180f1d51e: mov rax, qword ptr [r12]
    rax = v5670;

    // 0x180f1d529: mov rax, qword ptr [r12 + 8]
    rax = v6055;

    // 0x180f1d535: mov r10, qword ptr [r12 + 0x198]
    r10 = v7377;

    // 0x180f1d55c: mov rdx, rcx
    rdx = v7754;

    // 0x180f1d563: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180f1d59d: mov rcx, rdx
    rcx = v7824;

    // 0x180f1d5a3: mov rdi, rcx
    rdi = v7828;

    // 0x180f1d5b9: imul r8, rax
    r8 = v7848;

    // 0x180f1d5c3: mov r8, r12
    r8 = v6708;

    // 0x180f1d5c6: mov r11, qword ptr [r12 + 0x38]
    r11 = v6296;

    // 0x180f1d5cf: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180f1d5db: mov rdi, qword ptr [r12 + 0x78]
    rdi = v6603;

    // 0x180f1d5e7: mov rdi, qword ptr [r12 + 0x80]
    rdi = v6700;

    // 0x180f1d5f3: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x180f1d602: mov r12, qword ptr [r12 + 0xb8]
    r12 = v6743;

    // 0x180f1d611: mov rdi, qword ptr [r8 + 0xc8]
    rdi = v6805;

    // 0x180f1d61f: mov r15, qword ptr [r8 + 0xf0]
    r15 = v2247;

    // 0x180f1d63b: mov r9, qword ptr [r8 + 0x120]
    r9 = v6852;

    // 0x180f1d642: mov rdi, qword ptr [r8 + 0x170]
    rdi = v7068;

    // 0x180f1d650: mov r8, qword ptr [r8 + 0x178]
    r8 = v2057;

    // 0x180f1d676: mov rdi, rcx
    rdi = v7828;

    // 0x180f1d689: imul r8, rax
    r8 = v8059;

    // 0x180f1d6ae: mov rdi, rcx
    rdi = v7828;

    // 0x180f1d6c1: imul r8, rax
    r8 = v8121;

    // 0x180f1d6e6: mov rdi, rcx
    rdi = v7828;

    // 0x180f1d6f9: imul r8, rax
    r8 = v8183;

    // 0x180f1d71e: mov rdi, rcx
    rdi = v7828;

    // 0x180f1d731: imul r8, rax
    r8 = v8245;

    // 0x180f1d749: mov r12, r9
    r12 = v7997;

    // 0x180f1d760: mov rdi, rcx
    rdi = v7828;

    // 0x180f1d773: imul r8, rax
    r8 = v8320;

    // 0x180f1d787: mov r8, qword ptr [rbp - 0x90]
    r8 = v7713;

    // 0x180f1d79f: mov rdi, rcx
    rdi = v7828;

    // 0x180f1d7b2: imul r8, rax
    r8 = v8384;

    // 0x180f1d7d7: mov rdi, rcx
    rdi = v7828;

    // 0x180f1d801: imul r8, rax
    r8 = v8446;

    // 0x180f1d816: mov rdi, rcx
    rdi = v7828;

    // 0x180f1d853: imul r8, rax
    r8 = v8519;

    // 0x180f1d86f: mov r8, rdx
    r8 = v7824;

    // 0x180f1d882: imul r9, rax
    r9 = v8608;

    // 0x180f1d8a4: mov rdi, rbx
    rdi = v7769;

    // 0x180f1d8ca: mov r14, qword ptr [rbp - 0x10]
    r14 = v7788;

    // 0x180f1d8d2: sub rsi, rax
    rsi = v8687;

    // 0x180f1d903: mov r11, qword ptr [rbp - 0x78]
    r11 = v8012;

    // 0x180f1d907: add r8, r11
    r8 = t63;

    // 0x180f1d90a: sub r8, rsi
    r8 = t64;

    // 0x180f1d917: add r9, r8
    r9 = t65;

    // 0x180f1d91a: mov r13, qword ptr [rbp - 0x18]
    r13 = v7754;

    // 0x180f1d92f: add r8, r9
    r8 = v8784;

    // 0x180f1d932: add rax, rdx
    rax = v7824;

    // 0x180f1d973: add r8, r11
    r8 = t66;

    // 0x180f1d976: sub rdx, r8
    rdx = t67;

    // 0x180f1d983: add rdi, rdx
    rdi = t68;

    // 0x180f1d997: mov r9, rbx
    r9 = v7769;

    // 0x180f1d99a: sub r9, r8
    r9 = t69;

    // 0x180f1d99d: add rdx, r9
    rdx = t70;

    // 0x180f1d9a0: sub rdx, rdi
    rdx = v8930;

    // 0x180f1d9ad: add r11, rdx
    r11 = t71;

    // 0x180f1d9bd: add rdx, r9
    rdx = t72;

    // 0x180f1d9c4: sub rdx, rdi
    rdx = v8965;

    // 0x180f1d9c7: sub rdx, r11
    rdx = v8977;

    // 0x180f1d9d4: add r9, rdx
    r9 = t73;

    // 0x180f1d9d7: add rdi, r8
    rdi = v8881;

    // 0x180f1d9da: add rdi, r11
    rdi = v9003;

    // 0x180f1d9e1: add rdi, r9
    rdi = v9011;

    // 0x180f1da3d: xor r11, r12
    r11 = t74;

    // 0x180f1da47: mov rsi, r11
    rsi = v9111;

    // 0x180f1da4a: and rsi, r9
    rsi = t75;

    // 0x180f1da54: sub rsi, rdx
    rsi = t76;

    // 0x180f1da57: sub rsi, r8
    rsi = v9149;

    // 0x180f1da64: add r9, rsi
    r9 = t77;

    // 0x180f1da67: add r8, rdx
    r8 = v9033;

    // 0x180f1da7b: add rdx, r9
    rdx = v9193;

    // 0x180f1da99: mov rdx, rcx
    rdx = v7828;

    // 0x180f1dab3: add rdi, rsi
    rdi = v9251;

    // 0x180f1dac7: mov rdx, rcx
    rdx = v7828;

    // 0x180f1dae1: add r13, rsi
    r13 = v9311;

    // 0x180f1daf1: mov rdx, rcx
    rdx = v7828;

    // 0x180f1db0b: add rdi, rsi
    rdi = v9360;

    // 0x180f1db1f: mov rdx, rcx
    rdx = v7828;

    // 0x180f1db39: add rdi, rsi
    rdi = v9420;

    // 0x180f1db4d: mov rdx, rcx
    rdx = v7828;

    // 0x180f1db67: add rdi, rsi
    rdi = v9480;

    // 0x180f1db7b: mov rdx, rcx
    rdx = v7828;

    // 0x180f1db9c: add rdi, rsi
    rdi = v9540;

    // 0x180f1dbc7: add rsi, rdx
    rsi = v9609;

    // 0x180f1dbdb: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7945;

    // 0x180f1dbe2: mov rsi, rdi
    rsi = v9638;

    // 0x180f1dbe5: xor rsi, rdx
    rsi = t78;

    // 0x180f1dbe8: imul rsi, rdx
    rsi = t79;

    // 0x180f1dbec: mov rcx, rsi
    rcx = v9649;

    // 0x180f1dbef: shr rcx, 0x3c
    rcx = t80;

    // 0x180f1dbf3: mov rbx, rsi
    rbx = v9649;

    // 0x180f1dbf6: shr rbx, 0x20
    rbx = t81;

    // 0x180f1dbfa: shr rbx, cl
    rbx = t82;

    // 0x180f1dbfd: xor rbx, rsi
    rbx = t83;

    // 0x180f1dc0a: mov r14, rdi
    r14 = v9638;

    // 0x180f1dc0d: xor r14, r9
    r14 = t84;

    // 0x180f1dc10: imul r14, r9
    r14 = t85;

    // 0x180f1dc14: mov rcx, r14
    rcx = v9696;

    // 0x180f1dc17: shr rcx, 0x3c
    rcx = t86;

    // 0x180f1dc1b: mov rsi, r14
    rsi = v9696;

    // 0x180f1dc1e: shr rsi, 0x20
    rsi = t87;

    // 0x180f1dc22: shr rsi, cl
    rsi = t88;

    // 0x180f1dc25: imul rbx, rdx
    rbx = t89;

    // 0x180f1dc29: xor rsi, r14
    rsi = t90;

    // 0x180f1dc2c: imul rsi, r9
    rsi = t91;

    // 0x180f1dc30: xor rbx, rsi
    rbx = t92;

    // 0x180f1dc3d: mov r14, rdi
    r14 = v9638;

    // 0x180f1dc40: xor r14, rdx
    r14 = t93;

    // 0x180f1dc43: imul r14, rdx
    r14 = t94;

    // 0x180f1dc47: mov rcx, r14
    rcx = v9758;

    // 0x180f1dc4a: shr rcx, 0x3c
    rcx = t95;

    // 0x180f1dc4e: mov r15, r14
    r15 = v9758;

    // 0x180f1dc51: shr r15, 0x20
    r15 = t96;

    // 0x180f1dc55: shr r15, cl
    r15 = t97;

    // 0x180f1dc62: add r9, rbx
    r9 = t98;

    // 0x180f1dc65: xor r15, r14
    r15 = t99;

    // 0x180f1dc68: imul r15, rdx
    r15 = t100;

    // 0x180f1dc6c: xor r15, rsi
    r15 = t101;

    // 0x180f1dc79: xor rbx, r15
    rbx = t102;

    // 0x180f1dc86: mov r14, rdi
    r14 = v9638;

    // 0x180f1dc89: xor r14, rdx
    r14 = t103;

    // 0x180f1dc8c: imul r14, rdx
    r14 = t104;

    // 0x180f1dc90: mov rcx, r14
    rcx = v9835;

    // 0x180f1dc93: shr rcx, 0x3c
    rcx = t105;

    // 0x180f1dc97: mov r15, r14
    r15 = v9835;

    // 0x180f1dc9a: shr r15, 0x20
    r15 = t106;

    // 0x180f1dc9e: shr r15, cl
    r15 = t107;

    // 0x180f1dca1: xor r15, r14
    r15 = t108;

    // 0x180f1dca4: imul r15, rdx
    r15 = t109;

    // 0x180f1dca8: xor r15, rsi
    r15 = t110;

    // 0x180f1dcb5: xor rcx, r15
    rcx = t111;

    // 0x180f1dcba: or rcx, rbx
    rcx = t112;

    // 0x180f1dcbd: sete dl
    rdx = t113;

    // 0x180f1dcca: mov r14, rdi
    r14 = v9638;

    // 0x180f1dccd: xor r14, rbx
    r14 = t114;

    // 0x180f1dcd0: imul r14, rbx
    r14 = t115;

    // 0x180f1dcd4: mov rcx, r14
    rcx = v9918;

    // 0x180f1dcd7: shr rcx, 0x3c
    rcx = t116;

    // 0x180f1dcdb: mov r15, r14
    r15 = v9918;

    // 0x180f1dcde: shr r15, 0x20
    r15 = t117;

    // 0x180f1dce2: shr r15, cl
    r15 = t118;

    // 0x180f1dce5: xor r15, r14
    r15 = t119;

    // 0x180f1dce8: imul r15, rbx
    r15 = t120;

    // 0x180f1dcec: xor r15, rsi
    r15 = t121;

    // 0x180f1dd01: sete cl
    rcx = t122;

    // 0x180f1dd04: and ecx, edx
    rcx = t123;

    // 0x180f1dd06: imul rcx, r9
    rcx = t124;

    // 0x180f1dd0a: mov rdi, rcx
    rdi = v9987;

    // 0x180f1dd17: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7999;

    // 0x180f1dd1e: mov rbx, r11
    rbx = v9995;

    // 0x180f1dd28: mov rcx, rbx
    rcx = v10006;

    // 0x180f1dd2f: mov r9, rbx
    r9 = v10006;

    // 0x180f1dd43: mov r15, r11
    r15 = v9995;

    // 0x180f1dd4d: mov rcx, r15
    rcx = v10046;

    // 0x180f1dd54: mov rsi, r15
    rsi = v10046;

    // 0x180f1dd5b: shr rsi, cl
    rsi = v10061;

    // 0x180f1dd86: mov rbx, r11
    rbx = v9995;

    // 0x180f1dd90: mov rcx, rbx
    rcx = v10124;

    // 0x180f1dd97: mov r14, rbx
    r14 = v10124;

    // 0x180f1ddc4: mov r12, r10
    r12 = v7726;

    // 0x180f1dddf: sub r9, rdi
    r9 = t125;

    // 0x180f1dde2: add r9, 0x4c6a0
    r9 = t126;

    // 0x180f1ddfd: mov r14, r11
    r14 = v9995;

    // 0x180f1de07: mov rcx, r14
    rcx = v10268;

    // 0x180f1de0e: mov r15, r14
    r15 = v10268;

    // 0x180f1de36: mov r8, rdx
    r8 = v10339;

    // 0x180f1de46: mov rbx, r11
    rbx = v9995;

    // 0x180f1de50: mov rcx, rbx
    rcx = v10356;

    // 0x180f1de57: mov r14, rbx
    r14 = v10356;

    // 0x180f1de72: add r9, rdi
    r9 = v9991;

    // 0x180f1de75: sub r14, r9
    r14 = t127;

    // 0x180f1de82: add r10, r14
    r10 = t128;

    // 0x180f1de8f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7919;

    // 0x180f1de93: mov rbx, rdx
    rbx = v10449;

    // 0x180f1de96: xor rbx, rax
    rbx = t129;

    // 0x180f1de99: imul rbx, rax
    rbx = t130;

    // 0x180f1de9d: mov rcx, rbx
    rcx = v10460;

    // 0x180f1dea0: shr rcx, 0x3c
    rcx = t131;

    // 0x180f1dea4: mov rsi, rbx
    rsi = v10460;

    // 0x180f1dea7: shr rsi, 0x20
    rsi = t132;

    // 0x180f1deab: shr rsi, cl
    rsi = t133;

    // 0x180f1deb2: add r10, r9
    r10 = v10421;

    // 0x180f1deb5: xor rsi, rbx
    rsi = t134;

    // 0x180f1deb8: imul rsi, rax
    rsi = t135;

    // 0x180f1dec6: mov rbx, rdx
    rbx = v10449;

    // 0x180f1dec9: xor rbx, rax
    rbx = t136;

    // 0x180f1decc: imul rbx, rax
    rbx = t137;

    // 0x180f1ded0: mov rcx, rbx
    rcx = v10523;

    // 0x180f1ded3: shr rcx, 0x3c
    rcx = t138;

    // 0x180f1ded7: mov r9, rbx
    r9 = v10523;

    // 0x180f1deda: shr r9, 0x20
    r9 = t139;

    // 0x180f1dede: shr r9, cl
    r9 = t140;

    // 0x180f1dee1: xor r9, rbx
    r9 = t141;

    // 0x180f1dee4: imul r9, rax
    r9 = t142;

    // 0x180f1dee8: xor r9, rsi
    r9 = t143;

    // 0x180f1def5: mov r14, rdx
    r14 = v10449;

    // 0x180f1def8: mov rdi, rdx
    rdi = v10449;

    // 0x180f1defb: xor r14, rbx
    r14 = t144;

    // 0x180f1defe: imul r14, rbx
    r14 = t145;

    // 0x180f1df02: mov rcx, r14
    rcx = v10583;

    // 0x180f1df05: shr rcx, 0x3c
    rcx = t146;

    // 0x180f1df09: mov rax, r14
    rax = v10583;

    // 0x180f1df0c: shr rax, 0x20
    rax = t147;

    // 0x180f1df10: shr rax, cl
    rax = t148;

    // 0x180f1df1d: xor rcx, r9
    rcx = t149;

    // 0x180f1df20: mov rdx, rcx
    rdx = v10614;

    // 0x180f1df2a: xor rax, r14
    rax = t150;

    // 0x180f1df2d: imul rax, rbx
    rax = t151;

    // 0x180f1df31: xor rax, rsi
    rax = t152;

    // 0x180f1df3e: mov rbx, rdi
    rbx = v10574;

    // 0x180f1df41: mov r15, rdi
    r15 = v10574;

    // 0x180f1df44: xor rbx, r9
    rbx = t153;

    // 0x180f1df47: imul rbx, r9
    rbx = t154;

    // 0x180f1df4b: mov rcx, rbx
    rcx = v10665;

    // 0x180f1df4e: shr rcx, 0x3c
    rcx = t155;

    // 0x180f1df52: mov r14, rbx
    r14 = v10665;

    // 0x180f1df55: shr r14, 0x20
    r14 = t156;

    // 0x180f1df59: shr r14, cl
    r14 = t157;

    // 0x180f1df66: xor rcx, rax
    rcx = t158;

    // 0x180f1df69: mov rdi, rcx
    rdi = v10696;

    // 0x180f1df73: xor r14, rbx
    r14 = t159;

    // 0x180f1df76: imul r14, r9
    r14 = t160;

    // 0x180f1df7a: xor r14, rsi
    r14 = t161;

    // 0x180f1df87: xor rax, r14
    rax = t162;

    // 0x180f1df8a: mov r9, rax
    r9 = v10736;

    // 0x180f1df94: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7788;

    // 0x180f1df9d: mov rbx, r12
    rbx = v10195;

    // 0x180f1dfae: sub r8, r10
    r8 = t163;

    // 0x180f1dfbf: mov rax, rdi
    rax = v10703;

    // 0x180f1dfc2: or rax, rdx
    rax = t164;

    // 0x180f1dfc5: or rax, r9
    rax = t165;

    // 0x180f1dfce: sete r14b
    r14 = t166;

    // 0x180f1dfdf: mov r9, r15
    r9 = v10656;

    // 0x180f1dfe2: xor r9, rax
    r9 = t167;

    // 0x180f1dfe5: imul r9, rax
    r9 = t168;

    // 0x180f1dfe9: mov rcx, r9
    rcx = v10845;

    // 0x180f1dfec: shr rcx, 0x3c
    rcx = t169;

    // 0x180f1dff0: mov rdx, r9
    rdx = v10845;

    // 0x180f1dff3: shr rdx, 0x20
    rdx = t170;

    // 0x180f1dff7: shr rdx, cl
    rdx = t171;

    // 0x180f1dffa: xor rdx, r9
    rdx = t172;

    // 0x180f1dffd: imul rdx, rax
    rdx = t173;

    // 0x180f1e001: xor rdx, rsi
    rdx = t174;

    // 0x180f1e00b: mov rax, rdx
    rax = v10885;

    // 0x180f1e00e: sub rax, r10
    rax = t175;

    // 0x180f1e011: sub rax, r8
    rax = v10905;

    // 0x180f1e01e: add rdi, rax
    rdi = t176;

    // 0x180f1e02b: mov r9, r11
    r9 = v9995;

    // 0x180f1e035: mov rcx, r9
    rcx = v10942;

    // 0x180f1e03c: mov r15, r9
    r15 = v10942;

    // 0x180f1e053: mov rax, r11
    rax = v9995;

    // 0x180f1e05d: mov rcx, rax
    rcx = v10989;

    // 0x180f1e064: mov r9, rax
    r9 = v10989;

    // 0x180f1e06b: shr r9, cl
    r9 = v11004;

    // 0x180f1e086: mov rdx, r11
    rdx = v9995;

    // 0x180f1e090: mov rcx, rdx
    rcx = v11051;

    // 0x180f1e097: mov r12, rdx
    r12 = v11051;

    // 0x180f1e0d2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7754;

    // 0x180f1e0dd: add r9, r10
    r9 = v10493;

    // 0x180f1e0ea: sub r12, r9
    r12 = t177;

    // 0x180f1e10b: mov rdx, r11
    rdx = v9995;

    // 0x180f1e115: mov rcx, rdx
    rcx = v11206;

    // 0x180f1e11c: mov rax, rdx
    rax = v11206;

    // 0x180f1e147: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9259;

    // 0x180f1e16e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9368;

    // 0x180f1e187: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9428;

    // 0x180f1e19d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9488;

    // 0x180f1e1b6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9559;

    // 0x180f1e1cf: mov rbx, rcx
    rbx = v11358;

    // 0x180f1e1e3: mov rcx, r11
    rcx = v11376;

    // 0x180f1e1ea: mov rsi, r11
    rsi = v11376;

    // 0x180f1e1fe: sub rsi, r10
    rsi = t178;

    // 0x180f1e201: sub rsi, r8
    rsi = v11423;

    // 0x180f1e204: sub rsi, rdi
    rsi = v11431;

    // 0x180f1e207: sub rsi, r12
    rsi = v11439;

    // 0x180f1e214: add rax, rsi
    rax = t179;

    // 0x180f1e217: add r9, qword ptr [rbp - 0xc0]
    r9 = t180;

    // 0x180f1e21e: add r9, r12
    r9 = v11465;

    // 0x180f1e22b: add rcx, r9
    rcx = t181;

    // 0x180f1e232: mov r15, rbx
    r15 = v11365;

    // 0x180f1e239: add rcx, rax
    rcx = v11483;

    // 0x180f1e240: mov r9, qword ptr [rbp - 0x90]
    r9 = v7713;

    // 0x180f1e247: mov rax, r9
    rax = v11527;

    // 0x180f1e24a: sub rax, r13
    rax = v11529;

    // 0x180f1e24d: or r14, qword ptr [rbp - 0x98]
    r14 = v10790;

    // 0x180f1e254: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10197;

    // 0x180f1e258: mov rbx, qword ptr [rbp - 0x70]
    rbx = v10385;

    // 0x180f1e25c: or rdi, rbx
    rdi = v11548;

    // 0x180f1e266: mov rdx, r14
    rdx = v11539;

    // 0x180f1e269: or rdx, rdi
    rdx = v11550;

    // 0x180f1e277: mov r12, qword ptr [rbp - 0x68]
    r12 = v10195;

    // 0x180f1e284: shr r9, cl
    r9 = t182;

    // 0x180f1e2a1: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7880;

    // 0x180f1e2a5: add rdi, rcx
    rdi = t183;

    // 0x180f1e2a8: add rcx, r9
    rcx = t184;

    // 0x180f1e2ab: sub r9, r13
    r9 = v11611;

    // 0x180f1e2ae: sub r9, rax
    r9 = v11655;

    // 0x180f1e2b1: or r15, qword ptr [rbp - 0x10]
    r15 = v11162;

    // 0x180f1e2b9: add r9, rax
    r9 = v11588;

    // 0x180f1e2bc: add r9, r13
    r9 = v11282;

    // 0x180f1e2ce: or rax, qword ptr [rbp - 0x58]
    rax = v8849;

    // 0x180f1e2d2: or rax, rbx
    rax = v11729;

    // 0x180f1e2d5: or rax, r14
    rax = v11736;

    // 0x180f1e2dc: mov rsi, rdi
    rsi = v11639;

    // 0x180f1e2df: imul rsi, rax
    rsi = v11761;

    // 0x180f1e2e3: sub rcx, rsi
    rcx = t185;

    // 0x180f1e2e6: add rsi, rdx
    rsi = t186;

    // 0x180f1e2f3: add rdx, rsi
    rdx = t187;

    // 0x180f1e2fa: add rdx, rcx
    rdx = v11785;

    // 0x180f1e332: mov r8, qword ptr [rbp - 0x78]
    r8 = v8012;

    // 0x180f1e336: add r11, r8
    r11 = t188;

    // 0x180f1e339: add r11, rcx
    r11 = t189;

    // 0x180f1e346: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7906;

    // 0x180f1e34d: imul rcx, rsi
    rcx = t190;

    // 0x180f1e35b: mov rdi, rsi
    rdi = v11866;

    // 0x180f1e35e: imul rdi, rdx
    rdi = t191;

    // 0x180f1e362: add r8, r9
    r8 = t192;

    // 0x180f1e365: add r8, rdi
    r8 = t193;

    // 0x180f1e36d: add rcx, r8
    rcx = v11868;

    // 0x180f1e373: imul rdx, rsi
    rdx = t194;

    // 0x180f1e377: sub rdx, r8
    rdx = v11915;

    // 0x180f1e37a: add rdi, r11
    rdi = t195;

    // 0x180f1e37d: sub rdi, r8
    rdi = v11927;

    // 0x180f1e380: or rbx, r14
    rbx = v11539;

    // 0x180f1e387: add rcx, rdx
    rcx = v11900;

    // 0x180f1e38a: sub rdi, rdx
    rdi = v11935;

    // 0x180f1e391: add rdi, rcx
    rdi = v11954;

    // 0x180f1e3a1: mov r13, qword ptr [rbp - 0x158]
    r13 = v7984;

    // 0x180f1e3b8: mov r8, qword ptr [rbp - 0x30]
    r8 = v7919;

    // 0x180f1e3bc: add r8, r10
    r8 = t196;

    // 0x180f1e3bf: imul r8, rax
    r8 = v12013;

    // 0x180f1e3cc: mov r14, qword ptr [rbp - 0x130]
    r14 = v9111;

    // 0x180f1e3d3: shr r14, cl
    r14 = t197;

    // 0x180f1e3d6: add r14, r10
    r14 = t198;

    // 0x180f1e3e6: sub r14, r8
    r14 = t199;

    // 0x180f1e3ed: add r8, rax
    r8 = t200;

    // 0x180f1e3f0: add r8, r14
    r8 = v12081;

    // 0x180f1e3f7: mov rdx, qword ptr [rbp - 0x168]
    rdx = v7932;

    // 0x180f1e3fe: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11339;

    // 0x180f1e402: sub rdx, rcx
    rdx = v12108;

    // 0x180f1e405: mov r12, qword ptr [rbp - 0xd0]
    r12 = v11570;

    // 0x180f1e410: sub r11, rcx
    r11 = v11856;

    // 0x180f1e413: add rcx, rdx
    rcx = v12122;

    // 0x180f1e416: sub r11, rdx
    r11 = v12126;

    // 0x180f1e41d: add r11, rcx
    r11 = v12134;

    // 0x180f1e420: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7945;

    // 0x180f1e427: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v11322;

    // 0x180f1e42e: sub rdx, rcx
    rdx = v12162;

    // 0x180f1e435: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9069;

    // 0x180f1e439: sub rsi, rcx
    rsi = v12178;

    // 0x180f1e43c: add rcx, rdx
    rcx = v12174;

    // 0x180f1e43f: sub rsi, rdx
    rsi = v12180;

    // 0x180f1e446: add rsi, rcx
    rsi = v12188;

    // 0x180f1e44d: mov ecx, dword ptr [rbp - 0x90]
    rcx = t201;

    // 0x180f1e453: mov rdx, rcx
    rdx = v12228;

    // 0x180f1e456: or rdx, 0x1f
    rdx = t202;

    // 0x180f1e45a: neg rdx
    rdx = t203;

    // 0x180f1e45d: add rdx, rcx
    rdx = t204;

    // 0x180f1e460: add rdx, 0x1f
    rdx = t205;

    // 0x180f1e464: add rcx, 0x1f
    rcx = t206;

    // 0x180f1e46f: setb r10b
    r10 = t207;

    // 0x180f1e476: sbb r10d, 0
    r10 = t208;

    // 0x180f1e484: and rsi, rdx
    rsi = t209;

    // 0x180f1e487: shl r10, 0x26
    r10 = t210;

    // 0x180f1e48b: mov rdx, qword ptr [rbp - 0x170]
    rdx = v7958;

    // 0x180f1e492: sub rsi, rdx
    rsi = t211;

    // 0x180f1e495: add rsi, r10
    rsi = t212;

    // 0x180f1e49c: add rsi, rdx
    rsi = v12321;

    // 0x180f1e49f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8012;

    // 0x180f1e4a3: mov rdx, rcx
    rdx = v12351;

    // 0x180f1e4a6: mov r8, qword ptr [rbp - 0xe8]
    r8 = v11267;

    // 0x180f1e4ad: sub rdx, r8
    rdx = v12353;

    // 0x180f1e4b0: add r9, rdx
    r9 = t213;

    // 0x180f1e4b3: mov r14, qword ptr [rbp - 0x28]
    r14 = v10197;

    // 0x180f1e4bb: mov r10, qword ptr [rbp - 0x160]
    r10 = v7971;

    // 0x180f1e4c2: sub r10, r8
    r10 = v12379;

    // 0x180f1e4c5: sub r10, r9
    r10 = v12381;

    // 0x180f1e4cc: add rdx, qword ptr [rbp - 0x150]
    rdx = t214;

    // 0x180f1e4d3: add r8, r9
    r8 = v12375;

    // 0x180f1e4d6: sub rdx, r9
    rdx = v12401;

    // 0x180f1e4d9: add r8, r10
    r8 = v12397;

    // 0x180f1e4dc: sub rdx, r10
    rdx = v12417;

    // 0x180f1e4e9: add r9, rdx
    r9 = t215;

    // 0x180f1e4f0: add r9, r8
    r9 = v12425;

    // 0x180f1e4f3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11305;

    // 0x180f1e4f7: sub rax, rdx
    rax = v12061;

    // 0x180f1e4fe: sub r13, rdx
    r13 = v11991;

    // 0x180f1e501: add rdx, rax
    rdx = v12473;

    // 0x180f1e504: sub r13, rax
    r13 = v12477;

    // 0x180f1e507: mov r10, qword ptr [rbp - 0x20]
    r10 = v11539;

    // 0x180f1e50b: mov rax, r10
    rax = v12501;

    // 0x180f1e50e: mov r14, r15
    r14 = v11671;

    // 0x180f1e511: or rax, r15
    rax = v11671;

    // 0x180f1e514: or rax, qword ptr [rbp - 0x70]
    rax = v10385;

    // 0x180f1e51c: add rax, rdx
    rax = v12485;

    // 0x180f1e51f: mov r15, qword ptr [rbp - 0x88]
    r15 = v7997;

    // 0x180f1e526: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v11288;

    // 0x180f1e52d: sub r15, rdx
    r15 = v12533;

    // 0x180f1e530: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v11550;

    // 0x180f1e53b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7906;

    // 0x180f1e542: sub r8, rdx
    r8 = v12551;

    // 0x180f1e545: add rdx, rbx
    rdx = v12547;

    // 0x180f1e548: sub r8, rbx
    r8 = v12553;

    // 0x180f1e54b: sub r15, rbx
    r15 = v12537;

    // 0x180f1e552: add rdx, r8
    rdx = v12585;

    // 0x180f1e555: sub r15, r8
    r15 = v12577;

    // 0x180f1e563: add r15, rdx
    r15 = v12589;

    // 0x180f1e57b: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7999;

    // 0x180f1e586: mov r15, r12
    r15 = v12120;

    // 0x180f1e59f: add r12, r8
    r12 = v12645;

    // 0x180f1e5a6: add r10, qword ptr [rbp - 0x148]
    r10 = t216;

    // 0x180f1e5b1: add r15, r10
    r15 = v12675;

    // 0x180f1e5b8: add r15, r12
    r15 = v12663;

    // 0x180f1e5c9: mov rdx, rcx
    rdx = v12351;

    // 0x180f1e5cc: mov rbx, qword ptr [rbp - 0x138]
    rbx = v7769;

    // 0x180f1e5d3: sub rdx, rbx
    rdx = t217;

    // 0x180f1e5d6: sub rdx, r8
    rdx = t218;

    // 0x180f1e5d9: mov r10, rdx
    r10 = v12728;

    // 0x180f1e5e6: add rdx, r10
    rdx = t219;

    // 0x180f1e5e9: mov r10, qword ptr [rbp - 0x108]
    r10 = v10736;

    // 0x180f1e5f0: or r10, qword ptr [rbp - 0x110]
    r10 = t220;

    // 0x180f1e5fb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11709;

    // 0x180f1e602: or r10, qword ptr [rbp - 0x118]
    r10 = t221;

    // 0x180f1e613: mov r14, qword ptr [rbp - 0x140]
    r14 = v9617;

    // 0x180f1e61e: mov r14, qword ptr [rbp - 0x100]
    r14 = v6708;

    // 0x180f1e625: mov r13, qword ptr [rbp - 0x18]
    r13 = v11508;

    // 0x180f1e62c: mov r13, qword ptr [rbp - 0x60]
    r13 = v11690;

    // 0x180f1e634: mov r13, qword ptr [rbp - 0x58]
    r13 = v11797;

    // 0x180f1e640: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12089;

    // 0x180f1e652: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12208;

    // 0x180f1e672: mov rax, qword ptr [rbp - 0x88]
    rax = v12620;

    // 0x180f1e687: setne al
    rax = t222;

    // 0x180f1e68a: or al, r12b
    rax = t223;

    // 0x180f1e68d: and al, cl
    rax = t224;

    // 0x180f1e68f: movzx eax, al
    rax = t225;

    // 0x180f1e692: or rax, qword ptr [rbp - 0xc8]
    rax = v12945;

    // 0x180f1e699: imul rax, rdx
    rax = t226;

    // 0x180f1e6ad: add rcx, rax
    rcx = t227;

    // 0x180f1e6b7: mov rax, qword ptr [rbp - 0x178]
    rax = v8464;

    // 0x180f1e6be: sub rax, r10
    rax = v12995;

    // 0x180f1e6c6: add rax, r10
    rax = v12779;

    // 0x180f1e6de: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v7700;

    // 0x180f1e6e5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v7893;

    // 0x180f1e70d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10885;

    // 0x180f1e714: add rcx, rdi
    rcx = t228;

    // 0x180f1e717: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10790;

    // 0x180f1e722: sub rcx, rax
    rcx = t229;

    // 0x180f1e725: sub rcx, rsi
    rcx = v13087;

    // 0x180f1e728: mov r8, rcx
    r8 = v13095;

    // 0x180f1e735: add rcx, r8
    rcx = t230;

    // 0x180f1e738: add rsi, rax
    rsi = v13030;

    // 0x180f1e748: mov r10, qword ptr [rbp - 0xf8]
    r10 = v10827;

    // 0x180f1e753: add rax, rcx
    rax = v13125;

    // 0x180f1e75d: add rdx, qword ptr [rbp - 0x128]
    rdx = t231;

    // 0x180f1e775: mov r8, qword ptr [rbp - 0x28]
    r8 = v10197;

    // 0x180f1e795: add rcx, r8
    rcx = v13191;

    // 0x180f1e79d: sub r8, rcx
    r8 = v13187;

    // 0x180f1e7aa: add rdx, r8
    rdx = v13213;

    // 0x180f1e7b1: sub r8, rdx
    r8 = v13205;

    // 0x180f1e7be: add rsi, r8
    rsi = v13235;

    // 0x180f1e7c5: sub r8, rsi
    r8 = v13227;

    // 0x180f1e7d2: add rdi, r8
    rdi = v13257;

    // 0x180f1e7da: sub r8, rdi
    r8 = v13249;

    // 0x180f1e7dd: mov r10, r8
    r10 = v13271;

    // 0x180f1e7ea: add r8, r10
    r8 = v13281;

    // 0x180f1e7f2: add rax, r9
    rax = v13039;

    // 0x180f1e7f5: add rax, rcx
    rax = v13295;

    // 0x180f1e7f8: add rax, rdx
    rax = v13303;

    // 0x180f1e7fb: add rax, rsi
    rax = v13311;

    // 0x180f1e7fe: add rax, rdi
    rax = v13319;

    // 0x180f1e801: add rax, r8
    rax = v13327;

    // 0x180f1e811: add rcx, qword ptr [rbp - 0x18]
    rcx = t232;

    // 0x180f1e815: mov r12, r14
    r12 = v12781;

    // 0x180f1e81f: pop rbp
    rbp = v7662;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v13139;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v13158;

    // 0x180390c4e: mov rsp, r12
    rsp = v13361;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t233;
    zmm0 = t234;
    zmm0 = t235;
    zmm0 = t236;
    zmm0 = t237;
    zmm0 = t238;
    zmm0 = t239;

    // 0x180390c85: mov r12, rsp
    r12 = v14180;

    // 0x180d7d219: mov rax, qword ptr [r12]
    rax = v12783;

    // 0x180d7d227: add rcx, rax
    rcx = t240;

    // 0x180d7d238: add rdx, rax
    rdx = t241;

    // 0x180d7d243: add rcx, qword ptr [r12 + 0x50]
    rcx = t242;

    // 0x180d7d252: add rax, rcx
    rax = t243;

    // 0x18089efe0: mov rax, qword ptr [r12 + 0x78]
    rax = v11974;

    // 0x18089efef: mov rdi, rax
    rdi = v14292;

    // 0x18089eff2: mov r10, rax
    r10 = v14292;

    // 0x18089eff5: xor rdi, rdx
    rdi = t244;

    // 0x18089eff8: imul rdi, rdx
    rdi = t245;

    // 0x18089effc: mov rcx, rdi
    rcx = v14307;

    // 0x18089efff: shr rcx, 0x3c
    rcx = t246;

    // 0x18089f003: mov rsi, rdi
    rsi = v14307;

    // 0x18089f006: shr rsi, 0x20
    rsi = t247;

    // 0x18089f00a: shr rsi, cl
    rsi = t248;

    // 0x18089f017: mov r9, rax
    r9 = v14292;

    // 0x18089f01a: xor r9, r8
    r9 = t249;

    // 0x18089f01d: imul r9, r8
    r9 = t250;

    // 0x18089f021: mov rcx, r9
    rcx = v14347;

    // 0x18089f024: shr rcx, 0x3c
    rcx = t251;

    // 0x18089f028: mov rax, r9
    rax = v14347;

    // 0x18089f02b: shr rax, 0x20
    rax = t252;

    // 0x18089f02f: shr rax, cl
    rax = t253;

    // 0x18089f032: xor rsi, rdi
    rsi = t254;

    // 0x18089f035: imul rsi, rdx
    rsi = t255;

    // 0x18089f039: xor rax, r9
    rax = t256;

    // 0x18089f03c: imul rax, r8
    rax = t257;

    // 0x18089f040: xor rsi, rax
    rsi = t258;

    // 0x18089f04d: add rdx, rsi
    rdx = t259;

    // 0x18089f05a: mov rdi, r10
    rdi = v14298;

    // 0x18089f05d: xor rdi, rsi
    rdi = t260;

    // 0x18089f060: imul rdi, rsi
    rdi = t261;

    // 0x18089f064: mov rcx, rdi
    rcx = v14426;

    // 0x18089f067: shr rcx, 0x3c
    rcx = t262;

    // 0x18089f06b: mov r8, rdi
    r8 = v14426;

    // 0x18089f06e: shr r8, 0x20
    r8 = t263;

    // 0x18089f072: shr r8, cl
    r8 = t264;

    // 0x18089f075: xor r8, rdi
    r8 = t265;

    // 0x18089f078: imul r8, rsi
    r8 = t266;

    // 0x18089f07c: xor r8, rax
    r8 = t267;

    // 0x18089f089: xor rdi, r8
    rdi = t268;

    // 0x18089f096: mov r8, r10
    r8 = v14298;

    // 0x18089f09e: xor r8, rsi
    r8 = t269;

    // 0x18089f0a1: imul r8, rsi
    r8 = t270;

    // 0x18089f0a5: mov rcx, r8
    rcx = v14504;

    // 0x18089f0a8: shr rcx, 0x3c
    rcx = t271;

    // 0x18089f0ac: mov r9, r8
    r9 = v14504;

    // 0x18089f0af: shr r9, 0x20
    r9 = t272;

    // 0x18089f0b3: shr r9, cl
    r9 = t273;

    // 0x18089f0b6: xor r9, r8
    r9 = t274;

    // 0x18089f0b9: imul r9, rsi
    r9 = t275;

    // 0x18089f0bd: xor r9, rax
    r9 = t276;

    // 0x18089f0ca: xor rcx, r9
    rcx = t277;

    // 0x18089f0cf: or rcx, rdi
    rcx = t278;

    // 0x18089f0d2: sete sil
    rsi = t279;

    // 0x18089f0e0: mov r8, r10
    r8 = v14298;

    // 0x18089f0e3: xor r8, rdi
    r8 = t280;

    // 0x18089f0e6: imul r8, rdi
    r8 = t281;

    // 0x18089f0ea: mov rcx, r8
    rcx = v14587;

    // 0x18089f0ed: shr rcx, 0x3c
    rcx = t282;

    // 0x18089f0f1: mov r9, r8
    r9 = v14587;

    // 0x18089f0f4: shr r9, 0x20
    r9 = t283;

    // 0x18089f0f8: shr r9, cl
    r9 = t284;

    // 0x18089f0fb: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v14233;

    // 0x18089f103: xor r9, r8
    r9 = t285;

    // 0x18089f106: imul r9, rdi
    r9 = t286;

    // 0x18089f10a: xor r9, rax
    r9 = t287;

    // 0x18089f11c: sete al
    rax = t288;

    // 0x18089f11f: and eax, esi
    rax = t289;

    // 0x18089f121: imul rax, rdx
    rax = t290;

    // 0x18089f131: mov rdx, r10
    rdx = v14616;

    // 0x18089f137: seta sil
    rsi = t291;

    // 0x18089f140: mov ecx, edx
    rcx = t292;

    // 0x18089f142: mov r15, r10
    r15 = v14616;

    // 0x18089f145: and ecx, 0xff
    rcx = t293;

    // 0x18089f14b: mov edx, ecx
    rdx = t293;

    // 0x18089f14d: mov r14, rcx
    r14 = v14696;

    // 0x18089f150: and edx, esi
    rdx = t294;

    // 0x18089f152: mov rbx, rdx
    rbx = v14708;

    // 0x18089f164: sub rdx, rax
    rdx = t295;

    // 0x18089f171: mov r9, r8
    r9 = v14688;

    // 0x18089f174: mov r11, r8
    r11 = v14688;

    // 0x18089f177: xor r9, rdi
    r9 = v14738;

    // 0x18089f17e: mov rcx, r9
    rcx = v14751;

    // 0x18089f185: mov r8, r9
    r8 = v14751;

    // 0x18089f18f: add rdx, 0x59ce6
    rdx = t296;

    // 0x18089f1a7: mov r10, r11
    r10 = v14742;

    // 0x18089f1aa: xor r10, r9
    r10 = v14799;

    // 0x18089f1b1: mov rcx, r10
    rcx = v14810;

    // 0x18089f1b8: mov rdi, r10
    rdi = v14810;

    // 0x18089f1e3: mov r10, r11
    r10 = v14742;

    // 0x18089f1e6: mov r13, r11
    r13 = v14742;

    // 0x18089f1e9: xor r10, r8
    r10 = v14866;

    // 0x18089f1f0: mov rcx, r10
    rcx = v14879;

    // 0x18089f1f7: mov r11, r10
    r11 = v14879;

    // 0x18089f201: imul rdx, rbx
    rdx = t297;

    // 0x18089f229: mov r10, r13
    r10 = v14870;

    // 0x18089f231: xor r10, r9
    r10 = v14946;

    // 0x18089f238: mov rcx, r10
    rcx = v14968;

    // 0x18089f23f: mov r11, r10
    r11 = v14968;

    // 0x18089f26d: mov r11, rcx
    r11 = v15035;

    // 0x18089f27f: mov r9, r13
    r9 = v14870;

    // 0x18089f282: xor r9, r8
    r9 = v15055;

    // 0x18089f289: mov rcx, r9
    rcx = v15066;

    // 0x18089f290: mov r10, r9
    r10 = v15066;

    // 0x18089f29a: mov r13, r12
    r13 = v14189;

    // 0x18089f2b4: add rdx, rax
    rdx = t298;

    // 0x18089f2b7: mov rax, r10
    rax = v15110;

    // 0x18089f2ba: sub rax, rdx
    rax = t299;

    // 0x18089f2c7: add r12, rax
    r12 = t300;

    // 0x18089f2dd: seta al
    rax = t301;

    // 0x18089f2e0: add r12, rdx
    r12 = v15128;

    // 0x18089f2ed: mov r9, rsi
    r9 = v15097;

    // 0x18089f2f7: mov rcx, r9
    rcx = v15198;

    // 0x18089f2fe: mov rdi, r9
    rdi = v15198;

    // 0x18089f312: mov rbx, rsi
    rbx = v15097;

    // 0x18089f31c: mov rcx, rbx
    rcx = v15238;

    // 0x18089f323: mov rdx, rbx
    rdx = v15238;

    // 0x18089f355: mov r9, rsi
    r9 = v15097;

    // 0x18089f35f: mov rcx, r9
    rcx = v15316;

    // 0x18089f366: mov r11, r9
    r11 = v15316;

    // 0x18089f39b: mov rcx, rsi
    rcx = v15388;

    // 0x18089f3a2: mov r9, rsi
    r9 = v15388;

    // 0x18089f3ba: mov rbx, r13
    rbx = v15095;

    // 0x18089f3c2: and r14d, eax
    r14 = t302;

    // 0x18089f3e4: sub rbp, r12
    rbp = t303;

    // 0x18089f3e7: imul rbp, r14
    rbp = t304;

    // 0x18089f3fb: mov r9, r10
    r9 = v15428;

    // 0x18089f3fe: xor r9, rdi
    r9 = v15501;

    // 0x18089f405: mov rcx, r9
    rcx = v15512;

    // 0x18089f40c: mov r8, r9
    r8 = v15512;

    // 0x18089f420: mov r14, r10
    r14 = v15428;

    // 0x18089f423: xor r14, r11
    r14 = v15541;

    // 0x18089f42a: mov rcx, r14
    rcx = v15552;

    // 0x18089f431: mov rsi, r14
    rsi = v15552;

    // 0x18089f463: mov r9, r10
    r9 = v15428;

    // 0x18089f466: xor r9, r8
    r9 = v15619;

    // 0x18089f46d: mov rcx, r9
    rcx = v15630;

    // 0x18089f474: mov r11, r9
    r11 = v15630;

    // 0x18089f49f: mov r11, r10
    r11 = v15428;

    // 0x18089f4a2: xor r11, r9
    r11 = v15686;

    // 0x18089f4a9: mov rcx, r11
    rcx = v15697;

    // 0x18089f4b0: mov r14, r11
    r14 = v15697;

    // 0x18089f4e1: mov r8, rcx
    r8 = v15778;

    // 0x18089f4f3: mov rdx, r10
    rdx = v15428;

    // 0x18089f4f6: xor rdx, rax
    rdx = v15798;

    // 0x18089f4fd: mov rcx, rdx
    rcx = v15809;

    // 0x18089f504: mov rdi, rdx
    rdi = v15809;

    // 0x18089f518: sub rdi, r12
    rdi = t305;

    // 0x18089f51f: sub rdi, rbp
    rdi = t306;

    // 0x18089f52c: add r13, rdi
    r13 = t307;

    // 0x18089f545: mov rax, qword ptr [rbx + 0x38]
    rax = v12809;

    // 0x18089f549: seta bl
    rbx = t308;

    // 0x18089f556: mov rsi, rax
    rsi = v15918;

    // 0x18089f559: xor rsi, rdx
    rsi = t309;

    // 0x18089f55c: imul rsi, rdx
    rsi = t310;

    // 0x18089f560: mov rcx, rsi
    rcx = v15933;

    // 0x18089f563: shr rcx, 0x3c
    rcx = t311;

    // 0x18089f567: mov rdi, rsi
    rdi = v15933;

    // 0x18089f56a: shr rdi, 0x20
    rdi = t312;

    // 0x18089f56e: shr rdi, cl
    rdi = t313;

    // 0x18089f571: xor rdi, rsi
    rdi = t314;

    // 0x18089f574: imul rdi, rdx
    rdi = t315;

    // 0x18089f582: mov r8, rax
    r8 = v15918;

    // 0x18089f585: xor r8, rdx
    r8 = t316;

    // 0x18089f588: imul r8, rdx
    r8 = t317;

    // 0x18089f58c: mov rcx, r8
    rcx = v15984;

    // 0x18089f58f: shr rcx, 0x3c
    rcx = t318;

    // 0x18089f593: mov rsi, r8
    rsi = v15984;

    // 0x18089f596: shr rsi, 0x20
    rsi = t319;

    // 0x18089f59a: shr rsi, cl
    rsi = t320;

    // 0x18089f59d: xor rsi, r8
    rsi = t321;

    // 0x18089f5a0: imul rsi, rdx
    rsi = t322;

    // 0x18089f5a4: xor rdi, rsi
    rdi = t323;

    // 0x18089f5b1: xor rdx, rdi
    rdx = t324;

    // 0x18089f5be: mov r8, rax
    r8 = v15918;

    // 0x18089f5c1: xor r8, rdi
    r8 = t325;

    // 0x18089f5c4: imul r8, rdi
    r8 = t326;

    // 0x18089f5c8: mov rcx, r8
    rcx = v16051;

    // 0x18089f5cb: shr rcx, 0x3c
    rcx = t327;

    // 0x18089f5cf: mov r9, r8
    r9 = v16051;

    // 0x18089f5d2: shr r9, 0x20
    r9 = t328;

    // 0x18089f5d6: shr r9, cl
    r9 = t329;

    // 0x18089f5d9: xor r9, r8
    r9 = t330;

    // 0x18089f5dc: imul r9, rdi
    r9 = t331;

    // 0x18089f5e0: xor r9, rsi
    r9 = t332;

    // 0x18089f5ed: xor rcx, r9
    rcx = t333;

    // 0x18089f5f0: mov r9d, r15d
    r9 = t334;

    // 0x18089f5f3: and r9b, bl
    r9 = t335;

    // 0x18089f5f6: mov rdi, rbp
    rdi = v15488;

    // 0x18089f5f9: add rdi, r13
    rdi = v16117;

    // 0x18089f5fc: add rdi, r12
    rdi = t336;

    // 0x18089f609: sub r8, rdi
    r8 = t337;

    // 0x18089f60c: movzx ebp, r9b
    rbp = t338;

    // 0x18089f610: imul r8, rbp
    r8 = t339;

    // 0x18089f614: or rcx, rdx
    rcx = t340;

    // 0x18089f617: sete dl
    rdx = t341;

    // 0x18089f629: mov r14, rax
    r14 = v15918;

    // 0x18089f62c: xor r14, r11
    r14 = t342;

    // 0x18089f62f: imul r14, r11
    r14 = t343;

    // 0x18089f633: mov rcx, r14
    rcx = v16184;

    // 0x18089f636: shr rcx, 0x3c
    rcx = t344;

    // 0x18089f63a: mov r15, r14
    r15 = v16184;

    // 0x18089f63d: shr r15, 0x20
    r15 = t345;

    // 0x18089f641: shr r15, cl
    r15 = t346;

    // 0x18089f644: xor r15, r14
    r15 = t347;

    // 0x18089f647: imul r15, r11
    r15 = t348;

    // 0x18089f64b: and dl, bl
    rdx = t349;

    // 0x18089f64d: xor r15, rsi
    r15 = t350;

    // 0x18089f660: sete r9b
    r9 = t351;

    // 0x18089f66e: mov r14, rax
    r14 = v15918;

    // 0x18089f671: xor r14, r11
    r14 = t352;

    // 0x18089f674: imul r14, r11
    r14 = t353;

    // 0x18089f678: mov rcx, r14
    rcx = v16268;

    // 0x18089f67b: shr rcx, 0x3c
    rcx = t354;

    // 0x18089f67f: mov rax, r14
    rax = v16268;

    // 0x18089f682: shr rax, 0x20
    rax = t355;

    // 0x18089f686: shr rax, cl
    rax = t356;

    // 0x18089f689: movzx ecx, dl
    rcx = t357;

    // 0x18089f68c: and r9d, ecx
    r9 = t358;

    // 0x18089f68f: xor rax, r14
    rax = t359;

    // 0x18089f692: imul rax, r11
    rax = t360;

    // 0x18089f696: xor rax, rsi
    rax = t361;

    // 0x18089f6a3: add rcx, rax
    rcx = t362;

    // 0x18089f6ab: sub rax, r12
    rax = t363;

    // 0x18089f6ae: sub rax, qword ptr [rsp]
    rax = t364;

    // 0x18089f6b2: sub rax, r13
    rax = v16356;

    // 0x18089f6b5: sub rax, r8
    rax = t365;

    // 0x18089f6c2: add rcx, rax
    rcx = t366;

    // 0x18089f6c5: mov r11, qword ptr [rsp + 0x58]
    r11 = v15095;

    // 0x18089f6ca: mov rax, qword ptr [r11]
    rax = v14212;

    // 0x18089f6d2: add rdi, rax
    rdi = t367;

    // 0x18089f6d5: add rdi, r8
    rdi = t368;

    // 0x18089f6e2: add rax, rdi
    rax = t369;

    // 0x18089f6e5: imul rcx, r9
    rcx = t370;

    // 0x18089f6e9: add rax, rcx
    rax = t371;

    // 0x18089f6fa: mov rdx, r10
    rdx = v15428;

    // 0x18089f6fd: xor rdx, rax
    rdx = v16454;

    // 0x18089f704: mov rcx, rdx
    rcx = v16465;

    // 0x18089f70b: mov rsi, rdx
    rsi = v16465;

    // 0x18089f71c: mov rcx, qword ptr [r11 + 0x178]
    rcx = v12976;

    // 0x18089f723: mov rax, rcx
    rax = v16505;

    // 0x18089f726: mov r8, rcx
    r8 = v16505;

    // 0x18089f729: sub rcx, r10
    rcx = v16505;

    // 0x18089f72c: mov r15, r10
    r15 = v15428;

    // 0x18089f72f: mov rdx, r9
    rdx = v16302;

    // 0x18089f737: mov rdi, r9
    rdi = v16302;

    // 0x18089f73a: mov r9, rbp
    r9 = v16147;

    // 0x18089f73d: or rdi, rbp
    rdi = t372;

    // 0x18089f740: mov r13, rdi
    r13 = v16538;

    // 0x18089f743: mov r10, qword ptr [rsp + 0x18]
    r10 = v15035;

    // 0x18089f748: or r10, qword ptr [rsp + 0x20]
    r10 = v14708;

    // 0x18089f74d: mov rbp, qword ptr [rsp + 0x60]
    rbp = v15444;

    // 0x18089f752: or r9, rbp
    r9 = t373;

    // 0x18089f755: or r9, rdx
    r9 = t374;

    // 0x18089f758: or r9, r10
    r9 = t375;

    // 0x18089f75b: mov rdi, qword ptr [rsp + 0x10]
    rdi = v15778;

    // 0x18089f760: or r9, rdi
    r9 = v16572;

    // 0x18089f763: imul r9, rcx
    r9 = t376;

    // 0x18089f767: add r9, r15
    r9 = v16588;

    // 0x18089f779: xor r15, rdx
    r15 = v16611;

    // 0x18089f780: mov rcx, r15
    rcx = v16620;

    // 0x18089f787: mov rbx, r15
    rbx = v16620;

    // 0x18089f7a5: mov r14, qword ptr [rsp + 0x50]
    r14 = v14693;

    // 0x18089f7aa: xor rdx, r14
    rdx = t377;

    // 0x18089f7ad: mov rcx, qword ptr [rsp + 8]
    rcx = v14870;

    // 0x18089f7b2: sub rax, rcx
    rax = v16507;

    // 0x18089f7b5: lea r15, [rax + rdx]
    r15 = t378;

    // 0x18089f7c3: add r15, rsi
    r15 = t379;

    // 0x18089f7c6: imul r15, rbp
    r15 = t380;

    // 0x18089f7d7: sub rax, r15
    rax = t381;

    // 0x18089f7e4: add rax, rsi
    rax = t382;

    // 0x18089f7e7: add rax, r12
    rax = t383;

    // 0x18089f7ee: add rax, r15
    rax = v16700;

    // 0x18089f7f1: add rcx, rax
    rcx = v16743;

    // 0x18089f7f4: neg rax
    rax = t384;

    // 0x18089f7f7: mov r9, r13
    r9 = v16545;

    // 0x18089f7fa: imul rax, r13
    rax = t385;

    // 0x18089f7fe: add rax, rcx
    rax = t386;

    // 0x18089f801: mov r15, r11
    r15 = v16390;

    // 0x18089f80d: mov r13, qword ptr [r11 + 0x80]
    r13 = v12833;

    // 0x18089f814: mov rcx, qword ptr [rsp]
    rcx = v16435;

    // 0x18089f829: xor rax, r14
    rax = t387;

    // 0x18089f82c: mov r11, qword ptr [rsp + 0x48]
    r11 = v15918;

    // 0x18089f831: sub rax, r11
    rax = t388;

    // 0x18089f83e: add rdi, rax
    rdi = t389;

    // 0x18089f841: imul rdi, r10
    rdi = t390;

    // 0x18089f84f: xor rsi, r14
    rsi = t391;

    // 0x18089f852: add r11, rdi
    r11 = t392;

    // 0x18089f855: sub rsi, r11
    rsi = t393;

    // 0x18089f862: add rax, rsi
    rax = t394;

    // 0x18089f865: imul rax, rbp
    rax = t395;

    // 0x18089f876: add r11, rax
    r11 = t396;

    // 0x18089f879: sub rsi, r11
    rsi = t397;

    // 0x18089f886: add rcx, rsi
    rcx = t398;

    // 0x18089f889: add rax, rdi
    rax = t399;

    // 0x18089f88c: mov rdi, qword ptr [rsp + 0x10]
    rdi = v15778;

    // 0x18089f895: add rax, rcx
    rax = v16929;

    // 0x18089f898: add rcx, r11
    rcx = v16903;

    // 0x18089f89b: neg rax
    rax = t400;

    // 0x18089f89e: imul rax, r9
    rax = t401;

    // 0x18089f8a2: add rcx, rax
    rcx = t402;

    // 0x18089f8b3: xor rax, r14
    rax = t403;

    // 0x18089f8b6: mov rsi, qword ptr [rsp + 0x70]
    rsi = v14298;

    // 0x18089f8bb: sub r8, rsi
    r8 = t404;

    // 0x18089f8be: add rax, r8
    rax = t405;

    // 0x18089f8cb: add rcx, rax
    rcx = t406;

    // 0x18089f8ce: imul rcx, r10
    rcx = t407;

    // 0x18089f8d2: mov r11, r10
    r11 = v16549;

    // 0x18089f8d5: add rdx, r8
    rdx = t408;

    // 0x18089f8d8: sub rdx, rcx
    rdx = t409;

    // 0x18089f8e5: add rdx, rax
    rdx = t410;

    // 0x18089f8e8: add r8, r12
    r8 = t411;

    // 0x18089f8eb: imul rdx, rbp
    rdx = t412;

    // 0x18089f8ef: sub r8, rcx
    r8 = t413;

    // 0x18089f8f2: sub r8, rdx
    r8 = t414;

    // 0x18089f8ff: add r8, rax
    r8 = t415;

    // 0x18089f902: add rdx, rcx
    rdx = t416;

    // 0x18089f909: mov r10, rdi
    r10 = v16937;

    // 0x18089f90c: add rdx, r8
    rdx = v17097;

    // 0x18089f90f: mov rax, rsi
    rax = v16999;

    // 0x18089f912: add rax, rdx
    rax = t417;

    // 0x18089f915: neg rdx
    rdx = t418;

    // 0x18089f918: imul rdx, r9
    rdx = t419;

    // 0x18089f91c: add rdx, rax
    rdx = t420;

    // 0x18089f92d: xor rax, r14
    rax = t421;

    // 0x18089f930: sub rax, r13
    rax = t422;

    // 0x18089f93d: add rcx, rax
    rcx = t423;

    // 0x18089f940: imul rcx, r11
    rcx = t424;

    // 0x18089f94e: xor rax, r14
    rax = t425;

    // 0x18089f951: add r13, rcx
    r13 = t426;

    // 0x18089f954: sub rax, r13
    rax = t427;

    // 0x18089f961: add rdx, rax
    rdx = t428;

    // 0x18089f971: imul rdx, rbp
    rdx = t429;

    // 0x18089f975: add r13, rdx
    r13 = t430;

    // 0x18089f978: sub rax, r13
    rax = t431;

    // 0x18089f985: add rsi, rax
    rsi = t432;

    // 0x18089f988: add rdx, rcx
    rdx = t433;

    // 0x18089f98f: add rdx, rsi
    rdx = v17265;

    // 0x18089f992: add rsi, r13
    rsi = v17239;

    // 0x18089f995: neg rdx
    rdx = t434;

    // 0x18089f998: imul rdx, r9
    rdx = t435;

    // 0x18089f99c: add rsi, rdx
    rsi = t436;

    // 0x18089f9a6: mov rax, qword ptr [rsp + 0x28]
    rax = v16592;

    // 0x18089f9bc: xor rax, r14
    rax = t437;

    // 0x18089f9bf: mov rcx, qword ptr [rsp + 0x68]
    rcx = v15110;

    // 0x18089f9c4: mov rsi, qword ptr [rsp + 0x38]
    rsi = v16392;

    // 0x18089f9c9: add rcx, rsi
    rcx = t438;

    // 0x18089f9cc: sub rax, rcx
    rax = t439;

    // 0x18089f9cf: mov rdx, rcx
    rdx = v17350;

    // 0x18089f9dc: add rcx, rax
    rcx = t440;

    // 0x18089f9e9: add rax, rdx
    rax = t441;

    // 0x18089f9ec: imul rcx, r9
    rcx = t442;

    // 0x18089f9f0: mov r8, r9
    r8 = v16767;

    // 0x18089f9f3: add rax, rcx
    rax = t443;

    // 0x18089f9fd: mov rcx, qword ptr [rsp + 0x40]
    rcx = v16329;

    // 0x18089fa02: imul rcx, qword ptr [rsp + 0x30]
    rcx = t444;

    // 0x18089fa08: mov r9, qword ptr [rsp + 8]
    r9 = v16783;

    // 0x18089fa0d: add rsi, r9
    rsi = t445;

    // 0x18089fa1a: add rax, rsi
    rax = t446;

    // 0x18089fa1d: add rax, rcx
    rax = t447;

    // 0x18089fa31: mov rsi, qword ptr [rsp + 0x20]
    rsi = v14708;

    // 0x18089fa36: imul rax, rsi
    rax = t448;

    // 0x18089fa44: imul rsi, rcx
    rsi = t449;

    // 0x18089fa52: add rcx, rsi
    rcx = t450;

    // 0x18089fa5b: or r10, rbp
    r10 = v16556;

    // 0x18089fa5e: sub rsi, rcx
    rsi = v17468;

    // 0x18089fa6b: add rdx, rsi
    rdx = t451;

    // 0x18089fa6e: imul rdx, r10
    rdx = t452;

    // 0x18089fa72: sub rsi, rdx
    rsi = t453;

    // 0x18089fa75: mov rdi, rsi
    rdi = v17515;

    // 0x18089fa82: add rsi, rdi
    rsi = t454;

    // 0x18089fa85: imul rsi, r8
    rsi = t455;

    // 0x18089fa89: add rax, r9
    rax = t456;

    // 0x18089fa8c: add rax, rcx
    rax = v17539;

    // 0x18089fa8f: add rax, rdx
    rax = t457;

    // 0x18089fa92: add rax, rsi
    rax = t458;

    // 0x18089fa9f: add rcx, rax
    rcx = t459;

    // 0x18089faa2: add rcx, qword ptr [rsp]
    rcx = t460;

    // 0x18089faa6: mov r12, r15
    r12 = v16781;

    // 0x18089faad: pop rbp
    rbp = v13371;

    // 0x1803a77a3: mov rsp, r12
    rsp = v17589;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v16773;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v16971;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v17141;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v17305;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = 0x0;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12343;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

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
    rax = 0x1;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v17324;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803a77b3: ret
    rsp = 0x7fff001ff2a0;

    // 0x18040ad1d: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xad;
    *(uint64_t*)0x7fff001fee38 = 0x18040ad22;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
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
    *(uint8_t*)0x7fff001fee7f = t468;
    *(uint8_t*)0x7fff001fee7e = t469;
    *(uint8_t*)0x7fff001fee7d = t470;
    *(uint8_t*)0x7fff001fee7c = t471;
    *(uint8_t*)0x7fff001fee7b = t472;
    *(uint8_t*)0x7fff001fee7a = t473;
    *(uint8_t*)0x7fff001fee79 = t474;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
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
    *(uint8_t*)0x7fff001feebf = t482;
    *(uint8_t*)0x7fff001feebe = t483;
    *(uint8_t*)0x7fff001feebd = t484;
    *(uint8_t*)0x7fff001feebc = t485;
    *(uint8_t*)0x7fff001feebb = t486;
    *(uint8_t*)0x7fff001feeba = t487;
    *(uint8_t*)0x7fff001feeb9 = t488;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t489;
    *(uint8_t*)0x7fff001feec6 = t490;
    *(uint8_t*)0x7fff001feec5 = t491;
    *(uint8_t*)0x7fff001feec4 = t492;
    *(uint8_t*)0x7fff001feec3 = t493;
    *(uint8_t*)0x7fff001feec2 = t494;
    *(uint8_t*)0x7fff001feec1 = t495;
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
    *(uint8_t*)0x7fff001feee7 = t496;
    *(uint8_t*)0x7fff001feee6 = t497;
    *(uint8_t*)0x7fff001feee5 = t498;
    *(uint8_t*)0x7fff001feee4 = t499;
    *(uint8_t*)0x7fff001feee3 = t500;
    *(uint8_t*)0x7fff001feee2 = t501;
    *(uint8_t*)0x7fff001feee1 = t502;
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
    *(uint8_t*)0x7fff001feeff = t503;
    *(uint8_t*)0x7fff001feefe = t504;
    *(uint8_t*)0x7fff001feefd = t505;
    *(uint8_t*)0x7fff001feefc = t506;
    *(uint8_t*)0x7fff001feefb = t507;
    *(uint8_t*)0x7fff001feefa = t508;
    *(uint8_t*)0x7fff001feef9 = t509;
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
    *(uint8_t*)0x7fff001fef0f = t510;
    *(uint8_t*)0x7fff001fef0e = t511;
    *(uint8_t*)0x7fff001fef0d = t512;
    *(uint8_t*)0x7fff001fef0c = t513;
    *(uint8_t*)0x7fff001fef0b = t514;
    *(uint8_t*)0x7fff001fef0a = t515;
    *(uint8_t*)0x7fff001fef09 = t516;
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
    *(uint8_t*)0x7fff001fef37 = t517;
    *(uint8_t*)0x7fff001fef36 = t518;
    *(uint8_t*)0x7fff001fef35 = t519;
    *(uint8_t*)0x7fff001fef34 = t520;
    *(uint8_t*)0x7fff001fef33 = t521;
    *(uint8_t*)0x7fff001fef32 = t522;
    *(uint8_t*)0x7fff001fef31 = t523;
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
    *(uint8_t*)0x7fff001fef67 = t524;
    *(uint8_t*)0x7fff001fef66 = t525;
    *(uint8_t*)0x7fff001fef65 = t526;
    *(uint8_t*)0x7fff001fef64 = t527;
    *(uint8_t*)0x7fff001fef63 = t528;
    *(uint8_t*)0x7fff001fef62 = t529;
    *(uint8_t*)0x7fff001fef61 = t530;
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
    *(uint8_t*)0x7fff001fef7f = t531;
    *(uint8_t*)0x7fff001fef7e = t532;
    *(uint8_t*)0x7fff001fef7d = t533;
    *(uint8_t*)0x7fff001fef7c = t534;
    *(uint8_t*)0x7fff001fef7b = t535;
    *(uint8_t*)0x7fff001fef7a = t536;
    *(uint8_t*)0x7fff001fef79 = t537;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t538;
    *(uint8_t*)0x7fff001fefbe = t539;
    *(uint8_t*)0x7fff001fefbd = t540;
    *(uint8_t*)0x7fff001fefbc = t541;
    *(uint8_t*)0x7fff001fefbb = t542;
    *(uint8_t*)0x7fff001fefba = t543;
    *(uint8_t*)0x7fff001fefb9 = t544;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x18040ad2c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bd36cf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bd36dd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180bd36ef: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180bd3701: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180bd3716: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180b68fa7: push rbp
    *(uint8_t*)0x7fff001fee37 = t538;
    *(uint8_t*)0x7fff001fee36 = t539;
    *(uint8_t*)0x7fff001fee35 = t540;
    *(uint8_t*)0x7fff001fee34 = t541;
    *(uint8_t*)0x7fff001fee33 = t542;
    *(uint8_t*)0x7fff001fee32 = t543;
    *(uint8_t*)0x7fff001fee31 = t544;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b68fd6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa2abfa5ff5e64a76;

    // 0x180b68fe0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x180b69034: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2946;

    // 0x180b690a6: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v3030;

    // 0x180b690b0: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3074;

    // 0x180b6912c: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3235;

    // 0x180b6913f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t545;
    *(uint8_t*)0x7fff001fedfe = t546;
    *(uint8_t*)0x7fff001fedfd = t547;
    *(uint8_t*)0x7fff001fedfc = t548;
    *(uint8_t*)0x7fff001fedfb = t549;
    *(uint8_t*)0x7fff001fedfa = t550;
    *(uint8_t*)0x7fff001fedf9 = t551;
    *(uint64_t*)0x7fff001fedf8 = v3260;

    // 0x180b69150: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v3281;

    // 0x180b6916f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t552;
    *(uint8_t*)0x7fff001fed1e = t553;
    *(uint8_t*)0x7fff001fed1d = t554;
    *(uint8_t*)0x7fff001fed1c = t555;
    *(uint8_t*)0x7fff001fed1b = t556;
    *(uint8_t*)0x7fff001fed1a = t557;
    *(uint8_t*)0x7fff001fed19 = t558;
    *(uint64_t*)0x7fff001fed18 = v3311;

    // 0x180b6917e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t559;
    *(uint8_t*)0x7fff001fed26 = t560;
    *(uint8_t*)0x7fff001fed25 = t561;
    *(uint8_t*)0x7fff001fed24 = t562;
    *(uint8_t*)0x7fff001fed23 = t563;
    *(uint8_t*)0x7fff001fed22 = t564;
    *(uint8_t*)0x7fff001fed21 = t565;
    *(uint64_t*)0x7fff001fed20 = v3330;

    // 0x180b6919a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3372;

    // 0x180b691e0: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3459;

    // 0x180b69225: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2616fef878ba8e87;

    // 0x180b6922b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3561;

    // 0x180b6923c: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3578;

    // 0x180b6930b: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v3604;

    // 0x180b69340: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbe7431e52b079f10;

    // 0x180b69372: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3937;

    // 0x180b69380: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v3966;

    // 0x180b693aa: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x69ff67beca0c086;

    // 0x180b69464: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4224;

    // 0x180b694c0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfe9d07e7d2f0ee1e;

    // 0x180b694d3: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4348;

    // 0x180b69509: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v4419;

    // 0x180b6951c: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4256;

    // 0x180b69534: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4478;

    // 0x180b69545: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb1d4294968c88733;

    // 0x180b69556: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb1d4294968c88734;

    // 0x180b69559: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v2835;

    // 0x180b69611: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4728;

    // 0x180b6962c: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4759;

    // 0x180b69665: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4787;

    // 0x180b6966c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4840;

    // 0x180b69678: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4855;

    // 0x180b69683: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t566;
    *(uint8_t*)0x7fff001fed7e = t567;
    *(uint8_t*)0x7fff001fed7d = t568;
    *(uint8_t*)0x7fff001fed7c = t569;
    *(uint8_t*)0x7fff001fed7b = t570;
    *(uint8_t*)0x7fff001fed7a = t571;
    *(uint8_t*)0x7fff001fed79 = t572;
    *(uint64_t*)0x7fff001fed78 = v4868;

    // 0x180b69698: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t573;
    *(uint8_t*)0x7fff001fed6e = t574;
    *(uint8_t*)0x7fff001fed6d = t575;
    *(uint8_t*)0x7fff001fed6c = t576;
    *(uint8_t*)0x7fff001fed6b = t577;
    *(uint8_t*)0x7fff001fed6a = t578;
    *(uint8_t*)0x7fff001fed69 = t579;
    *(uint64_t*)0x7fff001fed68 = v4883;

    // 0x180b696a6: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t580;
    *(uint8_t*)0x7fff001fed66 = t581;
    *(uint8_t*)0x7fff001fed65 = t582;
    *(uint8_t*)0x7fff001fed64 = t583;
    *(uint8_t*)0x7fff001fed63 = t584;
    *(uint8_t*)0x7fff001fed62 = t585;
    *(uint8_t*)0x7fff001fed61 = t586;
    *(uint64_t*)0x7fff001fed60 = v4896;

    // 0x180b696b4: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t587;
    *(uint8_t*)0x7fff001fedee = t588;
    *(uint8_t*)0x7fff001feded = t589;
    *(uint8_t*)0x7fff001fedec = t590;
    *(uint8_t*)0x7fff001fedeb = t591;
    *(uint8_t*)0x7fff001fedea = t592;
    *(uint8_t*)0x7fff001fede9 = t593;
    *(uint64_t*)0x7fff001fede8 = v4909;

    // 0x180b696bf: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t594;
    *(uint8_t*)0x7fff001fedde = t595;
    *(uint8_t*)0x7fff001feddd = t596;
    *(uint8_t*)0x7fff001feddc = t597;
    *(uint8_t*)0x7fff001feddb = t598;
    *(uint8_t*)0x7fff001fedda = t599;
    *(uint8_t*)0x7fff001fedd9 = t600;
    *(uint64_t*)0x7fff001fedd8 = v4922;

    // 0x180b696ca: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v4935;

    // 0x180b696dc: mov qword ptr [r13 + r9], rcx
    *(uint8_t*)0x7fff001fecff = t601;
    *(uint8_t*)0x7fff001fecfe = t602;
    *(uint8_t*)0x7fff001fecfd = t603;
    *(uint8_t*)0x7fff001fecfc = t604;
    *(uint8_t*)0x7fff001fecfb = t605;
    *(uint8_t*)0x7fff001fecfa = t606;
    *(uint8_t*)0x7fff001fecf9 = t607;
    *(uint64_t*)0x7fff001fecf8 = v4881;

    // 0x180b696f7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x98f15678df4fe216;

    // 0x180b6970b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5004;

    // 0x180b6973e: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v5075;

    // 0x180b69771: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5143;

    // 0x180b6983b: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v5370;

    // 0x180b69859: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v4534;

    // 0x180b69892: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xff6fde3c7bd45cda;

    // 0x180b6991a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5662;

    // 0x180b6994b: lea eax, [rsi + rcx]
    *(bytes<0>*)<sym> = t608;

    // 0x180b6994e: and eax, r11d
    *(bytes<0>*)<sym> = t609;

    // 0x180b6996a: cmp ebx, eax
    *(bytes<0>*)<sym> = t610;

    // 0x180b69970: add edx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x180b69972: add r8d, edx
    *(bytes<0>*)<sym> = t612;

    // 0x180b6998a: add ecx, r8d
    *(bytes<0>*)<sym> = t613;

    // 0x180b6998d: and ebx, r11d
    *(bytes<0>*)<sym> = t614;

    // 0x180b69993: cmp edi, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x180b6999b: test edx, 0xffffff
    *(bytes<0>*)<sym> = t616;

    // 0x180b699a5: and edi, esi
    *(bytes<0>*)<sym> = t617;

    // 0x180b699a7: or edi, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x180b699aa: add edi, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x180b699ec: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5922;

    // 0x180b69a23: mov qword ptr [r9], r10
    *(uint64_t*)0x7fff001fee40 = v5670;

    // 0x180b69a29: mov qword ptr [r9 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t620;
    *(uint8_t*)0x7fff001fee4e = t621;
    *(uint8_t*)0x7fff001fee4d = t622;
    *(uint8_t*)0x7fff001fee4c = t623;
    *(uint8_t*)0x7fff001fee4b = t624;
    *(uint8_t*)0x7fff001fee4a = t625;
    *(uint8_t*)0x7fff001fee49 = t626;
    *(uint64_t*)0x7fff001fee48 = v6055;

    // 0x180b69a39: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6076;

    // 0x180b69a76: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v6152;

    // 0x180b69a94: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6181;

    // 0x180b69a9e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6202;

    // 0x180b69ab3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t627;
    *(uint8_t*)0x7fff001fedf6 = t628;
    *(uint8_t*)0x7fff001fedf5 = t629;
    *(uint8_t*)0x7fff001fedf4 = t630;
    *(uint8_t*)0x7fff001fedf3 = t631;
    *(uint8_t*)0x7fff001fedf2 = t632;
    *(uint8_t*)0x7fff001fedf1 = t633;
    *(uint64_t*)0x7fff001fedf0 = v6230;

    // 0x180b69ade: mov qword ptr [r9 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t634;
    *(uint8_t*)0x7fff001fee7e = t635;
    *(uint8_t*)0x7fff001fee7d = t636;
    *(uint8_t*)0x7fff001fee7c = t637;
    *(uint8_t*)0x7fff001fee7b = t638;
    *(uint8_t*)0x7fff001fee7a = t639;
    *(uint8_t*)0x7fff001fee79 = t640;
    *(uint64_t*)0x7fff001fee78 = v6296;

    // 0x180b69b4c: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t641;
    *(uint8_t*)0x7fff001fedee = t642;
    *(uint8_t*)0x7fff001feded = t643;
    *(uint8_t*)0x7fff001fedec = t644;
    *(uint8_t*)0x7fff001fedeb = t645;
    *(uint8_t*)0x7fff001fedea = t646;
    *(uint8_t*)0x7fff001fede9 = t647;
    *(uint64_t*)0x7fff001fede8 = v6423;

    // 0x180b69bc8: mov qword ptr [rcx + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t648;
    *(uint8_t*)0x7fff001feebe = t649;
    *(uint8_t*)0x7fff001feebd = t650;
    *(uint8_t*)0x7fff001feebc = t651;
    *(uint8_t*)0x7fff001feebb = t652;
    *(uint8_t*)0x7fff001feeba = t653;
    *(uint8_t*)0x7fff001feeb9 = t654;
    *(uint64_t*)0x7fff001feeb8 = v6603;

    // 0x180b69c1a: mov qword ptr [rcx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t655;
    *(uint8_t*)0x7fff001feec6 = t656;
    *(uint8_t*)0x7fff001feec5 = t657;
    *(uint8_t*)0x7fff001feec4 = t658;
    *(uint8_t*)0x7fff001feec3 = t659;
    *(uint8_t*)0x7fff001feec2 = t660;
    *(uint8_t*)0x7fff001feec1 = t661;
    *(uint64_t*)0x7fff001feec0 = v6700;

    // 0x180b69c35: mov qword ptr [rcx + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t662;
    *(uint8_t*)0x7fff001feefe = t663;
    *(uint8_t*)0x7fff001feefd = t664;
    *(uint8_t*)0x7fff001feefc = t665;
    *(uint8_t*)0x7fff001feefb = t666;
    *(uint8_t*)0x7fff001feefa = t667;
    *(uint8_t*)0x7fff001feef9 = t668;
    *(uint64_t*)0x7fff001feef8 = v6743;

    // 0x180b69c6e: mov qword ptr [rcx + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t669;
    *(uint8_t*)0x7fff001fef0e = t670;
    *(uint8_t*)0x7fff001fef0d = t671;
    *(uint8_t*)0x7fff001fef0c = t672;
    *(uint8_t*)0x7fff001fef0b = t673;
    *(uint8_t*)0x7fff001fef0a = t674;
    *(uint8_t*)0x7fff001fef09 = t675;
    *(uint64_t*)0x7fff001fef08 = v6805;

    // 0x180b69c87: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t676;
    *(uint8_t*)0x7fff001fef66 = t677;
    *(uint8_t*)0x7fff001fef65 = t678;
    *(uint8_t*)0x7fff001fef64 = t679;
    *(uint8_t*)0x7fff001fef63 = t680;
    *(uint8_t*)0x7fff001fef62 = t681;
    *(uint8_t*)0x7fff001fef61 = t682;
    *(uint64_t*)0x7fff001fef60 = v6852;

    // 0x180b69d29: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7068;

    // 0x180b69d50: cmp eax, edx
    *(bytes<0>*)<sym> = 0x9f61c4;

    // 0x180b69d6c: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x3241eb;

    // 0x180b69e15: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7377;

    // 0x180b69e59: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v7442;

    // 0x180b69e68: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x2a;
    *(uint8_t*)0x7fff001feff6 = 0x68;
    *(uint8_t*)0x7fff001feff5 = 0xc4;
    *(uint8_t*)0x7fff001feff4 = 0xa8;
    *(uint8_t*)0x7fff001feff3 = 0xac;
    *(uint8_t*)0x7fff001feff2 = 0xd2;
    *(uint8_t*)0x7fff001feff1 = 0x5e;
    *(uint64_t*)0x7fff001feff0 = v7461;

    // 0x180f1d50c: push rbp
    *(uint8_t*)0x7fff001fee37 = t683;
    *(uint8_t*)0x7fff001fee36 = t684;
    *(uint8_t*)0x7fff001fee35 = t685;
    *(uint8_t*)0x7fff001fee34 = t686;
    *(uint8_t*)0x7fff001fee33 = t687;
    *(uint8_t*)0x7fff001fee32 = t688;
    *(uint8_t*)0x7fff001fee31 = t689;
    *(uint64_t*)0x7fff001fee30 = v7662;

    // 0x180f1d517: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v6708;

    // 0x180f1d522: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xa9;
    *(uint8_t*)0x7fff001fed76 = 0xe3;
    *(uint8_t*)0x7fff001fed75 = 0x65;
    *(uint8_t*)0x7fff001fed74 = 0x12;
    *(uint8_t*)0x7fff001fed73 = 0xe4;
    *(uint8_t*)0x7fff001fed72 = 0x2e;
    *(uint8_t*)0x7fff001fed71 = 0x1d;
    *(uint64_t*)0x7fff001fed70 = v7700;

    // 0x180f1d52e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t690;
    *(uint8_t*)0x7fff001feda6 = t691;
    *(uint8_t*)0x7fff001feda5 = t692;
    *(uint8_t*)0x7fff001feda4 = t693;
    *(uint8_t*)0x7fff001feda3 = t694;
    *(uint8_t*)0x7fff001feda2 = t695;
    *(uint8_t*)0x7fff001feda1 = t696;
    *(uint64_t*)0x7fff001feda0 = v7713;

    // 0x180f1d556: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7b65fbfc214b0e44;

    // 0x180f1d55f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7754;

    // 0x180f1d577: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa4306064fde525ba;

    // 0x180f1d57d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7788;

    // 0x180f1d58b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa4306064fde525b9;

    // 0x180f1d591: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180f1d5cb: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t697;
    *(uint8_t*)0x7fff001fedd6 = t698;
    *(uint8_t*)0x7fff001fedd5 = t699;
    *(uint8_t*)0x7fff001fedd4 = t700;
    *(uint8_t*)0x7fff001fedd3 = t701;
    *(uint8_t*)0x7fff001fedd2 = t702;
    *(uint8_t*)0x7fff001fedd1 = t703;
    *(uint64_t*)0x7fff001fedd0 = v7880;

    // 0x180f1d5d4: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v7893;

    // 0x180f1d5e0: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t704;
    *(uint8_t*)0x7fff001fed86 = t705;
    *(uint8_t*)0x7fff001fed85 = t706;
    *(uint8_t*)0x7fff001fed84 = t707;
    *(uint8_t*)0x7fff001fed83 = t708;
    *(uint8_t*)0x7fff001fed82 = t709;
    *(uint8_t*)0x7fff001fed81 = t710;
    *(uint64_t*)0x7fff001fed80 = v7906;

    // 0x180f1d5ef: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t711;
    *(uint8_t*)0x7fff001fee06 = t712;
    *(uint8_t*)0x7fff001fee05 = t713;
    *(uint8_t*)0x7fff001fee04 = t714;
    *(uint8_t*)0x7fff001fee03 = t715;
    *(uint8_t*)0x7fff001fee02 = t716;
    *(uint8_t*)0x7fff001fee01 = t717;
    *(uint64_t*)0x7fff001fee00 = v7919;

    // 0x180f1d5fb: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t718;
    *(uint8_t*)0x7fff001fecce = t719;
    *(uint8_t*)0x7fff001feccd = t720;
    *(uint8_t*)0x7fff001feccc = t721;
    *(uint8_t*)0x7fff001feccb = t722;
    *(uint8_t*)0x7fff001fecca = t723;
    *(uint8_t*)0x7fff001fecc9 = t724;
    *(uint64_t*)0x7fff001fecc8 = v7932;

    // 0x180f1d60a: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t725;
    *(uint8_t*)0x7fff001fed8e = t726;
    *(uint8_t*)0x7fff001fed8d = t727;
    *(uint8_t*)0x7fff001fed8c = t728;
    *(uint8_t*)0x7fff001fed8b = t729;
    *(uint8_t*)0x7fff001fed8a = t730;
    *(uint8_t*)0x7fff001fed89 = t731;
    *(uint64_t*)0x7fff001fed88 = v7945;

    // 0x180f1d618: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t732;
    *(uint8_t*)0x7fff001fecc6 = t733;
    *(uint8_t*)0x7fff001fecc5 = t734;
    *(uint8_t*)0x7fff001fecc4 = t735;
    *(uint8_t*)0x7fff001fecc3 = t736;
    *(uint8_t*)0x7fff001fecc2 = t737;
    *(uint8_t*)0x7fff001fecc1 = t738;
    *(uint64_t*)0x7fff001fecc0 = v7958;

    // 0x180f1d626: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = t739;
    *(uint8_t*)0x7fff001fecd6 = t740;
    *(uint8_t*)0x7fff001fecd5 = t741;
    *(uint8_t*)0x7fff001fecd4 = t742;
    *(uint8_t*)0x7fff001fecd3 = t743;
    *(uint8_t*)0x7fff001fecd2 = t744;
    *(uint8_t*)0x7fff001fecd1 = t745;
    *(uint64_t*)0x7fff001fecd0 = v7971;

    // 0x180f1d634: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v7984;

    // 0x180f1d649: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x2d;
    *(uint8_t*)0x7fff001fed96 = 0x2a;
    *(uint8_t*)0x7fff001fed95 = 0x8e;
    *(uint8_t*)0x7fff001fed94 = 0x6;
    *(uint8_t*)0x7fff001fed93 = 0x5f;
    *(uint8_t*)0x7fff001fed92 = 0x86;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v7999;

    // 0x180f1d657: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t746;
    *(uint8_t*)0x7fff001fedbe = t747;
    *(uint8_t*)0x7fff001fedbd = t748;
    *(uint8_t*)0x7fff001fedbc = t749;
    *(uint8_t*)0x7fff001fedbb = t750;
    *(uint8_t*)0x7fff001fedba = t751;
    *(uint8_t*)0x7fff001fedb9 = t752;
    *(uint64_t*)0x7fff001fedb8 = v8012;

    // 0x180f1d665: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecb7 = t746;
    *(uint8_t*)0x7fff001fecb6 = t747;
    *(uint8_t*)0x7fff001fecb5 = t748;
    *(uint8_t*)0x7fff001fecb4 = t749;
    *(uint8_t*)0x7fff001fecb3 = t750;
    *(uint8_t*)0x7fff001fecb2 = t751;
    *(uint8_t*)0x7fff001fecb1 = t752;
    *(uint64_t*)0x7fff001fecb0 = v8012;

    // 0x180f1d69d: mov qword ptr [rdi + rsi], r13
    *(uint8_t*)0x7fff001fecb7 = t718;
    *(uint8_t*)0x7fff001fecb6 = t719;
    *(uint8_t*)0x7fff001fecb5 = t720;
    *(uint8_t*)0x7fff001fecb4 = t721;
    *(uint8_t*)0x7fff001fecb3 = t722;
    *(uint8_t*)0x7fff001fecb2 = t723;
    *(uint8_t*)0x7fff001fecb1 = t724;
    *(uint64_t*)0x7fff001fecb0 = v7932;

    // 0x180f1d6d5: mov qword ptr [rdi + rsi], r12
    *(uint8_t*)0x7fff001fecb7 = t725;
    *(uint8_t*)0x7fff001fecb6 = t726;
    *(uint8_t*)0x7fff001fecb5 = t727;
    *(uint8_t*)0x7fff001fecb4 = t728;
    *(uint8_t*)0x7fff001fecb3 = t729;
    *(uint8_t*)0x7fff001fecb2 = t730;
    *(uint8_t*)0x7fff001fecb1 = t731;
    *(uint64_t*)0x7fff001fecb0 = v7945;

    // 0x180f1d70d: mov qword ptr [rdi + rsi], r14
    *(uint64_t*)0x7fff001fecb0 = v7984;

    // 0x180f1d745: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001fecb7 = t753;
    *(uint8_t*)0x7fff001fecb6 = t754;
    *(uint8_t*)0x7fff001fecb5 = t755;
    *(uint8_t*)0x7fff001fecb4 = t756;
    *(uint8_t*)0x7fff001fecb3 = t757;
    *(uint8_t*)0x7fff001fecb2 = t758;
    *(uint8_t*)0x7fff001fecb1 = t759;
    *(uint64_t*)0x7fff001fecb0 = v7997;

    // 0x180f1d74c: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t753;
    *(uint8_t*)0x7fff001fedae = t754;
    *(uint8_t*)0x7fff001fedad = t755;
    *(uint8_t*)0x7fff001fedac = t756;
    *(uint8_t*)0x7fff001fedab = t757;
    *(uint8_t*)0x7fff001fedaa = t758;
    *(uint8_t*)0x7fff001feda9 = t759;
    *(uint64_t*)0x7fff001feda8 = v7997;

    // 0x180f1d78e: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecb7 = t760;
    *(uint8_t*)0x7fff001fecb6 = t761;
    *(uint8_t*)0x7fff001fecb5 = t762;
    *(uint8_t*)0x7fff001fecb4 = t763;
    *(uint8_t*)0x7fff001fecb3 = t764;
    *(uint8_t*)0x7fff001fecb2 = t765;
    *(uint8_t*)0x7fff001fecb1 = t766;
    *(uint64_t*)0x7fff001fecb0 = v8350;

    // 0x180f1d7c6: mov qword ptr [rdi + rsi], r15
    *(uint8_t*)0x7fff001fecb7 = t739;
    *(uint8_t*)0x7fff001fecb6 = t740;
    *(uint8_t*)0x7fff001fecb5 = t741;
    *(uint8_t*)0x7fff001fecb4 = t742;
    *(uint8_t*)0x7fff001fecb3 = t743;
    *(uint8_t*)0x7fff001fecb2 = t744;
    *(uint8_t*)0x7fff001fecb1 = t745;
    *(uint64_t*)0x7fff001fecb0 = v7971;

    // 0x180f1d7fa: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x3;
    *(uint8_t*)0x7fff001fecbe = 0xfa;
    *(uint8_t*)0x7fff001fecbd = 0xe9;
    *(uint8_t*)0x7fff001fecbc = 0xbd;
    *(uint8_t*)0x7fff001fecbb = 0xc2;
    *(uint8_t*)0x7fff001fecba = 0x23;
    *(uint8_t*)0x7fff001fecb9 = 0x55;
    *(uint64_t*)0x7fff001fecb8 = v8464;

    // 0x180f1d805: mov qword ptr [r8 + rdi], r11
    *(uint8_t*)0x7fff001fecb7 = t697;
    *(uint8_t*)0x7fff001fecb6 = t698;
    *(uint8_t*)0x7fff001fecb5 = t699;
    *(uint8_t*)0x7fff001fecb4 = t700;
    *(uint8_t*)0x7fff001fecb3 = t701;
    *(uint8_t*)0x7fff001fecb2 = t702;
    *(uint8_t*)0x7fff001fecb1 = t703;
    *(uint64_t*)0x7fff001fecb0 = v7880;

    // 0x180f1d857: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fecb0 = v8556;

    // 0x180f1d893: mov qword ptr [rax + r9], rdi
    *(uint64_t*)0x7fff001fecb0 = v8537;

    // 0x180f1d8fc: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x21;
    *(uint8_t*)0x7fff001fece6 = 0x19;
    *(uint8_t*)0x7fff001fece5 = 0xe9;
    *(uint8_t*)0x7fff001fece4 = 0xa5;
    *(uint8_t*)0x7fff001fece3 = 0x5c;
    *(uint8_t*)0x7fff001fece2 = 0xc4;
    *(uint8_t*)0x7fff001fece1 = 0xd9;
    *(uint64_t*)0x7fff001fece0 = v8730;

    // 0x180f1d939: mov qword ptr [rdi + rax], r8
    *(uint8_t*)0x7fff001fecb7 = 0xb3;
    *(uint8_t*)0x7fff001fecb6 = 0xf6;
    *(uint8_t*)0x7fff001fecb5 = 0x56;
    *(uint8_t*)0x7fff001fecb4 = 0x41;
    *(uint8_t*)0x7fff001fecb3 = 0x4e;
    *(uint8_t*)0x7fff001fecb2 = 0x3;
    *(uint8_t*)0x7fff001fecb1 = 0x1a;
    *(uint64_t*)0x7fff001fecb0 = v8792;

    // 0x180f1d956: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf488326b2c58e8e1;

    // 0x180f1d95d: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8849;

    // 0x180f1d96d: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xf488326b2c58e8e2;

    // 0x180f1da1b: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v9069;

    // 0x180f1da40: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t767;
    *(uint8_t*)0x7fff001fed06 = t768;
    *(uint8_t*)0x7fff001fed05 = t769;
    *(uint8_t*)0x7fff001fed04 = t770;
    *(uint8_t*)0x7fff001fed03 = t771;
    *(uint8_t*)0x7fff001fed02 = t772;
    *(uint8_t*)0x7fff001fed01 = t773;
    *(uint64_t*)0x7fff001fed00 = v9111;

    // 0x180f1da4d: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t774;
    *(uint8_t*)0x7fff001fecee = t775;
    *(uint8_t*)0x7fff001feced = t776;
    *(uint8_t*)0x7fff001fecec = t777;
    *(uint8_t*)0x7fff001feceb = t778;
    *(uint8_t*)0x7fff001fecea = t779;
    *(uint8_t*)0x7fff001fece9 = t780;
    *(uint64_t*)0x7fff001fece8 = v9131;

    // 0x180f1da88: mov qword ptr [rsi + rdi], rdx
    *(uint8_t*)0x1c7 = 0x0;
    *(uint8_t*)0x1c6 = 0x0;
    *(uint8_t*)0x1c5 = 0x0;
    *(uint8_t*)0x1c4 = 0x0;
    *(uint8_t*)0x1c3 = 0x0;
    *(uint8_t*)0x1c2 = 0x0;
    *(uint8_t*)0x1c1 = 0x0;
    *(uint64_t*)0x1c0 = v9197;

    // 0x180f1dab6: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v9259;

    // 0x180f1db0e: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v9368;

    // 0x180f1db3c: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v9428;

    // 0x180f1db6a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v9488;

    // 0x180f1db95: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v7769;

    // 0x180f1db9f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v9559;

    // 0x180f1dbca: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x12;
    *(uint8_t*)0x7fff001fecf6 = 0x59;
    *(uint8_t*)0x7fff001fecf5 = 0x62;
    *(uint8_t*)0x7fff001fecf4 = 0x5;
    *(uint8_t*)0x7fff001fecf3 = 0x6;
    *(uint8_t*)0x7fff001fecf2 = 0x5b;
    *(uint8_t*)0x7fff001fecf1 = 0xbd;
    *(uint64_t*)0x7fff001fecf0 = v9617;

    // 0x180f1dcf9: cmp r15, rcx
    *(bytes<0>*)<sym> = t781;

    // 0x180f1dd04: and ecx, edx
    *(bytes<0>*)<sym> = t782;

    // 0x180f1ddbe: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x80;

    // 0x180f1ddca: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10197;

    // 0x180f1ddd8: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t783;
    *(uint8_t*)0x7fff001fed0e = t784;
    *(uint8_t*)0x7fff001fed0d = t785;
    *(uint8_t*)0x7fff001fed0c = t786;
    *(uint8_t*)0x7fff001fed0b = t787;
    *(uint8_t*)0x7fff001fed0a = t788;
    *(uint8_t*)0x7fff001fed09 = t789;
    *(uint64_t*)0x7fff001fed08 = v9991;

    // 0x180f1de30: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x53089f8e45656ae4;

    // 0x180f1de64: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10385;

    // 0x180f1df23: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t790;
    *(uint8_t*)0x7fff001fed26 = t791;
    *(uint8_t*)0x7fff001fed25 = t792;
    *(uint8_t*)0x7fff001fed24 = t793;
    *(uint8_t*)0x7fff001fed23 = t794;
    *(uint8_t*)0x7fff001fed22 = t795;
    *(uint8_t*)0x7fff001fed21 = t796;
    *(uint64_t*)0x7fff001fed20 = v10614;

    // 0x180f1df6c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t797;
    *(uint8_t*)0x7fff001fed1e = t798;
    *(uint8_t*)0x7fff001fed1d = t799;
    *(uint8_t*)0x7fff001fed1c = t800;
    *(uint8_t*)0x7fff001fed1b = t801;
    *(uint8_t*)0x7fff001fed1a = t802;
    *(uint8_t*)0x7fff001fed19 = t803;
    *(uint64_t*)0x7fff001fed18 = v10696;

    // 0x180f1df8d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t804;
    *(uint8_t*)0x7fff001fed2e = t805;
    *(uint8_t*)0x7fff001fed2d = t806;
    *(uint8_t*)0x7fff001fed2c = t807;
    *(uint8_t*)0x7fff001fed2b = t808;
    *(uint8_t*)0x7fff001fed2a = t809;
    *(uint8_t*)0x7fff001fed29 = t810;
    *(uint64_t*)0x7fff001fed28 = v10736;

    // 0x180f1dfa0: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x4c;
    *(uint8_t*)0x7fff001fedce = 0x40;
    *(uint8_t*)0x7fff001fedcd = 0xe7;
    *(uint8_t*)0x7fff001fedcc = 0x65;
    *(uint8_t*)0x7fff001fedcb = 0xd4;
    *(uint8_t*)0x7fff001fedca = 0x12;
    *(uint8_t*)0x7fff001fedc9 = 0x2c;
    *(uint64_t*)0x7fff001fedc8 = v10195;

    // 0x180f1dfb4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10790;

    // 0x180f1e004: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t811;
    *(uint8_t*)0x7fff001fed16 = t812;
    *(uint8_t*)0x7fff001fed15 = t813;
    *(uint8_t*)0x7fff001fed14 = t814;
    *(uint8_t*)0x7fff001fed13 = t815;
    *(uint8_t*)0x7fff001fed12 = t816;
    *(uint8_t*)0x7fff001fed11 = t817;
    *(uint64_t*)0x7fff001fed10 = v10885;

    // 0x180f1e0c5: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10827;

    // 0x180f1e0f0: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11162;

    // 0x180f1e13a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6887aff4b3705b44;

    // 0x180f1e14f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11267;

    // 0x180f1e176: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11288;

    // 0x180f1e18f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11305;

    // 0x180f1e1a5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11322;

    // 0x180f1e1be: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11339;

    // 0x180f1e235: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11365;

    // 0x180f1e23c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t818;
    *(uint8_t*)0x7fff001fee1e = t819;
    *(uint8_t*)0x7fff001fee1d = t820;
    *(uint8_t*)0x7fff001fee1c = t821;
    *(uint8_t*)0x7fff001fee1b = t822;
    *(uint8_t*)0x7fff001fee1a = t823;
    *(uint8_t*)0x7fff001fee19 = t824;
    *(uint64_t*)0x7fff001fee18 = v11508;

    // 0x180f1e25f: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11550;

    // 0x180f1e26c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11570;

    // 0x180f1e2bf: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11690;

    // 0x180f1e2c7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11709;

    // 0x180f1e2d8: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11539;

    // 0x180f1e2fd: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t825;
    *(uint8_t*)0x7fff001fedde = t826;
    *(uint8_t*)0x7fff001feddd = t827;
    *(uint8_t*)0x7fff001feddc = t828;
    *(uint8_t*)0x7fff001feddb = t829;
    *(uint8_t*)0x7fff001fedda = t830;
    *(uint8_t*)0x7fff001fedd9 = t831;
    *(uint64_t*)0x7fff001fedd8 = v11797;

    // 0x180f1e3f3: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t832;
    *(uint8_t*)0x7fff001fee06 = t833;
    *(uint8_t*)0x7fff001fee05 = t834;
    *(uint8_t*)0x7fff001fee04 = t835;
    *(uint8_t*)0x7fff001fee03 = t836;
    *(uint8_t*)0x7fff001fee02 = t837;
    *(uint8_t*)0x7fff001fee01 = t838;
    *(uint64_t*)0x7fff001fee00 = v12089;

    // 0x180f1e449: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12208;

    // 0x180f1e44d: mov ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t839;

    // 0x180f1e46b: cmp rcx, 0x1f
    *(bytes<0>*)<sym> = t840;

    // 0x180f1e473: cmp rcx, rdx
    *(bytes<0>*)<sym> = t841;

    // 0x180f1e476: sbb r10d, 0
    *(bytes<0>*)<sym> = t842;

    // 0x180f1e55c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12505;

    // 0x180f1e566: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12620;

    // 0x180f1e629: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t843;
    *(uint8_t*)0x7fff001fee46 = t844;
    *(uint8_t*)0x7fff001fee45 = t845;
    *(uint8_t*)0x7fff001fee44 = t846;
    *(uint8_t*)0x7fff001fee43 = t847;
    *(uint8_t*)0x7fff001fee42 = t848;
    *(uint8_t*)0x7fff001fee41 = t849;
    *(uint64_t*)0x7fff001fee40 = v12783;

    // 0x180f1e630: mov qword ptr [r14 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12796;

    // 0x180f1e638: mov qword ptr [r14 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t850;
    *(uint8_t*)0x7fff001fee7e = t851;
    *(uint8_t*)0x7fff001fee7d = t852;
    *(uint8_t*)0x7fff001fee7c = t853;
    *(uint8_t*)0x7fff001fee7b = t854;
    *(uint8_t*)0x7fff001fee7a = t855;
    *(uint8_t*)0x7fff001fee79 = t856;
    *(uint64_t*)0x7fff001fee78 = v12809;

    // 0x180f1e63c: mov qword ptr [r14 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t857;
    *(uint8_t*)0x7fff001feebe = t858;
    *(uint8_t*)0x7fff001feebd = t859;
    *(uint8_t*)0x7fff001feebc = t860;
    *(uint8_t*)0x7fff001feebb = t861;
    *(uint8_t*)0x7fff001feeba = t862;
    *(uint8_t*)0x7fff001feeb9 = t863;
    *(uint64_t*)0x7fff001feeb8 = v11974;

    // 0x180f1e644: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t864;
    *(uint8_t*)0x7fff001feec6 = t865;
    *(uint8_t*)0x7fff001feec5 = t866;
    *(uint8_t*)0x7fff001feec4 = t867;
    *(uint8_t*)0x7fff001feec3 = t868;
    *(uint8_t*)0x7fff001feec2 = t869;
    *(uint8_t*)0x7fff001feec1 = t870;
    *(uint64_t*)0x7fff001feec0 = v12833;

    // 0x180f1e64b: mov qword ptr [r14 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v12154;

    // 0x180f1e656: mov qword ptr [r14 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v12857;

    // 0x180f1e65d: mov qword ptr [r14 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t871;
    *(uint8_t*)0x7fff001fef0e = t872;
    *(uint8_t*)0x7fff001fef0d = t873;
    *(uint8_t*)0x7fff001fef0c = t874;
    *(uint8_t*)0x7fff001fef0b = t875;
    *(uint8_t*)0x7fff001fef0a = t876;
    *(uint8_t*)0x7fff001fef09 = t877;
    *(uint64_t*)0x7fff001fef08 = v12343;

    // 0x180f1e664: mov qword ptr [r14 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12455;

    // 0x180f1e66b: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v12525;

    // 0x180f1e679: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v12903;

    // 0x180f1e680: mov qword ptr [r14 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12699;

    // 0x180f1e68f: movzx eax, al
    *(bytes<0>*)<sym> = t878;
    *(bytes<0>*)<sym> = t879;

    // 0x180f1e6b0: mov qword ptr [r14 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t880;
    *(uint8_t*)0x7fff001fefbe = t881;
    *(uint8_t*)0x7fff001fefbd = t882;
    *(uint8_t*)0x7fff001fefbc = t883;
    *(uint8_t*)0x7fff001fefbb = t884;
    *(uint8_t*)0x7fff001fefba = t885;
    *(uint8_t*)0x7fff001fefb9 = t886;
    *(uint64_t*)0x7fff001fefb8 = v12976;

    // 0x180f1e6c9: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v13009;

    // 0x180f1e756: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x2;
    *(uint64_t*)0x7fff001fefe0 = v13139;

    // 0x180f1e764: mov qword ptr [r14 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t887;
    *(uint8_t*)0x7fff001fefee = t888;
    *(uint8_t*)0x7fff001fefed = t889;
    *(uint8_t*)0x7fff001fefec = t890;
    *(uint8_t*)0x7fff001fefeb = t891;
    *(uint8_t*)0x7fff001fefea = t892;
    *(uint8_t*)0x7fff001fefe9 = t893;
    *(uint64_t*)0x7fff001fefe8 = v13158;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v13375;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t894;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff257 = v12985;
    *(uint8_t*)0x7fff001ff256 = v12986;
    *(uint8_t*)0x7fff001ff255 = v12987;
    *(uint8_t*)0x7fff001ff254 = v12988;
    *(uint8_t*)0x7fff001ff253 = v12989;
    *(uint8_t*)0x7fff001ff252 = v12990;
    *(uint8_t*)0x7fff001ff251 = v12991;
    *(uint8_t*)0x7fff001ff24f = v12917;
    *(uint8_t*)0x7fff001ff24e = v12918;
    *(uint8_t*)0x7fff001ff24d = v12919;
    *(uint8_t*)0x7fff001ff24c = v12920;
    *(uint8_t*)0x7fff001ff24b = v12921;
    *(uint8_t*)0x7fff001ff24a = v12922;
    *(uint8_t*)0x7fff001ff249 = v12923;
    *(uint128_t*)0x7fff001ff248 = v13461;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint8_t*)0x7fff001ff240 = 0x0;
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint128_t*)0x7fff001ff238 = 0x0;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x0;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t895;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff217 = v2554;
    *(uint8_t*)0x7fff001ff216 = v2555;
    *(uint8_t*)0x7fff001ff215 = v2556;
    *(uint8_t*)0x7fff001ff214 = v2557;
    *(uint8_t*)0x7fff001ff213 = v2558;
    *(uint8_t*)0x7fff001ff212 = v2559;
    *(uint8_t*)0x7fff001ff211 = v2560;
    *(uint8_t*)0x7fff001ff210 = v2561;
    *(uint8_t*)0x7fff001ff20f = v2535;
    *(uint8_t*)0x7fff001ff20e = v2536;
    *(uint8_t*)0x7fff001ff20d = v2537;
    *(uint8_t*)0x7fff001ff20c = v2538;
    *(uint8_t*)0x7fff001ff20b = v2539;
    *(uint8_t*)0x7fff001ff20a = v2540;
    *(uint8_t*)0x7fff001ff209 = v2541;
    *(uint128_t*)0x7fff001ff208 = v13582;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint8_t*)0x7fff001ff1d0 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint128_t*)0x7fff001ff1c8 = 0x0;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t896;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1a7 = v12871;
    *(uint8_t*)0x7fff001ff1a6 = v12872;
    *(uint8_t*)0x7fff001ff1a5 = v12873;
    *(uint8_t*)0x7fff001ff1a4 = v12874;
    *(uint8_t*)0x7fff001ff1a3 = v12875;
    *(uint8_t*)0x7fff001ff1a2 = v12876;
    *(uint8_t*)0x7fff001ff1a1 = v12877;
    *(uint8_t*)0x7fff001ff1a0 = v12878;
    *(uint8_t*)0x7fff001ff19f = v2401;
    *(uint8_t*)0x7fff001ff19e = v2402;
    *(uint8_t*)0x7fff001ff19d = v2403;
    *(uint8_t*)0x7fff001ff19c = v2404;
    *(uint8_t*)0x7fff001ff19b = v2405;
    *(uint8_t*)0x7fff001ff19a = v2406;
    *(uint8_t*)0x7fff001ff199 = v2407;
    *(uint128_t*)0x7fff001ff198 = v13793;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t897;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff167 = v2316;
    *(uint8_t*)0x7fff001ff166 = v2317;
    *(uint8_t*)0x7fff001ff165 = v2318;
    *(uint8_t*)0x7fff001ff164 = v2319;
    *(uint8_t*)0x7fff001ff163 = v2320;
    *(uint8_t*)0x7fff001ff162 = v2321;
    *(uint8_t*)0x7fff001ff161 = v2322;
    *(uint8_t*)0x7fff001ff160 = v2323;
    *(uint8_t*)0x7fff001ff15f = v12836;
    *(uint8_t*)0x7fff001ff15e = v12837;
    *(uint8_t*)0x7fff001ff15d = v12838;
    *(uint8_t*)0x7fff001ff15c = v12839;
    *(uint8_t*)0x7fff001ff15b = v12840;
    *(uint8_t*)0x7fff001ff15a = v12841;
    *(uint8_t*)0x7fff001ff159 = v12842;
    *(uint128_t*)0x7fff001ff158 = v13914;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t898;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff157 = v12823;
    *(uint8_t*)0x7fff001ff156 = v12824;
    *(uint8_t*)0x7fff001ff155 = v12825;
    *(uint8_t*)0x7fff001ff154 = v12826;
    *(uint8_t*)0x7fff001ff153 = v12827;
    *(uint8_t*)0x7fff001ff152 = v12828;
    *(uint8_t*)0x7fff001ff151 = v12829;
    *(uint8_t*)0x7fff001ff14f = v2275;
    *(uint8_t*)0x7fff001ff14e = v2276;
    *(uint8_t*)0x7fff001ff14d = v2277;
    *(uint8_t*)0x7fff001ff14c = v2278;
    *(uint8_t*)0x7fff001ff14b = v2279;
    *(uint8_t*)0x7fff001ff14a = v2280;
    *(uint8_t*)0x7fff001ff149 = v2281;
    *(uint128_t*)0x7fff001ff148 = v13945;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x1;
    *(uint8_t*)0x7fff001ff12b = 0x7f;
    *(uint8_t*)0x7fff001ff12a = 0xff;
    *(uint8_t*)0x7fff001ff129 = 0xb6;
    *(uint128_t*)0x7fff001ff128 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t899;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff117 = v12812;
    *(uint8_t*)0x7fff001ff116 = v12813;
    *(uint8_t*)0x7fff001ff115 = v12814;
    *(uint8_t*)0x7fff001ff114 = v12815;
    *(uint8_t*)0x7fff001ff113 = v12816;
    *(uint8_t*)0x7fff001ff112 = v12817;
    *(uint8_t*)0x7fff001ff111 = v12818;
    *(uint8_t*)0x7fff001ff10f = v2146;
    *(uint8_t*)0x7fff001ff10e = v2147;
    *(uint8_t*)0x7fff001ff10d = v2148;
    *(uint8_t*)0x7fff001ff10c = v2149;
    *(uint8_t*)0x7fff001ff10b = v2150;
    *(uint8_t*)0x7fff001ff10a = v2151;
    *(uint8_t*)0x7fff001ff109 = v2152;
    *(uint128_t*)0x7fff001ff108 = v14066;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t900;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v12799;
    *(uint8_t*)0x7fff001ff0e6 = v12800;
    *(uint8_t*)0x7fff001ff0e5 = v12801;
    *(uint8_t*)0x7fff001ff0e4 = v12802;
    *(uint8_t*)0x7fff001ff0e3 = v12803;
    *(uint8_t*)0x7fff001ff0e2 = v12804;
    *(uint8_t*)0x7fff001ff0e1 = v12805;
    *(uint8_t*)0x7fff001ff0df = v12786;
    *(uint8_t*)0x7fff001ff0de = v12787;
    *(uint8_t*)0x7fff001ff0dd = v12788;
    *(uint8_t*)0x7fff001ff0dc = v12789;
    *(uint8_t*)0x7fff001ff0db = v12790;
    *(uint8_t*)0x7fff001ff0da = v12791;
    *(uint8_t*)0x7fff001ff0d9 = v12792;
    *(uint128_t*)0x7fff001ff0d8 = v14157;

    // 0x180d7d22a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff0df = t901;
    *(uint8_t*)0x7fff001ff0de = t902;
    *(uint8_t*)0x7fff001ff0dd = t903;
    *(uint8_t*)0x7fff001ff0dc = t904;
    *(uint8_t*)0x7fff001ff0db = t905;
    *(uint8_t*)0x7fff001ff0da = t906;
    *(uint8_t*)0x7fff001ff0d9 = t907;
    *(uint64_t*)0x7fff001ff0d8 = v14212;

    // 0x180d7d23b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff27f = t908;
    *(uint8_t*)0x7fff001ff27e = t909;
    *(uint8_t*)0x7fff001ff27d = t910;
    *(uint8_t*)0x7fff001ff27c = t911;
    *(uint8_t*)0x7fff001ff27b = t912;
    *(uint8_t*)0x7fff001ff27a = t913;
    *(uint8_t*)0x7fff001ff279 = t914;
    *(uint64_t*)0x7fff001ff278 = v14233;

    // 0x18089efdb: push rbp
    *(uint8_t*)0x7fff001ff0c7 = t915;
    *(uint8_t*)0x7fff001ff0c6 = t916;
    *(uint8_t*)0x7fff001ff0c5 = t917;
    *(uint8_t*)0x7fff001ff0c4 = t918;
    *(uint8_t*)0x7fff001ff0c3 = t919;
    *(uint8_t*)0x7fff001ff0c2 = t920;
    *(uint8_t*)0x7fff001ff0c1 = t921;
    *(uint64_t*)0x7fff001ff0c0 = v13371;

    // 0x18089f099: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001ff0bf = t922;
    *(uint8_t*)0x7fff001ff0be = t923;
    *(uint8_t*)0x7fff001ff0bd = t924;
    *(uint8_t*)0x7fff001ff0bc = t925;
    *(uint8_t*)0x7fff001ff0bb = t926;
    *(uint8_t*)0x7fff001ff0ba = t927;
    *(uint8_t*)0x7fff001ff0b9 = t928;
    *(uint64_t*)0x7fff001ff0b8 = v14298;

    // 0x18089f119: cmp r9, rcx
    *(bytes<0>*)<sym> = t929;

    // 0x18089f11f: and eax, esi
    *(bytes<0>*)<sym> = t930;

    // 0x18089f134: cmp r10, rcx
    *(bytes<0>*)<sym> = t931;

    // 0x18089f140: mov ecx, edx
    *(bytes<0>*)<sym> = t932;

    // 0x18089f145: and ecx, 0xff
    *(bytes<0>*)<sym> = t933;

    // 0x18089f150: and edx, esi
    *(bytes<0>*)<sym> = t934;

    // 0x18089f155: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001ff06f = t935;
    *(uint8_t*)0x7fff001ff06e = t936;
    *(uint8_t*)0x7fff001ff06d = t937;
    *(uint8_t*)0x7fff001ff06c = t938;
    *(uint8_t*)0x7fff001ff06b = t939;
    *(uint8_t*)0x7fff001ff06a = t940;
    *(uint8_t*)0x7fff001ff069 = t941;
    *(uint64_t*)0x7fff001ff068 = v14708;

    // 0x18089f22c: mov qword ptr [rsp + 8], r13
    *(uint64_t*)0x7fff001ff050 = v14870;

    // 0x18089f270: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v15035;

    // 0x18089f2af: mov qword ptr [rsp + 0x68], r10
    *(uint8_t*)0x7fff001ff0b7 = 0x71;
    *(uint8_t*)0x7fff001ff0b6 = 0xa5;
    *(uint8_t*)0x7fff001ff0b5 = 0xfe;
    *(uint8_t*)0x7fff001ff0b4 = 0x59;
    *(uint8_t*)0x7fff001ff0b3 = 0xce;
    *(uint8_t*)0x7fff001ff0b2 = 0x33;
    *(uint8_t*)0x7fff001ff0b1 = 0x20;
    *(uint64_t*)0x7fff001ff0b0 = v15110;

    // 0x18089f2da: cmp r15, rcx
    *(bytes<0>*)<sym> = t942;

    // 0x18089f3bd: mov qword ptr [rsp + 0x58], r13
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x7f;
    *(uint8_t*)0x7fff001ff0a4 = 0xff;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x1f;
    *(uint8_t*)0x7fff001ff0a1 = 0xf0;
    *(uint64_t*)0x7fff001ff0a0 = v15095;

    // 0x18089f3c2: and r14d, eax
    *(bytes<0>*)<sym> = t943;

    // 0x18089f3c5: mov qword ptr [rsp + 0x60], r14
    *(uint8_t*)0x7fff001ff0af = t944;
    *(uint8_t*)0x7fff001ff0ae = t945;
    *(uint8_t*)0x7fff001ff0ad = t946;
    *(uint8_t*)0x7fff001ff0ac = t947;
    *(uint8_t*)0x7fff001ff0ab = t948;
    *(uint8_t*)0x7fff001ff0aa = t949;
    *(uint8_t*)0x7fff001ff0a9 = t950;
    *(uint64_t*)0x7fff001ff0a8 = v15444;

    // 0x18089f4e4: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint64_t*)0x7fff001ff058 = v15778;

    // 0x18089f51b: mov qword ptr [rsp], rbp
    *(uint8_t*)0x7fff001ff04f = t951;
    *(uint8_t*)0x7fff001ff04e = t952;
    *(uint8_t*)0x7fff001ff04d = t953;
    *(uint8_t*)0x7fff001ff04c = t954;
    *(uint8_t*)0x7fff001ff04b = t955;
    *(uint8_t*)0x7fff001ff04a = t956;
    *(uint8_t*)0x7fff001ff049 = t957;
    *(uint64_t*)0x7fff001ff048 = v15488;

    // 0x18089f53d: mov qword ptr [rsp + 0x50], r15
    *(uint8_t*)0x7fff001ff09f = t958;
    *(uint8_t*)0x7fff001ff09e = t959;
    *(uint8_t*)0x7fff001ff09d = t960;
    *(uint8_t*)0x7fff001ff09c = t961;
    *(uint8_t*)0x7fff001ff09b = t962;
    *(uint8_t*)0x7fff001ff09a = t963;
    *(uint8_t*)0x7fff001ff099 = t964;
    *(uint64_t*)0x7fff001ff098 = v14693;

    // 0x18089f542: cmp r15, rax
    *(bytes<0>*)<sym> = t965;

    // 0x18089f5f0: mov r9d, r15d
    *(bytes<0>*)<sym> = t966;

    // 0x18089f60c: movzx ebp, r9b
    *(bytes<0>*)<sym> = t967;
    *(bytes<0>*)<sym> = t968;

    // 0x18089f624: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001ff097 = t969;
    *(uint8_t*)0x7fff001ff096 = t970;
    *(uint8_t*)0x7fff001ff095 = t971;
    *(uint8_t*)0x7fff001ff094 = t972;
    *(uint8_t*)0x7fff001ff093 = t973;
    *(uint8_t*)0x7fff001ff092 = t974;
    *(uint8_t*)0x7fff001ff091 = t975;
    *(uint64_t*)0x7fff001ff090 = v15918;

    // 0x18089f65d: cmp r15, rcx
    *(bytes<0>*)<sym> = t976;

    // 0x18089f689: movzx ecx, dl
    *(bytes<0>*)<sym> = t977;
    *(bytes<0>*)<sym> = t978;

    // 0x18089f68c: and r9d, ecx
    *(bytes<0>*)<sym> = t979;

    // 0x18089f6a6: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001ff08f = t980;
    *(uint8_t*)0x7fff001ff08e = t981;
    *(uint8_t*)0x7fff001ff08d = t982;
    *(uint8_t*)0x7fff001ff08c = t983;
    *(uint8_t*)0x7fff001ff08b = t984;
    *(uint8_t*)0x7fff001ff08a = t985;
    *(uint8_t*)0x7fff001ff089 = t986;
    *(uint64_t*)0x7fff001ff088 = v16329;

    // 0x18089f6cd: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001ff087 = t987;
    *(uint8_t*)0x7fff001ff086 = t988;
    *(uint8_t*)0x7fff001ff085 = t989;
    *(uint8_t*)0x7fff001ff084 = t990;
    *(uint8_t*)0x7fff001ff083 = t991;
    *(uint8_t*)0x7fff001ff082 = t992;
    *(uint8_t*)0x7fff001ff081 = t993;
    *(uint64_t*)0x7fff001ff080 = v16392;

    // 0x18089f6ec: mov qword ptr [rsp], rax
    *(uint8_t*)0x7fff001ff04f = t994;
    *(uint8_t*)0x7fff001ff04e = t995;
    *(uint8_t*)0x7fff001ff04d = t996;
    *(uint8_t*)0x7fff001ff04c = t997;
    *(uint8_t*)0x7fff001ff04b = t998;
    *(uint8_t*)0x7fff001ff04a = t999;
    *(uint8_t*)0x7fff001ff049 = t1000;
    *(uint64_t*)0x7fff001ff048 = v16435;

    // 0x18089f732: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001ff07f = t1001;
    *(uint8_t*)0x7fff001ff07e = t1002;
    *(uint8_t*)0x7fff001ff07d = t1003;
    *(uint8_t*)0x7fff001ff07c = t1004;
    *(uint8_t*)0x7fff001ff07b = t1005;
    *(uint8_t*)0x7fff001ff07a = t1006;
    *(uint8_t*)0x7fff001ff079 = t1007;
    *(uint64_t*)0x7fff001ff078 = v16302;

    // 0x18089f76a: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001ff077 = t1008;
    *(uint8_t*)0x7fff001ff076 = t1009;
    *(uint8_t*)0x7fff001ff075 = t1010;
    *(uint8_t*)0x7fff001ff074 = t1011;
    *(uint8_t*)0x7fff001ff073 = t1012;
    *(uint8_t*)0x7fff001ff072 = t1013;
    *(uint8_t*)0x7fff001ff071 = t1014;
    *(uint64_t*)0x7fff001ff070 = v16592;

    // 0x18089f808: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x1;
    *(uint8_t*)0x7fff001ff053 = 0x7f;
    *(uint8_t*)0x7fff001ff052 = 0xff;
    *(uint8_t*)0x7fff001ff051 = 0xb6;
    *(uint64_t*)0x7fff001ff050 = v16783;

    // 0x18089f818: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001ff0df = t1015;
    *(uint8_t*)0x7fff001ff0de = t1016;
    *(uint8_t*)0x7fff001ff0dd = t1017;
    *(uint8_t*)0x7fff001ff0dc = t1018;
    *(uint8_t*)0x7fff001ff0db = t1019;
    *(uint8_t*)0x7fff001ff0da = t1020;
    *(uint8_t*)0x7fff001ff0d9 = t1021;
    *(uint64_t*)0x7fff001ff0d8 = v16798;

    // 0x18089f81b: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001ff0e7 = t1022;
    *(uint8_t*)0x7fff001ff0e6 = t1023;
    *(uint8_t*)0x7fff001ff0e5 = t1024;
    *(uint8_t*)0x7fff001ff0e4 = t1025;
    *(uint8_t*)0x7fff001ff0e3 = t1026;
    *(uint8_t*)0x7fff001ff0e2 = t1027;
    *(uint8_t*)0x7fff001ff0e1 = t1028;
    *(uint64_t*)0x7fff001ff0e0 = v16773;

    // 0x18089f8a5: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001ff117 = t1029;
    *(uint8_t*)0x7fff001ff116 = t1030;
    *(uint8_t*)0x7fff001ff115 = t1031;
    *(uint8_t*)0x7fff001ff114 = t1032;
    *(uint8_t*)0x7fff001ff113 = t1033;
    *(uint8_t*)0x7fff001ff112 = t1034;
    *(uint8_t*)0x7fff001ff111 = t1035;
    *(uint64_t*)0x7fff001ff110 = v16971;

    // 0x18089f91f: mov qword ptr [r15 + 0x78], rdx
    *(uint8_t*)0x7fff001ff157 = t1036;
    *(uint8_t*)0x7fff001ff156 = t1037;
    *(uint8_t*)0x7fff001ff155 = t1038;
    *(uint8_t*)0x7fff001ff154 = t1039;
    *(uint8_t*)0x7fff001ff153 = t1040;
    *(uint8_t*)0x7fff001ff152 = t1041;
    *(uint8_t*)0x7fff001ff151 = t1042;
    *(uint64_t*)0x7fff001ff150 = v17141;

    // 0x18089f99f: mov qword ptr [r15 + 0x80], rsi
    *(uint8_t*)0x7fff001ff15f = t1043;
    *(uint8_t*)0x7fff001ff15e = t1044;
    *(uint8_t*)0x7fff001ff15d = t1045;
    *(uint8_t*)0x7fff001ff15c = t1046;
    *(uint8_t*)0x7fff001ff15b = t1047;
    *(uint8_t*)0x7fff001ff15a = t1048;
    *(uint8_t*)0x7fff001ff159 = t1049;
    *(uint64_t*)0x7fff001ff158 = v17305;

    // 0x18089f9ab: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001ff257 = t1050;
    *(uint8_t*)0x7fff001ff256 = t1051;
    *(uint8_t*)0x7fff001ff255 = t1052;
    *(uint8_t*)0x7fff001ff254 = t1053;
    *(uint8_t*)0x7fff001ff253 = t1054;
    *(uint8_t*)0x7fff001ff252 = t1055;
    *(uint8_t*)0x7fff001ff251 = t1056;
    *(uint64_t*)0x7fff001ff250 = v17324;

    // 0x18089f9f6: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001ff277 = t1057;
    *(uint8_t*)0x7fff001ff276 = t1058;
    *(uint8_t*)0x7fff001ff275 = t1059;
    *(uint8_t*)0x7fff001ff274 = t1060;
    *(uint8_t*)0x7fff001ff273 = t1061;
    *(uint8_t*)0x7fff001ff272 = t1062;
    *(uint8_t*)0x7fff001ff271 = t1063;
    *(uint64_t*)0x7fff001ff270 = v17394;

    // 0x18089fa20: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff27f = t1064;
    *(uint8_t*)0x7fff001ff27e = t1065;
    *(uint8_t*)0x7fff001ff27d = t1066;
    *(uint8_t*)0x7fff001ff27c = t1067;
    *(uint8_t*)0x7fff001ff27b = t1068;
    *(uint8_t*)0x7fff001ff27a = t1069;
    *(uint8_t*)0x7fff001ff279 = t1070;
    *(uint64_t*)0x7fff001ff278 = v17439;

    // 0x1803a77a6: call 0x180390039
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x1;
    *(uint8_t*)0x7fff001ff0d3 = 0x80;
    *(uint8_t*)0x7fff001ff0d2 = 0x3a;
    *(uint8_t*)0x7fff001ff0d1 = 0x77;
    *(uint64_t*)0x7fff001ff0d0 = 0x1803a77ab;
```

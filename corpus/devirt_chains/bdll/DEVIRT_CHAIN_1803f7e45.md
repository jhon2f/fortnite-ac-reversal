# Devirtualized pseudocode — chain bdll_1803f7e45

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f7e45` |
| seed | `0x4be30a57ba88eb54` |
| insns_emulated | `4000` |
| expected_insns | `2163` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a580842a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2084 |
| raw mem_writes | 5238 |
| stmts after lifting | 3974 |
| constant-only writes before fold | 2023 |
| constant-only writes after fold  | 2023 |
| byte-stores coalesced | 185 |
| stmts killed by DCE | 1494 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.31 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a580842c
```

## CSE common sub-expressions

```
    t1 = (v6595 ^ v6593)
    t2 = (v6597 * v6593)
    t3 = (v6608 >> 0x3c)
    t4 = (v6617 >> 0x20)
    t5 = (v6619 >> (zext<64>(extract<7:0>(v6610)) & 0x3f))
    t6 = (v6626 ^ v6604)
    t7 = (v6642 ^ v6640)
    t8 = (v6644 * v6640)
    t9 = (v6655 >> 0x3c)
   t10 = (v6664 >> 0x20)
   t11 = (v6666 >> (zext<64>(extract<7:0>(v6657)) & 0x3f))
   t12 = (v6633 * v6593)
   t13 = (v6673 ^ v6651)
   t14 = (v6684 * v6640)
   t15 = (v6680 ^ v6691)
   t16 = (v6715 ^ v6702)
   t17 = (v6717 * v6702)
   t18 = (v6728 >> 0x3c)
   t19 = (v6737 >> 0x20)
   t20 = (v6739 >> (zext<64>(extract<7:0>(v6730)) & 0x3f))
   t21 = (v6753 ^ v6695)
   t22 = (v6746 ^ v6724)
   t23 = (v6762 * v6702)
   t24 = (v6769 ^ v6691)
   t25 = (v6791 ^ v6773)
   t26 = (v6793 | v6755)
   t27 = (v6591 ^ v6807)
   t28 = (v6809 * v6807)
   t29 = (v6820 >> 0x3c)
   t30 = (v6829 >> 0x20)
   t31 = (v6831 >> (zext<64>(extract<7:0>(v6822)) & 0x3f))
   t32 = (v6838 ^ v6816)
   t33 = (v6845 * v6807)
   t34 = (v6852 ^ v6691)
   t35 = (v6863 ^ v6856)
   t36 = (v6865 | v6800)
   t37 = concat(0x0, ((v6886 == 1) ? 0x1 : 0x0))
   t38 = (v7613 - v7107)
   t39 = (v7639 + v7107)
   t40 = -(v7086)
   t41 = (v7754 ^ v7752)
   t42 = (v7756 * v7752)
   t43 = (v7767 >> 0x3c)
   t44 = (v7776 >> 0x20)
   t45 = (v7778 >> (zext<64>(extract<7:0>(v7769)) & 0x3f))
   t46 = (v7792 + v7086)
   t47 = (v7785 ^ v7763)
   t48 = (v7804 * v7752)
   t49 = (v7817 ^ v7815)
   t50 = (v7819 * v7815)
   t51 = (v7830 >> 0x3c)
   t52 = (v7839 >> 0x20)
   t53 = (v7841 >> (zext<64>(extract<7:0>(v7832)) & 0x3f))
   t54 = (v7848 ^ v7826)
   t55 = (v7855 * v7815)
   t56 = (v7811 ^ v7862)
   t57 = (v7875 ^ v7873)
   t58 = (v7877 * v7873)
   t59 = (v7888 >> 0x3c)
   t60 = (v7897 >> 0x20)
   t61 = (v7899 >> (zext<64>(extract<7:0>(v7890)) & 0x3f))
   t62 = (v7913 + v7866)
   t63 = (v7906 ^ v7884)
   t64 = (v7923 * v7873)
   t65 = (v7930 ^ v7862)
   t66 = (v7943 ^ v7941)
   t67 = (v7945 * v7941)
   t68 = (v7956 >> 0x3c)
   t69 = (v7965 >> 0x20)
   t70 = (v7967 >> (zext<64>(extract<7:0>(v7958)) & 0x3f))
   t71 = (v7981 ^ v7934)
   t72 = (v7974 ^ v7952)
   t73 = (v7990 * v7941)
   t74 = (v7997 ^ v7862)
   t75 = (v8008 ^ v8001)
   t76 = (v8010 | v7983)
   t77 = concat(0x0, ((v8062 == 1) ? 0x1 : 0x0))
   t78 = (v7090 ^ v8066)
   t79 = (v8068 * v8066)
   t80 = (v8079 >> 0x3c)
   t81 = (v8088 >> 0x20)
   t82 = (v8090 >> (zext<64>(extract<7:0>(v8081)) & 0x3f))
   t83 = (v8097 ^ v8075)
   t84 = (v8104 * v8066)
   t85 = (v8111 ^ v7862)
   t86 = concat(0x0, ((v8130 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v8136)
   t88 = (v8159 ^ v8155)
   t89 = (v8161 * v8155)
   t90 = (v8172 >> 0x3c)
   t91 = (v8181 >> 0x20)
   t92 = (v8183 >> (zext<64>(extract<7:0>(v8174)) & 0x3f))
   t93 = (v8199 ^ v8197)
   t94 = (v8201 * v8197)
   t95 = (v8212 >> 0x3c)
   t96 = (v8221 >> 0x20)
   t97 = (v8223 >> (zext<64>(extract<7:0>(v8214)) & 0x3f))
   t98 = (v8190 ^ v8168)
   t99 = (v8237 * v8155)
  t100 = (v8230 ^ v8208)
  t101 = (v8248 * v8197)
  t102 = (v8244 ^ v8255)
  t103 = (v8266 ^ v8259)
  t104 = (v8277 ^ v8275)
  t105 = (v8279 * v8275)
  t106 = (v8290 >> 0x3c)
  t107 = (v8299 >> 0x20)
  t108 = (v8301 >> (zext<64>(extract<7:0>(v8292)) & 0x3f))
  t109 = (v8308 ^ v8286)
  t110 = (v8315 * v8275)
  t111 = (v8322 ^ v8255)
  t112 = (v8333 ^ v8326)
  t113 = (v7915 * v8137)
  t114 = (v8368 - v8342)
  t115 = (v8335 | v8268)
  t116 = concat(extract<63:8>(v8268), ((v8387 == 1) ? 0x1 : 0x0))
  t117 = (v8404 ^ v8402)
  t118 = (v8406 * v8402)
  t119 = (v8417 >> 0x3c)
  t120 = (v8426 >> 0x20)
  t121 = (v8428 >> (zext<64>(extract<7:0>(v8419)) & 0x3f))
  t122 = (v8435 ^ v8413)
  t123 = (v8468 * v8402)
  t124 = concat(0x0, (0x1 & ((v8387 == 1) ? 0x1 : 0x0)))
  t125 = (v8475 ^ v8255)
  t126 = (v8495 ^ v8488)
  t127 = concat(0x0, ((v8502 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v8520)
  t129 = zext<?>(v8523)
  t130 = (v8157 ^ v8544)
  t131 = (v8546 * v8544)
  t132 = (v8557 >> 0x3c)
  t133 = (v8566 >> 0x20)
  t134 = (v8568 >> (zext<64>(extract<7:0>(v8559)) & 0x3f))
  t135 = (v8575 ^ v8553)
  t136 = (v8582 * v8544)
  t137 = (v8589 ^ v8255)
  t138 = (v8378 + v8342)
  t139 = (v8593 - v8600)
  t140 = (v8616 + v8608)
  t141 = (v8618 * v8531)
  t142 = (v8626 + v8600)
  t143 = (v8838 - v8630)
  t144 = (v9036 - v8630)
  t145 = (v9038 - v8861)
  t146 = (v9054 + v9046)
  t147 = (v9080 ^ v9086)
  t148 = (v9088 * v9086)
  t149 = (v9099 >> 0x3c)
  t150 = (v9108 >> 0x20)
  t151 = (v9110 >> (zext<64>(extract<7:0>(v9101)) & 0x3f))
  t152 = (v9117 ^ v9095)
  t153 = (v9124 * v9086)
  t154 = (v9131 ^ v6691)
  t155 = (v9146 + v8630)
  t156 = (v9156 - v8630)
  t157 = (v9158 - v8861)
  t158 = (v9195 - v9148)
  t159 = (v9228 + v9220)
  t160 = (v9148 + v7030)
  t161 = (v9254 + v9246)
  t162 = (v9301 + v9314)
  t163 = concat(extract<63:8>(v9316), 0x0)
  t164 = (v9408 | v8382)
  t165 = concat(0x0, ((v9415 == 0) ? 0x1 : 0x0))
  t166 = concat(0x0, (((v9415 == 0) ? 0x1 : 0x0) & 0xc0))
  t167 = (v9496 + v9314)
  t168 = (v9511 | v8350)
  t169 = (v9520 * v8137)
  t170 = (v9526 + v9522)
  t171 = (v9528 * v9513)
  t172 = (v9540 - v9503)
  t173 = (v9522 - v9536)
  t174 = (v9578 + v9570)
  t175 = zext<?>(v9609)
  t176 = (v9601 | v9610)
  t177 = (v9612 * v9389)
  t178 = (v9625 + v9619)
  t179 = (v9656 - v9503)
  t180 = (v9658 - v9552)
  t181 = (v9674 + v9666)
  t182 = (v9676 + v9029)
  t183 = (v9706 + v9698)
  t184 = (v9666 + v9135)
  t185 = (v9744 + v9736)
  t186 = (v9552 + v9503)
  t187 = (v9778 + v9770)
  t188 = (v9852 * v8137)
  t189 = (v9570 - v9588)
  t190 = (v9866 + v9858)
  t191 = (v9888 + v9880)
  t192 = (v9854 + v9811)
  t193 = (v9902 + v9536)
  t194 = (v9910 + v9588)
  t195 = (v9942 + v9934)
  t196 = (v9944 + v9270)
  t197 = zext<?>(v10100)
  t198 = zext<?>(v10117)
  t199 = (v10127 - v10125)
  t200 = (v10129 * v10118)
  t201 = (v10159 + v10137)
  t202 = (v10248 ^ v10246)
  t203 = (v10250 * v10246)
  t204 = (v10261 >> 0x3c)
  t205 = (v10270 >> 0x20)
  t206 = (v10272 >> (zext<64>(extract<7:0>(v10263)) & 0x3f))
  t207 = (v10279 ^ v10257)
  t208 = (v10294 * v10246)
  t209 = (v10307 ^ v10305)
  t210 = (v10309 * v10305)
  t211 = (v10320 >> 0x3c)
  t212 = (v10329 >> 0x20)
  t213 = (v10331 >> (zext<64>(extract<7:0>(v10322)) & 0x3f))
  t214 = (v10338 ^ v10316)
  t215 = (v10345 * v10305)
  t216 = (v10352 ^ v10301)
  t217 = (v10363 ^ v10356)
  t218 = (v10374 ^ v10372)
  t219 = (v10376 * v10372)
  t220 = (v10387 >> 0x3c)
  t221 = (v10396 >> 0x20)
  t222 = (v10398 >> (zext<64>(extract<7:0>(v10389)) & 0x3f))
  t223 = (v10405 ^ v10383)
  t224 = (v10412 * v10372)
  t225 = (v10419 ^ v10301)
  t226 = (v10441 ^ v10423)
  t227 = (v10443 | v10365)
  t228 = concat(0x0, ((v10462 == 1) ? 0x1 : 0x0))
  t229 = (v10468 ^ v10466)
  t230 = (v10470 * v10466)
  t231 = (v10481 >> 0x3c)
  t232 = (v10490 >> 0x20)
  t233 = (v10492 >> (zext<64>(extract<7:0>(v10483)) & 0x3f))
  t234 = (v10499 ^ v10477)
  t235 = (v10506 * v10466)
  t236 = (v10513 ^ v10301)
  t237 = concat(0x0, ((v10532 == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v10538)
  t239 = (v10559 ^ v10557)
  t240 = (v10561 * v10557)
  t241 = (v10572 >> 0x3c)
  t242 = (v10581 >> 0x20)
  t243 = (v10583 >> (zext<64>(extract<7:0>(v10574)) & 0x3f))
  t244 = (v10599 ^ v10597)
  t245 = (v10601 * v10597)
  t246 = (v10612 >> 0x3c)
  t247 = (v10621 >> 0x20)
  t248 = (v10623 >> (zext<64>(extract<7:0>(v10614)) & 0x3f))
  t249 = (v10590 ^ v10568)
  t250 = (v10637 * v10557)
  t251 = (v10630 ^ v10608)
  t252 = (v10648 * v10597)
  t253 = (v10644 ^ v10655)
  t254 = (v10666 ^ v10659)
  t255 = (v10677 ^ v10675)
  t256 = (v10679 * v10675)
  t257 = (v10690 >> 0x3c)
  t258 = (v10699 >> 0x20)
  t259 = (v10701 >> (zext<64>(extract<7:0>(v10692)) & 0x3f))
  t260 = (v10708 ^ v10686)
  t261 = (v10715 * v10675)
  t262 = (v10722 ^ v10655)
  t263 = (v10733 ^ v10726)
  t264 = (v10735 | v10668)
  t265 = concat(extract<63:8>(v10775), ((v10780 == 1) ? 0x1 : 0x0))
  t266 = (v10786 ^ v10784)
  t267 = (v10788 * v10784)
  t268 = (v10799 >> 0x3c)
  t269 = (v10808 >> 0x20)
  t270 = (v10810 >> (zext<64>(extract<7:0>(v10801)) & 0x3f))
  t271 = (v10817 ^ v10795)
  t272 = (v10824 * v10784)
  t273 = concat(extract<63:8>(v10775), 0x0)
  t274 = (v10831 ^ v10655)
  t275 = concat(0x0, ((v10864 == 1) ? 0x1 : 0x0))
  t276 = (v10872 ^ v10870)
  t277 = (v10874 * v10870)
  t278 = (v10885 >> 0x3c)
  t279 = (v10894 >> 0x20)
  t280 = (v10896 >> (zext<64>(extract<7:0>(v10887)) & 0x3f))
  t281 = (v10903 ^ v10881)
  t282 = (v10930 * v10870)
  t283 = (v10943 ^ v10941)
  t284 = (v10945 * v10941)
  t285 = (v10956 >> 0x3c)
  t286 = (v10965 >> 0x20)
  t287 = (v10967 >> (zext<64>(extract<7:0>(v10958)) & 0x3f))
  t288 = (v10974 ^ v10952)
  t289 = (v10981 * v10941)
  t290 = (v10937 ^ v10988)
  t291 = (v11001 ^ v10999)
  t292 = (v11003 * v10999)
  t293 = (v11014 >> 0x3c)
  t294 = (v11023 >> 0x20)
  t295 = (v11025 >> (zext<64>(extract<7:0>(v11016)) & 0x3f))
  t296 = (v11039 ^ v10992)
  t297 = (v11032 ^ v11010)
  t298 = (v11048 * v10999)
  t299 = (v11055 ^ v10988)
  t300 = (v11066 ^ v11059)
  t301 = (v11068 | v11041)
  t302 = concat(extract<63:8>(v11010), ((v11109 == 1) ? 0x1 : 0x0))
  t303 = (v11115 ^ v11113)
  t304 = (v11117 * v11113)
  t305 = (v11128 >> 0x3c)
  t306 = (v11137 >> 0x20)
  t307 = (v11139 >> (zext<64>(extract<7:0>(v11130)) & 0x3f))
  t308 = (v11146 ^ v11124)
  t309 = (v11153 * v11113)
  t310 = concat(extract<63:8>(v11010), 0x0)
  t311 = (v11160 ^ v10988)
  t312 = concat(0x0, ((v11193 == 1) ? 0x1 : 0x0))
  t313 = (v11205 ^ v11203)
  t314 = (v11207 * v11203)
  t315 = (v11218 >> 0x3c)
  t316 = (v11227 >> 0x20)
  t317 = (v11229 >> (zext<64>(extract<7:0>(v11220)) & 0x3f))
  t318 = (v11236 ^ v11214)
  t319 = (v11265 * v11203)
  t320 = (v11276 ^ v11278)
  t321 = (v11280 * v11278)
  t322 = (v11291 >> 0x3c)
  t323 = (v11300 >> 0x20)
  t324 = (v11302 >> (zext<64>(extract<7:0>(v11293)) & 0x3f))
  t325 = (v11309 ^ v11287)
  t326 = (v11316 * v11278)
  t327 = (v11323 ^ v11272)
  t328 = (v11334 ^ v11336)
  t329 = (v11338 * v11336)
  t330 = (v11349 >> 0x3c)
  t331 = (v11358 >> 0x20)
  t332 = (v11360 >> (zext<64>(extract<7:0>(v11351)) & 0x3f))
  t333 = (v11374 ^ v11327)
  t334 = (v11367 ^ v11345)
  t335 = (v11383 * v11336)
  t336 = (v11390 ^ v11272)
  t337 = (v11401 ^ v11394)
  t338 = (v11403 | v11376)
  t339 = (v11417 ^ v11419)
  t340 = (v11421 * v11419)
  t341 = (v11432 >> 0x3c)
  t342 = (v11441 >> 0x20)
  t343 = (v11443 >> (zext<64>(extract<7:0>(v11434)) & 0x3f))
  t344 = (v11450 ^ v11428)
  t345 = (v11457 * v11419)
  t346 = (v11464 ^ v11272)
  t347 = (v11475 ^ v11468)
  t348 = (v11477 | v11410)
  t349 = concat(0x0, ((v11489 == 1) ? 0x1 : 0x0))
  t350 = (v11650 * v11652)
  t351 = (v11654 + v2234)
  t352 = (v11763 ^ v11759)
  t353 = (v11765 * v11759)
  t354 = (v11776 >> 0x3c)
  t355 = (v11785 >> 0x20)
  t356 = (v11787 >> (zext<64>(extract<7:0>(v11778)) & 0x3f))
  t357 = (v11794 ^ v11772)
  t358 = (v11801 * v11759)
  t359 = (v11808 ^ v10301)
  t360 = (v11821 ^ v11819)
  t361 = (v11834 * v11819)
  t362 = (v11845 >> 0x3c)
  t363 = (v11854 >> 0x20)
  t364 = (v11856 >> (zext<64>(extract<7:0>(v11847)) & 0x3f))
  t365 = (v11870 + v11812)
  t366 = (v11863 ^ v11841)
  t367 = (v11880 * v11819)
  t368 = (v11887 ^ v10655)
  t369 = (v11872 * v11652)
  t370 = (v11902 - v11898)
  t371 = (v11924 - v11916)
  t372 = (v11934 + v11926)
  t373 = (v11958 ^ v11956)
  t374 = (v11960 * v11956)
  t375 = (v11971 >> 0x3c)
  t376 = (v11980 >> 0x20)
  t377 = (v11982 >> (zext<64>(extract<7:0>(v11973)) & 0x3f))
  t378 = (v11996 - v11948)
  t379 = (v12010 - v11948)
  t380 = (v11989 ^ v11967)
  t381 = (v12028 * v11956)
  t382 = (v12035 ^ v10988)
  t383 = (v12061 - v11948)
  t384 = (v12087 + v12079)
  t385 = (v12097 ^ v12099)
  t386 = (v12101 * v12099)
  t387 = (v12112 >> 0x3c)
  t388 = (v12121 >> 0x20)
  t389 = (v12123 >> (zext<64>(extract<7:0>(v12114)) & 0x3f))
  t390 = (v12130 ^ v12108)
  t391 = (v12137 * v12099)
  t392 = (v12144 ^ v11272)
  t393 = (v12170 - v11948)
  t394 = (v12204 + v12196)
  t395 = (v11948 + v11677)
  t396 = (v12246 + v12238)
  t397 = (v12311 >> 0x9)
  t398 = (v12331 - v12313)
  t399 = (v12333 * v12345)
  t400 = (v12363 + v12313)
  t401 = zext<?>(v12386)
  t402 = (v12391 | v12389)
  t403 = -(v12393)
  t404 = (v12400 + v12387)
  t405 = (v12408 + 0x1ff)
  t406 = (v12387 + v12389)
  t407 = concat(0x0, ((v12441 == 1) ? 0x1 : 0x0))
  t408 = zext<?>(v12457)
  t409 = (v12466 & v12416)
  t410 = (v12458 << 0x26)
  t411 = (v12468 | v12475)
  t412 = (v12489 + v10074)
  t413 = (v12499 + v11891)
  t414 = (v12539 * v12343)
  t415 = (v12541 + v12545)
  t416 = (v12563 + v12555)
  t417 = (v11690 - v12482)
  t418 = (v12599 * v12606)
  t419 = (v12620 - v12482)
  t420 = (v12627 - v12614)
  t421 = (v12643 + v12635)
  t422 = (v12614 + v12482)
  t423 = (v12606 - v12614)
  t424 = concat(extract<63:8>(v12749), ~(extract<7:0>(v10100)))
  t425 = zext<?>(v12754)
  t426 = zext<?>(v12757)
  t427 = (v12758 | v10040)
  t428 = (v12772 - v12789)
  t429 = (v12838 * v12830)
  t430 = (v12852 - v12840)
  t431 = (v12808 * v12882)
  t432 = (v12882 - v12874)
  t433 = (v12830 - v12874)
  t434 = (v13006 - v12999)
  t435 = (v13016 + v13008)
  t436 = (v12742 * v13018)
  t437 = (v12999 + v13026)
  t438 = (v13032 - v13039)
  t439 = (v13055 + v13047)
  t440 = (v13071 - v13039)
  t441 = (v13094 + v13086)
  t442 = (v13104 - v13026)
  t443 = (v13180 + v13172)
  t444 = (v13215 - v13217)
  t445 = (v13219 * v12345)
  t446 = (v13227 + v13217)
  t447 = (v12776 ^ v13279)
  t448 = (v13281 * v13279)
  t449 = (v13292 >> 0x3c)
  t450 = (v13301 >> 0x20)
  t451 = (v13303 >> (zext<64>(extract<7:0>(v13294)) & 0x3f))
  t452 = (v13310 ^ v13288)
  t453 = (v13326 ^ v13324)
  t454 = (v13328 * v13324)
  t455 = (v13339 >> 0x3c)
  t456 = (v13348 >> 0x20)
  t457 = (v13350 >> (zext<64>(extract<7:0>(v13341)) & 0x3f))
  t458 = (v13317 * v13279)
  t459 = (v13357 ^ v13335)
  t460 = (v13368 * v13324)
  t461 = (v13375 ^ v13364)
  t462 = (v13386 ^ v13379)
  t463 = (v13395 * v13388)
  t464 = (v13411 + v13403)
  t465 = (v13433 + v13425)
  t466 = (v13397 - v13453)
  t467 = (v13469 + v13461)
  t468 = (v13581 + v13579)
  t469 = (v13603 + v13601)
  t470 = (v13680 + v13672)
  t471 = (v13698 + v13690)
  t472 = (v13739 + v13731)
  t473 = (v13753 + v13761)
  t474 = (v13823 + v13815)
  t475 = (v13825 + v12260)
  t476 = (v14045 * v14043)
  t477 = (v14051 >> 0x20)
  t478 = (v14060 >> 0x3c)
  t479 = zext<?>(v14071)
  t480 = (v14069 >> (zext<64>(extract<7:0>(v14062)) & 0x3f))
  t481 = (v14074 ^ v14047)
  t482 = (v14081 * v14043)
  t483 = (v14088 ^ v14041)
  t484 = (v14039 << 0x9)
  t485 = (v14099 | v13875)
  t486 = zext<?>(v14114)
  t487 = (v14053 >> (zext<64>(extract<7:0>(v14062)) & 0x3f))
  t488 = (v14047 ^ v14117)
  t489 = (v14124 * v14043)
  t490 = (v14131 ^ v14041)
  t491 = (v14142 * v14092)
  t492 = -(v14144)
  t493 = (v14160 * v14092)
  t494 = -(v14162)
  t495 = (v14178 * v14092)
  t496 = -(v14180)
  t497 = (v14196 * v14092)
  t498 = -(v14198)
  t499 = (v14214 * v14135)
  t500 = (v14220 ^ v14041)
  t501 = (v14222 ^ v14216)
  t502 = (v14236 * v14092)
  t503 = (v14242 - v14238)
  t504 = extract<63:56>(v2059)
  t505 = extract<55:48>(v2059)
  t506 = extract<47:40>(v2059)
  t507 = extract<39:32>(v2059)
  t508 = extract<31:24>(v2059)
  t509 = extract<23:16>(v2059)
  t510 = extract<15:8>(v2059)
  t511 = extract<63:56>(v2050)
  t512 = extract<55:48>(v2050)
  t513 = extract<47:40>(v2050)
  t514 = extract<39:32>(v2050)
  t515 = extract<31:24>(v2050)
  t516 = extract<23:16>(v2050)
  t517 = extract<15:8>(v2050)
  t518 = extract<63:56>(v2056)
  t519 = extract<55:48>(v2056)
  t520 = extract<47:40>(v2056)
  t521 = extract<39:32>(v2056)
  t522 = extract<31:24>(v2056)
  t523 = extract<23:16>(v2056)
  t524 = extract<15:8>(v2056)
  t525 = extract<63:56>(v2048)
  t526 = extract<55:48>(v2048)
  t527 = extract<47:40>(v2048)
  t528 = extract<39:32>(v2048)
  t529 = extract<31:24>(v2048)
  t530 = extract<23:16>(v2048)
  t531 = extract<15:8>(v2048)
  t532 = extract<63:56>(v2049)
  t533 = extract<55:48>(v2049)
  t534 = extract<47:40>(v2049)
  t535 = extract<39:32>(v2049)
  t536 = extract<31:24>(v2049)
  t537 = extract<23:16>(v2049)
  t538 = extract<15:8>(v2049)
  t539 = extract<63:56>(v2055)
  t540 = extract<55:48>(v2055)
  t541 = extract<47:40>(v2055)
  t542 = extract<39:32>(v2055)
  t543 = extract<31:24>(v2055)
  t544 = extract<23:16>(v2055)
  t545 = extract<15:8>(v2055)
  t546 = extract<63:56>(v2054)
  t547 = extract<55:48>(v2054)
  t548 = extract<47:40>(v2054)
  t549 = extract<39:32>(v2054)
  t550 = extract<31:24>(v2054)
  t551 = extract<23:16>(v2054)
  t552 = extract<15:8>(v2054)
  t553 = extract<63:56>(v2051)
  t554 = extract<55:48>(v2051)
  t555 = extract<47:40>(v2051)
  t556 = extract<39:32>(v2051)
  t557 = extract<31:24>(v2051)
  t558 = extract<23:16>(v2051)
  t559 = extract<15:8>(v2051)
  t560 = extract<63:56>(v2247)
  t561 = extract<55:48>(v2247)
  t562 = extract<47:40>(v2247)
  t563 = extract<39:32>(v2247)
  t564 = extract<31:24>(v2247)
  t565 = extract<23:16>(v2247)
  t566 = extract<15:8>(v2247)
  t567 = extract<63:56>(v2058)
  t568 = extract<55:48>(v2058)
  t569 = extract<47:40>(v2058)
  t570 = extract<39:32>(v2058)
  t571 = extract<31:24>(v2058)
  t572 = extract<23:16>(v2058)
  t573 = extract<15:8>(v2058)
  t574 = extract<63:56>(v2053)
  t575 = extract<55:48>(v2053)
  t576 = extract<47:40>(v2053)
  t577 = extract<39:32>(v2053)
  t578 = extract<31:24>(v2053)
  t579 = extract<23:16>(v2053)
  t580 = extract<15:8>(v2053)
  t581 = extract<63:56>(v2057)
  t582 = extract<55:48>(v2057)
  t583 = extract<47:40>(v2057)
  t584 = extract<39:32>(v2057)
  t585 = extract<31:24>(v2057)
  t586 = extract<23:16>(v2057)
  t587 = extract<15:8>(v2057)
  t588 = extract<63:56>(v4422)
  t589 = extract<55:48>(v4422)
  t590 = extract<47:40>(v4422)
  t591 = extract<39:32>(v4422)
  t592 = extract<31:24>(v4422)
  t593 = extract<23:16>(v4422)
  t594 = extract<15:8>(v4422)
  t595 = extract<63:56>(v5970)
  t596 = extract<55:48>(v5970)
  t597 = extract<47:40>(v5970)
  t598 = extract<39:32>(v5970)
  t599 = extract<31:24>(v5970)
  t600 = extract<23:16>(v5970)
  t601 = extract<15:8>(v5970)
  t602 = extract<63:56>(v6337)
  t603 = extract<55:48>(v6337)
  t604 = extract<47:40>(v6337)
  t605 = extract<39:32>(v6337)
  t606 = extract<31:24>(v6337)
  t607 = extract<23:16>(v6337)
  t608 = extract<15:8>(v6337)
  t609 = extract<63:56>(v6591)
  t610 = extract<55:48>(v6591)
  t611 = extract<47:40>(v6591)
  t612 = extract<39:32>(v6591)
  t613 = extract<31:24>(v6591)
  t614 = extract<23:16>(v6591)
  t615 = extract<15:8>(v6591)
  t616 = extract<63:56>(v6691)
  t617 = extract<55:48>(v6691)
  t618 = extract<47:40>(v6691)
  t619 = extract<39:32>(v6691)
  t620 = extract<31:24>(v6691)
  t621 = extract<23:16>(v6691)
  t622 = extract<15:8>(v6691)
  t623 = extract<63:56>(v7000)
  t624 = extract<55:48>(v7000)
  t625 = extract<47:40>(v7000)
  t626 = extract<39:32>(v7000)
  t627 = extract<31:24>(v7000)
  t628 = extract<23:16>(v7000)
  t629 = extract<15:8>(v7000)
  t630 = extract<63:56>(v7015)
  t631 = extract<55:48>(v7015)
  t632 = extract<47:40>(v7015)
  t633 = extract<39:32>(v7015)
  t634 = extract<31:24>(v7015)
  t635 = extract<23:16>(v7015)
  t636 = extract<15:8>(v7015)
  t637 = extract<63:56>(v7073)
  t638 = extract<55:48>(v7073)
  t639 = extract<47:40>(v7073)
  t640 = extract<39:32>(v7073)
  t641 = extract<31:24>(v7073)
  t642 = extract<23:16>(v7073)
  t643 = extract<15:8>(v7073)
  t644 = extract<63:56>(v7092)
  t645 = extract<55:48>(v7092)
  t646 = extract<47:40>(v7092)
  t647 = extract<39:32>(v7092)
  t648 = extract<31:24>(v7092)
  t649 = extract<23:16>(v7092)
  t650 = extract<15:8>(v7092)
  t651 = extract<63:56>(v7056)
  t652 = extract<55:48>(v7056)
  t653 = extract<47:40>(v7056)
  t654 = extract<39:32>(v7056)
  t655 = extract<31:24>(v7056)
  t656 = extract<23:16>(v7056)
  t657 = extract<15:8>(v7056)
  t658 = extract<63:56>(v7071)
  t659 = extract<55:48>(v7071)
  t660 = extract<47:40>(v7071)
  t661 = extract<39:32>(v7071)
  t662 = extract<31:24>(v7071)
  t663 = extract<23:16>(v7071)
  t664 = extract<15:8>(v7071)
  t665 = extract<63:56>(v7090)
  t666 = extract<55:48>(v7090)
  t667 = extract<47:40>(v7090)
  t668 = extract<39:32>(v7090)
  t669 = extract<31:24>(v7090)
  t670 = extract<23:16>(v7090)
  t671 = extract<15:8>(v7090)
  t672 = extract<63:56>(v7419)
  t673 = extract<55:48>(v7419)
  t674 = extract<47:40>(v7419)
  t675 = extract<39:32>(v7419)
  t676 = extract<31:24>(v7419)
  t677 = extract<23:16>(v7419)
  t678 = extract<15:8>(v7419)
  t679 = (v8115 - v8122)
  t680 = (extract<31:0>(v8134) & extract<31:0>(v8064))
  t681 = extract<63:56>(v8137)
  t682 = extract<55:48>(v8137)
  t683 = extract<47:40>(v8137)
  t684 = extract<39:32>(v8137)
  t685 = extract<31:24>(v8136)
  t686 = extract<23:16>(v8136)
  t687 = extract<15:8>(v8136)
  t688 = extract<63:56>(v8382)
  t689 = extract<55:48>(v8382)
  t690 = extract<47:40>(v8382)
  t691 = extract<39:32>(v8382)
  t692 = extract<31:24>(v8382)
  t693 = extract<23:16>(v8382)
  t694 = extract<15:8>(v8382)
  t695 = extract<63:56>(v7643)
  t696 = extract<55:48>(v7643)
  t697 = extract<47:40>(v7643)
  t698 = extract<39:32>(v7643)
  t699 = extract<31:24>(v7643)
  t700 = extract<23:16>(v7643)
  t701 = extract<15:8>(v7643)
  t702 = extract<63:56>(v7796)
  t703 = extract<55:48>(v7796)
  t704 = extract<47:40>(v7796)
  t705 = extract<39:32>(v7796)
  t706 = extract<31:24>(v7796)
  t707 = extract<23:16>(v7796)
  t708 = extract<15:8>(v7796)
  t709 = extract<63:56>(v8497)
  t710 = extract<55:48>(v8497)
  t711 = extract<47:40>(v8497)
  t712 = extract<39:32>(v8497)
  t713 = extract<31:24>(v8497)
  t714 = extract<23:16>(v8497)
  t715 = extract<15:8>(v8497)
  t716 = (0x1 & ((v8387 == 1) ? 0x1 : 0x0))
  t717 = zext<?>(v8519)
  t718 = (extract<31:0>(v8517) & v8520)
  t719 = extract<63:56>(v8524)
  t720 = extract<55:48>(v8524)
  t721 = extract<47:40>(v8524)
  t722 = extract<39:32>(v8524)
  t723 = extract<31:24>(v8523)
  t724 = extract<23:16>(v8523)
  t725 = extract<15:8>(v8523)
  t726 = extract<63:56>(v9270)
  t727 = extract<55:48>(v9270)
  t728 = extract<47:40>(v9270)
  t729 = extract<39:32>(v9270)
  t730 = extract<31:24>(v9270)
  t731 = extract<23:16>(v9270)
  t732 = extract<15:8>(v9270)
  t733 = extract<63:56>(v9278)
  t734 = extract<55:48>(v9278)
  t735 = extract<47:40>(v9278)
  t736 = extract<39:32>(v9278)
  t737 = extract<31:24>(v9278)
  t738 = extract<23:16>(v9278)
  t739 = extract<15:8>(v9278)
  t740 = extract<63:56>(v9082)
  t741 = extract<55:48>(v9082)
  t742 = extract<47:40>(v9082)
  t743 = extract<39:32>(v9082)
  t744 = extract<31:24>(v9082)
  t745 = extract<23:16>(v9082)
  t746 = extract<15:8>(v9082)
  t747 = extract<63:56>(v9441)
  t748 = extract<55:48>(v9441)
  t749 = extract<47:40>(v9441)
  t750 = extract<39:32>(v9441)
  t751 = extract<31:24>(v9441)
  t752 = extract<23:16>(v9441)
  t753 = extract<15:8>(v9441)
  t754 = extract<63:56>(v9454)
  t755 = extract<55:48>(v9454)
  t756 = extract<47:40>(v9454)
  t757 = extract<39:32>(v9454)
  t758 = extract<31:24>(v9454)
  t759 = extract<23:16>(v9454)
  t760 = extract<15:8>(v9454)
  t761 = (((v9415 == 0) ? 0x1 : 0x0) & 0xc0)
  t762 = zext<?>(v9608)
  t763 = extract<63:56>(v9633)
  t764 = extract<55:48>(v9633)
  t765 = extract<47:40>(v9633)
  t766 = extract<39:32>(v9633)
  t767 = extract<31:24>(v9633)
  t768 = extract<23:16>(v9633)
  t769 = extract<15:8>(v9633)
  t770 = extract<63:56>(v9792)
  t771 = extract<55:48>(v9792)
  t772 = extract<47:40>(v9792)
  t773 = extract<39:32>(v9792)
  t774 = extract<31:24>(v9792)
  t775 = extract<23:16>(v9792)
  t776 = extract<15:8>(v9792)
  t777 = extract<63:56>(v9970)
  t778 = extract<55:48>(v9970)
  t779 = extract<47:40>(v9970)
  t780 = extract<39:32>(v9970)
  t781 = extract<31:24>(v9970)
  t782 = extract<23:16>(v9970)
  t783 = extract<15:8>(v9970)
  t784 = extract<63:56>(v9999)
  t785 = extract<55:48>(v9999)
  t786 = extract<47:40>(v9999)
  t787 = extract<39:32>(v9999)
  t788 = extract<31:24>(v9999)
  t789 = extract<23:16>(v9999)
  t790 = extract<15:8>(v9999)
  t791 = extract<63:56>(v10074)
  t792 = extract<55:48>(v10074)
  t793 = extract<47:40>(v10074)
  t794 = extract<39:32>(v10074)
  t795 = extract<31:24>(v10074)
  t796 = extract<23:16>(v10074)
  t797 = extract<15:8>(v10074)
  t798 = (extract<31:0>(v10074) >> 0x6)
  t799 = extract<31:24>(v10100)
  t800 = extract<23:16>(v10100)
  t801 = extract<15:8>(v10100)
  t802 = (v10100 & 0x1)
  t803 = extract<63:56>(v10301)
  t804 = extract<55:48>(v10301)
  t805 = extract<47:40>(v10301)
  t806 = extract<39:32>(v10301)
  t807 = extract<31:24>(v10301)
  t808 = extract<23:16>(v10301)
  t809 = extract<15:8>(v10301)
  t810 = (v10517 - v10524)
  t811 = (extract<31:0>(v10536) & extract<31:0>(v10464))
  t812 = extract<63:56>(v10539)
  t813 = extract<55:48>(v10539)
  t814 = extract<47:40>(v10539)
  t815 = extract<39:32>(v10539)
  t816 = extract<31:24>(v10538)
  t817 = extract<23:16>(v10538)
  t818 = extract<15:8>(v10538)
  t819 = (v10842 - v10849)
  t820 = (v11171 - v11178)
  t821 = extract<63:56>(v11658)
  t822 = extract<55:48>(v11658)
  t823 = extract<47:40>(v11658)
  t824 = extract<39:32>(v11658)
  t825 = extract<31:24>(v11658)
  t826 = extract<23:16>(v11658)
  t827 = extract<15:8>(v11658)
  t828 = extract<63:56>(v11677)
  t829 = extract<55:48>(v11677)
  t830 = extract<47:40>(v11677)
  t831 = extract<39:32>(v11677)
  t832 = extract<31:24>(v11677)
  t833 = extract<23:16>(v11677)
  t834 = extract<15:8>(v11677)
  t835 = extract<63:56>(v11692)
  t836 = extract<55:48>(v11692)
  t837 = extract<47:40>(v11692)
  t838 = extract<39:32>(v11692)
  t839 = extract<31:24>(v11692)
  t840 = extract<23:16>(v11692)
  t841 = extract<15:8>(v11692)
  t842 = extract<63:56>(v11705)
  t843 = extract<55:48>(v11705)
  t844 = extract<47:40>(v11705)
  t845 = extract<39:32>(v11705)
  t846 = extract<31:24>(v11705)
  t847 = extract<23:16>(v11705)
  t848 = extract<15:8>(v11705)
  t849 = extract<63:56>(v11718)
  t850 = extract<55:48>(v11718)
  t851 = extract<47:40>(v11718)
  t852 = extract<39:32>(v11718)
  t853 = extract<31:24>(v11718)
  t854 = extract<23:16>(v11718)
  t855 = extract<15:8>(v11718)
  t856 = extract<63:56>(v11761)
  t857 = extract<55:48>(v11761)
  t858 = extract<47:40>(v11761)
  t859 = extract<39:32>(v11761)
  t860 = extract<31:24>(v11761)
  t861 = extract<23:16>(v11761)
  t862 = extract<15:8>(v11761)
  t863 = extract<63:56>(v12039)
  t864 = extract<55:48>(v12039)
  t865 = extract<47:40>(v12039)
  t866 = extract<39:32>(v12039)
  t867 = extract<31:24>(v12039)
  t868 = extract<23:16>(v12039)
  t869 = extract<15:8>(v12039)
  t870 = extract<63:56>(v12148)
  t871 = extract<55:48>(v12148)
  t872 = extract<47:40>(v12148)
  t873 = extract<39:32>(v12148)
  t874 = extract<31:24>(v12148)
  t875 = extract<23:16>(v12148)
  t876 = extract<15:8>(v12148)
  t877 = extract<63:56>(v12260)
  t878 = extract<55:48>(v12260)
  t879 = extract<47:40>(v12260)
  t880 = extract<39:32>(v12260)
  t881 = extract<31:24>(v12260)
  t882 = extract<23:16>(v12260)
  t883 = extract<15:8>(v12260)
  t884 = extract<63:56>(v12313)
  t885 = extract<55:48>(v12313)
  t886 = extract<47:40>(v12313)
  t887 = extract<39:32>(v12313)
  t888 = extract<31:24>(v12313)
  t889 = extract<23:16>(v12313)
  t890 = extract<15:8>(v12313)
  t891 = extract<63:56>(v12345)
  t892 = extract<55:48>(v12345)
  t893 = extract<47:40>(v12345)
  t894 = extract<39:32>(v12345)
  t895 = extract<63:56>(v12367)
  t896 = extract<55:48>(v12367)
  t897 = extract<47:40>(v12367)
  t898 = extract<39:32>(v12367)
  t899 = extract<31:24>(v12367)
  t900 = extract<23:16>(v12367)
  t901 = extract<15:8>(v12367)
  t902 = extract<31:0>(v11201)
  t903 = (v12424 - v12389)
  t904 = (v12424 - v12416)
  t905 = (extract<31:0>(v12447) - zext<?>(v12451))
  t906 = extract<63:56>(v12723)
  t907 = extract<55:48>(v12723)
  t908 = extract<47:40>(v12723)
  t909 = extract<39:32>(v12723)
  t910 = extract<31:24>(v12723)
  t911 = extract<23:16>(v12723)
  t912 = extract<15:8>(v12723)
  t913 = ~(extract<7:0>(v10100))
  t914 = zext<?>(v12753)
  t915 = (v12754 & 0x1)
  t916 = extract<63:56>(v12772)
  t917 = extract<55:48>(v12772)
  t918 = extract<47:40>(v12772)
  t919 = extract<39:32>(v12772)
  t920 = extract<31:24>(v12772)
  t921 = extract<23:16>(v12772)
  t922 = extract<15:8>(v12772)
  t923 = extract<63:56>(v12974)
  t924 = extract<55:48>(v12974)
  t925 = extract<47:40>(v12974)
  t926 = extract<39:32>(v12974)
  t927 = extract<31:24>(v12974)
  t928 = extract<23:16>(v12974)
  t929 = extract<15:8>(v12974)
  t930 = extract<63:56>(v13194)
  t931 = extract<55:48>(v13194)
  t932 = extract<47:40>(v13194)
  t933 = extract<39:32>(v13194)
  t934 = extract<31:24>(v13194)
  t935 = extract<23:16>(v13194)
  t936 = extract<15:8>(v13194)
  t937 = extract<63:56>(v13231)
  t938 = extract<55:48>(v13231)
  t939 = extract<47:40>(v13231)
  t940 = extract<39:32>(v13231)
  t941 = extract<31:24>(v13231)
  t942 = extract<23:16>(v13231)
  t943 = extract<15:8>(v13231)
  t944 = extract<63:56>(v12844)
  t945 = extract<55:48>(v12844)
  t946 = extract<47:40>(v12844)
  t947 = extract<39:32>(v12844)
  t948 = extract<31:24>(v12844)
  t949 = extract<23:16>(v12844)
  t950 = extract<15:8>(v12844)
  t951 = extract<63:56>(v13560)
  t952 = extract<55:48>(v13560)
  t953 = extract<47:40>(v13560)
  t954 = extract<39:32>(v13560)
  t955 = extract<31:24>(v13560)
  t956 = extract<23:16>(v13560)
  t957 = extract<15:8>(v13560)
  t958 = extract<63:56>(v13712)
  t959 = extract<55:48>(v13712)
  t960 = extract<47:40>(v13712)
  t961 = extract<39:32>(v13712)
  t962 = extract<31:24>(v13712)
  t963 = extract<23:16>(v13712)
  t964 = extract<15:8>(v13712)
  t965 = extract<63:56>(v13891)
  t966 = extract<55:48>(v13891)
  t967 = extract<47:40>(v13891)
  t968 = extract<39:32>(v13891)
  t969 = extract<31:24>(v13891)
  t970 = extract<23:16>(v13891)
  t971 = extract<15:8>(v13891)
  t972 = extract<63:56>(v13895)
  t973 = extract<55:48>(v13895)
  t974 = extract<47:40>(v13895)
  t975 = extract<39:32>(v13895)
  t976 = extract<31:24>(v13895)
  t977 = extract<23:16>(v13895)
  t978 = extract<15:8>(v13895)
  t979 = extract<63:56>(v13911)
  t980 = extract<55:48>(v13911)
  t981 = extract<47:40>(v13911)
  t982 = extract<39:32>(v13911)
  t983 = extract<31:24>(v13911)
  t984 = extract<23:16>(v13911)
  t985 = extract<15:8>(v13911)
  t986 = extract<63:56>(v13869)
  t987 = extract<55:48>(v13869)
  t988 = extract<47:40>(v13869)
  t989 = extract<39:32>(v13869)
  t990 = extract<31:24>(v13869)
  t991 = extract<23:16>(v13869)
  t992 = extract<15:8>(v13869)
  t993 = extract<63:56>(v13903)
  t994 = extract<55:48>(v13903)
  t995 = extract<47:40>(v13903)
  t996 = extract<39:32>(v13903)
  t997 = extract<31:24>(v13903)
  t998 = extract<23:16>(v13903)
  t999 = extract<15:8>(v13903)
  t1000 = extract<31:0>(v14062)
  t1001 = extract<7:0>(v14238)
  t1002 = (0x2 * extract<7:0>(v14238))
  t1003 = (0x3 * extract<7:0>(v14238))
  t1004 = (0x4 * extract<7:0>(v14238))
  t1005 = (0x5 * extract<7:0>(v14238))
  t1006 = (0x6 * extract<7:0>(v14238))
  t1007 = (0x7 * extract<7:0>(v14238))
  t1008 = (0x8 * extract<7:0>(v14238))
  t1009 = (0x9 * extract<7:0>(v14238))
  t1010 = (0xa * extract<7:0>(v14238))
  t1011 = (0xb * extract<7:0>(v14238))
  t1012 = (0xc * extract<7:0>(v14238))
  t1013 = (0xd * extract<7:0>(v14238))
  t1014 = (0xe * extract<7:0>(v14238))
  t1015 = (0xf * extract<7:0>(v14238))
  t1016 = (0x10 * extract<7:0>(v14238))
  t1017 = (0x11 * extract<7:0>(v14238))
  t1018 = (0x12 * extract<7:0>(v14238))
  t1019 = (0x13 * extract<7:0>(v14238))
  t1020 = (0x14 * extract<7:0>(v14238))
  t1021 = (0x15 * extract<7:0>(v14238))
  t1022 = (0x16 * extract<7:0>(v14238))
  t1023 = (0x17 * extract<7:0>(v14238))
  t1024 = (0x18 * extract<7:0>(v14238))
  t1025 = (0x19 * extract<7:0>(v14238))
  t1026 = (0x1a * extract<7:0>(v14238))
  t1027 = (0x1b * extract<7:0>(v14238))
  t1028 = (0x1c * extract<7:0>(v14238))
  t1029 = (0x1d * extract<7:0>(v14238))
  t1030 = (0x1e * extract<7:0>(v14238))
  t1031 = (0x1f * extract<7:0>(v14238))
  t1032 = (0x20 * extract<7:0>(v14238))
  t1033 = (0x21 * extract<7:0>(v14238))
  t1034 = (0x22 * extract<7:0>(v14238))
  t1035 = (0x23 * extract<7:0>(v14238))
  t1036 = (0x24 * extract<7:0>(v14238))
  t1037 = (0x25 * extract<7:0>(v14238))
  t1038 = (0x26 * extract<7:0>(v14238))
  t1039 = (0x27 * extract<7:0>(v14238))
  t1040 = (0x28 * extract<7:0>(v14238))
  t1041 = (0x29 * extract<7:0>(v14238))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180038807: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180bcd407: mov rbp, rsp
    rbp = v2770;

    // 0x180bcd411: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180bcd42b: mov r10, rcx
    r10 = v2811;

    // 0x180bcd432: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180bcd44b: mov rdx, r15
    rdx = v2826;

    // 0x180bcd46a: or r9, rax
    r9 = v2841;

    // 0x180bcd46d: mov rax, r15
    rax = v2826;

    // 0x180bcd48e: or r9, rax
    r9 = v2963;

    // 0x180bcd49b: mov rbx, r15
    rbx = v2826;

    // 0x180bcd49e: xor rbx, rsi
    rbx = v2977;

    // 0x180bcd4a5: mov rcx, rbx
    rcx = v2988;

    // 0x180bcd4ac: mov rdx, rbx
    rdx = v2988;

    // 0x180bcd4c0: mov r8, r15
    r8 = v2826;

    // 0x180bcd4c3: xor r8, rax
    r8 = v3017;

    // 0x180bcd4ca: mov rcx, r8
    rcx = v3028;

    // 0x180bcd4d1: mov rdi, r8
    rdi = v3028;

    // 0x180bcd503: mov rdx, r15
    rdx = v2826;

    // 0x180bcd506: xor rdx, rax
    rdx = v3095;

    // 0x180bcd50d: mov rcx, rdx
    rcx = v3106;

    // 0x180bcd514: mov rsi, rdx
    rsi = v3106;

    // 0x180bcd549: or rax, rbx
    rax = v3088;

    // 0x180bcd55a: mov rdx, r15
    rdx = v2826;

    // 0x180bcd55d: xor rdx, rax
    rdx = v3198;

    // 0x180bcd564: mov rcx, rdx
    rcx = v3209;

    // 0x180bcd56b: mov rbx, rdx
    rbx = v3209;

    // 0x180bcd59b: imul r8, rax
    r8 = v3164;

    // 0x180bcd5c0: imul r8, r10
    r8 = v3292;

    // 0x180bcd5e7: mov rsi, rcx
    rsi = v3365;

    // 0x180bcd5f8: mov rdx, r15
    rdx = v2826;

    // 0x180bcd5fb: xor rdx, rax
    rdx = v3380;

    // 0x180bcd602: mov rcx, rdx
    rcx = v3391;

    // 0x180bcd609: mov r9, rdx
    r9 = v3391;

    // 0x180bcd624: mov rdx, r15
    rdx = v2826;

    // 0x180bcd627: xor rdx, rax
    rdx = v3431;

    // 0x180bcd62e: mov rcx, rdx
    rcx = v3442;

    // 0x180bcd635: mov rdi, rdx
    rdi = v3442;

    // 0x180bcd63c: shr rdi, cl
    rdi = v3457;

    // 0x180bcd653: mov rdx, r15
    rdx = v2826;

    // 0x180bcd656: xor rdx, rax
    rdx = v3489;

    // 0x180bcd65d: mov rcx, rdx
    rcx = v3500;

    // 0x180bcd664: mov rbx, rdx
    rbx = v3500;

    // 0x180bcd6a6: mov r9, r15
    r9 = v2826;

    // 0x180bcd6a9: xor r9, rdx
    r9 = v3585;

    // 0x180bcd6b0: mov rcx, r9
    rcx = v3596;

    // 0x180bcd6b7: mov rbx, r9
    rbx = v3596;

    // 0x180bcd706: mov rax, r15
    rax = v2826;

    // 0x180bcd709: xor rax, rsi
    rax = v3696;

    // 0x180bcd710: mov rcx, rax
    rcx = v3707;

    // 0x180bcd717: mov r14, rax
    r14 = v3707;

    // 0x180bcd72b: mov r9, r15
    r9 = v2826;

    // 0x180bcd72e: xor r9, rdx
    r9 = v3736;

    // 0x180bcd735: mov rcx, r9
    rcx = v3747;

    // 0x180bcd740: mov rdi, r9
    rdi = v3747;

    // 0x180bcd772: mov rsi, r15
    rsi = v2826;

    // 0x180bcd775: xor rsi, rdx
    rsi = v3825;

    // 0x180bcd77c: mov rcx, rsi
    rcx = v3836;

    // 0x180bcd783: mov r9, rsi
    r9 = v3836;

    // 0x180bcd7c5: mov rsi, r15
    rsi = v2826;

    // 0x180bcd7c8: xor rsi, rdx
    rsi = v3925;

    // 0x180bcd7cf: mov rcx, rsi
    rcx = v3936;

    // 0x180bcd7d6: mov r9, rsi
    r9 = v3936;

    // 0x180bcd815: mov rdx, r15
    rdx = v2826;

    // 0x180bcd818: xor rdx, r14
    rdx = v4024;

    // 0x180bcd81f: mov rcx, rdx
    rcx = v4035;

    // 0x180bcd826: mov rbx, rdx
    rbx = v4035;

    // 0x180bcd82d: shr rbx, cl
    rbx = v4050;

    // 0x180bcd83a: mov r9, r15
    r9 = v2826;

    // 0x180bcd83d: xor r9, rsi
    r9 = v4064;

    // 0x180bcd844: mov rcx, r9
    rcx = v4075;

    // 0x180bcd84b: mov rax, r9
    rax = v4075;

    // 0x180bcd87d: mov r9, r15
    r9 = v2826;

    // 0x180bcd880: xor r9, rsi
    r9 = v4142;

    // 0x180bcd887: mov rcx, r9
    rcx = v4153;

    // 0x180bcd88e: mov rbx, r9
    rbx = v4153;

    // 0x180bcd8b3: mov r13, qword ptr [rbp - 0x50]
    r13 = v2811;

    // 0x180bcd8d3: mov r9, r15
    r9 = v2826;

    // 0x180bcd8d6: xor r9, rsi
    r9 = v4246;

    // 0x180bcd8dd: mov rcx, r9
    rcx = v4257;

    // 0x180bcd8e4: mov rbx, r9
    rbx = v4257;

    // 0x180bcd916: mov rdx, rsi
    rdx = v4327;

    // 0x180bcd920: mov rsi, r11
    rsi = v2792;

    // 0x180bcd936: or rcx, rdi
    rcx = v4376;

    // 0x180bcd939: or rdx, qword ptr [rbp - 0x38]
    rdx = v3666;

    // 0x180bcd93d: or rdx, rcx
    rdx = v4383;

    // 0x180bcd94a: imul rcx, rdx
    rcx = v4404;

    // 0x180bcd95b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x180bcd95f: imul rax, qword ptr [rcx + 0x178]
    rax = v2057;

    // 0x180bcd96e: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x180bcd975: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2234;

    // 0x180bcd98d: mov rax, qword ptr [rbp - 0x58]
    rax = v3311;

    // 0x180bcd995: mov rcx, r15
    rcx = v2826;

    // 0x180bcd99f: mov rdx, r14
    rdx = v4497;

    // 0x180bcd9a2: sub rdx, r15
    rdx = v4499;

    // 0x180bcd9a5: mov r11, qword ptr [rbp - 0x60]
    r11 = v3270;

    // 0x180bcd9a9: imul rdx, r11
    rdx = v4501;

    // 0x180bcd9bd: mov r12, rsi
    r12 = v4347;

    // 0x180bcd9d0: imul rdx, r13
    rdx = v4515;

    // 0x180bcd9ed: mov rax, qword ptr [rbp - 0x70]
    rax = v2850;

    // 0x180bcd9f4: mov r8, rsi
    r8 = v4597;

    // 0x180bcd9fb: or rdx, r8
    rdx = v4571;

    // 0x180bcda0e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2920;

    // 0x180bcda26: or rdx, r8
    rdx = v4657;

    // 0x180bcda29: mov rcx, r14
    rcx = v4497;

    // 0x180bcda32: imul rcx, r11
    rcx = v4673;

    // 0x180bcda46: mov r14, r12
    r14 = v4532;

    // 0x180bcda56: imul rcx, r13
    rcx = v4693;

    // 0x180bcda72: mov r9, r8
    r9 = v4763;

    // 0x180bcda79: or rdx, r9
    rdx = v4739;

    // 0x180bcda90: mov r12, rdi
    r12 = v4638;

    // 0x180bcda9a: or rdx, r9
    rdx = v4821;

    // 0x180bcdaa1: mov rsi, r9
    rsi = v4835;

    // 0x180bcdaaa: imul rsi, r11
    rsi = v4839;

    // 0x180bcdab1: imul rsi, r13
    rsi = v4859;

    // 0x180bcdad1: mov r8, rax
    r8 = v4908;

    // 0x180bcdad8: or rdx, r8
    rdx = v4884;

    // 0x180bcdaf4: or rdx, r8
    rdx = v4963;

    // 0x180bcdaf7: mov rax, r9
    rax = v4835;

    // 0x180bcdafd: imul rax, r11
    rax = v4986;

    // 0x180bcdb07: imul rax, r13
    rax = v5006;

    // 0x180bcdb45: mov rsi, r15
    rsi = v2826;

    // 0x180bcdb48: xor rsi, rdi
    rsi = v5072;

    // 0x180bcdb4f: mov rcx, rsi
    rcx = v5083;

    // 0x180bcdb56: mov rdx, rsi
    rdx = v5083;

    // 0x180bcdb6d: mov r9, r15
    r9 = v2826;

    // 0x180bcdb70: xor r9, r8
    r9 = v5119;

    // 0x180bcdb77: mov rcx, r9
    rcx = v5130;

    // 0x180bcdb7e: mov rsi, r9
    rsi = v5130;

    // 0x180bcdb85: shr rsi, cl
    rsi = v5145;

    // 0x180bcdb9d: mov r8, r15
    r8 = v2826;

    // 0x180bcdba0: xor r8, rdi
    r8 = v5174;

    // 0x180bcdba7: mov rcx, r8
    rcx = v5185;

    // 0x180bcdbae: mov r9, r8
    r9 = v5185;

    // 0x180bcdbd9: mov r9, r15
    r9 = v2826;

    // 0x180bcdbdc: xor r9, rdi
    r9 = v5241;

    // 0x180bcdbe3: mov rcx, r9
    rcx = v5252;

    // 0x180bcdbea: mov r10, r9
    r10 = v5252;

    // 0x180bcdc2e: mov r9, r15
    r9 = v2826;

    // 0x180bcdc31: xor r9, r8
    r9 = v5341;

    // 0x180bcdc38: mov rcx, r9
    rcx = v5352;

    // 0x180bcdc3f: mov r10, r9
    r10 = v5352;

    // 0x180bcdc6a: mov rsi, rcx
    rsi = v5413;

    // 0x180bcdc71: mov r10, qword ptr [rbp - 0x18]
    r10 = v3365;

    // 0x180bcdc86: mov r9, r15
    r9 = v2826;

    // 0x180bcdc89: xor r9, rdi
    r9 = v5453;

    // 0x180bcdc90: mov rcx, r9
    rcx = v5464;

    // 0x180bcdc97: mov r8, r9
    r8 = v5464;

    // 0x180bcdcba: sub rdi, r11
    rdi = v5515;

    // 0x180bcdcbd: imul rdi, r10
    rdi = v5517;

    // 0x180bcdcc1: add rdi, r11
    rdi = v5525;

    // 0x180bcdcce: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4437;

    // 0x180bcdcd8: mov rcx, r8
    rcx = v5504;

    // 0x180bcdceb: mov r14, qword ptr [rbp - 0x38]
    r14 = v3666;

    // 0x180bcdcfd: mov r11, r15
    r11 = v2826;

    // 0x180bcdd00: xor r11, r9
    r11 = v5583;

    // 0x180bcdd07: mov rcx, r11
    rcx = v5594;

    // 0x180bcdd0e: mov rbx, r11
    rbx = v5594;

    // 0x180bcdd18: add r8, rdi
    r8 = v5529;

    // 0x180bcdd3a: imul r9, rdi
    r9 = v5651;

    // 0x180bcdd5b: xor r15, r11
    r15 = v5691;

    // 0x180bcdd62: mov rcx, r15
    rcx = v5700;

    // 0x180bcdd69: mov r13, r15
    r13 = v5700;

    // 0x180bcdd9a: sub rdx, rax
    rdx = v5761;

    // 0x180bcdd9d: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5763;

    // 0x180bcdda2: add rdx, rax
    rdx = v5771;

    // 0x180bcdda5: mov r11, rdx
    r11 = v5775;

    // 0x180bcddab: mov rax, r11
    rax = v5785;

    // 0x180bcddc3: lea rcx, [r9 + r12]
    rcx = v5661;

    // 0x180bcddce: sub r11, rbx
    r11 = v5785;

    // 0x180bcddde: mov rax, r11
    rax = v5831;

    // 0x180bcddea: sub r13, r12
    r13 = v5867;

    // 0x180bcddff: imul r8, r12
    r8 = v5885;

    // 0x180bcde26: mov r8, qword ptr [rbp - 0x90]
    r8 = v4327;

    // 0x180bcde31: add r13, r9
    r13 = v5935;

    // 0x180bcde34: mov r9, qword ptr [rbp - 0x30]
    r9 = v2673;

    // 0x180bcde3b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4422;

    // 0x180bcde49: imul r15, rdi
    r15 = v5841;

    // 0x180bcde5d: imul rcx, r12
    rcx = v5997;

    // 0x180bcde77: add rdx, rbx
    rdx = v6035;

    // 0x180bcde91: mov r11, r8
    r11 = v5943;

    // 0x180bcde94: add rcx, rax
    rcx = v6069;

    // 0x180bcde97: mov rbx, r9
    rbx = v5957;

    // 0x180bcdeb2: mov rax, qword ptr [rbp - 0x10]
    rax = v5413;

    // 0x180bcded2: add rsi, r8
    rsi = v6129;

    // 0x180bcded5: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6131;

    // 0x180bcdeee: sub r8, r9
    r8 = v6143;

    // 0x180bcdefe: imul r10, rdi
    r10 = v6175;

    // 0x180bcdf17: sub r8, rax
    r8 = v6187;

    // 0x180bcdf27: imul rcx, r12
    rcx = v6219;

    // 0x180bcdf3f: add rdx, qword ptr [rbp - 0x20]
    rdx = v4450;

    // 0x180bcdf46: add rdx, r9
    rdx = v6261;

    // 0x180bcdf4c: add rdx, rax
    rdx = v6277;

    // 0x180bcdf52: add rdx, rdi
    rdx = v6293;

    // 0x180bcdf65: mov r12, rbx
    r12 = v6091;

    // 0x180bcdf6f: pop rbp
    rbp = v2057;

    // 0x181336cb7: mov rbp, rsp
    rbp = v6342;

    // 0x181336cc1: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x181336cc9: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6083;

    // 0x181336ce5: mov rdx, rdi
    rdx = v6379;

    // 0x181336d5c: imul rcx, r11
    rcx = v6399;

    // 0x181336d90: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x181336d9f: mov r10, rsi
    r10 = v6591;

    // 0x181336da2: xor r10, r8
    r10 = t1;

    // 0x181336da5: imul r10, r8
    r10 = t2;

    // 0x181336da9: mov rcx, r10
    rcx = v6604;

    // 0x181336dac: shr rcx, 0x3c
    rcx = t3;

    // 0x181336db0: mov rdx, r10
    rdx = v6604;

    // 0x181336db3: shr rdx, 0x20
    rdx = t4;

    // 0x181336db7: shr rdx, cl
    rdx = t5;

    // 0x181336dba: xor rdx, r10
    rdx = t6;

    // 0x181336dc7: mov r14, rsi
    r14 = v6591;

    // 0x181336dca: xor r14, r10
    r14 = t7;

    // 0x181336dcd: imul r14, r10
    r14 = t8;

    // 0x181336dd1: mov rcx, r14
    rcx = v6651;

    // 0x181336dd4: shr rcx, 0x3c
    rcx = t9;

    // 0x181336dd8: mov rax, r14
    rax = v6651;

    // 0x181336ddb: shr rax, 0x20
    rax = t10;

    // 0x181336ddf: shr rax, cl
    rax = t11;

    // 0x181336de2: imul rdx, r8
    rdx = t12;

    // 0x181336de6: xor rax, r14
    rax = t13;

    // 0x181336de9: imul rax, r10
    rax = t14;

    // 0x181336ded: xor rdx, rax
    rdx = t15;

    // 0x181336dfe: mov r10, rsi
    r10 = v6591;

    // 0x181336e01: xor r10, r8
    r10 = t16;

    // 0x181336e04: imul r10, r8
    r10 = t17;

    // 0x181336e08: mov rcx, r10
    rcx = v6724;

    // 0x181336e0b: shr rcx, 0x3c
    rcx = t18;

    // 0x181336e0f: mov r14, r10
    r14 = v6724;

    // 0x181336e12: shr r14, 0x20
    r14 = t19;

    // 0x181336e16: shr r14, cl
    r14 = t20;

    // 0x181336e23: xor rcx, rdx
    rcx = t21;

    // 0x181336e26: xor r14, r10
    r14 = t22;

    // 0x181336e29: imul r14, r8
    r14 = t23;

    // 0x181336e2d: xor r14, rax
    r14 = t24;

    // 0x181336e41: xor rdx, r14
    rdx = t25;

    // 0x181336e44: or rdx, rcx
    rdx = t26;

    // 0x181336e51: xor rsi, r8
    rsi = t27;

    // 0x181336e54: imul rsi, r8
    rsi = t28;

    // 0x181336e58: mov rcx, rsi
    rcx = v6816;

    // 0x181336e5b: shr rcx, 0x3c
    rcx = t29;

    // 0x181336e5f: mov r14, rsi
    r14 = v6816;

    // 0x181336e62: shr r14, 0x20
    r14 = t30;

    // 0x181336e66: shr r14, cl
    r14 = t31;

    // 0x181336e69: xor r14, rsi
    r14 = t32;

    // 0x181336e6c: imul r14, r8
    r14 = t33;

    // 0x181336e70: xor r14, rax
    r14 = t34;

    // 0x181336e7d: xor rcx, r14
    rcx = t35;

    // 0x181336e87: or rcx, rdx
    rcx = t36;

    // 0x181336e8f: sete al
    rax = t37;

    // 0x181336e95: mov rcx, rax
    rcx = v6892;

    // 0x181336eb1: or r13, rax
    r13 = v6559;

    // 0x181336eb4: or r13, rcx
    r13 = v6943;

    // 0x181336ec1: imul rcx, r13
    rcx = v6957;

    // 0x181336ee3: imul rcx, r13
    rcx = v6984;

    // 0x181336ef4: imul rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181336f01: imul rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x181336f11: mov rax, qword ptr [r12]
    rax = v5949;

    // 0x181336f19: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181336f22: mov r14, qword ptr [r12 + 0xa0]
    r14 = v2055;

    // 0x181336f2a: mov rax, r12
    rax = v6327;

    // 0x181336f31: mov r12, qword ptr [r12 + 0xb8]
    r12 = v2054;

    // 0x181336f39: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x181336f44: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2247;

    // 0x181336f52: mov r10, qword ptr [rax + 0x120]
    r10 = v2058;

    // 0x181336f59: mov rsi, qword ptr [rax + 0x138]
    rsi = v2053;

    // 0x181336f67: mov r8, qword ptr [rax + 0x170]
    r8 = v2411;

    // 0x181336f6e: mov rcx, qword ptr [rax + 0x178]
    rcx = v5970;

    // 0x181336f90: mov r9, rdi
    r9 = v6379;

    // 0x181336fa3: imul r14, r11
    r14 = v7143;

    // 0x181336fc8: mov r9, rdi
    r9 = v6379;

    // 0x181336fdb: imul r14, r11
    r14 = v7205;

    // 0x181337000: mov r9, rdi
    r9 = v6379;

    // 0x181337013: imul r14, r11
    r14 = v7267;

    // 0x181337038: mov r9, rdi
    r9 = v6379;

    // 0x18133704b: imul r14, r11
    r14 = v7329;

    // 0x181337080: imul r9, r11
    r9 = v7389;

    // 0x181337094: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6591;

    // 0x1813370c0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6484;

    // 0x1813370c4: imul rdi, rsi
    rdi = v7461;

    // 0x1813370e8: mov r14, qword ptr [rbp - 0x20]
    r14 = v6454;

    // 0x1813370ec: imul r11, r14
    r11 = v7502;

    // 0x181337118: mov r13, r8
    r13 = v7105;

    // 0x18133711b: mov r9, r8
    r9 = v7105;

    // 0x181337132: or r13, rdi
    r13 = v7528;

    // 0x18133713c: sub r13, rcx
    r13 = t38;

    // 0x18133713f: imul r13, r14
    r13 = v7631;

    // 0x181337143: add r13, rcx
    r13 = t39;

    // 0x181337177: imul rcx, rsi
    rcx = v7681;

    // 0x18133718b: imul rsi, r14
    rsi = v7720;

    // 0x18133718f: mov r8, r14
    r8 = v7510;

    // 0x181337195: mov r14, r9
    r14 = v7570;

    // 0x181337198: sub r14, rdx
    r14 = t40;

    // 0x1813371a5: mov r12, r10
    r12 = v7090;

    // 0x1813371a8: xor r12, rdi
    r12 = t41;

    // 0x1813371ab: imul r12, rdi
    r12 = t42;

    // 0x1813371af: mov rcx, r12
    rcx = v7763;

    // 0x1813371b2: shr rcx, 0x3c
    rcx = t43;

    // 0x1813371b6: mov rax, r12
    rax = v7763;

    // 0x1813371b9: shr rax, 0x20
    rax = t44;

    // 0x1813371bd: shr rax, cl
    rax = t45;

    // 0x1813371c0: imul r14, r8
    r14 = v7744;

    // 0x1813371c4: add r14, rdx
    r14 = t46;

    // 0x1813371c7: xor rax, r12
    rax = t47;

    // 0x1813371ca: imul rax, rdi
    rax = t48;

    // 0x1813371d8: mov r12, r10
    r12 = v7090;

    // 0x1813371db: xor r12, rdi
    r12 = t49;

    // 0x1813371de: imul r12, rdi
    r12 = t50;

    // 0x1813371e2: mov rcx, r12
    rcx = v7826;

    // 0x1813371e5: shr rcx, 0x3c
    rcx = t51;

    // 0x1813371e9: mov rdx, r12
    rdx = v7826;

    // 0x1813371ec: shr rdx, 0x20
    rdx = t52;

    // 0x1813371f0: shr rdx, cl
    rdx = t53;

    // 0x1813371f3: xor rdx, r12
    rdx = t54;

    // 0x1813371f6: imul rdx, rdi
    rdx = t55;

    // 0x1813371fa: xor rax, rdx
    rax = t56;

    // 0x181337207: mov r8, r10
    r8 = v7090;

    // 0x18133720a: xor r8, rdi
    r8 = t57;

    // 0x18133720d: imul r8, rdi
    r8 = t58;

    // 0x181337211: mov rcx, r8
    rcx = v7884;

    // 0x181337214: shr rcx, 0x3c
    rcx = t59;

    // 0x181337218: mov r12, r8
    r12 = v7884;

    // 0x18133721b: shr r12, 0x20
    r12 = t60;

    // 0x18133721f: shr r12, cl
    r12 = t61;

    // 0x18133722c: add r15, rax
    r15 = t62;

    // 0x18133722f: xor r12, r8
    r12 = t63;

    // 0x181337232: imul r12, rdi
    r12 = t64;

    // 0x181337236: xor r12, rdx
    r12 = t65;

    // 0x181337243: mov rdi, r10
    rdi = v7090;

    // 0x181337246: xor rdi, rax
    rdi = t66;

    // 0x181337249: imul rdi, rax
    rdi = t67;

    // 0x18133724d: mov rcx, rdi
    rcx = v7952;

    // 0x181337250: shr rcx, 0x3c
    rcx = t68;

    // 0x181337254: mov r8, rdi
    r8 = v7952;

    // 0x181337257: shr r8, 0x20
    r8 = t69;

    // 0x18133725b: shr r8, cl
    r8 = t70;

    // 0x181337268: xor rcx, r12
    rcx = t71;

    // 0x18133726b: xor r8, rdi
    r8 = t72;

    // 0x18133726e: imul r8, rax
    r8 = t73;

    // 0x181337272: xor r8, rdx
    r8 = t74;

    // 0x18133727f: xor rdi, r8
    rdi = t75;

    // 0x181337298: or rdi, rcx
    rdi = t76;

    // 0x18133729b: sete al
    rax = t77;

    // 0x1813372a8: xor r10, rdi
    r10 = t78;

    // 0x1813372ab: imul r10, rdi
    r10 = t79;

    // 0x1813372af: mov rcx, r10
    rcx = v8075;

    // 0x1813372b2: shr rcx, 0x3c
    rcx = t80;

    // 0x1813372b6: mov r8, r10
    r8 = v8075;

    // 0x1813372b9: shr r8, 0x20
    r8 = t81;

    // 0x1813372bd: shr r8, cl
    r8 = t82;

    // 0x1813372c0: xor r8, r10
    r8 = t83;

    // 0x1813372c3: imul r8, rdi
    r8 = t84;

    // 0x1813372c7: xor r8, rdx
    r8 = t85;

    // 0x1813372dc: sete bl
    rbx = t86;

    // 0x1813372df: and ebx, eax
    rbx = t87;

    // 0x1813372ef: mov r9, qword ptr [rbp - 0x40]
    r9 = v7073;

    // 0x1813372f3: mov r12, r9
    r12 = v8157;

    // 0x1813372f6: xor r12, rdx
    r12 = t88;

    // 0x1813372f9: imul r12, rdx
    r12 = t89;

    // 0x1813372fd: mov rcx, r12
    rcx = v8168;

    // 0x181337300: shr rcx, 0x3c
    rcx = t90;

    // 0x181337304: mov rax, r12
    rax = v8168;

    // 0x181337307: shr rax, 0x20
    rax = t91;

    // 0x18133730b: shr rax, cl
    rax = t92;

    // 0x181337318: mov r10, r9
    r10 = v8157;

    // 0x18133731b: xor r10, rdi
    r10 = t93;

    // 0x18133731e: imul r10, rdi
    r10 = t94;

    // 0x181337322: mov rcx, r10
    rcx = v8208;

    // 0x181337325: shr rcx, 0x3c
    rcx = t95;

    // 0x181337329: mov r8, r10
    r8 = v8208;

    // 0x18133732c: shr r8, 0x20
    r8 = t96;

    // 0x181337330: shr r8, cl
    r8 = t97;

    // 0x181337333: xor rax, r12
    rax = t98;

    // 0x181337336: imul rax, rdx
    rax = t99;

    // 0x18133733a: xor r8, r10
    r8 = t100;

    // 0x18133733d: imul r8, rdi
    r8 = t101;

    // 0x181337341: xor rax, r8
    rax = t102;

    // 0x18133734e: xor rdx, rax
    rdx = t103;

    // 0x18133735b: mov rdi, r9
    rdi = v8157;

    // 0x18133735e: xor rdi, rax
    rdi = t104;

    // 0x181337361: imul rdi, rax
    rdi = t105;

    // 0x181337365: mov rcx, rdi
    rcx = v8286;

    // 0x181337368: shr rcx, 0x3c
    rcx = t106;

    // 0x18133736c: mov r10, rdi
    r10 = v8286;

    // 0x18133736f: shr r10, 0x20
    r10 = t107;

    // 0x181337373: shr r10, cl
    r10 = t108;

    // 0x181337376: xor r10, rdi
    r10 = t109;

    // 0x181337379: imul r10, rax
    r10 = t110;

    // 0x18133737d: xor r10, r8
    r10 = t111;

    // 0x18133738a: xor rdi, r10
    rdi = t112;

    // 0x18133738d: imul r15, rbx
    r15 = t113;

    // 0x181337391: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6366;

    // 0x181337395: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6484;

    // 0x1813373ac: sub rax, r15
    rax = t114;

    // 0x1813373af: imul rax, rcx
    rax = v8370;

    // 0x1813373b3: or rdi, rdx
    rdi = t115;

    // 0x1813373bd: sete dl
    rdx = t116;

    // 0x1813373ca: mov r10, r9
    r10 = v8157;

    // 0x1813373cd: xor r10, rdi
    r10 = t117;

    // 0x1813373d0: imul r10, rdi
    r10 = t118;

    // 0x1813373d4: mov rcx, r10
    rcx = v8413;

    // 0x1813373d7: shr rcx, 0x3c
    rcx = t119;

    // 0x1813373db: mov r12, r10
    r12 = v8413;

    // 0x1813373de: shr r12, 0x20
    r12 = t120;

    // 0x1813373e2: shr r12, cl
    r12 = t121;

    // 0x1813373e5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7537;

    // 0x1813373ed: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8019;

    // 0x1813373f5: xor r12, r10
    r12 = t122;

    // 0x1813373f8: imul r12, rdi
    r12 = t123;

    // 0x1813373fc: mov rcx, rbx
    rcx = v8348;

    // 0x1813373ff: and cl, dl
    rcx = t124;

    // 0x181337401: xor r12, r8
    r12 = t125;

    // 0x18133740e: xor rdx, r12
    rdx = t126;

    // 0x18133741a: sete dl
    rdx = t127;

    // 0x18133741d: movzx ecx, cl
    rcx = t128;

    // 0x181337420: and edx, ecx
    rdx = t129;

    // 0x181337422: mov r10, rdx
    r10 = v8524;

    // 0x181337433: xor r9, rdx
    r9 = t130;

    // 0x181337436: imul r9, rdx
    r9 = t131;

    // 0x18133743a: mov rcx, r9
    rcx = v8553;

    // 0x18133743d: shr rcx, 0x3c
    rcx = t132;

    // 0x181337441: mov rdi, r9
    rdi = v8553;

    // 0x181337444: shr rdi, 0x20
    rdi = t133;

    // 0x181337448: shr rdi, cl
    rdi = t134;

    // 0x18133744b: xor rdi, r9
    rdi = t135;

    // 0x18133744e: imul rdi, rdx
    rdi = t136;

    // 0x181337452: xor rdi, r8
    rdi = t137;

    // 0x181337455: add rax, r15
    rax = t138;

    // 0x181337458: sub rdi, rax
    rdi = t139;

    // 0x181337465: add rsi, rdi
    rsi = t140;

    // 0x181337468: imul rsi, r10
    rsi = t141;

    // 0x18133746c: add rsi, rax
    rsi = t142;

    // 0x181337479: mov r12, qword ptr [rbp - 0x80]
    r12 = v7105;

    // 0x18133747d: mov rdx, r12
    rdx = v8640;

    // 0x181337480: xor rdx, rax
    rdx = v8638;

    // 0x181337487: mov rcx, rdx
    rcx = v8651;

    // 0x18133748e: mov r9, rdx
    r9 = v8651;

    // 0x1813374a2: mov r8, r12
    r8 = v8640;

    // 0x1813374a5: xor r8, rdi
    r8 = v8680;

    // 0x1813374ac: mov rcx, r8
    rcx = v8691;

    // 0x1813374b3: mov r10, r8
    r10 = v8691;

    // 0x1813374e5: mov rdi, r12
    rdi = v8640;

    // 0x1813374e8: xor rdi, rdx
    rdi = v8758;

    // 0x1813374ef: mov rcx, rdi
    rcx = v8769;

    // 0x1813374f6: mov r8, rdi
    r8 = v8769;

    // 0x181337517: mov r14, qword ptr [rbp - 0x50]
    r14 = v6366;

    // 0x18133751e: mov r15, qword ptr [rbp - 0x20]
    r15 = v6454;

    // 0x18133752f: sub rdx, rsi
    rdx = t143;

    // 0x181337539: imul rdx, rdi
    rdx = v8840;

    // 0x18133754d: mov r8, r12
    r8 = v8640;

    // 0x181337550: xor r8, rdi
    r8 = v8874;

    // 0x181337557: mov rcx, r8
    rcx = v8885;

    // 0x18133755e: mov r10, r8
    r10 = v8885;

    // 0x181337593: mov r8, r12
    r8 = v8640;

    // 0x181337596: xor r8, rdi
    r8 = v8958;

    // 0x18133759d: mov rcx, r8
    rcx = v8969;

    // 0x1813375a4: mov rbx, r8
    rbx = v8969;

    // 0x1813375c2: mov rax, rbx
    rax = v9029;

    // 0x1813375c5: sub rax, rsi
    rax = t144;

    // 0x1813375c8: sub rax, rdx
    rax = t145;

    // 0x1813375d5: add rdi, rax
    rdi = t146;

    // 0x1813375e2: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v9064;

    // 0x1813375f7: mov r8, qword ptr [rbp - 0x28]
    r8 = v6591;

    // 0x1813375fb: imul rax, r8
    rax = v9080;

    // 0x181337609: xor r8, r10
    r8 = t147;

    // 0x18133760c: imul r8, r10
    r8 = t148;

    // 0x181337610: mov rcx, r8
    rcx = v9095;

    // 0x181337613: shr rcx, 0x3c
    rcx = t149;

    // 0x181337617: mov r9, r8
    r9 = v9095;

    // 0x18133761a: shr r9, 0x20
    r9 = t150;

    // 0x18133761e: shr r9, cl
    r9 = t151;

    // 0x181337621: xor r9, r8
    r9 = t152;

    // 0x181337624: imul r9, r10
    r9 = t153;

    // 0x181337628: xor r9, qword ptr [rbp - 0xb0]
    r9 = t154;

    // 0x181337633: lea rcx, [rdx + rdi]
    rcx = v8861;

    // 0x181337637: add rcx, rsi
    rcx = t155;

    // 0x18133763a: mov r8, r9
    r8 = v9135;

    // 0x18133763d: sub r8, rsi
    r8 = t156;

    // 0x181337640: sub r8, rdx
    r8 = t157;

    // 0x181337643: sub r8, rdi
    r8 = v9166;

    // 0x181337646: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6578;

    // 0x18133764a: mov r15, r14
    r15 = v8825;

    // 0x18133765e: sub rdx, rcx
    rdx = t158;

    // 0x181337669: sub r8, rdx
    r8 = v9174;

    // 0x181337676: add rsi, r8
    rsi = t159;

    // 0x181337679: add rcx, qword ptr [rbp - 0x78]
    rcx = t160;

    // 0x18133767d: add rcx, rdx
    rcx = v9238;

    // 0x18133768a: add rdx, rcx
    rdx = t161;

    // 0x18133768d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6892;

    // 0x181337695: add rdx, rsi
    rdx = v9256;

    // 0x181337698: mov r14, rdx
    r14 = v9270;

    // 0x1813376a9: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7613;

    // 0x1813376c2: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6424;

    // 0x1813376c9: or rsi, qword ptr [rbp - 0xb8]
    rsi = v6925;

    // 0x1813376d0: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7092;

    // 0x1813376d7: add rdx, r8
    rdx = t162;

    // 0x1813376da: or r13, r10
    r13 = v9193;

    // 0x1813376e1: or rsi, rdi
    rsi = v9264;

    // 0x1813376e4: or rsi, r13
    rsi = v9324;

    // 0x1813376eb: add rsi, rcx
    rsi = v9295;

    // 0x1813376fb: mov rcx, r12
    rcx = v8640;

    // 0x18133770e: mov dl, byte ptr [rbp - 1]
    rdx = t163;

    // 0x181337711: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6912;

    // 0x18133771b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8497;

    // 0x18133771f: or rcx, qword ptr [rbp - 0x88]
    rcx = t164;

    // 0x181337726: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6327;

    // 0x181337731: mov rax, qword ptr [rbp - 0xc8]
    rax = v7000;

    // 0x18133773c: mov rax, qword ptr [rbp - 0xc0]
    rax = v7015;

    // 0x181337751: setne r13b
    r13 = t165;

    // 0x181337755: or r13b, dl
    r13 = t165;

    // 0x181337758: and r13b, dil
    r13 = t166;

    // 0x181337768: add r11, r8
    r11 = t167;

    // 0x18133776b: mov rax, qword ptr [rbp - 0x18]
    rax = v8524;

    // 0x18133776f: or rax, qword ptr [rbp - 0x90]
    rax = t168;

    // 0x181337780: imul r15, qword ptr [rbp - 0x58]
    r15 = t169;

    // 0x18133778f: add rdi, r15
    rdi = t170;

    // 0x181337792: imul rdi, rax
    rdi = t171;

    // 0x1813377a0: sub rcx, r11
    rcx = t172;

    // 0x1813377a3: mov rax, qword ptr [rbp - 0x40]
    rax = v8848;

    // 0x1813377a7: imul rcx, rax
    rcx = v9542;

    // 0x1813377b9: imul rdx, rax
    rdx = v9558;

    // 0x1813377bd: sub r15, rdi
    r15 = t173;

    // 0x1813377ca: add rsi, r15
    rsi = t174;

    // 0x1813377cd: imul rsi, rax
    rsi = v9580;

    // 0x1813377d1: mov r14, qword ptr [rbp - 0x60]
    r14 = v6892;

    // 0x1813377d5: or rax, r14
    rax = v9550;

    // 0x1813377d8: or rax, qword ptr [rbp - 0x10]
    rax = v9594;

    // 0x1813377dc: movzx r13d, r13b
    r13 = t175;

    // 0x1813377e0: or rax, r13
    rax = t176;

    // 0x1813377e3: imul rax, r12
    rax = t177;

    // 0x1813377f4: add r12, rax
    r12 = t178;

    // 0x1813377f7: mov r10, qword ptr [rbp - 0x68]
    r10 = v6327;

    // 0x181337802: mov r13, qword ptr [rbp - 0x78]
    r13 = v7030;

    // 0x181337806: mov rax, r13
    rax = v9654;

    // 0x181337809: sub rax, r11
    rax = t179;

    // 0x18133780c: sub rax, rcx
    rax = t180;

    // 0x181337819: add r8, rax
    r8 = t181;

    // 0x18133781c: add r8, rbx
    r8 = t182;

    // 0x181337824: mov rbx, rax
    rbx = v9666;

    // 0x181337827: sub rbx, r8
    rbx = v9696;

    // 0x181337834: add r12, rbx
    r12 = t183;

    // 0x18133783c: add rax, r9
    rax = t184;

    // 0x18133783f: sub rax, r8
    rax = v9720;

    // 0x181337842: sub rax, r12
    rax = v9728;

    // 0x18133784f: add r9, rax
    r9 = t185;

    // 0x181337852: add rcx, r11
    rcx = t186;

    // 0x181337855: add rcx, r8
    rcx = v9754;

    // 0x181337858: add rcx, r12
    rcx = v9762;

    // 0x181337865: add rax, rcx
    rax = t187;

    // 0x18133786c: add rax, r9
    rax = v9780;

    // 0x181337876: mov r8, qword ptr [rbp - 0x70]
    r8 = v7043;

    // 0x18133787a: mov rcx, r13
    rcx = v9654;

    // 0x1813378a1: imul rax, qword ptr [rbp - 0x58]
    rax = t188;

    // 0x1813378a6: sub r15, rsi
    r15 = t189;

    // 0x1813378b3: add rcx, r15
    rcx = t190;

    // 0x1813378bb: sub r15, rcx
    r15 = v9858;

    // 0x1813378c8: add rdx, r15
    rdx = t191;

    // 0x1813378cf: add rax, r8
    rax = t192;

    // 0x1813378d2: add rax, rdi
    rax = t193;

    // 0x1813378d5: add rax, rsi
    rax = t194;

    // 0x1813378d8: add rax, rcx
    rax = v9918;

    // 0x1813378db: add rax, rdx
    rax = v9926;

    // 0x1813378e8: add rcx, rax
    rcx = t195;

    // 0x1813378eb: add rcx, qword ptr [rbp - 0x28]
    rcx = t196;

    // 0x1813378ef: mov r12, r10
    r12 = v9641;

    // 0x1813378f9: pop rbp
    rbp = v6337;

    // 0x1806004c1: mov rbp, rsp
    rbp = v9975;

    // 0x1806004cb: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1806004d3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1806004e2: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v9833;

    // 0x18060051b: mov rdi, r12
    rdi = v9960;

    // 0x180600528: mov rcx, qword ptr [rdi + 0x198]
    rcx = v9792;

    // 0x18060052f: mov r11, rdi
    r11 = v10055;

    // 0x18060053a: shr ecx, 6
    rcx = t197;

    // 0x180600540: mov edx, ecx
    rdx = t197;

    // 0x180600542: and edx, 1
    rdx = t198;

    // 0x18060054c: mov rdi, rsi
    rdi = v9999;

    // 0x18060054f: sub rdi, rcx
    rdi = t199;

    // 0x180600552: imul rdi, rdx
    rdi = t200;

    // 0x180600569: add rcx, rdi
    rcx = t201;

    // 0x18060058e: mov rdx, qword ptr [r11 + 0x170]
    rdx = v9633;

    // 0x180600598: sub rsi, rcx
    rsi = v10210;

    // 0x1806005a2: add r9, rcx
    r9 = v10230;

    // 0x1806005af: mov rdi, rdx
    rdi = v10208;

    // 0x1806005b2: xor rdi, rax
    rdi = t202;

    // 0x1806005b5: imul rdi, rax
    rdi = t203;

    // 0x1806005b9: mov rcx, rdi
    rcx = v10257;

    // 0x1806005bc: shr rcx, 0x3c
    rcx = t204;

    // 0x1806005c0: mov r10, rdi
    r10 = v10257;

    // 0x1806005c3: shr r10, 0x20
    r10 = t205;

    // 0x1806005c7: shr r10, cl
    r10 = t206;

    // 0x1806005ca: add r9, rsi
    r9 = v10238;

    // 0x1806005cd: xor r10, rdi
    r10 = t207;

    // 0x1806005d0: imul r10, rax
    r10 = t208;

    // 0x1806005de: mov rsi, rdx
    rsi = v10208;

    // 0x1806005e1: xor rsi, rax
    rsi = t209;

    // 0x1806005e4: imul rsi, rax
    rsi = t210;

    // 0x1806005e8: mov rcx, rsi
    rcx = v10316;

    // 0x1806005eb: shr rcx, 0x3c
    rcx = t211;

    // 0x1806005ef: mov rdi, rsi
    rdi = v10316;

    // 0x1806005f2: shr rdi, 0x20
    rdi = t212;

    // 0x1806005f6: shr rdi, cl
    rdi = t213;

    // 0x1806005f9: xor rdi, rsi
    rdi = t214;

    // 0x1806005fc: imul rdi, rax
    rdi = t215;

    // 0x180600600: xor rdi, r10
    rdi = t216;

    // 0x18060060d: xor rsi, rdi
    rsi = t217;

    // 0x18060061a: mov rdi, rdx
    rdi = v10208;

    // 0x18060061d: xor rdi, rax
    rdi = t218;

    // 0x180600620: imul rdi, rax
    rdi = t219;

    // 0x180600624: mov rcx, rdi
    rcx = v10383;

    // 0x180600627: shr rcx, 0x3c
    rcx = t220;

    // 0x18060062b: mov r11, rdi
    r11 = v10383;

    // 0x18060062e: shr r11, 0x20
    r11 = t221;

    // 0x180600632: shr r11, cl
    r11 = t222;

    // 0x180600635: xor r11, rdi
    r11 = t223;

    // 0x180600638: imul r11, rax
    r11 = t224;

    // 0x18060063c: xor r11, r10
    r11 = t225;

    // 0x18060064d: xor rcx, r11
    rcx = t226;

    // 0x180600652: or rcx, rsi
    rcx = t227;

    // 0x180600655: sete al
    rax = t228;

    // 0x180600662: mov rdi, rdx
    rdi = v10208;

    // 0x180600665: xor rdi, rsi
    rdi = t229;

    // 0x180600668: imul rdi, rsi
    rdi = t230;

    // 0x18060066c: mov rcx, rdi
    rcx = v10477;

    // 0x18060066f: shr rcx, 0x3c
    rcx = t231;

    // 0x180600673: mov r11, rdi
    r11 = v10477;

    // 0x180600676: shr r11, 0x20
    r11 = t232;

    // 0x18060067a: shr r11, cl
    r11 = t233;

    // 0x18060067d: xor r11, rdi
    r11 = t234;

    // 0x180600680: imul r11, rsi
    r11 = t235;

    // 0x180600684: xor r11, r10
    r11 = t236;

    // 0x180600699: sete cl
    rcx = t237;

    // 0x18060069c: and ecx, eax
    rcx = t238;

    // 0x1806006ac: mov rdi, rdx
    rdi = v10208;

    // 0x1806006af: xor rdi, rsi
    rdi = t239;

    // 0x1806006b2: imul rdi, rsi
    rdi = t240;

    // 0x1806006b6: mov rcx, rdi
    rcx = v10568;

    // 0x1806006b9: shr rcx, 0x3c
    rcx = t241;

    // 0x1806006bd: mov rax, rdi
    rax = v10568;

    // 0x1806006c0: shr rax, 0x20
    rax = t242;

    // 0x1806006c4: shr rax, cl
    rax = t243;

    // 0x1806006d1: mov rbx, rdx
    rbx = v10208;

    // 0x1806006d4: xor rbx, r11
    rbx = t244;

    // 0x1806006d7: imul rbx, r11
    rbx = t245;

    // 0x1806006db: mov rcx, rbx
    rcx = v10608;

    // 0x1806006de: shr rcx, 0x3c
    rcx = t246;

    // 0x1806006e2: mov r14, rbx
    r14 = v10608;

    // 0x1806006e5: shr r14, 0x20
    r14 = t247;

    // 0x1806006e9: shr r14, cl
    r14 = t248;

    // 0x1806006ec: xor rax, rdi
    rax = t249;

    // 0x1806006ef: imul rax, rsi
    rax = t250;

    // 0x1806006f3: xor r14, rbx
    r14 = t251;

    // 0x1806006f6: imul r14, r11
    r14 = t252;

    // 0x1806006fa: xor rax, r14
    rax = t253;

    // 0x180600707: xor rsi, rax
    rsi = t254;

    // 0x180600714: mov rdi, rdx
    rdi = v10208;

    // 0x180600717: xor rdi, rax
    rdi = t255;

    // 0x18060071a: imul rdi, rax
    rdi = t256;

    // 0x18060071e: mov rcx, rdi
    rcx = v10686;

    // 0x180600721: shr rcx, 0x3c
    rcx = t257;

    // 0x180600725: mov r11, rdi
    r11 = v10686;

    // 0x180600728: shr r11, 0x20
    r11 = t258;

    // 0x18060072c: shr r11, cl
    r11 = t259;

    // 0x18060072f: xor r11, rdi
    r11 = t260;

    // 0x180600732: imul r11, rax
    r11 = t261;

    // 0x180600736: xor r11, r14
    r11 = t262;

    // 0x180600743: xor rax, r11
    rax = t263;

    // 0x180600749: mov r10, r8
    r10 = v10012;

    // 0x180600757: or rax, rsi
    rax = t264;

    // 0x18060075a: sete al
    rax = t265;

    // 0x180600767: mov rdi, rdx
    rdi = v10208;

    // 0x18060076a: xor rdi, rsi
    rdi = t266;

    // 0x18060076d: imul rdi, rsi
    rdi = t267;

    // 0x180600771: mov rcx, rdi
    rcx = v10795;

    // 0x180600774: shr rcx, 0x3c
    rcx = t268;

    // 0x180600778: mov r11, rdi
    r11 = v10795;

    // 0x18060077b: shr r11, 0x20
    r11 = t269;

    // 0x18060077f: shr r11, cl
    r11 = t270;

    // 0x180600782: xor r11, rdi
    r11 = t271;

    // 0x180600785: imul r11, rsi
    r11 = t272;

    // 0x180600789: and al, r12b
    rax = t273;

    // 0x18060078c: xor r11, r14
    r11 = t274;

    // 0x18060079e: sete sil
    rsi = t275;

    // 0x1806007a2: mov r8, rsi
    r8 = v10866;

    // 0x1806007af: mov r11, rdx
    r11 = v10208;

    // 0x1806007b2: xor r11, rdi
    r11 = t276;

    // 0x1806007b5: imul r11, rdi
    r11 = t277;

    // 0x1806007b9: mov rcx, r11
    rcx = v10881;

    // 0x1806007bc: shr rcx, 0x3c
    rcx = t278;

    // 0x1806007c0: mov rsi, r11
    rsi = v10881;

    // 0x1806007c3: shr rsi, 0x20
    rsi = t279;

    // 0x1806007c7: shr rsi, cl
    rsi = t280;

    // 0x1806007d7: xor rsi, r11
    rsi = t281;

    // 0x1806007da: imul rsi, rdi
    rsi = t282;

    // 0x1806007e8: mov r11, rdx
    r11 = v10208;

    // 0x1806007eb: xor r11, rax
    r11 = t283;

    // 0x1806007ee: imul r11, rax
    r11 = t284;

    // 0x1806007f2: mov rcx, r11
    rcx = v10952;

    // 0x1806007f5: shr rcx, 0x3c
    rcx = t285;

    // 0x1806007f9: mov rdi, r11
    rdi = v10952;

    // 0x1806007fc: shr rdi, 0x20
    rdi = t286;

    // 0x180600800: shr rdi, cl
    rdi = t287;

    // 0x180600803: xor rdi, r11
    rdi = t288;

    // 0x180600806: imul rdi, rax
    rdi = t289;

    // 0x18060080a: xor rsi, rdi
    rsi = t290;

    // 0x180600817: mov r11, rdx
    r11 = v10208;

    // 0x18060081a: xor r11, rax
    r11 = t291;

    // 0x18060081d: imul r11, rax
    r11 = t292;

    // 0x180600821: mov rcx, r11
    rcx = v11010;

    // 0x180600824: shr rcx, 0x3c
    rcx = t293;

    // 0x180600828: mov rbx, r11
    rbx = v11010;

    // 0x18060082b: shr rbx, 0x20
    rbx = t294;

    // 0x18060082f: shr rbx, cl
    rbx = t295;

    // 0x18060083c: xor rcx, rsi
    rcx = t296;

    // 0x18060083f: xor rbx, r11
    rbx = t297;

    // 0x180600842: imul rbx, rax
    rbx = t298;

    // 0x180600846: xor rbx, rdi
    rbx = t299;

    // 0x180600853: xor rax, rbx
    rax = t300;

    // 0x18060085d: mov r10, r15
    r10 = v10196;

    // 0x180600867: or rax, rcx
    rax = t301;

    // 0x18060086a: sete r11b
    r11 = t302;

    // 0x180600878: mov rsi, rdx
    rsi = v10208;

    // 0x18060087b: xor rsi, rax
    rsi = t303;

    // 0x18060087e: imul rsi, rax
    rsi = t304;

    // 0x180600882: mov rcx, rsi
    rcx = v11124;

    // 0x180600885: shr rcx, 0x3c
    rcx = t305;

    // 0x180600889: mov r15, rsi
    r15 = v11124;

    // 0x18060088c: shr r15, 0x20
    r15 = t306;

    // 0x180600890: shr r15, cl
    r15 = t307;

    // 0x180600893: xor r15, rsi
    r15 = t308;

    // 0x180600896: imul r15, rax
    r15 = t309;

    // 0x18060089a: and r11b, r10b
    r11 = t310;

    // 0x18060089d: xor r15, rdi
    r15 = t311;

    // 0x1806008af: sete cl
    rcx = t312;

    // 0x1806008b2: mov rsi, rcx
    rsi = v11195;

    // 0x1806008b5: mov rax, qword ptr [rbp - 0x10]
    rax = v10055;

    // 0x1806008b9: mov rbx, qword ptr [rax + 8]
    rbx = v9082;

    // 0x1806008c7: mov r13, rbx
    r13 = v11201;

    // 0x1806008ca: xor r13, r15
    r13 = t313;

    // 0x1806008cd: imul r13, r15
    r13 = t314;

    // 0x1806008d1: mov rcx, r13
    rcx = v11214;

    // 0x1806008d4: shr rcx, 0x3c
    rcx = t315;

    // 0x1806008d8: mov rax, r13
    rax = v11214;

    // 0x1806008db: shr rax, 0x20
    rax = t316;

    // 0x1806008df: shr rax, cl
    rax = t317;

    // 0x1806008e8: mov r10, rsi
    r10 = v11245;

    // 0x1806008ef: xor rax, r13
    rax = t318;

    // 0x1806008f2: imul rax, r15
    rax = t319;

    // 0x1806008f6: mov r15, rbx
    r15 = v11201;

    // 0x180600903: xor r15, r13
    r15 = t320;

    // 0x180600906: imul r15, r13
    r15 = t321;

    // 0x18060090a: mov rcx, r15
    rcx = v11287;

    // 0x18060090d: shr rcx, 0x3c
    rcx = t322;

    // 0x180600911: mov r11, r15
    r11 = v11287;

    // 0x180600914: shr r11, 0x20
    r11 = t323;

    // 0x180600918: shr r11, cl
    r11 = t324;

    // 0x18060091b: xor r11, r15
    r11 = t325;

    // 0x18060091e: imul r11, r13
    r11 = t326;

    // 0x180600922: xor r11, rax
    r11 = t327;

    // 0x180600925: mov rsi, rbx
    rsi = v11201;

    // 0x180600932: xor rsi, r13
    rsi = t328;

    // 0x180600935: imul rsi, r13
    rsi = t329;

    // 0x180600939: mov rcx, rsi
    rcx = v11345;

    // 0x18060093c: shr rcx, 0x3c
    rcx = t330;

    // 0x180600940: mov r15, rsi
    r15 = v11345;

    // 0x180600943: shr r15, 0x20
    r15 = t331;

    // 0x180600947: shr r15, cl
    r15 = t332;

    // 0x180600954: xor rcx, r11
    rcx = t333;

    // 0x180600957: xor r15, rsi
    r15 = t334;

    // 0x18060095a: imul r15, r13
    r15 = t335;

    // 0x18060095e: xor r15, rax
    r15 = t336;

    // 0x18060096b: xor r11, r15
    r11 = t337;

    // 0x18060096e: or r11, rcx
    r11 = t338;

    // 0x180600971: mov rsi, rbx
    rsi = v11201;

    // 0x18060097e: xor rsi, r15
    rsi = t339;

    // 0x180600981: imul rsi, r15
    rsi = t340;

    // 0x180600985: mov rcx, rsi
    rcx = v11428;

    // 0x180600988: shr rcx, 0x3c
    rcx = t341;

    // 0x18060098c: mov r13, rsi
    r13 = v11428;

    // 0x18060098f: shr r13, 0x20
    r13 = t342;

    // 0x180600993: shr r13, cl
    r13 = t343;

    // 0x180600996: xor r13, rsi
    r13 = t344;

    // 0x180600999: imul r13, r15
    r13 = t345;

    // 0x18060099d: xor r13, rax
    r13 = t346;

    // 0x1806009aa: xor rcx, r13
    rcx = t347;

    // 0x1806009ad: or rcx, r11
    rcx = t348;

    // 0x1806009b5: sete cl
    rcx = t349;

    // 0x1806009c7: mov r12, qword ptr [rbp - 0x60]
    r12 = v10757;

    // 0x1806009cb: mov r11, r12
    r11 = v11526;

    // 0x1806009ce: or r11, rsi
    r11 = v11513;

    // 0x1806009e0: mov r8, r11
    r8 = v11530;

    // 0x1806009e3: or r8, rsi
    r8 = v11548;

    // 0x1806009e6: mov rsi, r10
    rsi = v11252;

    // 0x1806009e9: or rsi, rcx
    rsi = v11495;

    // 0x1806009f3: mov r10, qword ptr [rbp - 0x88]
    r10 = v10912;

    // 0x1806009fa: or r8, r10
    r8 = v11590;

    // 0x1806009fd: or r8, rsi
    r8 = v11572;

    // 0x180600a1c: add rsi, rcx
    rsi = v11623;

    // 0x180600a1f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10055;

    // 0x180600a3c: mov r15, qword ptr [rbp - 0x58]
    r15 = v10539;

    // 0x180600a40: imul rsi, r15
    rsi = t350;

    // 0x180600a44: add rsi, qword ptr [rcx + 0x50]
    rsi = t351;

    // 0x180600a4f: mov rsi, qword ptr [rcx]
    rsi = v9278;

    // 0x180600a56: mov r13, qword ptr [rcx + 0x38]
    r13 = v9441;

    // 0x180600a5a: mov rsi, qword ptr [rcx + 0x78]
    rsi = v2048;

    // 0x180600a65: mov rsi, qword ptr [rcx + 0x80]
    rsi = v9454;

    // 0x180600a73: mov rsi, qword ptr [rcx + 0xc8]
    rsi = v2051;

    // 0x180600aab: mov r11, rdx
    r11 = v10208;

    // 0x180600aae: mov r8, rdx
    r8 = v10208;

    // 0x180600ab1: xor r8, rsi
    r8 = t352;

    // 0x180600ab4: imul r8, rsi
    r8 = t353;

    // 0x180600ab8: mov rcx, r8
    rcx = v11772;

    // 0x180600abb: shr rcx, 0x3c
    rcx = t354;

    // 0x180600abf: mov r9, r8
    r9 = v11772;

    // 0x180600ac2: shr r9, 0x20
    r9 = t355;

    // 0x180600ac6: shr r9, cl
    r9 = t356;

    // 0x180600ac9: xor r9, r8
    r9 = t357;

    // 0x180600acc: imul r9, rsi
    r9 = t358;

    // 0x180600ad0: xor r9, qword ptr [rbp - 0x28]
    r9 = t359;

    // 0x180600ade: mov rsi, r11
    rsi = v11761;

    // 0x180600ae8: xor rsi, rdx
    rsi = t360;

    // 0x180600aeb: imul rsi, rdx
    rsi = t361;

    // 0x180600aef: mov rcx, rsi
    rcx = v11841;

    // 0x180600af2: shr rcx, 0x3c
    rcx = t362;

    // 0x180600af6: mov r8, rsi
    r8 = v11841;

    // 0x180600af9: shr r8, 0x20
    r8 = t363;

    // 0x180600afd: shr r8, cl
    r8 = t364;

    // 0x180600b0a: add rcx, r9
    rcx = t365;

    // 0x180600b0d: xor r8, rsi
    r8 = t366;

    // 0x180600b10: imul r8, rdx
    r8 = t367;

    // 0x180600b14: xor r8, r14
    r8 = t368;

    // 0x180600b17: imul rcx, r15
    rcx = t369;

    // 0x180600b25: sub rsi, rcx
    rsi = t370;

    // 0x180600b2c: add rsi, rcx
    rsi = v11898;

    // 0x180600b2f: mov rcx, r8
    rcx = v11891;

    // 0x180600b32: sub rcx, rsi
    rcx = t371;

    // 0x180600b3f: add rdx, rcx
    rdx = t372;

    // 0x180600b46: add rdx, rsi
    rdx = v11916;

    // 0x180600b53: mov r15, r11
    r15 = v11761;

    // 0x180600b56: xor r15, rsi
    r15 = t373;

    // 0x180600b59: imul r15, rsi
    r15 = t374;

    // 0x180600b5d: mov rcx, r15
    rcx = v11967;

    // 0x180600b60: shr rcx, 0x3c
    rcx = t375;

    // 0x180600b64: mov r12, r15
    r12 = v11967;

    // 0x180600b67: shr r12, 0x20
    r12 = t376;

    // 0x180600b6b: shr r12, cl
    r12 = t377;

    // 0x180600b78: sub r11, rdx
    r11 = t378;

    // 0x180600b8a: sub r14, rdx
    r14 = t379;

    // 0x180600b8d: sub r14, r11
    r14 = v12012;

    // 0x180600b90: xor r12, r15
    r12 = t380;

    // 0x180600b93: imul r12, rsi
    r12 = t381;

    // 0x180600b97: xor r12, rdi
    r12 = t382;

    // 0x180600ba3: mov rcx, r12
    rcx = v12039;

    // 0x180600ba6: sub rcx, rdx
    rcx = t383;

    // 0x180600ba9: sub rcx, r11
    rcx = v12063;

    // 0x180600bac: sub rcx, r14
    rcx = v12071;

    // 0x180600bb9: add rdi, rcx
    rdi = t384;

    // 0x180600bbc: mov rsi, rbx
    rsi = v11201;

    // 0x180600bc9: xor rsi, r15
    rsi = t385;

    // 0x180600bcc: imul rsi, r15
    rsi = t386;

    // 0x180600bd0: mov rcx, rsi
    rcx = v12108;

    // 0x180600bd3: shr rcx, 0x3c
    rcx = t387;

    // 0x180600bd7: mov r9, rsi
    r9 = v12108;

    // 0x180600bda: shr r9, 0x20
    r9 = t388;

    // 0x180600bde: shr r9, cl
    r9 = t389;

    // 0x180600be1: xor r9, rsi
    r9 = t390;

    // 0x180600be4: imul r9, r15
    r9 = t391;

    // 0x180600be8: xor r9, rax
    r9 = t392;

    // 0x180600bf7: mov rax, r9
    rax = v12148;

    // 0x180600bfa: sub rax, rdx
    rax = t393;

    // 0x180600bfd: sub rax, r11
    rax = v12172;

    // 0x180600c00: sub rax, r14
    rax = v12180;

    // 0x180600c03: sub rax, rdi
    rax = v12188;

    // 0x180600c10: add rcx, rax
    rcx = t394;

    // 0x180600c13: add rdx, qword ptr [rbp - 0x70]
    rdx = t395;

    // 0x180600c17: add rdx, r11
    rdx = v12214;

    // 0x180600c1a: add rdx, r14
    rdx = v12222;

    // 0x180600c1d: add rdx, rdi
    rdx = v12230;

    // 0x180600c2a: add rax, rdx
    rax = t396;

    // 0x180600c32: add rax, rcx
    rax = v12248;

    // 0x180600c3c: mov r9, qword ptr [rbp - 0x10]
    r9 = v10055;

    // 0x180600c43: mov r14, qword ptr [rbp - 0x50]
    r14 = v10012;

    // 0x180600c50: mov rsi, rbx
    rsi = v11201;

    // 0x180600c53: shr rsi, cl
    rsi = t397;

    // 0x180600c5d: mov rax, rbx
    rax = v11201;

    // 0x180600c60: sub rax, rsi
    rax = t398;

    // 0x180600c63: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11599;

    // 0x180600c67: mov r15, qword ptr [rbp - 0x58]
    r15 = v10539;

    // 0x180600c6b: or rcx, r15
    rcx = v12343;

    // 0x180600c72: imul rax, rcx
    rax = t399;

    // 0x180600c76: add rax, rsi
    rax = t400;

    // 0x180600c7d: mov eax, ebx
    rax = t401;

    // 0x180600c84: mov rdx, rax
    rdx = v12387;

    // 0x180600c87: or rdx, rcx
    rdx = t402;

    // 0x180600c8a: neg rdx
    rdx = t403;

    // 0x180600c8d: add rdx, rax
    rdx = t404;

    // 0x180600c90: add rdx, 0x1ff
    rdx = t405;

    // 0x180600c97: add rax, rcx
    rax = t406;

    // 0x180600c9f: setb sil
    rsi = t407;

    // 0x180600ca6: sbb esi, 0
    rsi = t408;

    // 0x180600cb3: and r11, rdx
    r11 = t409;

    // 0x180600cb6: shl rsi, 0x26
    rsi = t410;

    // 0x180600cba: or r11, rsi
    r11 = t411;

    // 0x180600cc7: add rax, qword ptr [rbp - 0x30]
    rax = t412;

    // 0x180600cd5: add rcx, r8
    rcx = t413;

    // 0x180600cf2: imul r8, r15
    r8 = t414;

    // 0x180600d00: lea r12, [r8 + rcx]
    r12 = t415;

    // 0x180600d04: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10757;

    // 0x180600d0c: sub r8, r12
    r8 = v12541;

    // 0x180600d19: add rdx, r8
    rdx = t416;

    // 0x180600d24: mov rdi, r10
    rdi = v11590;

    // 0x180600d27: or rdi, r15
    rdi = v12343;

    // 0x180600d2a: mov rax, qword ptr [rbp - 0xa0]
    rax = v11530;

    // 0x180600d31: or rax, rdi
    rax = v12590;

    // 0x180600d34: sub r13, r11
    r13 = t417;

    // 0x180600d37: imul rax, r13
    rax = t418;

    // 0x180600d48: sub r10, r11
    r10 = t419;

    // 0x180600d4b: sub r10, rax
    r10 = t420;

    // 0x180600d58: add r15, r10
    r15 = t421;

    // 0x180600d5b: lea r10, [rax + r11]
    r10 = t422;

    // 0x180600d5f: sub r13, rax
    r13 = t423;

    // 0x180600d62: mov r11, r15
    r11 = v12645;

    // 0x180600d65: mov rdx, qword ptr [rbp - 8]
    rdx = v11548;

    // 0x180600d6d: add r10, r11
    r10 = v12653;

    // 0x180600d70: sub r13, r11
    r13 = v12655;

    // 0x180600d73: sub r15, r11
    r15 = v12645;

    // 0x180600d76: mov r14, qword ptr [rbp - 0x40]
    r14 = v11245;

    // 0x180600d7e: add r10, r13
    r10 = v12671;

    // 0x180600d81: sub r15, r13
    r15 = v12687;

    // 0x180600d84: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11495;

    // 0x180600d8c: add r15, r10
    r15 = v12701;

    // 0x180600d93: or rdi, rcx
    rdi = v12590;

    // 0x180600d96: mov eax, dword ptr [rbp - 0x18]
    rax = t197;

    // 0x180600d99: not al
    rax = t424;

    // 0x180600d9b: movzx ebx, al
    rbx = t425;

    // 0x180600d9e: and ebx, 1
    rbx = t426;

    // 0x180600da1: or rbx, qword ptr [rbp - 0xf8]
    rbx = t427;

    // 0x180600da8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11761;

    // 0x180600daf: mov r10, rcx
    r10 = v12772;

    // 0x180600db2: mov r15, rcx
    r15 = v12772;

    // 0x180600db9: mov rax, qword ptr [rbp - 0xf0]
    rax = v9999;

    // 0x180600dc0: sub rcx, rax
    rcx = t428;

    // 0x180600dc3: or rbx, rdx
    rbx = v12765;

    // 0x180600dc6: mov r13, qword ptr [rbp - 0xb8]
    r13 = v11572;

    // 0x180600dcd: or rbx, r13
    rbx = v12799;

    // 0x180600dd0: or r13, rdx
    r13 = v12665;

    // 0x180600dd7: mov r9, qword ptr [rbp - 0x68]
    r9 = v11746;

    // 0x180600ddb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11692;

    // 0x180600de2: sub rdx, r9
    rdx = v12828;

    // 0x180600de5: mov rcx, rdi
    rcx = v12742;

    // 0x180600de8: imul rcx, rdx
    rcx = t429;

    // 0x180600dec: add r13, rax
    r13 = v12789;

    // 0x180600def: sub rax, r9
    rax = v12789;

    // 0x180600df2: sub rax, rcx
    rax = t430;

    // 0x180600df5: mov r11, qword ptr [rbp - 0x48]
    r11 = v11513;

    // 0x180600dfd: add rax, rcx
    rax = v12840;

    // 0x180600e00: sub r10, r9
    r10 = v12774;

    // 0x180600e03: imul rbx, r10
    rbx = t431;

    // 0x180600e07: sub r10, rax
    r10 = t432;

    // 0x180600e0a: sub rdx, rax
    rdx = t433;

    // 0x180600e0d: add rax, r9
    rax = v12874;

    // 0x180600e10: mov rcx, r10
    rcx = v12894;

    // 0x180600e13: mov r9, qword ptr [rbp - 8]
    r9 = v11548;

    // 0x180600e1b: add rax, rcx
    rax = v12910;

    // 0x180600e1e: sub rdx, rcx
    rdx = v12902;

    // 0x180600e21: sub r10, rcx
    r10 = v12894;

    // 0x180600e28: add rax, rdx
    rax = v12926;

    // 0x180600e2b: sub r10, rdx
    r10 = v12942;

    // 0x180600e32: add r10, rax
    r10 = v12954;

    // 0x180600e35: mov rax, qword ptr [rbp - 0x10]
    rax = v10055;

    // 0x180600e47: mov r14, qword ptr [rbp - 0x50]
    r14 = v10012;

    // 0x180600e4e: mov rax, qword ptr [rbp - 0xc8]
    rax = v11705;

    // 0x180600e55: sub rax, rsi
    rax = t434;

    // 0x180600e62: add rcx, rax
    rcx = t435;

    // 0x180600e65: imul rdi, rcx
    rdi = t436;

    // 0x180600e76: add rsi, rdi
    rsi = t437;

    // 0x180600e79: sub r10, rsi
    r10 = t438;

    // 0x180600e86: add rax, r10
    rax = t439;

    // 0x180600e9a: sub r10, rsi
    r10 = t440;

    // 0x180600e9d: sub r10, rax
    r10 = v13078;

    // 0x180600eaa: add rdx, r10
    rdx = t441;

    // 0x180600ead: sub rcx, rax
    rcx = v13018;

    // 0x180600eb0: sub rcx, rdi
    rcx = t442;

    // 0x180600eb3: add rax, rsi
    rax = v13039;

    // 0x180600eb6: mov rsi, rdx
    rsi = v13096;

    // 0x180600ebd: sub rcx, rsi
    rcx = v13112;

    // 0x180600ec0: sub rdx, rsi
    rdx = v13096;

    // 0x180600ec3: add rax, rsi
    rax = v13120;

    // 0x180600ec6: mov r9, qword ptr [rbp - 0x40]
    r9 = v11245;

    // 0x180600ece: sub rdx, rcx
    rdx = v13142;

    // 0x180600ed1: add rax, rcx
    rax = v13150;

    // 0x180600ede: add rcx, rax
    rcx = t443;

    // 0x180600ee6: add rcx, rdx
    rcx = v13182;

    // 0x180600ee9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10055;

    // 0x180600ef4: mov rax, qword ptr [rbp - 0xd0]
    rax = v11718;

    // 0x180600efb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12313;

    // 0x180600f02: sub rax, rcx
    rax = t444;

    // 0x180600f05: imul rax, qword ptr [rbp - 0x38]
    rax = t445;

    // 0x180600f0a: add rax, rcx
    rax = t446;

    // 0x180600f21: mov r10, qword ptr [rbp - 0xd8]
    r10 = v11731;

    // 0x180600f42: xor r15, rax
    r15 = t447;

    // 0x180600f45: imul r15, rax
    r15 = t448;

    // 0x180600f49: mov rcx, r15
    rcx = v13288;

    // 0x180600f4c: shr rcx, 0x3c
    rcx = t449;

    // 0x180600f50: mov rdx, r15
    rdx = v13288;

    // 0x180600f53: shr rdx, 0x20
    rdx = t450;

    // 0x180600f57: shr rdx, cl
    rdx = t451;

    // 0x180600f5a: xor rdx, r15
    rdx = t452;

    // 0x180600f67: mov r11, qword ptr [rbp - 0x18]
    r11 = v12772;

    // 0x180600f6b: xor r11, rsi
    r11 = t453;

    // 0x180600f6e: imul r11, rsi
    r11 = t454;

    // 0x180600f72: mov rcx, r11
    rcx = v13335;

    // 0x180600f75: shr rcx, 0x3c
    rcx = t455;

    // 0x180600f79: mov rdi, r11
    rdi = v13335;

    // 0x180600f7c: shr rdi, 0x20
    rdi = t456;

    // 0x180600f80: shr rdi, cl
    rdi = t457;

    // 0x180600f83: imul rdx, rax
    rdx = t458;

    // 0x180600f87: xor rdi, r11
    rdi = t459;

    // 0x180600f8a: imul rdi, rsi
    rdi = t460;

    // 0x180600f8e: xor rdi, rdx
    rdi = t461;

    // 0x180600f9b: xor rax, rdi
    rax = t462;

    // 0x180600fa8: imul rdx, rax
    rdx = t463;

    // 0x180600fac: mov r15, qword ptr [rbp - 0x78]
    r15 = v12573;

    // 0x180600fb0: sub r8, r15
    r8 = v12555;

    // 0x180600fbd: add rcx, r8
    rcx = t464;

    // 0x180600fc5: sub r8, rcx
    r8 = v13403;

    // 0x180600fd2: add r11, r8
    r11 = t465;

    // 0x180600fd5: mov rax, qword ptr [rbp - 8]
    rax = v11548;

    // 0x180600fe1: add r10, rax
    r10 = v13259;

    // 0x180600fe4: sub rdx, r10
    rdx = t466;

    // 0x180600ff1: add rsi, rdx
    rsi = t467;

    // 0x180600ff4: sub r14, rax
    r14 = v13271;

    // 0x180600ff7: mov rdx, r9
    rdx = v13158;

    // 0x180600ffe: add r10, rsi
    r10 = v13453;

    // 0x180601001: sub r14, rsi
    r14 = v13479;

    // 0x180601004: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11495;

    // 0x18060100c: add r14, r10
    r14 = v13493;

    // 0x18060100f: mov r10, qword ptr [rbp - 0x10]
    r10 = v10055;

    // 0x180601021: mov rax, qword ptr [rbp - 0xe0]
    rax = v11635;

    // 0x18060102f: add rbx, qword ptr [rbp - 0x68]
    rbx = v12890;

    // 0x18060103a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v11677;

    // 0x18060103e: mov rax, qword ptr [rbp - 0x28]
    rax = v12039;

    // 0x180601042: add rax, rbx
    rax = t468;

    // 0x180601045: mov r9, qword ptr [rbp - 0x80]
    r9 = v12509;

    // 0x180601049: sub rax, r9
    rax = v13583;

    // 0x18060104c: mov rsi, rax
    rsi = v13593;

    // 0x180601059: add rax, rsi
    rax = t469;

    // 0x180601060: mov rsi, rdx
    rsi = v13487;

    // 0x180601063: add rax, r9
    rax = v13591;

    // 0x180601070: add rdx, rax
    rdx = v13627;

    // 0x18060107a: add rdx, rax
    rdx = v13629;

    // 0x180601084: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v12148;

    // 0x18060108b: mov r9, qword ptr [rbp - 0x30]
    r9 = v12524;

    // 0x18060108f: sub rdx, r9
    rdx = v13668;

    // 0x18060109c: add rax, rdx
    rax = t470;

    // 0x18060109f: add r9, rbx
    r9 = v13579;

    // 0x1806010ac: add rdx, r9
    rdx = t471;

    // 0x1806010b3: add rdx, rax
    rdx = v13700;

    // 0x1806010bd: sub r8, r11
    r8 = v13425;

    // 0x1806010ca: add rax, r8
    rax = t472;

    // 0x1806010d1: sub r8, rax
    r8 = v13731;

    // 0x1806010de: add r8, rdx
    r8 = t473;

    // 0x1806010e5: add r12, qword ptr [rbp - 0xe8]
    r12 = v11658;

    // 0x1806010ec: add r12, r15
    r12 = v13775;

    // 0x1806010ef: add r12, rcx
    r12 = v13783;

    // 0x1806010f2: add r12, r11
    r12 = v13791;

    // 0x1806010f5: add r12, rax
    r12 = v13799;

    // 0x1806010f8: add r12, r8
    r12 = v13807;

    // 0x180601105: add rax, r12
    rax = t474;

    // 0x180601108: add rax, qword ptr [rbp - 0xc0]
    rax = t475;

    // 0x18060110f: mov r12, r10
    r12 = v13523;

    // 0x180601119: pop rbp
    rbp = v9970;

    // 0x1803f181c: mov rsp, r12
    rsp = v13841;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12367;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12723;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12974;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13194;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13231;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13515;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12844;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13547;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13560;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5970;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v13897;

    // 0x180185f4a: mov rdi, rcx
    rdi = v13883;

    // 0x180185f57: mov r15, rcx
    r15 = v13883;

    // 0x180185f5a: imul r15, r14
    r15 = t476;

    // 0x180185f5e: mov r13, r15
    r13 = v14047;

    // 0x180185f61: shr r13, 0x20
    r13 = t477;

    // 0x180185f65: mov rbx, r15
    rbx = v14047;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t478;

    // 0x180185f6c: mov r12, r13
    r12 = v14053;

    // 0x180185f6f: mov ecx, ebx
    rcx = t479;

    // 0x180185f71: shr r12, cl
    r12 = t480;

    // 0x180185f74: xor r12, r15
    r12 = t481;

    // 0x180185f77: imul r12, r14
    r12 = t482;

    // 0x180185f7b: xor r12, rdi
    r12 = t483;

    // 0x180185f7e: shl rsi, 9
    rsi = t484;

    // 0x180185f82: or rsi, r8
    rsi = t485;

    // 0x180185f97: mov ecx, ebx
    rcx = t486;

    // 0x180185f99: shr r13, cl
    r13 = t487;

    // 0x180185f9c: xor r15, r13
    r15 = t488;

    // 0x180185f9f: imul r15, r14
    r15 = t489;

    // 0x180185fa3: xor r15, rdi
    r15 = t490;

    // 0x180185fb0: imul rax, r12
    rax = t491;

    // 0x180185fbb: neg rax
    rax = t492;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t493;

    // 0x180185fd7: neg rax
    rax = t494;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t495;

    // 0x180185ff3: neg rax
    rax = t496;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t497;

    // 0x18018600f: neg rax
    rax = t498;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t499;

    // 0x18018602e: xor r8, rdi
    r8 = t500;

    // 0x180186031: xor r8, rax
    r8 = t501;

    // 0x18018603e: imul rax, r12
    rax = t502;

    // 0x180186049: sub r9, rax
    r9 = t503;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t504;
    *(uint8_t*)0x7fff001fee4e = t505;
    *(uint8_t*)0x7fff001fee4d = t506;
    *(uint8_t*)0x7fff001fee4c = t507;
    *(uint8_t*)0x7fff001fee4b = t508;
    *(uint8_t*)0x7fff001fee4a = t509;
    *(uint8_t*)0x7fff001fee49 = t510;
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
    *(uint8_t*)0x7fff001fee7f = t511;
    *(uint8_t*)0x7fff001fee7e = t512;
    *(uint8_t*)0x7fff001fee7d = t513;
    *(uint8_t*)0x7fff001fee7c = t514;
    *(uint8_t*)0x7fff001fee7b = t515;
    *(uint8_t*)0x7fff001fee7a = t516;
    *(uint8_t*)0x7fff001fee79 = t517;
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
    *(uint8_t*)0x7fff001fee27 = t518;
    *(uint8_t*)0x7fff001fee26 = t519;
    *(uint8_t*)0x7fff001fee25 = t520;
    *(uint8_t*)0x7fff001fee24 = t521;
    *(uint8_t*)0x7fff001fee23 = t522;
    *(uint8_t*)0x7fff001fee22 = t523;
    *(uint8_t*)0x7fff001fee21 = t524;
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
    *(uint8_t*)0x7fff001feebf = t525;
    *(uint8_t*)0x7fff001feebe = t526;
    *(uint8_t*)0x7fff001feebd = t527;
    *(uint8_t*)0x7fff001feebc = t528;
    *(uint8_t*)0x7fff001feebb = t529;
    *(uint8_t*)0x7fff001feeba = t530;
    *(uint8_t*)0x7fff001feeb9 = t531;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t532;
    *(uint8_t*)0x7fff001feec6 = t533;
    *(uint8_t*)0x7fff001feec5 = t534;
    *(uint8_t*)0x7fff001feec4 = t535;
    *(uint8_t*)0x7fff001feec3 = t536;
    *(uint8_t*)0x7fff001feec2 = t537;
    *(uint8_t*)0x7fff001feec1 = t538;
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
    *(uint8_t*)0x7fff001feee7 = t539;
    *(uint8_t*)0x7fff001feee6 = t540;
    *(uint8_t*)0x7fff001feee5 = t541;
    *(uint8_t*)0x7fff001feee4 = t542;
    *(uint8_t*)0x7fff001feee3 = t543;
    *(uint8_t*)0x7fff001feee2 = t544;
    *(uint8_t*)0x7fff001feee1 = t545;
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
    *(uint8_t*)0x7fff001feeff = t546;
    *(uint8_t*)0x7fff001feefe = t547;
    *(uint8_t*)0x7fff001feefd = t548;
    *(uint8_t*)0x7fff001feefc = t549;
    *(uint8_t*)0x7fff001feefb = t550;
    *(uint8_t*)0x7fff001feefa = t551;
    *(uint8_t*)0x7fff001feef9 = t552;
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
    *(uint8_t*)0x7fff001fef0f = t553;
    *(uint8_t*)0x7fff001fef0e = t554;
    *(uint8_t*)0x7fff001fef0d = t555;
    *(uint8_t*)0x7fff001fef0c = t556;
    *(uint8_t*)0x7fff001fef0b = t557;
    *(uint8_t*)0x7fff001fef0a = t558;
    *(uint8_t*)0x7fff001fef09 = t559;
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
    *(uint8_t*)0x7fff001fef37 = t560;
    *(uint8_t*)0x7fff001fef36 = t561;
    *(uint8_t*)0x7fff001fef35 = t562;
    *(uint8_t*)0x7fff001fef34 = t563;
    *(uint8_t*)0x7fff001fef33 = t564;
    *(uint8_t*)0x7fff001fef32 = t565;
    *(uint8_t*)0x7fff001fef31 = t566;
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
    *(uint8_t*)0x7fff001fef67 = t567;
    *(uint8_t*)0x7fff001fef66 = t568;
    *(uint8_t*)0x7fff001fef65 = t569;
    *(uint8_t*)0x7fff001fef64 = t570;
    *(uint8_t*)0x7fff001fef63 = t571;
    *(uint8_t*)0x7fff001fef62 = t572;
    *(uint8_t*)0x7fff001fef61 = t573;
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
    *(uint8_t*)0x7fff001fef7f = t574;
    *(uint8_t*)0x7fff001fef7e = t575;
    *(uint8_t*)0x7fff001fef7d = t576;
    *(uint8_t*)0x7fff001fef7c = t577;
    *(uint8_t*)0x7fff001fef7b = t578;
    *(uint8_t*)0x7fff001fef7a = t579;
    *(uint8_t*)0x7fff001fef79 = t580;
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
    *(uint8_t*)0x7fff001fefbf = t581;
    *(uint8_t*)0x7fff001fefbe = t582;
    *(uint8_t*)0x7fff001fefbd = t583;
    *(uint8_t*)0x7fff001fefbc = t584;
    *(uint8_t*)0x7fff001fefbb = t585;
    *(uint8_t*)0x7fff001fefba = t586;
    *(uint8_t*)0x7fff001fefb9 = t587;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f7e5c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180038818: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180038829: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180bcd406: push rbp
    *(uint8_t*)0x7fff001fee37 = t581;
    *(uint8_t*)0x7fff001fee36 = t582;
    *(uint8_t*)0x7fff001fee35 = t583;
    *(uint8_t*)0x7fff001fee34 = t584;
    *(uint8_t*)0x7fff001fee33 = t585;
    *(uint8_t*)0x7fff001fee32 = t586;
    *(uint8_t*)0x7fff001fee31 = t587;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180bcd425: cmp r11, rax
    *(bytes<0>*)<sym> = 0xea179816f85b226;

    // 0x180bcd42e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2811;

    // 0x180bcd452: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2850;

    // 0x180bcd45a: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x180bcd474: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2920;

    // 0x180bcd478: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcd589: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcd597: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3270;

    // 0x180bcd5bc: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3311;

    // 0x180bcd5ce: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4be75ff285692795;

    // 0x180bcd5e1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4be75ff285692796;

    // 0x180bcd5ea: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3365;

    // 0x180bcd685: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3478;

    // 0x180bcd6d8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfd6e85f8edd55f32;

    // 0x180bcd6e8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3666;

    // 0x180bcd6f6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x18823e3f3921bc88;

    // 0x180bcd73c: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x180bcd794: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3805;

    // 0x180bcd7f6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x16895cec8d0160fa;

    // 0x180bcd807: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4006;

    // 0x180bcd8a2: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4122;

    // 0x180bcd905: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x98df34087c0d59a9;

    // 0x180bcd919: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4327;

    // 0x180bcd967: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t588;
    *(uint8_t*)0x7fff001fedae = t589;
    *(uint8_t*)0x7fff001fedad = t590;
    *(uint8_t*)0x7fff001fedac = t591;
    *(uint8_t*)0x7fff001fedab = t592;
    *(uint8_t*)0x7fff001fedaa = t593;
    *(uint8_t*)0x7fff001feda9 = t594;
    *(uint64_t*)0x7fff001feda8 = v4422;

    // 0x180bcd971: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4437;

    // 0x180bcd979: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4450;

    // 0x180bcd983: mov dword ptr [rbp - 0x24], eax
    *(uint32_t*)0x7fff001fee0c = 0x400;

    // 0x180bcd991: mov qword ptr [r8 + rbx], rax
    *(uint64_t*)0x7fff001fede8 = v4474;

    // 0x180bcd9d4: mov qword ptr [rdx + rbx], rsi
    *(uint64_t*)0x7fff001fede8 = v4544;

    // 0x180bcd9e7: cmp edx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcda01: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcda5a: mov qword ptr [rcx + rbx], rsi
    *(uint64_t*)0x7fff001fede8 = v4714;

    // 0x180bcda67: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcda7f: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcdac8: cmp edx, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcdade: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcdb25: mov qword ptr [rax + rbx], rsi
    *(uint64_t*)0x7fff001fede8 = v5029;

    // 0x180bcdb38: mov dword ptr [rcx + rbx], edx
    *(uint32_t*)0x7fff001fede8 = 0xffffffff;

    // 0x180bcdc5d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x73c51e1229d31075;

    // 0x180bcdc6d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5413;

    // 0x180bcdc78: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5435;

    // 0x180bcde38: mov qword ptr [r9], r13
    *(uint64_t*)0x7fff001fee40 = v5949;

    // 0x180bcde42: mov qword ptr [r9 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t595;
    *(uint8_t*)0x7fff001fefbe = t596;
    *(uint8_t*)0x7fff001fefbd = t597;
    *(uint8_t*)0x7fff001fefbc = t598;
    *(uint8_t*)0x7fff001fefbb = t599;
    *(uint8_t*)0x7fff001fefba = t600;
    *(uint8_t*)0x7fff001fefb9 = t601;
    *(uint64_t*)0x7fff001fefb8 = v5970;

    // 0x180bcde9a: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6083;

    // 0x180bcdea1: mov qword ptr [r9 + 0x1a0], r10
    *(uint64_t*)0x7fff001fefe0 = v5549;

    // 0x181336cb6: push rbp
    *(uint8_t*)0x7fff001fee37 = t602;
    *(uint8_t*)0x7fff001fee36 = t603;
    *(uint8_t*)0x7fff001fee35 = t604;
    *(uint8_t*)0x7fff001fee34 = t605;
    *(uint8_t*)0x7fff001fee33 = t606;
    *(uint8_t*)0x7fff001fee32 = t607;
    *(uint8_t*)0x7fff001fee31 = t608;
    *(uint64_t*)0x7fff001fee30 = v6337;

    // 0x181336d05: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x13e961ce60e4b1d7;

    // 0x181336d0c: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v6424;

    // 0x181336d1f: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x13e961ce60e4b1d8;

    // 0x181336d26: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6454;

    // 0x181336d37: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x59fdc2accac990e6;

    // 0x181336d3e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6484;

    // 0x181336d4c: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x59fdc2accac990e5;

    // 0x181336d73: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdf6c71badb29f4b5;

    // 0x181336d86: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdf6c71badb29f4b6;

    // 0x181336d8c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6578;

    // 0x181336dfa: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t609;
    *(uint8_t*)0x7fff001fee0e = t610;
    *(uint8_t*)0x7fff001fee0d = t611;
    *(uint8_t*)0x7fff001fee0c = t612;
    *(uint8_t*)0x7fff001fee0b = t613;
    *(uint8_t*)0x7fff001fee0a = t614;
    *(uint8_t*)0x7fff001fee09 = t615;
    *(uint64_t*)0x7fff001fee08 = v6591;

    // 0x181336e30: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t616;
    *(uint8_t*)0x7fff001fed86 = t617;
    *(uint8_t*)0x7fff001fed85 = t618;
    *(uint8_t*)0x7fff001fed84 = t619;
    *(uint8_t*)0x7fff001fed83 = t620;
    *(uint8_t*)0x7fff001fed82 = t621;
    *(uint8_t*)0x7fff001fed81 = t622;
    *(uint64_t*)0x7fff001fed80 = v6691;

    // 0x181336e98: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6892;

    // 0x181336ea0: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v6912;

    // 0x181336eaa: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v6925;

    // 0x181336ec5: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v6950;

    // 0x181336efa: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t623;
    *(uint8_t*)0x7fff001fed6e = t624;
    *(uint8_t*)0x7fff001fed6d = t625;
    *(uint8_t*)0x7fff001fed6c = t626;
    *(uint8_t*)0x7fff001fed6b = t627;
    *(uint8_t*)0x7fff001fed6a = t628;
    *(uint8_t*)0x7fff001fed69 = t629;
    *(uint64_t*)0x7fff001fed68 = v7000;

    // 0x181336f0a: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t630;
    *(uint8_t*)0x7fff001fed76 = t631;
    *(uint8_t*)0x7fff001fed75 = t632;
    *(uint8_t*)0x7fff001fed74 = t633;
    *(uint8_t*)0x7fff001fed73 = t634;
    *(uint8_t*)0x7fff001fed72 = t635;
    *(uint8_t*)0x7fff001fed71 = t636;
    *(uint64_t*)0x7fff001fed70 = v7015;

    // 0x181336f15: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7030;

    // 0x181336f1e: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7043;

    // 0x181336f2d: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v6327;

    // 0x181336f40: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t637;
    *(uint8_t*)0x7fff001fedf6 = t638;
    *(uint8_t*)0x7fff001fedf5 = t639;
    *(uint8_t*)0x7fff001fedf4 = t640;
    *(uint8_t*)0x7fff001fedf3 = t641;
    *(uint8_t*)0x7fff001fedf2 = t642;
    *(uint8_t*)0x7fff001fedf1 = t643;
    *(uint64_t*)0x7fff001fedf0 = v7073;

    // 0x181336f60: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t644;
    *(uint8_t*)0x7fff001fed8e = t645;
    *(uint8_t*)0x7fff001fed8d = t646;
    *(uint8_t*)0x7fff001fed8c = t647;
    *(uint8_t*)0x7fff001fed8b = t648;
    *(uint8_t*)0x7fff001fed8a = t649;
    *(uint8_t*)0x7fff001fed89 = t650;
    *(uint64_t*)0x7fff001fed88 = v7092;

    // 0x181336f7f: mov qword ptr [rax + r9], r14
    *(uint8_t*)0x7fff001fedef = t651;
    *(uint8_t*)0x7fff001fedee = t652;
    *(uint8_t*)0x7fff001feded = t653;
    *(uint8_t*)0x7fff001fedec = t654;
    *(uint8_t*)0x7fff001fedeb = t655;
    *(uint8_t*)0x7fff001fedea = t656;
    *(uint8_t*)0x7fff001fede9 = t657;
    *(uint64_t*)0x7fff001fede8 = v7056;

    // 0x181336fb7: mov qword ptr [r9 + rax], r12
    *(uint8_t*)0x7fff001fedef = t658;
    *(uint8_t*)0x7fff001fedee = t659;
    *(uint8_t*)0x7fff001feded = t660;
    *(uint8_t*)0x7fff001fedec = t661;
    *(uint8_t*)0x7fff001fedeb = t662;
    *(uint8_t*)0x7fff001fedea = t663;
    *(uint8_t*)0x7fff001fede9 = t664;
    *(uint64_t*)0x7fff001fede8 = v7071;

    // 0x181336fef: mov qword ptr [r9 + rax], rsi
    *(uint8_t*)0x7fff001fedef = t644;
    *(uint8_t*)0x7fff001fedee = t645;
    *(uint8_t*)0x7fff001feded = t646;
    *(uint8_t*)0x7fff001fedec = t647;
    *(uint8_t*)0x7fff001fedeb = t648;
    *(uint8_t*)0x7fff001fedea = t649;
    *(uint8_t*)0x7fff001fede9 = t650;
    *(uint64_t*)0x7fff001fede8 = v7092;

    // 0x181337027: mov qword ptr [r9 + rax], r13
    *(uint64_t*)0x7fff001fede8 = v7088;

    // 0x18133705f: mov qword ptr [r9 + rax], r10
    *(uint8_t*)0x7fff001fedef = t665;
    *(uint8_t*)0x7fff001fedee = t666;
    *(uint8_t*)0x7fff001feded = t667;
    *(uint8_t*)0x7fff001fedec = t668;
    *(uint8_t*)0x7fff001fedeb = t669;
    *(uint8_t*)0x7fff001fedea = t670;
    *(uint8_t*)0x7fff001fede9 = t671;
    *(uint64_t*)0x7fff001fede8 = v7090;

    // 0x181337098: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001fedef = t672;
    *(uint8_t*)0x7fff001fedee = t673;
    *(uint8_t*)0x7fff001feded = t674;
    *(uint8_t*)0x7fff001fedec = t675;
    *(uint8_t*)0x7fff001fedeb = t676;
    *(uint8_t*)0x7fff001fedea = t677;
    *(uint8_t*)0x7fff001fede9 = t678;
    *(uint64_t*)0x7fff001fede8 = v7419;

    // 0x18133710c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7537;

    // 0x18133711e: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v7105;

    // 0x181337126: cmp rdi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181337135: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v7613;

    // 0x181337150: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v6366;

    // 0x18133728a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8019;

    // 0x1813372d4: cmp r8, rcx
    *(bytes<0>*)<sym> = t679;

    // 0x1813372df: and ebx, eax
    *(bytes<0>*)<sym> = t680;

    // 0x1813372e1: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t681;
    *(uint8_t*)0x7fff001fedde = t682;
    *(uint8_t*)0x7fff001feddd = t683;
    *(uint8_t*)0x7fff001feddc = t684;
    *(uint8_t*)0x7fff001feddb = t685;
    *(uint8_t*)0x7fff001fedda = t686;
    *(uint8_t*)0x7fff001fedd9 = t687;
    *(uint64_t*)0x7fff001fedd8 = v8137;

    // 0x18133739b: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v8350;

    // 0x1813373b6: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t688;
    *(uint8_t*)0x7fff001fedae = t689;
    *(uint8_t*)0x7fff001fedad = t690;
    *(uint8_t*)0x7fff001fedac = t691;
    *(uint8_t*)0x7fff001fedab = t692;
    *(uint8_t*)0x7fff001fedaa = t693;
    *(uint8_t*)0x7fff001feda9 = t694;
    *(uint64_t*)0x7fff001feda8 = v8382;

    // 0x1813373e9: mov qword ptr [r11 + rcx], r13
    *(uint8_t*)0x7fff001ff037 = t695;
    *(uint8_t*)0x7fff001ff036 = t696;
    *(uint8_t*)0x7fff001ff035 = t697;
    *(uint8_t*)0x7fff001ff034 = t698;
    *(uint8_t*)0x7fff001ff033 = t699;
    *(uint8_t*)0x7fff001ff032 = t700;
    *(uint8_t*)0x7fff001ff031 = t701;
    *(uint64_t*)0x7fff001ff030 = v7643;

    // 0x1813373f1: mov qword ptr [rsi + rcx], r14
    *(uint8_t*)0x7fff001ff03f = t702;
    *(uint8_t*)0x7fff001ff03e = t703;
    *(uint8_t*)0x7fff001ff03d = t704;
    *(uint8_t*)0x7fff001ff03c = t705;
    *(uint8_t*)0x7fff001ff03b = t706;
    *(uint8_t*)0x7fff001ff03a = t707;
    *(uint8_t*)0x7fff001ff039 = t708;
    *(uint64_t*)0x7fff001ff038 = v7796;

    // 0x181337411: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t709;
    *(uint8_t*)0x7fff001fedfe = t710;
    *(uint8_t*)0x7fff001fedfd = t711;
    *(uint8_t*)0x7fff001fedfc = t712;
    *(uint8_t*)0x7fff001fedfb = t713;
    *(uint8_t*)0x7fff001fedfa = t714;
    *(uint8_t*)0x7fff001fedf9 = t715;
    *(uint64_t*)0x7fff001fedf8 = v8497;

    // 0x18133741d: movzx ecx, cl
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x181337420: and edx, ecx
    *(bytes<0>*)<sym> = t718;

    // 0x181337425: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t719;
    *(uint8_t*)0x7fff001fee1e = t720;
    *(uint8_t*)0x7fff001fee1d = t721;
    *(uint8_t*)0x7fff001fee1c = t722;
    *(uint8_t*)0x7fff001fee1b = t723;
    *(uint8_t*)0x7fff001fee1a = t724;
    *(uint8_t*)0x7fff001fee19 = t725;
    *(uint64_t*)0x7fff001fee18 = v8524;

    // 0x181337535: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v8848;

    // 0x181337582: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa5e75a6c9d7e497;

    // 0x1813375b4: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v9000;

    // 0x181337665: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v9193;

    // 0x18133769b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t726;
    *(uint8_t*)0x7fff001fee0e = t727;
    *(uint8_t*)0x7fff001fee0d = t728;
    *(uint8_t*)0x7fff001fee0c = t729;
    *(uint8_t*)0x7fff001fee0b = t730;
    *(uint8_t*)0x7fff001fee0a = t731;
    *(uint8_t*)0x7fff001fee09 = t732;
    *(uint64_t*)0x7fff001fee08 = v9270;

    // 0x1813376dd: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v9324;

    // 0x18133772a: mov qword ptr [rcx], r14
    *(uint8_t*)0x7fff001fee47 = t733;
    *(uint8_t*)0x7fff001fee46 = t734;
    *(uint8_t*)0x7fff001fee45 = t735;
    *(uint8_t*)0x7fff001fee44 = t736;
    *(uint8_t*)0x7fff001fee43 = t737;
    *(uint8_t*)0x7fff001fee42 = t738;
    *(uint8_t*)0x7fff001fee41 = t739;
    *(uint64_t*)0x7fff001fee40 = v9278;

    // 0x18133772d: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t740;
    *(uint8_t*)0x7fff001fee4e = t741;
    *(uint8_t*)0x7fff001fee4d = t742;
    *(uint8_t*)0x7fff001fee4c = t743;
    *(uint8_t*)0x7fff001fee4b = t744;
    *(uint8_t*)0x7fff001fee4a = t745;
    *(uint8_t*)0x7fff001fee49 = t746;
    *(uint64_t*)0x7fff001fee48 = v9082;

    // 0x181337738: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t747;
    *(uint8_t*)0x7fff001fee7e = t748;
    *(uint8_t*)0x7fff001fee7d = t749;
    *(uint8_t*)0x7fff001fee7c = t750;
    *(uint8_t*)0x7fff001fee7b = t751;
    *(uint8_t*)0x7fff001fee7a = t752;
    *(uint8_t*)0x7fff001fee79 = t753;
    *(uint64_t*)0x7fff001fee78 = v9441;

    // 0x181337743: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t754;
    *(uint8_t*)0x7fff001feec6 = t755;
    *(uint8_t*)0x7fff001feec5 = t756;
    *(uint8_t*)0x7fff001feec4 = t757;
    *(uint8_t*)0x7fff001feec3 = t758;
    *(uint8_t*)0x7fff001feec2 = t759;
    *(uint8_t*)0x7fff001feec1 = t760;
    *(uint64_t*)0x7fff001feec0 = v9454;

    // 0x18133774a: mov qword ptr [rcx + 0x138], rsi
    *(uint64_t*)0x7fff001fef78 = v9360;

    // 0x1813377dc: movzx r13d, r13b
    *(bytes<0>*)<sym> = t761;
    *(bytes<0>*)<sym> = t762;

    // 0x1813377fb: mov qword ptr [r10 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t763;
    *(uint8_t*)0x7fff001fefb6 = t764;
    *(uint8_t*)0x7fff001fefb5 = t765;
    *(uint8_t*)0x7fff001fefb4 = t766;
    *(uint8_t*)0x7fff001fefb3 = t767;
    *(uint8_t*)0x7fff001fefb2 = t768;
    *(uint8_t*)0x7fff001fefb1 = t769;
    *(uint64_t*)0x7fff001fefb0 = v9633;

    // 0x18133786f: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t770;
    *(uint8_t*)0x7fff001fefde = t771;
    *(uint8_t*)0x7fff001fefdd = t772;
    *(uint8_t*)0x7fff001fefdc = t773;
    *(uint8_t*)0x7fff001fefdb = t774;
    *(uint8_t*)0x7fff001fefda = t775;
    *(uint8_t*)0x7fff001fefd9 = t776;
    *(uint64_t*)0x7fff001fefd8 = v9792;

    // 0x181337890: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9833;

    // 0x1806004c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t777;
    *(uint8_t*)0x7fff001fee36 = t778;
    *(uint8_t*)0x7fff001fee35 = t779;
    *(uint8_t*)0x7fff001fee34 = t780;
    *(uint8_t*)0x7fff001fee33 = t781;
    *(uint8_t*)0x7fff001fee32 = t782;
    *(uint8_t*)0x7fff001fee31 = t783;
    *(uint64_t*)0x7fff001fee30 = v9970;

    // 0x1806004db: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t784;
    *(uint8_t*)0x7fff001fed46 = t785;
    *(uint8_t*)0x7fff001fed45 = t786;
    *(uint8_t*)0x7fff001fed44 = t787;
    *(uint8_t*)0x7fff001fed43 = t788;
    *(uint8_t*)0x7fff001fed42 = t789;
    *(uint8_t*)0x7fff001fed41 = t790;
    *(uint64_t*)0x7fff001fed40 = v9999;

    // 0x180600503: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xde2f32765d9ac6d5;

    // 0x18060050a: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10040;

    // 0x180600521: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xde2f32765d9ac6d6;

    // 0x180600532: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xee;
    *(uint64_t*)0x7fff001fee20 = v10055;

    // 0x180600536: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t791;
    *(uint8_t*)0x7fff001fee06 = t792;
    *(uint8_t*)0x7fff001fee05 = t793;
    *(uint8_t*)0x7fff001fee04 = t794;
    *(uint8_t*)0x7fff001fee03 = t795;
    *(uint8_t*)0x7fff001fee02 = t796;
    *(uint8_t*)0x7fff001fee01 = t797;
    *(uint64_t*)0x7fff001fee00 = v10074;

    // 0x18060053a: shr ecx, 6
    *(bytes<0>*)<sym> = t798;

    // 0x18060053d: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t799;
    *(uint8_t*)0x7fff001fee1a = t800;
    *(uint8_t*)0x7fff001fee19 = t801;
    *(uint32_t*)0x7fff001fee18 = v10100;

    // 0x180600542: and edx, 1
    *(bytes<0>*)<sym> = t802;

    // 0x18060057d: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x7c4806bb95a8a648;

    // 0x18060063f: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t803;
    *(uint8_t*)0x7fff001fee0e = t804;
    *(uint8_t*)0x7fff001fee0d = t805;
    *(uint8_t*)0x7fff001fee0c = t806;
    *(uint8_t*)0x7fff001fee0b = t807;
    *(uint8_t*)0x7fff001fee0a = t808;
    *(uint8_t*)0x7fff001fee09 = t809;
    *(uint64_t*)0x7fff001fee08 = v10301;

    // 0x180600691: cmp r11, rcx
    *(bytes<0>*)<sym> = t810;

    // 0x18060069c: and ecx, eax
    *(bytes<0>*)<sym> = t811;

    // 0x18060069e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t812;
    *(uint8_t*)0x7fff001fedde = t813;
    *(uint8_t*)0x7fff001feddd = t814;
    *(uint8_t*)0x7fff001feddc = t815;
    *(uint8_t*)0x7fff001feddb = t816;
    *(uint8_t*)0x7fff001fedda = t817;
    *(uint8_t*)0x7fff001fedd9 = t818;
    *(uint64_t*)0x7fff001fedd8 = v10539;

    // 0x18060074c: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x19;
    *(uint8_t*)0x7fff001fede6 = 0xee;
    *(uint8_t*)0x7fff001fede5 = 0xca;
    *(uint8_t*)0x7fff001fede4 = 0x53;
    *(uint8_t*)0x7fff001fede3 = 0x5d;
    *(uint8_t*)0x7fff001fede2 = 0xe7;
    *(uint8_t*)0x7fff001fede1 = 0x4f;
    *(uint64_t*)0x7fff001fede0 = v10012;

    // 0x180600753: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10757;

    // 0x18060079b: cmp r11, rcx
    *(bytes<0>*)<sym> = t819;

    // 0x1806007d0: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10912;

    // 0x180600860: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v10196;

    // 0x1806008ac: cmp r15, rax
    *(bytes<0>*)<sym> = t820;

    // 0x1806008eb: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11245;

    // 0x1806009bb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11495;

    // 0x1806009c3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11513;

    // 0x1806009d1: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11530;

    // 0x1806009dc: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11548;

    // 0x1806009ec: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11572;

    // 0x180600a00: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v11599;

    // 0x180600a2b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11635;

    // 0x180600a48: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t821;
    *(uint8_t*)0x7fff001fed4e = t822;
    *(uint8_t*)0x7fff001fed4d = t823;
    *(uint8_t*)0x7fff001fed4c = t824;
    *(uint8_t*)0x7fff001fed4b = t825;
    *(uint8_t*)0x7fff001fed4a = t826;
    *(uint8_t*)0x7fff001fed49 = t827;
    *(uint64_t*)0x7fff001fed48 = v11658;

    // 0x180600a52: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t828;
    *(uint8_t*)0x7fff001fedc6 = t829;
    *(uint8_t*)0x7fff001fedc5 = t830;
    *(uint8_t*)0x7fff001fedc4 = t831;
    *(uint8_t*)0x7fff001fedc3 = t832;
    *(uint8_t*)0x7fff001fedc2 = t833;
    *(uint8_t*)0x7fff001fedc1 = t834;
    *(uint64_t*)0x7fff001fedc0 = v11677;

    // 0x180600a5e: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t835;
    *(uint8_t*)0x7fff001fed8e = t836;
    *(uint8_t*)0x7fff001fed8d = t837;
    *(uint8_t*)0x7fff001fed8c = t838;
    *(uint8_t*)0x7fff001fed8b = t839;
    *(uint8_t*)0x7fff001fed8a = t840;
    *(uint8_t*)0x7fff001fed89 = t841;
    *(uint64_t*)0x7fff001fed88 = v11692;

    // 0x180600a6c: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t842;
    *(uint8_t*)0x7fff001fed6e = t843;
    *(uint8_t*)0x7fff001fed6d = t844;
    *(uint8_t*)0x7fff001fed6c = t845;
    *(uint8_t*)0x7fff001fed6b = t846;
    *(uint8_t*)0x7fff001fed6a = t847;
    *(uint8_t*)0x7fff001fed69 = t848;
    *(uint64_t*)0x7fff001fed68 = v11705;

    // 0x180600a7a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t849;
    *(uint8_t*)0x7fff001fed66 = t850;
    *(uint8_t*)0x7fff001fed65 = t851;
    *(uint8_t*)0x7fff001fed64 = t852;
    *(uint8_t*)0x7fff001fed63 = t853;
    *(uint8_t*)0x7fff001fed62 = t854;
    *(uint8_t*)0x7fff001fed61 = t855;
    *(uint64_t*)0x7fff001fed60 = v11718;

    // 0x180600a88: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v11731;

    // 0x180600a9d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11746;

    // 0x180600ae1: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t856;
    *(uint8_t*)0x7fff001fed9e = t857;
    *(uint8_t*)0x7fff001fed9d = t858;
    *(uint8_t*)0x7fff001fed9c = t859;
    *(uint8_t*)0x7fff001fed9b = t860;
    *(uint8_t*)0x7fff001fed9a = t861;
    *(uint8_t*)0x7fff001fed99 = t862;
    *(uint64_t*)0x7fff001fed98 = v11761;

    // 0x180600b9a: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t863;
    *(uint8_t*)0x7fff001fee0e = t864;
    *(uint8_t*)0x7fff001fee0d = t865;
    *(uint8_t*)0x7fff001fee0c = t866;
    *(uint8_t*)0x7fff001fee0b = t867;
    *(uint8_t*)0x7fff001fee0a = t868;
    *(uint8_t*)0x7fff001fee09 = t869;
    *(uint64_t*)0x7fff001fee08 = v12039;

    // 0x180600beb: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t870;
    *(uint8_t*)0x7fff001fed86 = t871;
    *(uint8_t*)0x7fff001fed85 = t872;
    *(uint8_t*)0x7fff001fed84 = t873;
    *(uint8_t*)0x7fff001fed83 = t874;
    *(uint8_t*)0x7fff001fed82 = t875;
    *(uint8_t*)0x7fff001fed81 = t876;
    *(uint64_t*)0x7fff001fed80 = v12148;

    // 0x180600c35: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t877;
    *(uint8_t*)0x7fff001fed76 = t878;
    *(uint8_t*)0x7fff001fed75 = t879;
    *(uint8_t*)0x7fff001fed74 = t880;
    *(uint8_t*)0x7fff001fed73 = t881;
    *(uint8_t*)0x7fff001fed72 = t882;
    *(uint8_t*)0x7fff001fed71 = t883;
    *(uint64_t*)0x7fff001fed70 = v12260;

    // 0x180600c40: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t877;
    *(uint8_t*)0x7fff001fee46 = t878;
    *(uint8_t*)0x7fff001fee45 = t879;
    *(uint8_t*)0x7fff001fee44 = t880;
    *(uint8_t*)0x7fff001fee43 = t881;
    *(uint8_t*)0x7fff001fee42 = t882;
    *(uint8_t*)0x7fff001fee41 = t883;
    *(uint64_t*)0x7fff001fee40 = v12260;

    // 0x180600c56: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t884;
    *(uint8_t*)0x7fff001feda6 = t885;
    *(uint8_t*)0x7fff001feda5 = t886;
    *(uint8_t*)0x7fff001feda4 = t887;
    *(uint8_t*)0x7fff001feda3 = t888;
    *(uint8_t*)0x7fff001feda2 = t889;
    *(uint8_t*)0x7fff001feda1 = t890;
    *(uint64_t*)0x7fff001feda0 = v12313;

    // 0x180600c6e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t891;
    *(uint8_t*)0x7fff001fedfe = t892;
    *(uint8_t*)0x7fff001fedfd = t893;
    *(uint8_t*)0x7fff001fedfc = t894;
    *(uint8_t*)0x7fff001fedfb = t816;
    *(uint8_t*)0x7fff001fedfa = t817;
    *(uint8_t*)0x7fff001fedf9 = t818;
    *(uint64_t*)0x7fff001fedf8 = v12345;

    // 0x180600c79: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t895;
    *(uint8_t*)0x7fff001fee4e = t896;
    *(uint8_t*)0x7fff001fee4d = t897;
    *(uint8_t*)0x7fff001fee4c = t898;
    *(uint8_t*)0x7fff001fee4b = t899;
    *(uint8_t*)0x7fff001fee4a = t900;
    *(uint8_t*)0x7fff001fee49 = t901;
    *(uint64_t*)0x7fff001fee48 = v12367;

    // 0x180600c7d: mov eax, ebx
    *(bytes<0>*)<sym> = t902;

    // 0x180600c9c: cmp rax, rcx
    *(bytes<0>*)<sym> = t903;

    // 0x180600ca3: cmp rax, rdx
    *(bytes<0>*)<sym> = t904;

    // 0x180600ca6: sbb esi, 0
    *(bytes<0>*)<sym> = t905;

    // 0x180600cdc: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12509;

    // 0x180600ce4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12524;

    // 0x180600d20: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12573;

    // 0x180600d8f: mov qword ptr [r9 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t906;
    *(uint8_t*)0x7fff001fee7e = t907;
    *(uint8_t*)0x7fff001fee7d = t908;
    *(uint8_t*)0x7fff001fee7c = t909;
    *(uint8_t*)0x7fff001fee7b = t910;
    *(uint8_t*)0x7fff001fee7a = t911;
    *(uint8_t*)0x7fff001fee79 = t912;
    *(uint64_t*)0x7fff001fee78 = v12723;

    // 0x180600d9b: movzx ebx, al
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x180600d9e: and ebx, 1
    *(bytes<0>*)<sym> = t915;

    // 0x180600db5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t916;
    *(uint8_t*)0x7fff001fee1e = t917;
    *(uint8_t*)0x7fff001fee1d = t918;
    *(uint8_t*)0x7fff001fee1c = t919;
    *(uint8_t*)0x7fff001fee1b = t920;
    *(uint8_t*)0x7fff001fee1a = t921;
    *(uint8_t*)0x7fff001fee19 = t922;
    *(uint64_t*)0x7fff001fee18 = v12772;

    // 0x180600e39: mov qword ptr [rax + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t923;
    *(uint8_t*)0x7fff001feebe = t924;
    *(uint8_t*)0x7fff001feebd = t925;
    *(uint8_t*)0x7fff001feebc = t926;
    *(uint8_t*)0x7fff001feebb = t927;
    *(uint8_t*)0x7fff001feeba = t928;
    *(uint8_t*)0x7fff001feeb9 = t929;
    *(uint64_t*)0x7fff001feeb8 = v12974;

    // 0x180600eed: mov qword ptr [rdx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t930;
    *(uint8_t*)0x7fff001feec6 = t931;
    *(uint8_t*)0x7fff001feec5 = t932;
    *(uint8_t*)0x7fff001feec4 = t933;
    *(uint8_t*)0x7fff001feec3 = t934;
    *(uint8_t*)0x7fff001feec2 = t935;
    *(uint8_t*)0x7fff001feec1 = t936;
    *(uint64_t*)0x7fff001feec0 = v13194;

    // 0x180600f0d: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t937;
    *(uint8_t*)0x7fff001fef0e = t938;
    *(uint8_t*)0x7fff001fef0d = t939;
    *(uint8_t*)0x7fff001fef0c = t940;
    *(uint8_t*)0x7fff001fef0b = t941;
    *(uint8_t*)0x7fff001fef0a = t942;
    *(uint8_t*)0x7fff001fef09 = t943;
    *(uint64_t*)0x7fff001fef08 = v13231;

    // 0x180601013: mov qword ptr [r10 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v13515;

    // 0x18060101a: mov qword ptr [r10 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t944;
    *(uint8_t*)0x7fff001fef66 = t945;
    *(uint8_t*)0x7fff001fef65 = t946;
    *(uint8_t*)0x7fff001fef64 = t947;
    *(uint8_t*)0x7fff001fef63 = t948;
    *(uint8_t*)0x7fff001fef62 = t949;
    *(uint8_t*)0x7fff001fef61 = t950;
    *(uint64_t*)0x7fff001fef60 = v12844;

    // 0x180601028: mov qword ptr [r10 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v13547;

    // 0x180601033: mov qword ptr [r10 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t951;
    *(uint8_t*)0x7fff001fefb6 = t952;
    *(uint8_t*)0x7fff001fefb5 = t953;
    *(uint8_t*)0x7fff001fefb4 = t954;
    *(uint8_t*)0x7fff001fefb3 = t955;
    *(uint8_t*)0x7fff001fefb2 = t956;
    *(uint8_t*)0x7fff001fefb1 = t957;
    *(uint64_t*)0x7fff001fefb0 = v13560;

    // 0x18060107d: mov qword ptr [r10 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13649;

    // 0x1806010b6: mov qword ptr [r10 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t958;
    *(uint8_t*)0x7fff001fefe6 = t959;
    *(uint8_t*)0x7fff001fefe5 = t960;
    *(uint8_t*)0x7fff001fefe4 = t961;
    *(uint8_t*)0x7fff001fefe3 = t962;
    *(uint8_t*)0x7fff001fefe2 = t963;
    *(uint8_t*)0x7fff001fefe1 = t964;
    *(uint64_t*)0x7fff001fefe0 = v13712;

    // 0x1803f181f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1803f1824;

    // 0x1803f182c: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1803f1831;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t965;
    *(uint8_t*)0x7fff001feff6 = t966;
    *(uint8_t*)0x7fff001feff5 = t967;
    *(uint8_t*)0x7fff001feff4 = t968;
    *(uint8_t*)0x7fff001feff3 = t969;
    *(uint8_t*)0x7fff001feff2 = t970;
    *(uint8_t*)0x7fff001feff1 = t971;
    *(uint64_t*)0x7fff001feff0 = v13891;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t972;
    *(uint8_t*)0x7fff001fefee = t973;
    *(uint8_t*)0x7fff001fefed = t974;
    *(uint8_t*)0x7fff001fefec = t975;
    *(uint8_t*)0x7fff001fefeb = t976;
    *(uint8_t*)0x7fff001fefea = t977;
    *(uint8_t*)0x7fff001fefe9 = t978;
    *(uint64_t*)0x7fff001fefe8 = v13895;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v13915;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v13905;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t979;
    *(uint8_t*)0x7fff001fefd6 = t980;
    *(uint8_t*)0x7fff001fefd5 = t981;
    *(uint8_t*)0x7fff001fefd4 = t982;
    *(uint8_t*)0x7fff001fefd3 = t983;
    *(uint8_t*)0x7fff001fefd2 = t984;
    *(uint8_t*)0x7fff001fefd1 = t985;
    *(uint64_t*)0x7fff001fefd0 = v13911;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t986;
    *(uint8_t*)0x7fff001fefce = t987;
    *(uint8_t*)0x7fff001fefcd = t988;
    *(uint8_t*)0x7fff001fefcc = t989;
    *(uint8_t*)0x7fff001fefcb = t990;
    *(uint8_t*)0x7fff001fefca = t991;
    *(uint8_t*)0x7fff001fefc9 = t992;
    *(uint64_t*)0x7fff001fefc8 = v13869;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t993;
    *(uint8_t*)0x7fff001fefc6 = t994;
    *(uint8_t*)0x7fff001fefc5 = t995;
    *(uint8_t*)0x7fff001fefc4 = t996;
    *(uint8_t*)0x7fff001fefc3 = t997;
    *(uint8_t*)0x7fff001fefc2 = t998;
    *(uint8_t*)0x7fff001fefc1 = t999;
    *(uint64_t*)0x7fff001fefc0 = v13903;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t1000;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t1000;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;
```

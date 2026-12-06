# Devirtualized pseudocode — chain bdll_18039bf9a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039bf9a` |
| seed | `0xeae928a8547246dd` |
| insns_emulated | `4819` |
| expected_insns | `1051` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5a0f0ed4c11470f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2496 |
| raw mem_writes | 6695 |
| stmts after lifting | 5175 |
| constant-only writes before fold | 2831 |
| constant-only writes after fold  | 2831 |
| byte-stores coalesced | 254 |
| stmts killed by DCE | 2219 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.66 |

## Final register state (meta.final_regs)

```
   rax = 0x5a0f0ed4c11460f0
   rcx = 0x0
   rdx = 0x7fff001ff050
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x5a0f0ed4c11470f2
```

## CSE common sub-expressions

```
    t1 = (v6414 ^ v6410)
    t2 = (v6416 * v6410)
    t3 = (v6427 >> 0x3c)
    t4 = (v6436 >> 0x20)
    t5 = (v6438 >> (zext<64>(extract<7:0>(v6429)) & 0x3f))
    t6 = (v6445 ^ v6423)
    t7 = (v6459 * v6410)
    t8 = (v6472 ^ v6470)
    t9 = (v6474 * v6470)
   t10 = (v6485 >> 0x3c)
   t11 = (v6494 >> 0x20)
   t12 = (v6496 >> (zext<64>(extract<7:0>(v6487)) & 0x3f))
   t13 = (v6503 ^ v6481)
   t14 = (v6510 * v6470)
   t15 = (v6517 ^ v6466)
   t16 = (v6528 ^ v6521)
   t17 = (v6539 ^ v6537)
   t18 = (v6541 * v6537)
   t19 = (v6552 >> 0x3c)
   t20 = (v6561 >> 0x20)
   t21 = (v6563 >> (zext<64>(extract<7:0>(v6554)) & 0x3f))
   t22 = (v6570 ^ v6548)
   t23 = (v6577 * v6537)
   t24 = (v6584 ^ v6466)
   t25 = (v6595 ^ v6588)
   t26 = (v6597 | v6530)
   t27 = concat(0x0, ((v6624 == 1) ? 0x1 : 0x0))
   t28 = (v6630 ^ v6628)
   t29 = (v6632 * v6628)
   t30 = (v6643 >> 0x3c)
   t31 = (v6652 >> 0x20)
   t32 = (v6654 >> (zext<64>(extract<7:0>(v6645)) & 0x3f))
   t33 = (v6661 ^ v6639)
   t34 = (v6685 * v6628)
   t35 = (v6692 ^ v6466)
   t36 = concat(0x0, ((v6718 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v6722)
   t38 = (v6723 | v4815)
   t39 = -(v6757)
   t40 = (v6745 - v6757)
   t41 = (v6858 - v6779)
   t42 = (v6874 - v6757)
   t43 = (v6914 - v6779)
   t44 = (v6898 + v6779)
   t45 = (v7241 * v6730)
   t46 = (v7249 + v7220)
   t47 = (v7261 - v7253)
   t48 = -(v7253)
   t49 = (v7279 - v7273)
   t50 = (v7301 - v7253)
   t51 = (v7303 + v3516)
   t52 = (v7311 - v7273)
   t53 = (v7319 - v7295)
   t54 = (v7335 + v7327)
   t55 = (v7370 - v7253)
   t56 = (v7377 - v7273)
   t57 = (v7273 + v7295)
   t58 = (v7385 - v7295)
   t59 = (v7263 - v7393)
   t60 = (v7253 + v7393)
   t61 = (v7409 - v7345)
   t62 = (v7401 - v7345)
   t63 = (v7417 + v7345)
   t64 = (v7580 - v7299)
   t65 = (v7602 - v7634)
   t66 = (v7646 + v7638)
   t67 = (v7612 - v7634)
   t68 = (v7662 - v7658)
   t69 = -(v7634)
   t70 = (v7722 - v7658)
   t71 = (v7706 + v7658)
   t72 = (v7807 - v6804)
   t73 = (v7817 + v7809)
   t74 = (v7854 + v6832)
   t75 = zext<?>(v9350)
   t76 = (v9355 ^ v9353)
   t77 = (v9357 * v9353)
   t78 = (v9368 >> 0x3c)
   t79 = (v9377 >> 0x20)
   t80 = (v9379 >> (zext<64>(extract<7:0>(v9370)) & 0x3f))
   t81 = (v9386 ^ v9364)
   t82 = (v9393 * v9353)
   t83 = (v9406 ^ v9404)
   t84 = (v9408 * v9404)
   t85 = (v9419 >> 0x3c)
   t86 = (v9428 >> 0x20)
   t87 = (v9430 >> (zext<64>(extract<7:0>(v9421)) & 0x3f))
   t88 = (v9439 ^ v9415)
   t89 = (v9446 * v9404)
   t90 = (v9400 ^ v9462)
   t91 = concat(0x0, ((v9519 == 1) ? 0x1 : 0x0))
   t92 = (v9532 ^ v9530)
   t93 = (v9545 * v9530)
   t94 = (v9556 >> 0x3c)
   t95 = (v9565 >> 0x20)
   t96 = (v9567 >> (zext<64>(extract<7:0>(v9558)) & 0x3f))
   t97 = (v9574 ^ v9552)
   t98 = (v9581 * v9530)
   t99 = (v9588 ^ v9462)
  t100 = concat(0x0, ((v9625 == 1) ? 0x1 : 0x0))
  t101 = (v9351 ^ v9642)
  t102 = (v9644 * v9642)
  t103 = (v9655 >> 0x3c)
  t104 = (v9664 >> 0x20)
  t105 = (v9666 >> (zext<64>(extract<7:0>(v9657)) & 0x3f))
  t106 = (v9673 ^ v9651)
  t107 = (v9680 * v9642)
  t108 = zext<?>(v9691)
  t109 = (v9687 ^ v9462)
  t110 = concat(0x0, ((v9714 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v9727)
  t112 = (v9737 * v9728)
  t113 = (v9755 - v9739)
  t114 = (v9771 + v9739)
  t115 = (v9779 + v9796)
  t116 = (v9819 ^ v9840)
  t117 = (v10054 * v9728)
  t118 = (v10060 - v10056)
  t119 = (v10076 + v10056)
  t120 = (v10084 + v10092)
  t121 = (v10115 ^ v9840)
  t122 = (v10162 * v9728)
  t123 = (v10168 - v10164)
  t124 = (v10184 + v10164)
  t125 = (v10192 + v10200)
  t126 = (v10223 ^ v9840)
  t127 = (v10270 * v9728)
  t128 = (v10272 - v10280)
  t129 = (v10296 + v10280)
  t130 = (v10315 + v10292)
  t131 = (v10342 ^ v9840)
  t132 = (v10391 * v9728)
  t133 = (v10421 + v10429)
  t134 = (v10512 ^ v9840)
  t135 = (v10493 & v10520)
  t136 = (v10534 - v10527)
  t137 = (v10600 * v9728)
  t138 = (v10618 + v10626)
  t139 = (v10520 >> 0x1e)
  t140 = (v10701 - v10694)
  t141 = (v10767 * v9728)
  t142 = (v10785 + v10793)
  t143 = (v10857 ^ v9840)
  t144 = (v10872 - v10865)
  t145 = (v10938 * v9728)
  t146 = (v10956 + v10964)
  t147 = (v11026 ^ v9840)
  t148 = (v9966 - v11034)
  t149 = (v11105 * v9728)
  t150 = (v11123 + v11131)
  t151 = (v11193 ^ v9840)
  t152 = (v11208 - v11201)
  t153 = (v11274 * v9728)
  t154 = (v11292 + v11300)
  t155 = (v11362 ^ v9840)
  t156 = (v11377 - v11370)
  t157 = (v11443 * v9728)
  t158 = (v11461 + v11469)
  t159 = zext<?>(v11539)
  t160 = (v11540 ^ v11531)
  t161 = (v11560 - v11553)
  t162 = (v11626 * v9728)
  t163 = (v11644 + v11652)
  t164 = (v11675 ^ v9840)
  t165 = (v11729 >> 0x2c)
  t166 = (v11753 - v11736)
  t167 = (v11871 * v9728)
  t168 = (v11889 + v11897)
  t169 = (v11924 - v11931)
  t170 = (v11941 + v11933)
  t171 = (v12042 * v11901)
  t172 = (v12069 + v12077)
  t173 = (v12174 - v12165)
  t174 = (v12184 + v12176)
  t175 = zext<?>(v12321)
  t176 = zext<?>(v12326)
  t177 = (v12334 >> 0x17)
  t178 = concat(0x0, ((v12354 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v12362)
  t180 = (v12371 << 0x17)
  t181 = (v12327 | v12373)
  t182 = (v12387 >> 0x2e)
  t183 = concat(0x0, ((v12408 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v12412)
  t185 = zext<?>(v12420)
  t186 = (v12421 << 0x2e)
  t187 = (v12380 & v12436)
  t188 = (v12438 | v12429)
  t189 = (v12454 - v12445)
  t190 = (v12470 - v12445)
  t191 = (v12735 & v12731)
  t192 = (v12651 + 0x8)
  t193 = (v12744 & v12731)
  t194 = (v12733 >> 0x23)
  t195 = zext<?>(v12774)
  t196 = (v12775 << 0x23)
  t197 = (v12783 | v12752)
  t198 = (v12801 ^ v12799)
  t199 = (v12803 * v12799)
  t200 = (v12814 >> 0x3c)
  t201 = (v12823 >> 0x20)
  t202 = (v12825 >> (zext<64>(extract<7:0>(v12816)) & 0x3f))
  t203 = (v12841 ^ v12839)
  t204 = (v12843 * v12839)
  t205 = (v12854 >> 0x3c)
  t206 = (v12863 >> 0x20)
  t207 = (v12865 >> (zext<64>(extract<7:0>(v12856)) & 0x3f))
  t208 = (v12832 ^ v12810)
  t209 = (v12879 * v12799)
  t210 = (v12872 ^ v12850)
  t211 = (v12890 * v12839)
  t212 = (v12903 ^ v12901)
  t213 = (v12905 * v12901)
  t214 = (v12916 >> 0x3c)
  t215 = (v12925 >> 0x20)
  t216 = (v12927 >> (zext<64>(extract<7:0>(v12918)) & 0x3f))
  t217 = (v12934 ^ v12912)
  t218 = (v12941 * v12901)
  t219 = (v12948 ^ v12897)
  t220 = (v12961 ^ v12959)
  t221 = (v12963 * v12959)
  t222 = (v12974 >> 0x3c)
  t223 = (v12983 >> 0x20)
  t224 = (v12985 >> (zext<64>(extract<7:0>(v12976)) & 0x3f))
  t225 = (v12999 ^ v12952)
  t226 = (v12992 ^ v12970)
  t227 = (v13008 * v12959)
  t228 = (v13015 ^ v12897)
  t229 = (v13026 ^ v13019)
  t230 = (v12797 - v12686)
  t231 = (v12886 ^ v12897)
  t232 = (v13084 + v13066)
  t233 = (v13028 | v13001)
  t234 = concat(0x0, ((v13106 == 1) ? 0x1 : 0x0))
  t235 = (v13112 ^ v13110)
  t236 = (v13114 * v13110)
  t237 = (v13125 >> 0x3c)
  t238 = (v13134 >> 0x20)
  t239 = (v13136 >> (zext<64>(extract<7:0>(v13127)) & 0x3f))
  t240 = (v13143 ^ v13121)
  t241 = (v13150 * v13110)
  t242 = (v13157 ^ v12897)
  t243 = concat(0x0, ((v13176 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v13182)
  t245 = (v13207 ^ v13203)
  t246 = (v13209 * v13203)
  t247 = (v13220 >> 0x3c)
  t248 = (v13229 >> 0x20)
  t249 = (v13231 >> (zext<64>(extract<7:0>(v13222)) & 0x3f))
  t250 = (v13238 ^ v13216)
  t251 = (v13254 ^ v13252)
  t252 = (v13256 * v13252)
  t253 = (v13267 >> 0x3c)
  t254 = (v13276 >> 0x20)
  t255 = (v13278 >> (zext<64>(extract<7:0>(v13269)) & 0x3f))
  t256 = (v13245 * v13203)
  t257 = (v13285 ^ v13263)
  t258 = (v13296 * v13252)
  t259 = (v13086 * v13190)
  t260 = (v13357 - v13307)
  t261 = (v13292 ^ v13303)
  t262 = concat(0x0, ((v13393 == 1) ? 0x1 : 0x0))
  t263 = (v13399 ^ v13397)
  t264 = (v13403 * v13397)
  t265 = (v13414 >> 0x3c)
  t266 = (v13423 >> 0x20)
  t267 = (v13425 >> (zext<64>(extract<7:0>(v13416)) & 0x3f))
  t268 = (v13432 ^ v13410)
  t269 = (v13439 * v13397)
  t270 = (v13446 ^ v13303)
  t271 = concat(0x0, ((v13472 == 1) ? 0x1 : 0x0))
  t272 = (v13478 ^ v13476)
  t273 = (v13480 * v13476)
  t274 = (v13491 >> 0x3c)
  t275 = (v13500 >> 0x20)
  t276 = (v13502 >> (zext<64>(extract<7:0>(v13493)) & 0x3f))
  t277 = (v13509 ^ v13487)
  t278 = (v13516 * v13476)
  t279 = (v13523 ^ v13303)
  t280 = concat(0x0, ((v13549 == 1) ? 0x1 : 0x0))
  t281 = (v13401 ^ v13553)
  t282 = (v13555 * v13553)
  t283 = (v13566 >> 0x3c)
  t284 = (v13575 >> 0x20)
  t285 = (v13577 >> (zext<64>(extract<7:0>(v13568)) & 0x3f))
  t286 = (v13584 ^ v13562)
  t287 = (v13591 * v13553)
  t288 = (v13598 ^ v13303)
  t289 = (v13628 - v13620)
  t290 = (v13638 + v13630)
  t291 = zext<?>(v13648)
  t292 = (v13685 ^ v13683)
  t293 = (v13687 * v13683)
  t294 = (v13698 >> 0x3c)
  t295 = (v13707 >> 0x20)
  t296 = (v13709 >> (zext<64>(extract<7:0>(v13700)) & 0x3f))
  t297 = (v13716 ^ v13694)
  t298 = (v13723 * v13683)
  t299 = (v13730 ^ v9462)
  t300 = (v13764 - v13756)
  t301 = (v13774 + v13766)
  t302 = (v13820 ^ v13816)
  t303 = (v13822 * v13816)
  t304 = (v13833 >> 0x3c)
  t305 = (v13842 >> 0x20)
  t306 = (v13844 >> (zext<64>(extract<7:0>(v13835)) & 0x3f))
  t307 = (v13860 ^ v13858)
  t308 = (v13862 * v13858)
  t309 = (v13873 >> 0x3c)
  t310 = (v13882 >> 0x20)
  t311 = (v13884 >> (zext<64>(extract<7:0>(v13875)) & 0x3f))
  t312 = (v13851 ^ v13829)
  t313 = (v13898 * v13816)
  t314 = (v13891 ^ v13869)
  t315 = (v13909 * v13858)
  t316 = (v13905 ^ v13916)
  t317 = (v13927 ^ v13920)
  t318 = (v13953 ^ v13949)
  t319 = (v13955 * v13949)
  t320 = (v13966 >> 0x3c)
  t321 = (v13975 >> 0x20)
  t322 = (v13977 >> (zext<64>(extract<7:0>(v13968)) & 0x3f))
  t323 = (v13984 ^ v13962)
  t324 = (v13991 * v13949)
  t325 = (v13998 ^ v13916)
  t326 = (v14009 ^ v14002)
  t327 = (v14033 ^ v14031)
  t328 = (v14037 * v14031)
  t329 = (v14048 >> 0x3c)
  t330 = (v14057 >> 0x20)
  t331 = (v14059 >> (zext<64>(extract<7:0>(v14050)) & 0x3f))
  t332 = (v14066 ^ v14044)
  t333 = (v14073 * v14031)
  t334 = (v14080 ^ v13916)
  t335 = (v14091 ^ v14084)
  t336 = (v14124 - v13808)
  t337 = (v14153 | v13936)
  t338 = (v14155 | v14100)
  t339 = concat(0x0, ((v14174 == 1) ? 0x1 : 0x0))
  t340 = (v14035 ^ v14178)
  t341 = (v14180 * v14178)
  t342 = (v14191 >> 0x3c)
  t343 = (v14200 >> 0x20)
  t344 = (v14202 >> (zext<64>(extract<7:0>(v14193)) & 0x3f))
  t345 = (v14209 ^ v14187)
  t346 = (v14232 * v14178)
  t347 = (v14239 ^ v13916)
  t348 = (v14243 - v14250)
  t349 = (v14266 + v14258)
  t350 = (v14783 - v14775)
  t351 = (v14793 + v14785)
  t352 = (v14775 + v9849)
  t353 = (v14811 + v14803)
  t354 = (v14846 - v14848)
  t355 = zext<?>(v14914)
  t356 = zext<?>(v14917)
  t357 = (v14918 + v14918)
  t358 = (v14933 + v14912)
  t359 = (v14935 - v14925)
  t360 = (v14844 - v14953)
  t361 = (v14986 * v14955)
  t362 = (v15003 & v15005)
  t363 = (v14943 & v15005)
  t364 = (v15021 >> 0x23)
  t365 = (v15030 >> 0x22)
  t366 = zext<?>(v15039)
  t367 = zext<?>(v15055)
  t368 = (v14945 & v15005)
  t369 = zext<?>(v15079)
  t370 = zext<?>(v15088)
  t371 = (v15089 << 0x23)
  t372 = (v15097 | v15064)
  t373 = (v15111 - v14953)
  t374 = (v15113 - v14999)
  t375 = (v15129 - v14999)
  t376 = (v14999 + v14953)
  t377 = (v15203 - v15205)
  t378 = (v15207 + v15215)
  t379 = (v15225 * v15217)
  t380 = (v15205 + v15227)
  t381 = -(v15239)
  t382 = (v15243 + v15215)
  t383 = (v15217 - v15227)
  t384 = (v15227 + v12283)
  t385 = -(v15309)
  t386 = (v15344 | v14011)
  t387 = (v15353 - v15104)
  t388 = concat(extract<63:8>(v14955), 0x1)
  t389 = zext<?>(v15387)
  t390 = concat(extract<63:8>(v15388), 0x45)
  t391 = (v15346 | v13929)
  t392 = concat(extract<63:8>(v15397), ((v15402 == 0) ? 0x1 : 0x0))
  t393 = concat(extract<63:8>(v15397), (((v15402 == 0) ? 0x1 : 0x0) | 0x1))
  t394 = concat(extract<63:8>(v15397), ((((v15402 == 0) ? 0x1 : 0x0) | 0x1) & 0x45))
  t395 = zext<?>(v15421)
  t396 = (v15471 * v15424)
  t397 = (v15473 + v15104)
  t398 = (v15680 * v15424)
  t399 = (v15732 + v15724)
  t400 = (v15724 + v9914)
  t401 = (v15788 - v15784)
  t402 = (v15784 + v15715)
  t403 = (v15812 + v15804)
  t404 = (v15856 - v15847)
  t405 = (v15866 + v15858)
  t406 = (v15934 + v15928)
  t407 = zext<?>(v16010)
  t408 = zext<?>(v16022)
  t409 = (v16773 - v16765)
  t410 = (v16783 * v16775)
  t411 = (v16791 - v16785)
  t412 = (v16799 + v16807)
  t413 = (v16785 + v16765)
  t414 = (v16823 - v16785)
  t415 = (v16874 * v16876)
  t416 = (v16876 + v16882)
  t417 = (v16878 - v16894)
  t418 = (v16898 + v16882)
  t419 = (v16884 - v16894)
  t420 = (v16948 + v16940)
  t421 = (v16977 - v16979)
  t422 = (v17003 - v16995)
  t423 = (v17013 + v17005)
  t424 = (v17037 - v17029)
  t425 = (v17047 + v17039)
  t426 = (v17069 - v17061)
  t427 = (v17079 + v17071)
  t428 = (v17061 + v9849)
  t429 = (v17101 + v17093)
  t430 = (v17130 * v17132)
  t431 = (v17138 * v17132)
  t432 = (v17144 + v17140)
  t433 = (v17166 + v17158)
  t434 = (v17180 + v17188)
  t435 = (v17204 + v17196)
  t436 = (v17226 + v17218)
  t437 = (v17240 + v17188)
  t438 = (v17134 + v9888)
  t439 = (v17308 + v14825)
  t440 = (v17324 + v17316)
  t441 = extract<63:56>(v2059)
  t442 = extract<55:48>(v2059)
  t443 = extract<47:40>(v2059)
  t444 = extract<39:32>(v2059)
  t445 = extract<31:24>(v2059)
  t446 = extract<23:16>(v2059)
  t447 = extract<15:8>(v2059)
  t448 = extract<63:56>(v2050)
  t449 = extract<55:48>(v2050)
  t450 = extract<47:40>(v2050)
  t451 = extract<39:32>(v2050)
  t452 = extract<31:24>(v2050)
  t453 = extract<23:16>(v2050)
  t454 = extract<15:8>(v2050)
  t455 = extract<63:56>(v2056)
  t456 = extract<55:48>(v2056)
  t457 = extract<47:40>(v2056)
  t458 = extract<39:32>(v2056)
  t459 = extract<31:24>(v2056)
  t460 = extract<23:16>(v2056)
  t461 = extract<15:8>(v2056)
  t462 = extract<63:56>(v2048)
  t463 = extract<55:48>(v2048)
  t464 = extract<47:40>(v2048)
  t465 = extract<39:32>(v2048)
  t466 = extract<31:24>(v2048)
  t467 = extract<23:16>(v2048)
  t468 = extract<15:8>(v2048)
  t469 = extract<63:56>(v2049)
  t470 = extract<55:48>(v2049)
  t471 = extract<47:40>(v2049)
  t472 = extract<39:32>(v2049)
  t473 = extract<31:24>(v2049)
  t474 = extract<23:16>(v2049)
  t475 = extract<15:8>(v2049)
  t476 = extract<63:56>(v2055)
  t477 = extract<55:48>(v2055)
  t478 = extract<47:40>(v2055)
  t479 = extract<39:32>(v2055)
  t480 = extract<31:24>(v2055)
  t481 = extract<23:16>(v2055)
  t482 = extract<15:8>(v2055)
  t483 = extract<63:56>(v2054)
  t484 = extract<55:48>(v2054)
  t485 = extract<47:40>(v2054)
  t486 = extract<39:32>(v2054)
  t487 = extract<31:24>(v2054)
  t488 = extract<23:16>(v2054)
  t489 = extract<15:8>(v2054)
  t490 = extract<63:56>(v2051)
  t491 = extract<55:48>(v2051)
  t492 = extract<47:40>(v2051)
  t493 = extract<39:32>(v2051)
  t494 = extract<31:24>(v2051)
  t495 = extract<23:16>(v2051)
  t496 = extract<15:8>(v2051)
  t497 = extract<63:56>(v2247)
  t498 = extract<55:48>(v2247)
  t499 = extract<47:40>(v2247)
  t500 = extract<39:32>(v2247)
  t501 = extract<31:24>(v2247)
  t502 = extract<23:16>(v2247)
  t503 = extract<15:8>(v2247)
  t504 = extract<63:56>(v2058)
  t505 = extract<55:48>(v2058)
  t506 = extract<47:40>(v2058)
  t507 = extract<39:32>(v2058)
  t508 = extract<31:24>(v2058)
  t509 = extract<23:16>(v2058)
  t510 = extract<15:8>(v2058)
  t511 = extract<63:56>(v2053)
  t512 = extract<55:48>(v2053)
  t513 = extract<47:40>(v2053)
  t514 = extract<39:32>(v2053)
  t515 = extract<31:24>(v2053)
  t516 = extract<23:16>(v2053)
  t517 = extract<15:8>(v2053)
  t518 = extract<63:56>(v2057)
  t519 = extract<55:48>(v2057)
  t520 = extract<47:40>(v2057)
  t521 = extract<39:32>(v2057)
  t522 = extract<31:24>(v2057)
  t523 = extract<23:16>(v2057)
  t524 = extract<15:8>(v2057)
  t525 = extract<63:56>(v2990)
  t526 = extract<55:48>(v2990)
  t527 = extract<47:40>(v2990)
  t528 = extract<39:32>(v2990)
  t529 = extract<31:24>(v2990)
  t530 = extract<23:16>(v2990)
  t531 = extract<15:8>(v2990)
  t532 = extract<63:56>(v3032)
  t533 = extract<55:48>(v3032)
  t534 = extract<47:40>(v3032)
  t535 = extract<39:32>(v3032)
  t536 = extract<31:24>(v3032)
  t537 = extract<23:16>(v3032)
  t538 = extract<15:8>(v3032)
  t539 = extract<63:56>(v3070)
  t540 = extract<55:48>(v3070)
  t541 = extract<47:40>(v3070)
  t542 = extract<39:32>(v3070)
  t543 = extract<31:24>(v3070)
  t544 = extract<23:16>(v3070)
  t545 = extract<15:8>(v3070)
  t546 = extract<63:56>(v3083)
  t547 = extract<55:48>(v3083)
  t548 = extract<47:40>(v3083)
  t549 = extract<39:32>(v3083)
  t550 = extract<31:24>(v3083)
  t551 = extract<23:16>(v3083)
  t552 = extract<15:8>(v3083)
  t553 = extract<63:56>(v3096)
  t554 = extract<55:48>(v3096)
  t555 = extract<47:40>(v3096)
  t556 = extract<39:32>(v3096)
  t557 = extract<31:24>(v3096)
  t558 = extract<23:16>(v3096)
  t559 = extract<15:8>(v3096)
  t560 = extract<63:56>(v3109)
  t561 = extract<55:48>(v3109)
  t562 = extract<47:40>(v3109)
  t563 = extract<39:32>(v3109)
  t564 = extract<31:24>(v3109)
  t565 = extract<23:16>(v3109)
  t566 = extract<15:8>(v3109)
  t567 = extract<63:56>(v3122)
  t568 = extract<55:48>(v3122)
  t569 = extract<47:40>(v3122)
  t570 = extract<39:32>(v3122)
  t571 = extract<31:24>(v3122)
  t572 = extract<23:16>(v3122)
  t573 = extract<15:8>(v3122)
  t574 = (v6696 - v6703)
  t575 = (extract<31:0>(v6720) & extract<31:0>(v6626))
  t576 = extract<63:56>(v6984)
  t577 = extract<55:48>(v6984)
  t578 = extract<47:40>(v6984)
  t579 = extract<39:32>(v6984)
  t580 = extract<31:24>(v6984)
  t581 = extract<23:16>(v6984)
  t582 = extract<15:8>(v6984)
  t583 = extract<63:56>(v7549)
  t584 = extract<55:48>(v7549)
  t585 = extract<47:40>(v7549)
  t586 = extract<39:32>(v7549)
  t587 = extract<31:24>(v7549)
  t588 = extract<23:16>(v7549)
  t589 = extract<15:8>(v7549)
  t590 = extract<63:56>(v7788)
  t591 = extract<55:48>(v7788)
  t592 = extract<47:40>(v7788)
  t593 = extract<39:32>(v7788)
  t594 = extract<31:24>(v7788)
  t595 = extract<23:16>(v7788)
  t596 = extract<15:8>(v7788)
  t597 = extract<63:56>(v7858)
  t598 = extract<55:48>(v7858)
  t599 = extract<47:40>(v7858)
  t600 = extract<39:32>(v7858)
  t601 = extract<31:24>(v7858)
  t602 = extract<23:16>(v7858)
  t603 = extract<15:8>(v7858)
  t604 = extract<63:56>(v8164)
  t605 = extract<55:48>(v8164)
  t606 = extract<47:40>(v8164)
  t607 = extract<39:32>(v8164)
  t608 = extract<31:24>(v8164)
  t609 = extract<23:16>(v8164)
  t610 = extract<15:8>(v8164)
  t611 = extract<63:56>(v8168)
  t612 = extract<55:48>(v8168)
  t613 = extract<47:40>(v8168)
  t614 = extract<39:32>(v8168)
  t615 = extract<31:24>(v8168)
  t616 = extract<23:16>(v8168)
  t617 = extract<15:8>(v8168)
  t618 = extract<63:56>(v8188)
  t619 = extract<55:48>(v8188)
  t620 = extract<47:40>(v8188)
  t621 = extract<39:32>(v8188)
  t622 = extract<31:24>(v8188)
  t623 = extract<23:16>(v8188)
  t624 = extract<15:8>(v8188)
  t625 = extract<63:56>(v8184)
  t626 = extract<55:48>(v8184)
  t627 = extract<47:40>(v8184)
  t628 = extract<39:32>(v8184)
  t629 = extract<31:24>(v8184)
  t630 = extract<23:16>(v8184)
  t631 = extract<15:8>(v8184)
  t632 = extract<63:56>(v8142)
  t633 = extract<55:48>(v8142)
  t634 = extract<47:40>(v8142)
  t635 = extract<39:32>(v8142)
  t636 = extract<31:24>(v8142)
  t637 = extract<23:16>(v8142)
  t638 = extract<15:8>(v8142)
  t639 = extract<63:56>(v8198)
  t640 = extract<55:48>(v8198)
  t641 = extract<47:40>(v8198)
  t642 = extract<39:32>(v8198)
  t643 = extract<31:24>(v8198)
  t644 = extract<23:16>(v8198)
  t645 = extract<15:8>(v8198)
  t646 = extract<63:56>(v8176)
  t647 = extract<55:48>(v8176)
  t648 = extract<47:40>(v8176)
  t649 = extract<39:32>(v8176)
  t650 = extract<31:24>(v8176)
  t651 = extract<23:16>(v8176)
  t652 = extract<15:8>(v8176)
  t653 = extract<63:56>(v8324)
  t654 = extract<55:48>(v8324)
  t655 = extract<47:40>(v8324)
  t656 = extract<39:32>(v8324)
  t657 = extract<31:24>(v8324)
  t658 = extract<23:16>(v8324)
  t659 = extract<15:8>(v8324)
  t660 = (v8429 - 0xf)
  t661 = extract<63:56>(v8488)
  t662 = extract<55:48>(v8488)
  t663 = extract<47:40>(v8488)
  t664 = extract<39:32>(v8488)
  t665 = extract<31:24>(v8488)
  t666 = extract<23:16>(v8488)
  t667 = extract<15:8>(v8488)
  t668 = extract<63:56>(v8443)
  t669 = extract<55:48>(v8443)
  t670 = extract<47:40>(v8443)
  t671 = extract<39:32>(v8443)
  t672 = extract<31:24>(v8443)
  t673 = extract<23:16>(v8443)
  t674 = extract<15:8>(v8443)
  t675 = extract<63:56>(v8429)
  t676 = extract<55:48>(v8429)
  t677 = extract<47:40>(v8429)
  t678 = extract<39:32>(v8429)
  t679 = extract<31:24>(v8429)
  t680 = extract<23:16>(v8429)
  t681 = extract<15:8>(v8429)
  t682 = extract<63:56>(v8571)
  t683 = extract<55:48>(v8571)
  t684 = extract<47:40>(v8571)
  t685 = extract<39:32>(v8571)
  t686 = extract<31:24>(v8571)
  t687 = extract<23:16>(v8571)
  t688 = extract<15:8>(v8571)
  t689 = extract<63:56>(v8482)
  t690 = extract<55:48>(v8482)
  t691 = extract<47:40>(v8482)
  t692 = extract<39:32>(v8482)
  t693 = extract<31:24>(v8482)
  t694 = extract<23:16>(v8482)
  t695 = extract<15:8>(v8482)
  t696 = extract<63:56>(v8427)
  t697 = extract<55:48>(v8427)
  t698 = extract<47:40>(v8427)
  t699 = extract<39:32>(v8427)
  t700 = extract<31:24>(v8427)
  t701 = extract<23:16>(v8427)
  t702 = extract<15:8>(v8427)
  t703 = extract<63:56>(v8158)
  t704 = extract<55:48>(v8158)
  t705 = extract<47:40>(v8158)
  t706 = extract<39:32>(v8158)
  t707 = extract<31:24>(v8158)
  t708 = extract<23:16>(v8158)
  t709 = extract<15:8>(v8158)
  t710 = extract<63:56>(v8503)
  t711 = extract<55:48>(v8503)
  t712 = extract<47:40>(v8503)
  t713 = extract<39:32>(v8503)
  t714 = extract<31:24>(v8503)
  t715 = extract<23:16>(v8503)
  t716 = extract<15:8>(v8503)
  t717 = extract<63:56>(v8500)
  t718 = extract<55:48>(v8500)
  t719 = extract<47:40>(v8500)
  t720 = extract<39:32>(v8500)
  t721 = extract<31:24>(v8500)
  t722 = extract<23:16>(v8500)
  t723 = extract<15:8>(v8500)
  t724 = extract<63:56>(v8698)
  t725 = extract<55:48>(v8698)
  t726 = extract<47:40>(v8698)
  t727 = extract<39:32>(v8698)
  t728 = extract<31:24>(v8698)
  t729 = extract<23:16>(v8698)
  t730 = extract<15:8>(v8698)
  t731 = extract<63:56>(v8695)
  t732 = extract<55:48>(v8695)
  t733 = extract<47:40>(v8695)
  t734 = extract<39:32>(v8695)
  t735 = extract<31:24>(v8695)
  t736 = extract<23:16>(v8695)
  t737 = extract<15:8>(v8695)
  t738 = extract<63:56>(v8491)
  t739 = extract<55:48>(v8491)
  t740 = extract<47:40>(v8491)
  t741 = extract<39:32>(v8491)
  t742 = extract<31:24>(v8491)
  t743 = extract<23:16>(v8491)
  t744 = extract<15:8>(v8491)
  t745 = extract<63:56>(v8497)
  t746 = extract<55:48>(v8497)
  t747 = extract<47:40>(v8497)
  t748 = extract<39:32>(v8497)
  t749 = extract<31:24>(v8497)
  t750 = extract<23:16>(v8497)
  t751 = extract<15:8>(v8497)
  t752 = extract<63:56>(v8859)
  t753 = extract<55:48>(v8859)
  t754 = extract<47:40>(v8859)
  t755 = extract<39:32>(v8859)
  t756 = extract<31:24>(v8859)
  t757 = extract<23:16>(v8859)
  t758 = extract<15:8>(v8859)
  t759 = extract<63:56>(v8485)
  t760 = extract<55:48>(v8485)
  t761 = extract<47:40>(v8485)
  t762 = extract<39:32>(v8485)
  t763 = extract<31:24>(v8485)
  t764 = extract<23:16>(v8485)
  t765 = extract<15:8>(v8485)
  t766 = extract<63:56>(v9242)
  t767 = extract<55:48>(v9242)
  t768 = extract<47:40>(v9242)
  t769 = extract<39:32>(v9242)
  t770 = extract<31:24>(v9242)
  t771 = extract<23:16>(v9242)
  t772 = extract<15:8>(v9242)
  t773 = extract<31:0>(v9242)
  t774 = (v9497 - v9504)
  t775 = extract<31:0>(v9521)
  t776 = extract<63:56>(v9351)
  t777 = extract<55:48>(v9351)
  t778 = extract<47:40>(v9351)
  t779 = extract<39:32>(v9351)
  t780 = extract<63:56>(v9462)
  t781 = extract<55:48>(v9462)
  t782 = extract<47:40>(v9462)
  t783 = extract<39:32>(v9462)
  t784 = extract<31:24>(v9462)
  t785 = extract<23:16>(v9462)
  t786 = extract<15:8>(v9462)
  t787 = (v9592 - v9610)
  t788 = (extract<31:0>(v9629) & extract<31:0>(v9521))
  t789 = (v9699 - v9706)
  t790 = ((v9714 == 1) ? 0x1 : 0x0)
  t791 = extract<31:0>(v9718)
  t792 = (v9691 & extract<31:0>(v9718))
  t793 = extract<63:56>(v9862)
  t794 = extract<55:48>(v9862)
  t795 = extract<47:40>(v9862)
  t796 = extract<39:32>(v9862)
  t797 = extract<31:24>(v9862)
  t798 = extract<23:16>(v9862)
  t799 = extract<15:8>(v9862)
  t800 = extract<63:56>(v9875)
  t801 = extract<55:48>(v9875)
  t802 = extract<47:40>(v9875)
  t803 = extract<39:32>(v9875)
  t804 = extract<31:24>(v9875)
  t805 = extract<23:16>(v9875)
  t806 = extract<15:8>(v9875)
  t807 = extract<63:56>(v9901)
  t808 = extract<55:48>(v9901)
  t809 = extract<47:40>(v9901)
  t810 = extract<39:32>(v9901)
  t811 = extract<31:24>(v9901)
  t812 = extract<23:16>(v9901)
  t813 = extract<15:8>(v9901)
  t814 = extract<63:56>(v9914)
  t815 = extract<55:48>(v9914)
  t816 = extract<47:40>(v9914)
  t817 = extract<39:32>(v9914)
  t818 = extract<31:24>(v9914)
  t819 = extract<23:16>(v9914)
  t820 = extract<15:8>(v9914)
  t821 = extract<63:56>(v9927)
  t822 = extract<55:48>(v9927)
  t823 = extract<47:40>(v9927)
  t824 = extract<39:32>(v9927)
  t825 = extract<31:24>(v9927)
  t826 = extract<23:16>(v9927)
  t827 = extract<15:8>(v9927)
  t828 = extract<63:56>(v9940)
  t829 = extract<55:48>(v9940)
  t830 = extract<47:40>(v9940)
  t831 = extract<39:32>(v9940)
  t832 = extract<31:24>(v9940)
  t833 = extract<23:16>(v9940)
  t834 = extract<15:8>(v9940)
  t835 = extract<63:56>(v9953)
  t836 = extract<55:48>(v9953)
  t837 = extract<47:40>(v9953)
  t838 = extract<39:32>(v9953)
  t839 = extract<31:24>(v9953)
  t840 = extract<23:16>(v9953)
  t841 = extract<15:8>(v9953)
  t842 = extract<63:56>(v9968)
  t843 = extract<55:48>(v9968)
  t844 = extract<47:40>(v9968)
  t845 = extract<39:32>(v9968)
  t846 = extract<31:24>(v9968)
  t847 = extract<23:16>(v9968)
  t848 = extract<15:8>(v9968)
  t849 = extract<63:56>(v10007)
  t850 = extract<55:48>(v10007)
  t851 = extract<47:40>(v10007)
  t852 = extract<39:32>(v10007)
  t853 = extract<31:24>(v10007)
  t854 = extract<23:16>(v10007)
  t855 = extract<15:8>(v10007)
  t856 = extract<63:56>(v9842)
  t857 = extract<55:48>(v9842)
  t858 = extract<47:40>(v9842)
  t859 = extract<39:32>(v9842)
  t860 = extract<31:24>(v9842)
  t861 = extract<23:16>(v9842)
  t862 = extract<15:8>(v9842)
  t863 = extract<63:56>(v10123)
  t864 = extract<55:48>(v10123)
  t865 = extract<47:40>(v10123)
  t866 = extract<39:32>(v10123)
  t867 = extract<31:24>(v10123)
  t868 = extract<23:16>(v10123)
  t869 = extract<15:8>(v10123)
  t870 = extract<63:56>(v10231)
  t871 = extract<55:48>(v10231)
  t872 = extract<47:40>(v10231)
  t873 = extract<39:32>(v10231)
  t874 = extract<31:24>(v10231)
  t875 = extract<23:16>(v10231)
  t876 = extract<15:8>(v10231)
  t877 = extract<63:56>(v10350)
  t878 = extract<55:48>(v10350)
  t879 = extract<47:40>(v10350)
  t880 = extract<39:32>(v10350)
  t881 = extract<31:24>(v10350)
  t882 = extract<23:16>(v10350)
  t883 = extract<15:8>(v10350)
  t884 = extract<63:56>(v10548)
  t885 = extract<55:48>(v10548)
  t886 = extract<47:40>(v10548)
  t887 = extract<39:32>(v10548)
  t888 = extract<31:24>(v10548)
  t889 = extract<23:16>(v10548)
  t890 = extract<15:8>(v10548)
  t891 = extract<63:56>(v10715)
  t892 = extract<55:48>(v10715)
  t893 = extract<47:40>(v10715)
  t894 = extract<39:32>(v10715)
  t895 = extract<31:24>(v10715)
  t896 = extract<23:16>(v10715)
  t897 = extract<15:8>(v10715)
  t898 = extract<63:56>(v10886)
  t899 = extract<55:48>(v10886)
  t900 = extract<47:40>(v10886)
  t901 = extract<39:32>(v10886)
  t902 = extract<31:24>(v10886)
  t903 = extract<23:16>(v10886)
  t904 = extract<15:8>(v10886)
  t905 = extract<63:56>(v11053)
  t906 = extract<55:48>(v11053)
  t907 = extract<47:40>(v11053)
  t908 = extract<39:32>(v11053)
  t909 = extract<31:24>(v11053)
  t910 = extract<23:16>(v11053)
  t911 = extract<15:8>(v11053)
  t912 = extract<63:56>(v11222)
  t913 = extract<55:48>(v11222)
  t914 = extract<47:40>(v11222)
  t915 = extract<39:32>(v11222)
  t916 = extract<31:24>(v11222)
  t917 = extract<23:16>(v11222)
  t918 = extract<15:8>(v11222)
  t919 = extract<63:56>(v11391)
  t920 = extract<55:48>(v11391)
  t921 = extract<47:40>(v11391)
  t922 = extract<39:32>(v11391)
  t923 = extract<31:24>(v11391)
  t924 = extract<23:16>(v11391)
  t925 = extract<15:8>(v11391)
  t926 = extract<31:0>(v9840)
  t927 = extract<63:56>(v9840)
  t928 = extract<55:48>(v9840)
  t929 = extract<47:40>(v9840)
  t930 = extract<39:32>(v9840)
  t931 = extract<31:24>(v9840)
  t932 = extract<23:16>(v9840)
  t933 = extract<15:8>(v9840)
  t934 = extract<63:56>(v11574)
  t935 = extract<55:48>(v11574)
  t936 = extract<47:40>(v11574)
  t937 = extract<39:32>(v11574)
  t938 = extract<31:24>(v11574)
  t939 = extract<23:16>(v11574)
  t940 = extract<15:8>(v11574)
  t941 = extract<63:56>(v11767)
  t942 = extract<55:48>(v11767)
  t943 = extract<47:40>(v11767)
  t944 = extract<39:32>(v11767)
  t945 = extract<31:24>(v11767)
  t946 = extract<23:16>(v11767)
  t947 = extract<15:8>(v11767)
  t948 = extract<63:56>(v9728)
  t949 = extract<55:48>(v9728)
  t950 = extract<47:40>(v9728)
  t951 = extract<39:32>(v9728)
  t952 = extract<31:24>(v9727)
  t953 = extract<23:16>(v9727)
  t954 = extract<15:8>(v9727)
  t955 = extract<63:56>(v12004)
  t956 = extract<55:48>(v12004)
  t957 = extract<47:40>(v12004)
  t958 = extract<39:32>(v12004)
  t959 = extract<31:24>(v12004)
  t960 = extract<23:16>(v12004)
  t961 = extract<15:8>(v12004)
  t962 = extract<31:0>((0x8 + v12172))
  t963 = (v12321 & 0x7fffff)
  t964 = (v12326 - 0x8)
  t965 = (extract<31:0>(v12338) + extract<31:0>(v12360))
  t966 = (v12362 & 0x7fffff)
  t967 = (extract<31:0>(v12410) & extract<31:0>(v12360))
  t968 = (v12412 + extract<31:0>(v12389))
  t969 = extract<63:56>(v12468)
  t970 = extract<55:48>(v12468)
  t971 = extract<47:40>(v12468)
  t972 = extract<39:32>(v12468)
  t973 = extract<31:24>(v12468)
  t974 = extract<23:16>(v12468)
  t975 = extract<15:8>(v12468)
  t976 = (v12752 - v12737)
  t977 = (extract<31:0>(v12759) + zext<?>(v12768))
  t978 = extract<63:56>(v13066)
  t979 = extract<55:48>(v13066)
  t980 = extract<47:40>(v13066)
  t981 = extract<39:32>(v13066)
  t982 = extract<31:24>(v13066)
  t983 = extract<23:16>(v13066)
  t984 = extract<15:8>(v13066)
  t985 = (v13161 - v13168)
  t986 = (extract<31:0>(v13180) & extract<31:0>(v13108))
  t987 = extract<63:56>(v13183)
  t988 = extract<55:48>(v13183)
  t989 = extract<47:40>(v13183)
  t990 = extract<39:32>(v13183)
  t991 = extract<31:24>(v13182)
  t992 = extract<23:16>(v13182)
  t993 = extract<15:8>(v13182)
  t994 = (v13371 - v13378)
  t995 = (v13450 - v13457)
  t996 = (v13527 - v13534)
  t997 = extract<63:56>(v13602)
  t998 = extract<55:48>(v13602)
  t999 = extract<47:40>(v13602)
  t1000 = extract<39:32>(v13602)
  t1001 = extract<31:24>(v13602)
  t1002 = extract<23:16>(v13602)
  t1003 = extract<15:8>(v13602)
  t1004 = (extract<31:0>(v13551) & extract<31:0>(v13474))
  t1005 = extract<63:56>(v13734)
  t1006 = extract<55:48>(v13734)
  t1007 = extract<47:40>(v13734)
  t1008 = extract<39:32>(v13734)
  t1009 = extract<31:24>(v13734)
  t1010 = extract<23:16>(v13734)
  t1011 = extract<15:8>(v13734)
  t1012 = extract<63:56>(v13929)
  t1013 = extract<55:48>(v13929)
  t1014 = extract<47:40>(v13929)
  t1015 = extract<39:32>(v13929)
  t1016 = extract<31:24>(v13929)
  t1017 = extract<23:16>(v13929)
  t1018 = extract<15:8>(v13929)
  t1019 = extract<63:56>(v14011)
  t1020 = extract<55:48>(v14011)
  t1021 = extract<47:40>(v14011)
  t1022 = extract<39:32>(v14011)
  t1023 = extract<31:24>(v14011)
  t1024 = extract<23:16>(v14011)
  t1025 = extract<15:8>(v14011)
  t1026 = extract<63:56>(v14093)
  t1027 = extract<55:48>(v14093)
  t1028 = extract<47:40>(v14093)
  t1029 = extract<39:32>(v14093)
  t1030 = extract<31:24>(v14093)
  t1031 = extract<23:16>(v14093)
  t1032 = extract<15:8>(v14093)
  t1033 = extract<63:56>(v14825)
  t1034 = extract<55:48>(v14825)
  t1035 = extract<47:40>(v14825)
  t1036 = extract<39:32>(v14825)
  t1037 = extract<31:24>(v14825)
  t1038 = extract<23:16>(v14825)
  t1039 = extract<15:8>(v14825)
  t1040 = extract<63:56>(v14893)
  t1041 = extract<55:48>(v14893)
  t1042 = extract<47:40>(v14893)
  t1043 = extract<39:32>(v14893)
  t1044 = extract<31:24>(v14893)
  t1045 = extract<23:16>(v14893)
  t1046 = extract<15:8>(v14893)
  t1047 = extract<31:0>(v14912)
  t1048 = (v14914 & 0xd633a3d6)
  t1049 = extract<63:56>(v14979)
  t1050 = extract<55:48>(v14979)
  t1051 = extract<47:40>(v14979)
  t1052 = extract<39:32>(v14979)
  t1053 = (extract<31:0>(v15032) & 0x256bd8d)
  t1054 = (v15014 - v15007)
  t1055 = (extract<31:0>(v15023) + zext<?>(v15049))
  t1056 = (v15014 - v15064)
  t1057 = (v15055 - (v15039 + zext<?>(v15073)))
  t1058 = (v15079 + 0x112b5ec6)
  t1059 = extract<63:56>(v15184)
  t1060 = extract<55:48>(v15184)
  t1061 = extract<47:40>(v15184)
  t1062 = extract<39:32>(v15184)
  t1063 = extract<31:24>(v15184)
  t1064 = extract<23:16>(v15184)
  t1065 = extract<15:8>(v15184)
  t1066 = extract<63:56>(v15325)
  t1067 = extract<55:48>(v15325)
  t1068 = extract<47:40>(v15325)
  t1069 = extract<39:32>(v15325)
  t1070 = extract<31:24>(v15325)
  t1071 = extract<23:16>(v15325)
  t1072 = extract<15:8>(v15325)
  t1073 = extract<31:0>(v15385)
  t1074 = ((((v15402 == 0) ? 0x1 : 0x0) | 0x1) & 0x45)
  t1075 = zext<?>(v15420)
  t1076 = extract<63:56>(v15477)
  t1077 = extract<55:48>(v15477)
  t1078 = extract<47:40>(v15477)
  t1079 = extract<39:32>(v15477)
  t1080 = extract<31:24>(v15477)
  t1081 = extract<23:16>(v15477)
  t1082 = extract<15:8>(v15477)
  t1083 = extract<63:56>(v15692)
  t1084 = extract<55:48>(v15692)
  t1085 = extract<47:40>(v15692)
  t1086 = extract<39:32>(v15692)
  t1087 = extract<31:24>(v15692)
  t1088 = extract<23:16>(v15692)
  t1089 = extract<15:8>(v15692)
  t1090 = extract<63:56>(v15826)
  t1091 = extract<55:48>(v15826)
  t1092 = extract<47:40>(v15826)
  t1093 = extract<39:32>(v15826)
  t1094 = extract<31:24>(v15826)
  t1095 = extract<23:16>(v15826)
  t1096 = extract<15:8>(v15826)
  t1097 = extract<63:56>(v15942)
  t1098 = extract<55:48>(v15942)
  t1099 = extract<47:40>(v15942)
  t1100 = extract<39:32>(v15942)
  t1101 = extract<31:24>(v15942)
  t1102 = extract<23:16>(v15942)
  t1103 = extract<15:8>(v15942)
  t1104 = (extract<31:0>(v16020) & extract<31:0>(v9718))
  t1105 = extract<63:56>(v16498)
  t1106 = extract<55:48>(v16498)
  t1107 = extract<47:40>(v16498)
  t1108 = extract<39:32>(v16498)
  t1109 = extract<31:24>(v16498)
  t1110 = extract<23:16>(v16498)
  t1111 = extract<15:8>(v16498)
  t1112 = extract<63:56>(v16511)
  t1113 = extract<55:48>(v16511)
  t1114 = extract<47:40>(v16511)
  t1115 = extract<39:32>(v16511)
  t1116 = extract<31:24>(v16511)
  t1117 = extract<23:16>(v16511)
  t1118 = extract<15:8>(v16511)
  t1119 = extract<63:56>(v16524)
  t1120 = extract<55:48>(v16524)
  t1121 = extract<47:40>(v16524)
  t1122 = extract<39:32>(v16524)
  t1123 = extract<31:24>(v16524)
  t1124 = extract<23:16>(v16524)
  t1125 = extract<15:8>(v16524)
  t1126 = extract<63:56>(v15299)
  t1127 = extract<55:48>(v15299)
  t1128 = extract<47:40>(v15299)
  t1129 = extract<39:32>(v15299)
  t1130 = extract<31:24>(v15299)
  t1131 = extract<23:16>(v15299)
  t1132 = extract<15:8>(v15299)
  t1133 = extract<63:56>(v16548)
  t1134 = extract<55:48>(v16548)
  t1135 = extract<47:40>(v16548)
  t1136 = extract<39:32>(v16548)
  t1137 = extract<31:24>(v16548)
  t1138 = extract<23:16>(v16548)
  t1139 = extract<15:8>(v16548)
  t1140 = extract<63:56>(v16561)
  t1141 = extract<55:48>(v16561)
  t1142 = extract<47:40>(v16561)
  t1143 = extract<39:32>(v16561)
  t1144 = extract<31:24>(v16561)
  t1145 = extract<23:16>(v16561)
  t1146 = extract<15:8>(v16561)
  t1147 = extract<63:56>(v16585)
  t1148 = extract<55:48>(v16585)
  t1149 = extract<47:40>(v16585)
  t1150 = extract<39:32>(v16585)
  t1151 = extract<31:24>(v16585)
  t1152 = extract<23:16>(v16585)
  t1153 = extract<15:8>(v16585)
  t1154 = extract<63:56>(v16598)
  t1155 = extract<55:48>(v16598)
  t1156 = extract<47:40>(v16598)
  t1157 = extract<39:32>(v16598)
  t1158 = extract<31:24>(v16598)
  t1159 = extract<23:16>(v16598)
  t1160 = extract<15:8>(v16598)
  t1161 = extract<63:56>(v16611)
  t1162 = extract<55:48>(v16611)
  t1163 = extract<47:40>(v16611)
  t1164 = extract<39:32>(v16611)
  t1165 = extract<31:24>(v16611)
  t1166 = extract<23:16>(v16611)
  t1167 = extract<15:8>(v16611)
  t1168 = extract<63:56>(v16855)
  t1169 = extract<55:48>(v16855)
  t1170 = extract<47:40>(v16855)
  t1171 = extract<39:32>(v16855)
  t1172 = extract<31:24>(v16855)
  t1173 = extract<23:16>(v16855)
  t1174 = extract<15:8>(v16855)
  t1175 = extract<63:56>(v16958)
  t1176 = extract<55:48>(v16958)
  t1177 = extract<47:40>(v16958)
  t1178 = extract<39:32>(v16958)
  t1179 = extract<31:24>(v16958)
  t1180 = extract<23:16>(v16958)
  t1181 = extract<15:8>(v16958)
  t1182 = extract<63:56>(v17111)
  t1183 = extract<55:48>(v17111)
  t1184 = extract<47:40>(v17111)
  t1185 = extract<39:32>(v17111)
  t1186 = extract<31:24>(v17111)
  t1187 = extract<23:16>(v17111)
  t1188 = extract<15:8>(v17111)
  t1189 = extract<7:0>(v17414)
  t1190 = (0x2 * extract<7:0>(v17414))
  t1191 = (0x3 * extract<7:0>(v17414))
  t1192 = (0x4 * extract<7:0>(v17414))
  t1193 = (0x5 * extract<7:0>(v17414))
  t1194 = (0x6 * extract<7:0>(v17414))
  t1195 = (0x7 * extract<7:0>(v17414))
  t1196 = (0x8 * extract<7:0>(v17414))
  t1197 = (0x9 * extract<7:0>(v17414))
  t1198 = (0xa * extract<7:0>(v17414))
  t1199 = (0xb * extract<7:0>(v17414))
  t1200 = (0xc * extract<7:0>(v17414))
  t1201 = (0xd * extract<7:0>(v17414))
  t1202 = (0xe * extract<7:0>(v17414))
  t1203 = (0xf * extract<7:0>(v17414))
  t1204 = (0x10 * extract<7:0>(v17414))
  t1205 = (0x11 * extract<7:0>(v17414))
  t1206 = (0x12 * extract<7:0>(v17414))
  t1207 = (0x13 * extract<7:0>(v17414))
  t1208 = (0x14 * extract<7:0>(v17414))
  t1209 = (0x15 * extract<7:0>(v17414))
  t1210 = (0x16 * extract<7:0>(v17414))
  t1211 = (0x17 * extract<7:0>(v17414))
  t1212 = (0x18 * extract<7:0>(v17414))
  t1213 = (0x19 * extract<7:0>(v17414))
  t1214 = (0x1a * extract<7:0>(v17414))
  t1215 = (0x1b * extract<7:0>(v17414))
  t1216 = (0x1c * extract<7:0>(v17414))
  t1217 = (0x1d * extract<7:0>(v17414))
  t1218 = (0x1e * extract<7:0>(v17414))
  t1219 = (0x1f * extract<7:0>(v17414))
  t1220 = (0x20 * extract<7:0>(v17414))
  t1221 = (0x21 * extract<7:0>(v17414))
  t1222 = (0x22 * extract<7:0>(v17414))
  t1223 = (0x23 * extract<7:0>(v17414))
  t1224 = (0x24 * extract<7:0>(v17414))
  t1225 = (0x25 * extract<7:0>(v17414))
  t1226 = (0x26 * extract<7:0>(v17414))
  t1227 = (0x27 * extract<7:0>(v17414))
  t1228 = (0x28 * extract<7:0>(v17414))
  t1229 = (0x29 * extract<7:0>(v17414))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181421471: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807c0e31: mov rbp, rsp
    rbp = v2770;

    // 0x1807c0e3b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807c0e46: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1807c0e7e: mov rdi, rdx
    rdi = v2847;

    // 0x1807c0ea2: imul rcx, rdi
    rcx = v2881;

    // 0x1807c0eca: mov r9, rdi
    r9 = v2924;

    // 0x1807c0ed1: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1807c0ee7: mov rsi, rdx
    rsi = v2943;

    // 0x1807c0efd: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1807c0f09: mov rbx, r8
    rbx = v2939;

    // 0x1807c0f13: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1807c0f20: add rax, rdi
    rax = v3024;

    // 0x1807c0f23: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1807c0f2f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1807c0f3b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1807c0f4a: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1807c0f59: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1807c0f68: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1807c0f77: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1807c0f9e: mov rdi, rax
    rdi = v3150;

    // 0x1807c0fa1: xor rdi, rsi
    rdi = v3152;

    // 0x1807c0fa8: mov rcx, rdi
    rcx = v3163;

    // 0x1807c0faf: mov rdx, rdi
    rdx = v3163;

    // 0x1807c0fc3: mov r9, rax
    r9 = v3150;

    // 0x1807c0fc6: xor r9, r8
    r9 = v3192;

    // 0x1807c0fcd: mov rcx, r9
    rcx = v3203;

    // 0x1807c0fd4: mov r10, r9
    r10 = v3203;

    // 0x1807c0ff9: mov r13, r11
    r13 = v2805;

    // 0x1807c100a: mov r15, rcx
    r15 = v3278;

    // 0x1807c1039: mov r10, rax
    r10 = v3150;

    // 0x1807c103c: xor r10, r8
    r10 = v3324;

    // 0x1807c1043: mov rcx, r10
    rcx = v3335;

    // 0x1807c104a: mov r14, r10
    r14 = v3335;

    // 0x1807c105e: mov rdi, rdx
    rdi = v3239;

    // 0x1807c1081: mov r10, rax
    r10 = v3150;

    // 0x1807c1084: xor r10, r8
    r10 = v3414;

    // 0x1807c108b: mov rcx, r10
    rcx = v3425;

    // 0x1807c1092: mov r14, r10
    r14 = v3425;

    // 0x1807c10d1: mov rcx, r15
    rcx = v3286;

    // 0x1807c10d4: mov rdx, r15
    rdx = v3286;

    // 0x1807c10de: mov r13, rdi
    r13 = v3516;

    // 0x1807c10ff: mov r14, rax
    r14 = v3150;

    // 0x1807c1102: xor r14, rbx
    r14 = v3569;

    // 0x1807c1109: mov rcx, r14
    rcx = v3580;

    // 0x1807c1110: mov r10, r14
    r10 = v3580;

    // 0x1807c1117: shr r10, cl
    r10 = v3595;

    // 0x1807c112e: mov r12, rax
    r12 = v3150;

    // 0x1807c1131: xor r12, r15
    r12 = v3616;

    // 0x1807c1138: mov rcx, r12
    rcx = v3638;

    // 0x1807c113f: mov r14, r12
    r14 = v3638;

    // 0x1807c1161: mov r15, rax
    r15 = v3150;

    // 0x1807c1164: xor r15, rbx
    r15 = v3689;

    // 0x1807c116b: mov rcx, r15
    rcx = v3700;

    // 0x1807c1172: mov r12, r15
    r12 = v3700;

    // 0x1807c11ad: mov r15, rax
    r15 = v3150;

    // 0x1807c11b0: xor r15, rbx
    r15 = v3772;

    // 0x1807c11b7: mov rcx, r15
    rcx = v3783;

    // 0x1807c11be: mov r12, r15
    r12 = v3783;

    // 0x1807c11ed: imul rbx, rdi
    rbx = v3859;

    // 0x1807c11f8: mov rdx, rax
    rdx = v3150;

    // 0x1807c11fb: mov r14, rax
    r14 = v3150;

    // 0x1807c120c: mov r10, rax
    r10 = v3150;

    // 0x1807c1212: mov r12, rax
    r12 = v3150;

    // 0x1807c122b: sub r9, rax
    r9 = v3931;

    // 0x1807c1246: mov r12, rax
    r12 = v3150;

    // 0x1807c127f: imul r8, rax
    r8 = v3561;

    // 0x1807c1292: sub r11, rcx
    r11 = v4100;

    // 0x1807c1295: mov r13, qword ptr [rbp - 0x60]
    r13 = v2939;

    // 0x1807c129c: add rsi, rcx
    rsi = v4122;

    // 0x1807c12a4: add rsi, r11
    rsi = v4130;

    // 0x1807c12bf: mov r8, rdx
    r8 = v3874;

    // 0x1807c12c2: add rax, rdx
    rax = v4154;

    // 0x1807c12ec: mov r15, rcx
    r15 = v4152;

    // 0x1807c12f3: mov rsi, rcx
    rsi = v4152;

    // 0x1807c12f6: mov r10, rcx
    r10 = v4152;

    // 0x1807c12fc: mov rax, rcx
    rax = v4152;

    // 0x1807c1305: mov rcx, r8
    rcx = v4156;

    // 0x1807c1308: mov r9, r8
    r9 = v4156;

    // 0x1807c130f: sub rcx, r10
    rcx = v4254;

    // 0x1807c1312: mov rbx, r10
    rbx = v4228;

    // 0x1807c131c: mov r8, rcx
    r8 = v4269;

    // 0x1807c1350: sub rbx, r9
    rbx = v4277;

    // 0x1807c135a: mov rax, rbx
    rax = v4386;

    // 0x1807c1398: or r14, r8
    r14 = v4292;

    // 0x1807c13a5: mov rax, r14
    rax = v4519;

    // 0x1807c13a8: xor rax, r10
    rax = v4526;

    // 0x1807c13af: mov rcx, rax
    rcx = v4537;

    // 0x1807c13b6: mov r11, rax
    r11 = v4537;

    // 0x1807c13cd: mov rdi, r14
    rdi = v4519;

    // 0x1807c13d0: xor rdi, rax
    rdi = v4573;

    // 0x1807c13d7: mov rcx, rdi
    rcx = v4584;

    // 0x1807c13de: mov r8, rdi
    r8 = v4584;

    // 0x1807c1400: mov rdi, r14
    rdi = v4519;

    // 0x1807c1403: xor rdi, rax
    rdi = v4635;

    // 0x1807c140a: mov rcx, rdi
    rcx = v4646;

    // 0x1807c1411: mov r9, rdi
    r9 = v4646;

    // 0x1807c144c: xor r14, rdi
    r14 = v4718;

    // 0x1807c1453: mov rcx, r14
    rcx = v4727;

    // 0x1807c145a: mov r9, r14
    r9 = v4727;

    // 0x1807c1496: mov r9, qword ptr [rbp - 0x58]
    r9 = v3841;

    // 0x1807c149d: imul rcx, r12
    rcx = v4209;

    // 0x1807c14ae: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2805;

    // 0x1807c14c2: mov r14, r13
    r14 = v4120;

    // 0x1807c14c5: mov rax, r13
    rax = v4120;

    // 0x1807c14ce: mov r11, qword ptr [rbp - 0x18]
    r11 = v2847;

    // 0x1807c14d2: imul rdx, r11
    rdx = v4882;

    // 0x1807c14dd: mov rax, r8
    rax = v4896;

    // 0x1807c14e9: mov r13, qword ptr [rbp - 0x10]
    r13 = v2924;

    // 0x1807c1506: mov rax, qword ptr [rbp - 0x30]
    rax = v3286;

    // 0x1807c151a: imul rdx, r9
    rdx = v4964;

    // 0x1807c154f: imul rdi, r11
    rdi = v4997;

    // 0x1807c1570: add rcx, rsi
    rcx = v5060;

    // 0x1807c158e: mov rdx, r14
    rdx = v4870;

    // 0x1807c15a1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4156;

    // 0x1807c15a5: xor rsi, rax
    rsi = v5111;

    // 0x1807c15ac: mov rcx, rsi
    rcx = v5122;

    // 0x1807c15b3: mov r8, rsi
    r8 = v5122;

    // 0x1807c15ca: mov r10, rcx
    r10 = v5153;

    // 0x1807c15d4: mov r14, r8
    r14 = v5170;

    // 0x1807c15e1: mov rdx, rdi
    rdx = v5082;

    // 0x1807c15e4: xor rdx, rax
    rdx = v5176;

    // 0x1807c15eb: mov rcx, rdx
    rcx = v5187;

    // 0x1807c15f2: mov rsi, rdx
    rsi = v5187;

    // 0x1807c1600: mov r12, r14
    r12 = v5216;

    // 0x1807c161b: mov r14, rdi
    r14 = v5082;

    // 0x1807c161e: xor rdi, rax
    rdi = v5247;

    // 0x1807c1625: mov rcx, rdi
    rcx = v5258;

    // 0x1807c162c: mov rdx, rdi
    rdx = v5258;

    // 0x1807c1657: mov rdi, r14
    rdi = v5249;

    // 0x1807c165a: xor rdi, rsi
    rdi = v5314;

    // 0x1807c1661: mov rcx, rdi
    rcx = v5325;

    // 0x1807c1668: mov r8, rdi
    r8 = v5325;

    // 0x1807c16a1: imul rsi, r9
    rsi = v5398;

    // 0x1807c16b2: mov rdi, rbx
    rdi = v4851;

    // 0x1807c16be: mov r8, r11
    r8 = v4890;

    // 0x1807c16cb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4067;

    // 0x1807c16e1: or rdi, r10
    rdi = v5466;

    // 0x1807c16e8: imul r9, rdi
    r9 = v5412;

    // 0x1807c16ff: mov r8, r14
    r8 = v5249;

    // 0x1807c1702: xor r8, rdi
    r8 = v5517;

    // 0x1807c1709: mov rcx, r8
    rcx = v5528;

    // 0x1807c1710: mov r10, r8
    r10 = v5528;

    // 0x1807c1737: mov r11, rdi
    r11 = v5592;

    // 0x1807c1744: mov r8, r14
    r8 = v5249;

    // 0x1807c1747: xor r8, rdi
    r8 = v5596;

    // 0x1807c174e: mov rcx, r8
    rcx = v5607;

    // 0x1807c1755: mov r10, r8
    r10 = v5607;

    // 0x1807c177e: mov rax, r10
    rax = v5667;

    // 0x1807c178e: mov r12, r14
    r12 = v5249;

    // 0x1807c1791: xor r12, r10
    r12 = v5697;

    // 0x1807c1798: mov rcx, r12
    rcx = v5708;

    // 0x1807c179f: mov rdx, r12
    rdx = v5708;

    // 0x1807c17a6: shr rdx, cl
    rdx = v5723;

    // 0x1807c17c7: sub r8, rdi
    r8 = v5753;

    // 0x1807c17db: mov r12, r14
    r12 = v5249;

    // 0x1807c17de: xor r12, r10
    r12 = v5780;

    // 0x1807c17e5: mov rcx, r12
    rcx = v5791;

    // 0x1807c17ec: mov rax, r12
    rax = v5791;

    // 0x1807c1817: mov r11, r14
    r11 = v5249;

    // 0x1807c181a: xor r11, rdx
    r11 = v5847;

    // 0x1807c1821: mov rcx, r11
    rcx = v5858;

    // 0x1807c1828: mov r12, r11
    r12 = v5858;

    // 0x1807c1849: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x1807c184d: mov r11, r13
    r11 = v4924;

    // 0x1807c1874: mov r11, r14
    r11 = v5249;

    // 0x1807c1877: mov r13, r14
    r13 = v5249;

    // 0x1807c187e: xor r11, r10
    r11 = v5958;

    // 0x1807c1885: mov rcx, r11
    rcx = v5982;

    // 0x1807c188c: mov r12, r11
    r12 = v5982;

    // 0x1807c18b4: mov r14, r10
    r14 = v6046;

    // 0x1807c18c1: mov r12, r13
    r12 = v5962;

    // 0x1807c18c4: xor r12, r11
    r12 = v6050;

    // 0x1807c18cb: mov rcx, r12
    rcx = v6061;

    // 0x1807c18d2: mov r13, r12
    r13 = v6061;

    // 0x1807c18f0: mov rax, r13
    rax = v6121;

    // 0x1807c18f6: sub rax, rdi
    rax = v6130;

    // 0x1807c18f9: sub rax, r8
    rax = v6138;

    // 0x1807c1913: add rsi, rdi
    rsi = v6172;

    // 0x1807c1916: add rsi, r8
    rsi = v6180;

    // 0x1807c192a: add rax, rcx
    rax = v6198;

    // 0x1807c1931: mov r12, qword ptr [rbp - 0x80]
    r12 = v4930;

    // 0x1807c193d: mov rdx, rcx
    rdx = v6231;

    // 0x1807c1940: or rdx, rax
    rdx = v6233;

    // 0x1807c1946: lea r10, [rcx + rdx]
    r10 = v6244;

    // 0x1807c1951: add rcx, rax
    rcx = v6233;

    // 0x1807c1973: or r10, rdx
    r10 = v6303;

    // 0x1807c1979: mov rdx, rcx
    rdx = v6326;

    // 0x1807c197c: or rdx, rax
    rdx = v6233;

    // 0x1807c1982: lea rdi, [rcx + rdx]
    rdi = v6337;

    // 0x1807c198d: add rcx, rax
    rcx = v6233;

    // 0x1807c19b2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2990;

    // 0x1807c19b6: mov r9, rbx
    r9 = v6412;

    // 0x1807c19b9: xor r9, rax
    r9 = t1;

    // 0x1807c19bc: imul r9, rax
    r9 = t2;

    // 0x1807c19c0: mov rcx, r9
    rcx = v6423;

    // 0x1807c19c3: shr rcx, 0x3c
    rcx = t3;

    // 0x1807c19c7: mov rsi, r9
    rsi = v6423;

    // 0x1807c19ca: shr rsi, 0x20
    rsi = t4;

    // 0x1807c19ce: shr rsi, cl
    rsi = t5;

    // 0x1807c19d1: or rdi, r8
    rdi = v6396;

    // 0x1807c19d4: xor rsi, r9
    rsi = t6;

    // 0x1807c19d7: imul rsi, rax
    rsi = t7;

    // 0x1807c19e5: mov r8, rbx
    r8 = v6412;

    // 0x1807c19e8: xor r8, rax
    r8 = t8;

    // 0x1807c19eb: imul r8, rax
    r8 = t9;

    // 0x1807c19ef: mov rcx, r8
    rcx = v6481;

    // 0x1807c19f2: shr rcx, 0x3c
    rcx = t10;

    // 0x1807c19f6: mov r9, r8
    r9 = v6481;

    // 0x1807c19f9: shr r9, 0x20
    r9 = t11;

    // 0x1807c19fd: shr r9, cl
    r9 = t12;

    // 0x1807c1a00: xor r9, r8
    r9 = t13;

    // 0x1807c1a03: imul r9, rax
    r9 = t14;

    // 0x1807c1a07: xor r9, rsi
    r9 = t15;

    // 0x1807c1a14: xor r8, r9
    r8 = t16;

    // 0x1807c1a21: mov r9, rbx
    r9 = v6412;

    // 0x1807c1a24: xor r9, rax
    r9 = t17;

    // 0x1807c1a27: imul r9, rax
    r9 = t18;

    // 0x1807c1a2b: mov rcx, r9
    rcx = v6548;

    // 0x1807c1a2e: shr rcx, 0x3c
    rcx = t19;

    // 0x1807c1a32: mov r11, r9
    r11 = v6548;

    // 0x1807c1a35: shr r11, 0x20
    r11 = t20;

    // 0x1807c1a39: shr r11, cl
    r11 = t21;

    // 0x1807c1a3c: xor r11, r9
    r11 = t22;

    // 0x1807c1a3f: imul r11, rax
    r11 = t23;

    // 0x1807c1a43: xor r11, rsi
    r11 = t24;

    // 0x1807c1a50: xor rcx, r11
    rcx = t25;

    // 0x1807c1a53: sub rdi, r10
    rdi = v6452;

    // 0x1807c1a58: or rcx, r8
    rcx = t26;

    // 0x1807c1a5b: sete al
    rax = t27;

    // 0x1807c1a68: mov r11, rbx
    r11 = v6412;

    // 0x1807c1a6b: xor r11, r8
    r11 = t28;

    // 0x1807c1a6e: imul r11, r8
    r11 = t29;

    // 0x1807c1a72: mov rcx, r11
    rcx = v6639;

    // 0x1807c1a75: shr rcx, 0x3c
    rcx = t30;

    // 0x1807c1a79: mov r9, r11
    r9 = v6639;

    // 0x1807c1a7c: shr r9, 0x20
    r9 = t31;

    // 0x1807c1a80: shr r9, cl
    r9 = t32;

    // 0x1807c1a8a: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5381;

    // 0x1807c1a91: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5249;

    // 0x1807c1a99: xor r9, r11
    r9 = t33;

    // 0x1807c1a9c: imul r9, r8
    r9 = t34;

    // 0x1807c1aa0: xor r9, rsi
    r9 = t35;

    // 0x1807c1ab2: sete sil
    rsi = t36;

    // 0x1807c1ab6: and esi, eax
    rsi = t37;

    // 0x1807c1ab8: or rsi, qword ptr [rbp - 0xc8]
    rsi = t38;

    // 0x1807c1ac7: mov r11, qword ptr [rbp - 0x28]
    r11 = v3032;

    // 0x1807c1acb: sub r11, rdx
    r11 = v6743;

    // 0x1807c1ace: mov r8, r11
    r8 = v6745;

    // 0x1807c1ad1: mov r14, qword ptr [rbp - 0x58]
    r14 = v3841;

    // 0x1807c1ad5: imul r8, r14
    r8 = v6753;

    // 0x1807c1ad9: mov rbx, r12
    rbx = v6229;

    // 0x1807c1adc: sub rbx, rdx
    rbx = v6761;

    // 0x1807c1adf: sub rbx, r8
    rbx = t39;

    // 0x1807c1ae2: imul rbx, qword ptr [rbp - 0x38]
    rbx = v6771;

    // 0x1807c1ae7: mov rax, qword ptr [rbp - 0x48]
    rax = v2805;

    // 0x1807c1b1c: sub r11, r8
    r11 = t40;

    // 0x1807c1b1f: sub r11, rbx
    r11 = t41;

    // 0x1807c1b22: sub r9, rdx
    r9 = v6851;

    // 0x1807c1b25: sub r9, r8
    r9 = t42;

    // 0x1807c1b28: add r8, r10
    r8 = v6757;

    // 0x1807c1b2b: add r8, rdi
    r8 = v6890;

    // 0x1807c1b2e: mov rax, r11
    rax = v6866;

    // 0x1807c1b31: mov r10, qword ptr [rbp - 0x30]
    r10 = v5638;

    // 0x1807c1b39: sub r9, rax
    r9 = v6882;

    // 0x1807c1b3c: sub r9, rbx
    r9 = t43;

    // 0x1807c1b3f: add r8, rbx
    r8 = t44;

    // 0x1807c1b42: mov rcx, r11
    rcx = v6866;

    // 0x1807c1b45: sub rcx, rax
    rcx = v6938;

    // 0x1807c1b48: add r8, rax
    r8 = v6930;

    // 0x1807c1b4b: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5925;

    // 0x1807c1b56: sub rcx, r9
    rcx = v6940;

    // 0x1807c1b59: add r8, r9
    r8 = v6948;

    // 0x1807c1b5c: mov r9, qword ptr [rbp - 0x10]
    r9 = v6092;

    // 0x1807c1b64: add r8, rcx
    r8 = v6970;

    // 0x1807c1b67: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x1807c1b6e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6210;

    // 0x1807c1b8c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4067;

    // 0x1807c1b9d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3070;

    // 0x1807c1ba4: mov rax, qword ptr [rbp - 0x78]
    rax = v5249;

    // 0x1807c1ba8: sub rdx, rax
    rdx = v7070;

    // 0x1807c1bb2: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3096;

    // 0x1807c1bb9: sub rdi, rax
    rdi = v7093;

    // 0x1807c1bbc: add rax, rcx
    rax = v7089;

    // 0x1807c1bbf: sub rdi, rcx
    rdi = v7095;

    // 0x1807c1bc2: sub rdx, rcx
    rdx = v7074;

    // 0x1807c1bc9: add rax, rdi
    rax = v7127;

    // 0x1807c1bcc: mov rcx, rdx
    rcx = v7119;

    // 0x1807c1bcf: sub rcx, rdi
    rcx = v7139;

    // 0x1807c1bd6: add rcx, rax
    rcx = v7131;

    // 0x1807c1bde: mov rax, qword ptr [rbp - 0xe8]
    rax = v4386;

    // 0x1807c1bf6: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4407;

    // 0x1807c1c00: mov rcx, rax
    rcx = v7184;

    // 0x1807c1c03: mov rax, qword ptr [rbp - 0xd8]
    rax = v4453;

    // 0x1807c1c14: or rax, rcx
    rax = v7201;

    // 0x1807c1c1b: or r15, rdx
    r15 = v7191;

    // 0x1807c1c21: imul r15, rsi
    r15 = t45;

    // 0x1807c1c25: add r15, rax
    r15 = t46;

    // 0x1807c1c28: mov r8, qword ptr [rbp - 0x120]
    r8 = v3083;

    // 0x1807c1c2f: sub r8, r15
    r8 = t47;

    // 0x1807c1c32: mov rcx, r8
    rcx = v7263;

    // 0x1807c1c35: imul rcx, r14
    rcx = v7271;

    // 0x1807c1c39: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4228;

    // 0x1807c1c40: sub r9, r15
    r9 = t48;

    // 0x1807c1c43: sub r9, rcx
    r9 = t49;

    // 0x1807c1c46: imul r9, qword ptr [rbp - 0xb8]
    r9 = v7287;

    // 0x1807c1c4e: mov r11, qword ptr [rbp - 0x60]
    r11 = v2939;

    // 0x1807c1c52: mov rdx, r11
    rdx = v7299;

    // 0x1807c1c55: sub rdx, r15
    rdx = t50;

    // 0x1807c1c58: add rdx, qword ptr [rbp - 0x100]
    rdx = t51;

    // 0x1807c1c5f: sub rdx, rcx
    rdx = t52;

    // 0x1807c1c62: sub rdx, r9
    rdx = t53;

    // 0x1807c1c6f: add rax, rdx
    rax = t54;

    // 0x1807c1c72: imul rax, qword ptr [rbp - 0xc0]
    rax = v7337;

    // 0x1807c1c84: mov r14, qword ptr [rbp - 0x48]
    r14 = v2805;

    // 0x1807c1c9c: sub rdx, r15
    rdx = t55;

    // 0x1807c1c9f: sub rdx, rcx
    rdx = t56;

    // 0x1807c1ca2: add rcx, r9
    rcx = t57;

    // 0x1807c1ca5: sub rdx, r9
    rdx = t58;

    // 0x1807c1ca8: sub r8, rcx
    r8 = t59;

    // 0x1807c1cab: add r15, rcx
    r15 = t60;

    // 0x1807c1cae: sub r8, rax
    r8 = t61;

    // 0x1807c1cb1: sub rdx, rax
    rdx = t62;

    // 0x1807c1cb4: add r15, rax
    r15 = t63;

    // 0x1807c1cb7: mov rax, r8
    rax = v7425;

    // 0x1807c1cbe: sub rdx, rax
    rdx = v7433;

    // 0x1807c1cc1: sub r8, rax
    r8 = v7425;

    // 0x1807c1cc4: add r15, rax
    r15 = v7441;

    // 0x1807c1ccb: mov r10, rbx
    r10 = v6956;

    // 0x1807c1cce: sub r8, rdx
    r8 = v7463;

    // 0x1807c1cd1: add r15, rdx
    r15 = v7471;

    // 0x1807c1cde: mov rcx, r14
    rcx = v7351;

    // 0x1807c1cef: mov r14, qword ptr [rbp - 0x80]
    r14 = v4930;

    // 0x1807c1cf6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4156;

    // 0x1807c1cfd: add r15, r8
    r15 = v7493;

    // 0x1807c1d08: sub rbx, r14
    rbx = v7542;

    // 0x1807c1d0f: mov r9, qword ptr [rbp - 0x128]
    r9 = v3122;

    // 0x1807c1d16: mov rsi, r11
    rsi = v7299;

    // 0x1807c1d19: sub r9, r11
    r9 = t64;

    // 0x1807c1d20: sub rsi, rdx
    rsi = v7582;

    // 0x1807c1d26: mov r11, qword ptr [rbp - 0x130]
    r11 = v3109;

    // 0x1807c1d2d: sub r11, rdx
    r11 = v7610;

    // 0x1807c1d3a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3841;

    // 0x1807c1d3e: imul rax, rdi
    rax = v7620;

    // 0x1807c1d4c: imul rcx, rdi
    rcx = v7628;

    // 0x1807c1d50: imul rdi, r11
    rdi = v7612;

    // 0x1807c1d54: sub rsi, rdi
    rsi = t65;

    // 0x1807c1d61: add r8, rsi
    r8 = t66;

    // 0x1807c1d64: mov r15, qword ptr [rbp - 0x38]
    r15 = v5479;

    // 0x1807c1d68: imul r8, r15
    r8 = v7648;

    // 0x1807c1d6c: sub r11, rdi
    r11 = t67;

    // 0x1807c1d6f: sub r11, r8
    r11 = t68;

    // 0x1807c1d72: mov rsi, r11
    rsi = v7670;

    // 0x1807c1d75: mov r11, qword ptr [rbp - 0x138]
    r11 = v3135;

    // 0x1807c1d7c: sub r11, rdx
    r11 = v7680;

    // 0x1807c1d7f: sub r11, rdi
    r11 = t69;

    // 0x1807c1d82: add rdi, r14
    rdi = v7634;

    // 0x1807c1d85: add rdi, rbx
    rdi = v7698;

    // 0x1807c1d88: mov rdx, rsi
    rdx = v7678;

    // 0x1807c1d8b: mov r14, qword ptr [rbp - 0x30]
    r14 = v5638;

    // 0x1807c1d93: sub r11, rdx
    r11 = v7690;

    // 0x1807c1d96: sub r11, r8
    r11 = t70;

    // 0x1807c1d99: add rdi, r8
    rdi = t71;

    // 0x1807c1d9c: sub rsi, rdx
    rsi = v7678;

    // 0x1807c1d9f: add rdi, rdx
    rdi = v7738;

    // 0x1807c1da6: sub rsi, r11
    rsi = v7746;

    // 0x1807c1da9: add rdi, r11
    rdi = v7754;

    // 0x1807c1dac: mov r8, qword ptr [rbp - 0x10]
    r8 = v6092;

    // 0x1807c1db4: add rdi, rsi
    rdi = v7774;

    // 0x1807c1dbf: mov rsi, r9
    rsi = v7584;

    // 0x1807c1dc2: sub rsi, qword ptr [rbp - 0x50]
    rsi = t72;

    // 0x1807c1dd0: add rdx, rsi
    rdx = t73;

    // 0x1807c1ddf: or rsi, r8
    rsi = v7838;

    // 0x1807c1de2: mov r9, r8
    r9 = v7782;

    // 0x1807c1de5: imul rsi, rdx
    rsi = v7819;

    // 0x1807c1de9: add rsi, qword ptr [rbp - 0x28]
    rsi = t74;

    // 0x1807c1df5: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5667;

    // 0x1807c1dfc: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5216;

    // 0x1807c1e1a: sub r13, rdx
    r13 = v7903;

    // 0x1807c1e31: add rdi, rdx
    rdi = v7929;

    // 0x1807c1e45: add rdx, rsi
    rdx = v7947;

    // 0x1807c1e64: imul rdx, r15
    rdx = v7988;

    // 0x1807c1e7c: sub rcx, rsi
    rcx = v8000;

    // 0x1807c1e90: sub rcx, rdi
    rcx = v8022;

    // 0x1807c1ea7: add rdx, rsi
    rdx = v8066;

    // 0x1807c1eaa: add rdx, rdi
    rdx = v8074;

    // 0x1807c1ead: add rdx, r8
    rdx = v8082;

    // 0x1807c1ec8: pop rbp
    rbp = v2057;

    // 0x1803b41a1: mov rsp, r12
    rsp = v6992;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6984;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7153;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7549;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7788;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7858;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180002790: mov rbx, r8
    rbx = v8148;

    // 0x180002793: mov rdi, rcx
    rdi = v8156;

    // 0x1800027a0: mov r8, rcx
    r8 = v8156;

    // 0x1800027a7: mov r13, r8
    r13 = v8332;

    // 0x1800027ae: mov rcx, r8
    rcx = v8332;

    // 0x1800027b8: xor r13, r8
    r13 = v8354;

    // 0x1800027bf: xor r13, rdi
    r13 = v8368;

    // 0x1800027de: xor r15, rax
    r15 = v8387;

    // 0x180002965: mov rdi, r9
    rdi = v8170;

    // 0x180002974: mov rcx, rdi
    rcx = v8405;

    // 0x180002977: mov r8, rbx
    r8 = v8324;

    // 0x180291f30: mov rax, rcx
    rax = v8427;

    // 0x180002987: pop rbx
    rbx = v8176;

    // 0x180002988: pop rbp
    rbp = v8198;

    // 0x180002989: pop rdi
    rdi = v8142;

    // 0x18000298a: pop rsi
    rsi = v8184;

    // 0x18000298b: pop r12
    r12 = v8178;

    // 0x18000298d: pop r13
    r13 = v8188;

    // 0x18000298f: pop r14
    r14 = v8168;

    // 0x180002991: pop r15
    r15 = v8164;

    // 0x180390143: pop rax
    rax = v8443;

    // 0x18039025e: pop rbx
    rbx = v8482;

    // 0x18039025f: pop rax
    rax = v8571;

    // 0x1803901b4: pop rax
    rax = v8698;

    // 0x1801b17a1: mov rax, qword ptr [r12]
    rax = v9125;

    // 0x180ea149c: mov rbp, rsp
    rbp = v9218;

    // 0x180ea14a6: mov r15, r12
    r15 = v9121;

    // 0x180ea14a9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v8859;

    // 0x180ea14b8: mov r12, qword ptr [r12 + 0x198]
    r12 = v9179;

    // 0x180ea1514: mov esi, esi
    rsi = t75;

    // 0x180ea1520: mov rdx, rsi
    rdx = v9351;

    // 0x180ea1523: xor rdx, rax
    rdx = t76;

    // 0x180ea1526: imul rdx, rax
    rdx = t77;

    // 0x180ea152a: mov rcx, rdx
    rcx = v9364;

    // 0x180ea152d: shr rcx, 0x3c
    rcx = t78;

    // 0x180ea1531: mov rdi, rdx
    rdi = v9364;

    // 0x180ea1534: shr rdi, 0x20
    rdi = t79;

    // 0x180ea1538: shr rdi, cl
    rdi = t80;

    // 0x180ea153b: xor rdi, rdx
    rdi = t81;

    // 0x180ea153e: imul rdi, rax
    rdi = t82;

    // 0x180ea154c: mov rdx, rsi
    rdx = v9351;

    // 0x180ea154f: xor rdx, rax
    rdx = t83;

    // 0x180ea1552: imul rdx, rax
    rdx = t84;

    // 0x180ea1556: mov rcx, rdx
    rcx = v9415;

    // 0x180ea1559: shr rcx, 0x3c
    rcx = t85;

    // 0x180ea155d: mov r9, rdx
    r9 = v9415;

    // 0x180ea1560: shr r9, 0x20
    r9 = t86;

    // 0x180ea1564: mov r13, qword ptr [r15 + 0xc0]
    r13 = v8846;

    // 0x180ea156b: shr r9, cl
    r9 = t87;

    // 0x180ea156e: xor r9, rdx
    r9 = t88;

    // 0x180ea157e: imul r9, rax
    r9 = t89;

    // 0x180ea159d: xor rdi, r9
    rdi = t90;

    // 0x180ea15af: sete bl
    rbx = t91;

    // 0x180ea15c2: mov r8, rsi
    r8 = v9351;

    // 0x180ea15c9: xor r8, rdi
    r8 = t92;

    // 0x180ea15cc: imul r8, rdi
    r8 = t93;

    // 0x180ea15d0: mov rcx, r8
    rcx = v9552;

    // 0x180ea15d3: shr rcx, 0x3c
    rcx = t94;

    // 0x180ea15d7: mov r10, r8
    r10 = v9552;

    // 0x180ea15da: shr r10, 0x20
    r10 = t95;

    // 0x180ea15de: shr r10, cl
    r10 = t96;

    // 0x180ea15e1: xor r10, r8
    r10 = t97;

    // 0x180ea15e4: imul r10, rdi
    r10 = t98;

    // 0x180ea15e8: xor r10, r9
    r10 = t99;

    // 0x180ea15fe: sete dil
    rdi = t100;

    // 0x180ea1602: mov r11, rdi
    r11 = v9627;

    // 0x180ea1616: xor rsi, rdi
    rsi = t101;

    // 0x180ea1619: imul rsi, rdi
    rsi = t102;

    // 0x180ea161d: mov rcx, rsi
    rcx = v9651;

    // 0x180ea1620: shr rcx, 0x3c
    rcx = t103;

    // 0x180ea1624: mov r10, rsi
    r10 = v9651;

    // 0x180ea1627: shr r10, 0x20
    r10 = t104;

    // 0x180ea162b: shr r10, cl
    r10 = t105;

    // 0x180ea162e: xor r10, rsi
    r10 = t106;

    // 0x180ea1631: imul r10, rdi
    r10 = t107;

    // 0x180ea1635: and r11d, ebx
    r11 = t108;

    // 0x180ea1638: xor r10, r9
    r10 = t109;

    // 0x180ea164d: sete cl
    rcx = t110;

    // 0x180ea1656: and r11d, ecx
    r11 = t111;

    // 0x180ea1659: mov r9, qword ptr [rbp - 0x20]
    r9 = v9468;

    // 0x180ea1661: imul rdi, r11
    rdi = t112;

    // 0x180ea166c: mov rsi, r13
    rsi = v9437;

    // 0x180ea1675: sub rax, rdi
    rax = t113;

    // 0x180ea167b: add rdx, rdi
    rdx = t114;

    // 0x180ea167e: mov r8, qword ptr [rbp - 0x70]
    r8 = v9318;

    // 0x180ea1682: or r8, r14
    r8 = v9787;

    // 0x180ea1685: imul rax, r8
    rax = v9763;

    // 0x180ea1689: add rdx, rax
    rdx = t115;

    // 0x180ea16b5: mov rdi, qword ptr [r15 + 0x120]
    rdi = v8491;

    // 0x180ea16bc: xor r10, rdi
    r10 = t116;

    // 0x180ea16bf: mov rax, qword ptr [r15]
    rax = v9158;

    // 0x180ea16c9: mov rax, qword ptr [r15 + 8]
    rax = v8488;

    // 0x180ea16d1: mov rax, qword ptr [r15 + 0x38]
    rax = v8429;

    // 0x180ea16d9: mov rax, qword ptr [r15 + 0x50]
    rax = v8682;

    // 0x180ea16e4: mov rax, qword ptr [r15 + 0x78]
    rax = v8427;

    // 0x180ea16ec: mov rax, qword ptr [r15 + 0x80]
    rax = v8158;

    // 0x180ea16f7: mov rax, qword ptr [r15 + 0xa0]
    rax = v8503;

    // 0x180ea1702: mov rax, qword ptr [r15 + 0xb8]
    rax = v8500;

    // 0x180ea170d: mov rax, qword ptr [r15 + 0xf0]
    rax = v8695;

    // 0x180ea171b: mov rax, qword ptr [r15 + 0xf8]
    rax = v8494;

    // 0x180ea1722: mov rbx, qword ptr [r15 + 0x138]
    rbx = v8497;

    // 0x180ea1749: mov rbx, qword ptr [r15 + 0x178]
    rbx = v8485;

    // 0x180ea177f: mov r13, r9
    r13 = v9735;

    // 0x180ea1786: imul rbx, r11
    rbx = t117;

    // 0x180ea178d: sub r10, rbx
    r10 = t118;

    // 0x180ea1793: add rdx, rbx
    rdx = t119;

    // 0x180ea1796: imul r10, r8
    r10 = v10068;

    // 0x180ea179a: add rdx, r10
    rdx = t120;

    // 0x180ea17b7: xor rbx, rdi
    rbx = t121;

    // 0x180ea17e6: imul rbx, r11
    rbx = t122;

    // 0x180ea17ed: sub r10, rbx
    r10 = t123;

    // 0x180ea17f3: add rdx, rbx
    rdx = t124;

    // 0x180ea17f6: imul r10, r8
    r10 = v10176;

    // 0x180ea17fa: add rdx, r10
    rdx = t125;

    // 0x180ea1817: xor rbx, rdi
    rbx = t126;

    // 0x180ea1849: imul rbx, r11
    rbx = t127;

    // 0x180ea184d: sub r10, rbx
    r10 = t128;

    // 0x180ea1850: imul r10, r8
    r10 = v10284;

    // 0x180ea185e: add rdx, rbx
    rdx = t129;

    // 0x180ea1861: add rdx, r10
    rdx = t130;

    // 0x180ea187e: xor r8, rdi
    r8 = t131;

    // 0x180ea189c: mov rcx, r9
    rcx = v9735;

    // 0x180ea18af: mov r8, rsi
    r8 = v9745;

    // 0x180ea18cc: imul r10, r11
    r10 = t132;

    // 0x180ea18d0: add rcx, r10
    rcx = t133;

    // 0x180ea18d3: mov r9, qword ptr [rbp - 0xa8]
    r9 = v9288;

    // 0x180ea18ee: sub rdx, rcx
    rdx = v10456;

    // 0x180ea1932: xor rdx, rdi
    rdx = t134;

    // 0x180ea1935: and rbx, rdx
    rbx = t135;

    // 0x180ea1938: mov r15, qword ptr [rbp - 0x30]
    r15 = v9927;

    // 0x180ea193c: sub r15, rbx
    r15 = t136;

    // 0x180ea1943: add r15, rbx
    r15 = v10527;

    // 0x180ea1946: add rcx, rsi
    rcx = v10401;

    // 0x180ea195e: mov r10, r13
    r10 = v10052;

    // 0x180ea1981: imul rbx, r11
    rbx = t137;

    // 0x180ea1985: add r10, rbx
    r10 = t138;

    // 0x180ea199c: sub rcx, r10
    rcx = v10651;

    // 0x180ea19b5: shr rdx, cl
    rdx = t139;

    // 0x180ea19b8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9940;

    // 0x180ea19bc: sub rcx, rdx
    rcx = t140;

    // 0x180ea19c3: add rcx, rdx
    rcx = v10694;

    // 0x180ea19c6: add r10, rsi
    r10 = v10401;

    // 0x180ea19de: mov rcx, r13
    rcx = v10052;

    // 0x180ea1a01: imul r10, r11
    r10 = t141;

    // 0x180ea1a05: add rcx, r10
    rcx = t142;

    // 0x180ea1a0c: mov r15, r9
    r15 = v10441;

    // 0x180ea1a1f: sub rdx, rcx
    rdx = v10820;

    // 0x180ea1a49: xor rbx, rdi
    rbx = t143;

    // 0x180ea1a4c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9968;

    // 0x180ea1a50: sub rdx, rbx
    rdx = t144;

    // 0x180ea1a57: add rdx, rbx
    rdx = v10865;

    // 0x180ea1a5a: add rcx, rsi
    rcx = v10401;

    // 0x180ea1a72: mov rcx, r13
    rcx = v10052;

    // 0x180ea1a95: imul r10, r11
    r10 = t145;

    // 0x180ea1a99: add rcx, r10
    rcx = t146;

    // 0x180ea1ab0: sub rdx, rcx
    rdx = v10989;

    // 0x180ea1ada: xor rbx, rdi
    rbx = t147;

    // 0x180ea1add: sub rax, rbx
    rax = t148;

    // 0x180ea1ae4: add rax, rbx
    rax = v11034;

    // 0x180ea1ae7: add rcx, rsi
    rcx = v10401;

    // 0x180ea1aff: mov rax, r13
    rax = v10052;

    // 0x180ea1b22: imul rdx, r11
    rdx = t149;

    // 0x180ea1b26: add rax, rdx
    rax = t150;

    // 0x180ea1b3d: sub rcx, rax
    rcx = v11156;

    // 0x180ea1b67: xor r10, rdi
    r10 = t151;

    // 0x180ea1b6a: mov rcx, rdi
    rcx = v9840;

    // 0x180ea1b6d: sub rcx, r10
    rcx = t152;

    // 0x180ea1b74: add rcx, r10
    rcx = v11201;

    // 0x180ea1b77: add rax, rsi
    rax = v10401;

    // 0x180ea1b8f: mov rax, r13
    rax = v10052;

    // 0x180ea1bb2: imul rdx, r11
    rdx = t153;

    // 0x180ea1bb6: add rax, rdx
    rax = t154;

    // 0x180ea1bcd: sub rcx, rax
    rcx = v11325;

    // 0x180ea1bf7: xor r10, rdi
    r10 = t155;

    // 0x180ea1bfa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9862;

    // 0x180ea1bfe: sub rcx, r10
    rcx = t156;

    // 0x180ea1c05: add rcx, r10
    rcx = v11370;

    // 0x180ea1c08: add rax, rsi
    rax = v10401;

    // 0x180ea1c20: mov rax, r13
    rax = v10052;

    // 0x180ea1c43: imul rdx, r11
    rdx = t157;

    // 0x180ea1c47: add rax, rdx
    rax = t158;

    // 0x180ea1c5e: sub rcx, rax
    rcx = v11494;

    // 0x180ea1c88: mov ecx, edi
    rcx = t159;

    // 0x180ea1c91: xor rcx, r10
    rcx = t160;

    // 0x180ea1c94: mov r10, qword ptr [rbp - 0xd0]
    r10 = v10007;

    // 0x180ea1c9b: sub r10, rcx
    r10 = t161;

    // 0x180ea1ca2: add r10, rcx
    r10 = v11553;

    // 0x180ea1ca5: add rax, rsi
    rax = v10401;

    // 0x180ea1cbd: mov rax, r13
    rax = v10052;

    // 0x180ea1ce0: imul rdx, r11
    rdx = t162;

    // 0x180ea1ce4: add rax, rdx
    rax = t163;

    // 0x180ea1d15: sub r10, rax
    r10 = v11696;

    // 0x180ea1d21: xor rdx, rdi
    rdx = t164;

    // 0x180ea1d24: shr rdx, cl
    rdx = t165;

    // 0x180ea1d34: mov r10, qword ptr [rbp - 0x88]
    r10 = v9953;

    // 0x180ea1d3b: sub r10, rdx
    r10 = t166;

    // 0x180ea1d42: add r10, rdx
    r10 = v11736;

    // 0x180ea1d45: add rax, rsi
    rax = v10401;

    // 0x180ea1d75: mov r9, rsi
    r9 = v10401;

    // 0x180ea1d85: mov rax, r13
    rax = v10052;

    // 0x180ea1da8: imul rdx, r11
    rdx = t167;

    // 0x180ea1dac: mov rdi, r11
    rdi = v9728;

    // 0x180ea1db3: add rax, rdx
    rax = t168;

    // 0x180ea1dc3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9927;

    // 0x180ea1dc7: sub rcx, rsi
    rcx = t169;

    // 0x180ea1dd4: add rdx, rcx
    rdx = t170;

    // 0x180ea1dec: mov rbx, r10
    rbx = v11957;

    // 0x180ea1def: sub rcx, rax
    rcx = v11964;

    // 0x180ea1df2: add rax, r9
    rax = v11848;

    // 0x180ea1e02: mov r11, r14
    r11 = v9348;

    // 0x180ea1e0d: add rdx, rsi
    rdx = v11931;

    // 0x180ea1e4e: imul rdx, rdi
    rdx = t171;

    // 0x180ea1e52: add rax, rdx
    rax = t172;

    // 0x180ea1e55: mov r9, qword ptr [rbp - 0xb8]
    r9 = v9745;

    // 0x180ea1e6c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9888;

    // 0x180ea1e76: mov r14, rsi
    r14 = v12091;

    // 0x180ea1e83: mov rdi, r15
    rdi = v10809;

    // 0x180ea1e8a: sub rdx, rax
    rdx = v12131;

    // 0x180ea1ea7: mov r15, qword ptr [rbp - 0x28]
    r15 = v9862;

    // 0x180ea1eab: mov rsi, r15
    rsi = v12172;

    // 0x180ea1eae: sub rsi, rdx
    rsi = t173;

    // 0x180ea1ebb: add r10, rsi
    r10 = t174;

    // 0x180ea1ec2: mov rsi, rbx
    rsi = v11966;

    // 0x180ea1ed2: sub rsi, r10
    rsi = v12219;

    // 0x180ea1ee2: add r10, rdx
    r10 = v12165;

    // 0x180ea1ef6: add rdx, rbx
    rdx = v12263;

    // 0x180ea1efd: mov rbx, r11
    rbx = v11994;

    // 0x180ea1f14: add rax, rsi
    rax = v12283;

    // 0x180ea1f1b: lea eax, [r15 + 8]
    rax = t175;

    // 0x180ea1f24: and eax, ecx
    rax = t176;

    // 0x180ea1f26: mov rcx, r15
    rcx = v12172;

    // 0x180ea1f29: mov r11, r15
    r11 = v12172;

    // 0x180ea1f2c: shr rcx, 0x17
    rcx = t177;

    // 0x180ea1f35: setb dl
    rdx = t178;

    // 0x180ea1f38: add ecx, edx
    rcx = t179;

    // 0x180ea1f3a: mov rsi, rcx
    rsi = v12363;

    // 0x180ea1f3d: shl rsi, 0x17
    rsi = t180;

    // 0x180ea1f41: or rax, rsi
    rax = t181;

    // 0x180ea1f44: mov rsi, r15
    rsi = v12172;

    // 0x180ea1f47: shr rsi, 0x2e
    rsi = t182;

    // 0x180ea1f54: sete r10b
    r10 = t183;

    // 0x180ea1f58: and r10d, edx
    r10 = t184;

    // 0x180ea1f5b: add r10d, esi
    r10 = t185;

    // 0x180ea1f5e: shl r10, 0x2e
    r10 = t186;

    // 0x180ea1f6c: and rax, r9
    rax = t187;

    // 0x180ea1f6f: or rax, r10
    rax = t188;

    // 0x180ea1f79: mov rcx, r13
    rcx = v12452;

    // 0x180ea1f7c: sub rcx, rax
    rcx = t189;

    // 0x180ea1f83: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9875;

    // 0x180ea1f87: mov rdx, rsi
    rdx = v12468;

    // 0x180ea1f8a: sub rdx, rax
    rdx = t190;

    // 0x180ea1f8d: add rax, rcx
    rax = v12445;

    // 0x180ea1f90: sub rdx, rcx
    rdx = v12472;

    // 0x180ea1fbc: mov r15, rbx
    r15 = v12279;

    // 0x180ea1fd9: mov rdx, r10
    rdx = v12500;

    // 0x180ea1ff5: or r14, rdx
    r14 = v12559;

    // 0x180ea1ffb: mov rdx, r10
    rdx = v12500;

    // 0x180ea2004: mov rcx, rsi
    rcx = v12468;

    // 0x180ea2015: or r14, rdx
    r14 = v12679;

    // 0x180ea2018: mov rax, r13
    rax = v12452;

    // 0x180ea2026: mov r13, rax
    r13 = v12714;

    // 0x180ea2037: mov rdx, rcx
    rdx = v12651;

    // 0x180ea203a: mov rax, rcx
    rax = v12651;

    // 0x180ea203d: and rax, rsi
    rax = t191;

    // 0x180ea2040: add rcx, 8
    rcx = t192;

    // 0x180ea2044: and rcx, rsi
    rcx = t193;

    // 0x180ea2047: shr rdx, 0x23
    rdx = t194;

    // 0x180ea204e: adc edx, 0
    rdx = t195;

    // 0x180ea2051: shl rdx, 0x23
    rdx = t196;

    // 0x180ea2055: or rdx, rcx
    rdx = t197;

    // 0x180ea2058: mov rsi, rdx
    rsi = v12790;

    // 0x180ea2065: mov r8, r11
    r8 = v12336;

    // 0x180ea2068: xor r8, rax
    r8 = t198;

    // 0x180ea206b: imul r8, rax
    r8 = t199;

    // 0x180ea206f: mov rcx, r8
    rcx = v12810;

    // 0x180ea2072: shr rcx, 0x3c
    rcx = t200;

    // 0x180ea2076: mov r9, r8
    r9 = v12810;

    // 0x180ea2079: shr r9, 0x20
    r9 = t201;

    // 0x180ea207d: shr r9, cl
    r9 = t202;

    // 0x180ea208a: mov rbx, r11
    rbx = v12336;

    // 0x180ea208d: xor rbx, r10
    rbx = t203;

    // 0x180ea2090: imul rbx, r10
    rbx = t204;

    // 0x180ea2094: mov rcx, rbx
    rcx = v12850;

    // 0x180ea2097: shr rcx, 0x3c
    rcx = t205;

    // 0x180ea209b: mov rdx, rbx
    rdx = v12850;

    // 0x180ea209e: shr rdx, 0x20
    rdx = t206;

    // 0x180ea20a2: shr rdx, cl
    rdx = t207;

    // 0x180ea20a5: xor r9, r8
    r9 = t208;

    // 0x180ea20a8: imul r9, rax
    r9 = t209;

    // 0x180ea20ac: xor rdx, rbx
    rdx = t210;

    // 0x180ea20af: imul rdx, r10
    rdx = t211;

    // 0x180ea20bd: mov r10, r11
    r10 = v12336;

    // 0x180ea20c0: xor r10, r8
    r10 = t212;

    // 0x180ea20c3: imul r10, r8
    r10 = t213;

    // 0x180ea20c7: mov rcx, r10
    rcx = v12912;

    // 0x180ea20ca: shr rcx, 0x3c
    rcx = t214;

    // 0x180ea20ce: mov rax, r10
    rax = v12912;

    // 0x180ea20d1: shr rax, 0x20
    rax = t215;

    // 0x180ea20d5: shr rax, cl
    rax = t216;

    // 0x180ea20d8: xor rax, r10
    rax = t217;

    // 0x180ea20db: imul rax, r8
    rax = t218;

    // 0x180ea20df: xor rax, rdx
    rax = t219;

    // 0x180ea20ec: mov r10, r11
    r10 = v12336;

    // 0x180ea20ef: xor r10, r8
    r10 = t220;

    // 0x180ea20f2: imul r10, r8
    r10 = t221;

    // 0x180ea20f6: mov rcx, r10
    rcx = v12970;

    // 0x180ea20f9: shr rcx, 0x3c
    rcx = t222;

    // 0x180ea20fd: mov rbx, r10
    rbx = v12970;

    // 0x180ea2100: shr rbx, 0x20
    rbx = t223;

    // 0x180ea2104: shr rbx, cl
    rbx = t224;

    // 0x180ea2111: xor rcx, rax
    rcx = t225;

    // 0x180ea2114: xor rbx, r10
    rbx = t226;

    // 0x180ea2117: imul rbx, r8
    rbx = t227;

    // 0x180ea211b: xor rbx, rdx
    rbx = t228;

    // 0x180ea2128: xor r8, rbx
    r8 = t229;

    // 0x180ea212b: sub rsi, r14
    rsi = t230;

    // 0x180ea212e: sub rsi, r13
    rsi = v13035;

    // 0x180ea2139: xor r9, rdx
    r9 = t231;

    // 0x180ea214d: add rsi, r9
    rsi = t232;

    // 0x180ea2152: or r8, rcx
    r8 = t233;

    // 0x180ea2155: sete bl
    rbx = t234;

    // 0x180ea2162: mov r10, r11
    r10 = v12336;

    // 0x180ea2165: xor r10, r8
    r10 = t235;

    // 0x180ea2168: imul r10, r8
    r10 = t236;

    // 0x180ea216c: mov rcx, r10
    rcx = v13121;

    // 0x180ea216f: shr rcx, 0x3c
    rcx = t237;

    // 0x180ea2173: mov r15, r10
    r15 = v13121;

    // 0x180ea2176: shr r15, 0x20
    r15 = t238;

    // 0x180ea217a: shr r15, cl
    r15 = t239;

    // 0x180ea217d: xor r15, r10
    r15 = t240;

    // 0x180ea2180: imul r15, r8
    r15 = t241;

    // 0x180ea2184: xor r15, rdx
    r15 = t242;

    // 0x180ea2199: sete cl
    rcx = t243;

    // 0x180ea219c: and ecx, ebx
    rcx = t244;

    // 0x180ea219e: mov rax, rcx
    rax = v13183;

    // 0x180ea21b2: mov r13, qword ptr [rbp - 0xc8]
    r13 = v9242;

    // 0x180ea21b9: mov r8, r13
    r8 = v13205;

    // 0x180ea21bc: xor r8, rdx
    r8 = t245;

    // 0x180ea21bf: imul r8, rdx
    r8 = t246;

    // 0x180ea21c3: mov rcx, r8
    rcx = v13216;

    // 0x180ea21c6: shr rcx, 0x3c
    rcx = t247;

    // 0x180ea21ca: mov r10, r8
    r10 = v13216;

    // 0x180ea21cd: shr r10, 0x20
    r10 = t248;

    // 0x180ea21d1: shr r10, cl
    r10 = t249;

    // 0x180ea21d4: xor r10, r8
    r10 = t250;

    // 0x180ea21e1: mov r15, r13
    r15 = v13205;

    // 0x180ea21e4: xor r15, rbx
    r15 = t251;

    // 0x180ea21e7: imul r15, rbx
    r15 = t252;

    // 0x180ea21eb: mov rcx, r15
    rcx = v13263;

    // 0x180ea21ee: shr rcx, 0x3c
    rcx = t253;

    // 0x180ea21f2: mov r8, r15
    r8 = v13263;

    // 0x180ea21f5: shr r8, 0x20
    r8 = t254;

    // 0x180ea21f9: shr r8, cl
    r8 = t255;

    // 0x180ea21fc: imul r10, rdx
    r10 = t256;

    // 0x180ea2200: xor r8, r15
    r8 = t257;

    // 0x180ea2203: imul r8, rbx
    r8 = t258;

    // 0x180ea2207: imul rsi, rax
    rsi = t259;

    // 0x180ea220b: mov r9, r12
    r9 = v9255;

    // 0x180ea2233: sub rdx, rsi
    rdx = t260;

    // 0x180ea223a: xor r10, r8
    r10 = t261;

    // 0x180ea224c: sete bl
    rbx = t262;

    // 0x180ea2259: mov r15, r13
    r15 = v13205;

    // 0x180ea225c: mov rax, r13
    rax = v13205;

    // 0x180ea225f: xor r15, r10
    r15 = t263;

    // 0x180ea2262: imul r15, r10
    r15 = t264;

    // 0x180ea2266: mov rcx, r15
    rcx = v13410;

    // 0x180ea2269: shr rcx, 0x3c
    rcx = t265;

    // 0x180ea226d: mov r12, r15
    r12 = v13410;

    // 0x180ea2270: shr r12, 0x20
    r12 = t266;

    // 0x180ea2274: shr r12, cl
    r12 = t267;

    // 0x180ea2277: xor r12, r15
    r12 = t268;

    // 0x180ea227a: imul r12, r10
    r12 = t269;

    // 0x180ea227e: xor r12, r8
    r12 = t270;

    // 0x180ea2291: sete r10b
    r10 = t271;

    // 0x180ea229f: mov r12, r13
    r12 = v13205;

    // 0x180ea22a2: xor r12, r15
    r12 = t272;

    // 0x180ea22a5: imul r12, r15
    r12 = t273;

    // 0x180ea22a9: mov rcx, r12
    rcx = v13487;

    // 0x180ea22ac: shr rcx, 0x3c
    rcx = t274;

    // 0x180ea22b0: mov r13, r12
    r13 = v13487;

    // 0x180ea22b3: shr r13, 0x20
    r13 = t275;

    // 0x180ea22b7: shr r13, cl
    r13 = t276;

    // 0x180ea22ba: xor r13, r12
    r13 = t277;

    // 0x180ea22bd: imul r13, r15
    r13 = t278;

    // 0x180ea22c1: xor r13, r8
    r13 = t279;

    // 0x180ea22d4: sete r14b
    r14 = t280;

    // 0x180ea22e2: xor rax, r15
    rax = t281;

    // 0x180ea22e5: imul rax, r15
    rax = t282;

    // 0x180ea22e9: mov rcx, rax
    rcx = v13562;

    // 0x180ea22ec: shr rcx, 0x3c
    rcx = t283;

    // 0x180ea22f0: mov r13, rax
    r13 = v13562;

    // 0x180ea22f3: shr r13, 0x20
    r13 = t284;

    // 0x180ea22f7: shr r13, cl
    r13 = t285;

    // 0x180ea22fa: xor r13, rax
    r13 = t286;

    // 0x180ea22fd: imul r13, r15
    r13 = t287;

    // 0x180ea2301: xor r13, r8
    r13 = t288;

    // 0x180ea230b: add rdx, rsi
    rdx = v13307;

    // 0x180ea230e: mov rax, r13
    rax = v13602;

    // 0x180ea2311: sub rax, rdx
    rax = t289;

    // 0x180ea231e: add r8, rax
    r8 = t290;

    // 0x180ea2321: and r14d, r10d
    r14 = t291;

    // 0x180ea2324: mov r10, rdi
    r10 = v12139;

    // 0x180ea233b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9351;

    // 0x180ea233f: xor rdi, rax
    rdi = t292;

    // 0x180ea2342: imul rdi, rax
    rdi = t293;

    // 0x180ea2346: mov rcx, rdi
    rcx = v13694;

    // 0x180ea2349: shr rcx, 0x3c
    rcx = t294;

    // 0x180ea234d: mov rsi, rdi
    rsi = v13694;

    // 0x180ea2350: shr rsi, 0x20
    rsi = t295;

    // 0x180ea2354: shr rsi, cl
    rsi = t296;

    // 0x180ea2357: xor rsi, rdi
    rsi = t297;

    // 0x180ea235a: imul rsi, rax
    rsi = t298;

    // 0x180ea235e: xor rsi, qword ptr [rbp - 0x58]
    rsi = t299;

    // 0x180ea236d: add r8, rdx
    r8 = v13620;

    // 0x180ea2370: mov rcx, rsi
    rcx = v13734;

    // 0x180ea2373: sub rcx, r8
    rcx = t300;

    // 0x180ea2380: add rax, rcx
    rax = t301;

    // 0x180ea2383: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9728;

    // 0x180ea2392: add rax, r8
    rax = v13756;

    // 0x180ea239f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9901;

    // 0x180ea23a3: mov rbx, rdi
    rbx = v13818;

    // 0x180ea23a6: xor rbx, r10
    rbx = t302;

    // 0x180ea23a9: imul rbx, r10
    rbx = t303;

    // 0x180ea23ad: mov rcx, rbx
    rcx = v13829;

    // 0x180ea23b0: shr rcx, 0x3c
    rcx = t304;

    // 0x180ea23b4: mov rdx, rbx
    rdx = v13829;

    // 0x180ea23b7: shr rdx, 0x20
    rdx = t305;

    // 0x180ea23bb: shr rdx, cl
    rdx = t306;

    // 0x180ea23c8: mov r12, rdi
    r12 = v13818;

    // 0x180ea23cb: xor r12, r15
    r12 = t307;

    // 0x180ea23ce: imul r12, r15
    r12 = t308;

    // 0x180ea23d2: mov rcx, r12
    rcx = v13869;

    // 0x180ea23d5: shr rcx, 0x3c
    rcx = t309;

    // 0x180ea23d9: mov r8, r12
    r8 = v13869;

    // 0x180ea23dc: shr r8, 0x20
    r8 = t310;

    // 0x180ea23e0: shr r8, cl
    r8 = t311;

    // 0x180ea23e3: xor rdx, rbx
    rdx = t312;

    // 0x180ea23e6: imul rdx, r10
    rdx = t313;

    // 0x180ea23ea: xor r8, r12
    r8 = t314;

    // 0x180ea23ed: imul r8, r15
    r8 = t315;

    // 0x180ea23f1: xor rdx, r8
    rdx = t316;

    // 0x180ea23fe: xor rcx, rdx
    rcx = t317;

    // 0x180ea2401: mov rsi, rcx
    rsi = v13929;

    // 0x180ea2415: mov r11, rdi
    r11 = v13818;

    // 0x180ea2418: mov r10, rdi
    r10 = v13818;

    // 0x180ea241b: xor r10, rdx
    r10 = t318;

    // 0x180ea241e: imul r10, rdx
    r10 = t319;

    // 0x180ea2422: mov rcx, r10
    rcx = v13962;

    // 0x180ea2425: shr rcx, 0x3c
    rcx = t320;

    // 0x180ea2429: mov rbx, r10
    rbx = v13962;

    // 0x180ea242c: shr rbx, 0x20
    rbx = t321;

    // 0x180ea2430: shr rbx, cl
    rbx = t322;

    // 0x180ea2433: xor rbx, r10
    rbx = t323;

    // 0x180ea2436: imul rbx, rdx
    rbx = t324;

    // 0x180ea243a: xor rbx, r8
    rbx = t325;

    // 0x180ea2447: xor rcx, rbx
    rcx = t326;

    // 0x180ea244a: mov rdi, rcx
    rdi = v14011;

    // 0x180ea245e: mov r10, r11
    r10 = v13951;

    // 0x180ea2461: mov r15, r11
    r15 = v13951;

    // 0x180ea2464: xor r10, rdx
    r10 = t327;

    // 0x180ea2467: imul r10, rdx
    r10 = t328;

    // 0x180ea246b: mov rcx, r10
    rcx = v14044;

    // 0x180ea246e: shr rcx, 0x3c
    rcx = t329;

    // 0x180ea2472: mov rbx, r10
    rbx = v14044;

    // 0x180ea2475: shr rbx, 0x20
    rbx = t330;

    // 0x180ea2479: shr rbx, cl
    rbx = t331;

    // 0x180ea247c: xor rbx, r10
    rbx = t332;

    // 0x180ea247f: imul rbx, rdx
    rbx = t333;

    // 0x180ea2483: xor rbx, r8
    rbx = t334;

    // 0x180ea2490: xor rcx, rbx
    rcx = t335;

    // 0x180ea2493: mov rdx, rcx
    rdx = v14093;

    // 0x180ea249d: mov r14, qword ptr [rbp - 0x90]
    r14 = v12279;

    // 0x180ea24b4: sub rbx, rax
    rbx = t336;

    // 0x180ea24be: mov r13, rcx
    r13 = v14134;

    // 0x180ea24c5: mov rcx, rdi
    rcx = v14018;

    // 0x180ea24c8: or rcx, rsi
    rcx = t337;

    // 0x180ea24cd: or rcx, rdx
    rcx = t338;

    // 0x180ea24d0: sete dil
    rdi = t339;

    // 0x180ea24de: xor r15, r10
    r15 = t340;

    // 0x180ea24e1: imul r15, r10
    r15 = t341;

    // 0x180ea24e5: mov rcx, r15
    rcx = v14187;

    // 0x180ea24e8: shr rcx, 0x3c
    rcx = t342;

    // 0x180ea24ec: mov r12, r15
    r12 = v14187;

    // 0x180ea24ef: shr r12, 0x20
    r12 = t343;

    // 0x180ea24f3: shr r12, cl
    r12 = t344;

    // 0x180ea24f6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12686;

    // 0x180ea24fa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12714;

    // 0x180ea24fe: add rcx, rdx
    rcx = v14216;

    // 0x180ea2501: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13051;

    // 0x180ea2509: xor r12, r15
    r12 = t345;

    // 0x180ea250c: imul r12, r10
    r12 = t346;

    // 0x180ea2510: xor r12, r8
    r12 = t347;

    // 0x180ea2513: add rbx, rax
    rbx = v13808;

    // 0x180ea2516: sub r12, rbx
    r12 = t348;

    // 0x180ea2523: add rsi, r12
    rsi = t349;

    // 0x180ea252d: mov r12, rdi
    r12 = v14276;

    // 0x180ea2534: mov r10, rcx
    r10 = v14230;

    // 0x180ea254b: mov rax, qword ptr [rbp - 0x18]
    rax = v12500;

    // 0x180ea254f: mov rdi, rax
    rdi = v14330;

    // 0x180ea2552: sub rdi, r10
    rdi = v14332;

    // 0x180ea2559: mov r8, r10
    r8 = v14300;

    // 0x180ea2577: or rax, rdi
    rax = v14358;

    // 0x180ea2584: mov r10, rax
    r10 = v14412;

    // 0x180ea2587: xor r10, r8
    r10 = v14419;

    // 0x180ea258e: mov rcx, r10
    rcx = v14430;

    // 0x180ea2595: mov rdi, r10
    rdi = v14430;

    // 0x180ea25b0: mov r11, rax
    r11 = v14412;

    // 0x180ea25b3: xor r11, r10
    r11 = v14470;

    // 0x180ea25ba: mov rcx, r11
    rcx = v14481;

    // 0x180ea25c1: mov r8, r11
    r8 = v14481;

    // 0x180ea25df: mov r11, rax
    r11 = v14412;

    // 0x180ea25e2: xor r11, r10
    r11 = v14528;

    // 0x180ea25e9: mov rcx, r11
    rcx = v14539;

    // 0x180ea25f0: mov r15, r11
    r15 = v14539;

    // 0x180ea261e: or r8, rcx
    r8 = v14570;

    // 0x180ea262f: mov r11, rax
    r11 = v14412;

    // 0x180ea2632: xor r11, r10
    r11 = v14613;

    // 0x180ea2639: mov rcx, r11
    rcx = v14624;

    // 0x180ea2640: mov r15, r11
    r15 = v14624;

    // 0x180ea2675: mov r11, rax
    r11 = v14412;

    // 0x180ea2678: xor r11, r10
    r11 = v14697;

    // 0x180ea267f: mov rcx, r11
    rcx = v14708;

    // 0x180ea2686: mov r15, r11
    r15 = v14708;

    // 0x180ea26a8: add rsi, rbx
    rsi = v14250;

    // 0x180ea26ab: mov rcx, r15
    rcx = v14757;

    // 0x180ea26ae: sub rcx, rsi
    rcx = t350;

    // 0x180ea26bb: add rdi, rcx
    rdi = t351;

    // 0x180ea26be: add rsi, qword ptr [rbp - 0xe0]
    rsi = t352;

    // 0x180ea26cf: add rcx, rsi
    rcx = t353;

    // 0x180ea26d6: add rcx, rdi
    rcx = v14813;

    // 0x180ea26dd: mov rbx, qword ptr [rbp - 0x78]
    rbx = v9901;

    // 0x180ea26e1: mov rdx, rbx
    rdx = v14844;

    // 0x180ea26e4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9862;

    // 0x180ea26e8: sub rdx, rcx
    rdx = t354;

    // 0x180ea26eb: mov r9, r12
    r9 = v14287;

    // 0x180ea26ee: or r9, r13
    r9 = v14140;

    // 0x180ea26f1: mov rsi, r14
    rsi = v14739;

    // 0x180ea26f4: mov r12, r14
    r12 = v14739;

    // 0x180ea26f7: or rsi, r9
    rsi = v14860;

    // 0x180ea2702: add rdx, rcx
    rdx = v14848;

    // 0x180ea2709: mov r13, qword ptr [rbp - 0x68]
    r13 = v9914;

    // 0x180ea270d: mov esi, r13d
    rsi = t355;

    // 0x180ea2710: and esi, 0xd633a3d6
    rsi = t356;

    // 0x180ea2716: add rsi, rsi
    rsi = t357;

    // 0x180ea2723: add rcx, r13
    rcx = t358;

    // 0x180ea2726: mov r8, rcx
    r8 = v14935;

    // 0x180ea2729: sub rcx, rsi
    rcx = t359;

    // 0x180ea272c: mov r15, qword ptr [rbp - 0x38]
    r15 = v9968;

    // 0x180ea2730: sub rbx, r15
    rbx = t360;

    // 0x180ea2733: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13665;

    // 0x180ea2737: or rdx, qword ptr [rbp - 0xb0]
    rdx = v13183;

    // 0x180ea273e: or rdx, qword ptr [rbp - 0xc0]
    rdx = v14965;

    // 0x180ea2745: or rdx, qword ptr [rbp - 0x40]
    rdx = v14972;

    // 0x180ea2749: mov rdi, rdx
    rdi = v14979;

    // 0x180ea2753: imul rdi, rbx
    rdi = t361;

    // 0x180ea2757: mov r10, r13
    r10 = v14912;

    // 0x180ea2764: and r10, r14
    r10 = t362;

    // 0x180ea2767: and r8, r14
    r8 = t363;

    // 0x180ea276a: mov rsi, r13
    rsi = v14912;

    // 0x180ea276d: shr rsi, 0x23
    rsi = t364;

    // 0x180ea2771: mov r11, r13
    r11 = v14912;

    // 0x180ea2774: shr r11, 0x22
    r11 = t365;

    // 0x180ea2778: and r11d, 0x256bd8d
    r11 = t366;

    // 0x180ea2782: adc esi, 0
    rsi = t367;

    // 0x180ea2785: and rcx, r14
    rcx = t368;

    // 0x180ea278b: sbb esi, r11d
    rsi = t369;

    // 0x180ea278e: add esi, 0x112b5ec6
    rsi = t370;

    // 0x180ea2794: shl rsi, 0x23
    rsi = t371;

    // 0x180ea2798: or rsi, rcx
    rsi = t372;

    // 0x180ea279b: mov rcx, rsi
    rcx = v15104;

    // 0x180ea279e: sub rcx, r15
    rcx = t373;

    // 0x180ea27a1: sub rcx, rdi
    rcx = t374;

    // 0x180ea27a4: mov r8, rbx
    r8 = v14955;

    // 0x180ea27a7: sub r8, rdi
    r8 = t375;

    // 0x180ea27aa: add rdi, r15
    rdi = t376;

    // 0x180ea27b8: add rdi, rcx
    rdi = v15139;

    // 0x180ea27bb: sub r8, rcx
    r8 = v15131;

    // 0x180ea27be: mov r14, r12
    r14 = v14869;

    // 0x180ea27c5: add r8, rdi
    r8 = v15162;

    // 0x180ea27cc: mov rcx, r13
    rcx = v14912;

    // 0x180ea27cf: mov r8, qword ptr [rbp - 0x120]
    r8 = v12091;

    // 0x180ea27d6: sub rcx, r8
    rcx = t377;

    // 0x180ea27e3: add rcx, rdi
    rcx = t378;

    // 0x180ea27e6: mov r13, rdx
    r13 = v14979;

    // 0x180ea27e9: imul r13, rcx
    r13 = t379;

    // 0x180ea27ed: add r8, r13
    r8 = t380;

    // 0x180ea27f0: mov r10, r8
    r10 = v15231;

    // 0x180ea27f3: mov r8, qword ptr [rbp - 0x18]
    r8 = v12500;

    // 0x180ea27f7: sub r8, r10
    r8 = t381;

    // 0x180ea27fa: add r8, rdi
    r8 = t382;

    // 0x180ea27fd: sub rcx, r13
    rcx = t383;

    // 0x180ea2800: add r13, qword ptr [rbp - 0x98]
    r13 = t384;

    // 0x180ea280b: sub rcx, r8
    rcx = v15259;

    // 0x180ea280e: add r13, r8
    r13 = v15267;

    // 0x180ea2815: add r13, rcx
    r13 = v15287;

    // 0x180ea2818: mov rdx, qword ptr [rbp - 0x60]
    rdx = v14230;

    // 0x180ea281c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9927;

    // 0x180ea2820: sub rdx, rcx
    rdx = t385;

    // 0x180ea2823: mov r9, qword ptr [rbp - 0x48]
    r9 = v14871;

    // 0x180ea282b: add rdx, rcx
    rdx = v15309;

    // 0x180ea2832: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v14093;

    // 0x180ea2839: or rdx, qword ptr [rbp - 0xf8]
    rdx = t386;

    // 0x180ea2840: mov r11, qword ptr [rbp - 0x80]
    r11 = v9940;

    // 0x180ea2844: sub r11, rsi
    r11 = t387;

    // 0x180ea2859: mov bl, byte ptr [rbp - 2]
    rbx = t388;

    // 0x180ea285c: mov ecx, ebx
    rcx = t389;

    // 0x180ea285e: or cl, dil
    rcx = t390;

    // 0x180ea2861: or rdx, qword ptr [rbp - 0x100]
    rdx = t391;

    // 0x180ea2868: setne dl
    rdx = t392;

    // 0x180ea286b: or dl, bl
    rdx = t393;

    // 0x180ea286d: and dl, cl
    rdx = t394;

    // 0x180ea286f: movzx edx, dl
    rdx = t395;

    // 0x180ea2872: or edx, r14d
    rdx = t395;

    // 0x180ea287f: mov r10, rax
    r10 = v14412;

    // 0x180ea2882: xor r10, r8
    r10 = v15431;

    // 0x180ea2889: mov rcx, r10
    rcx = v15442;

    // 0x180ea2890: mov rdi, r10
    rdi = v15442;

    // 0x180ea289a: mov rcx, r11
    rcx = v15355;

    // 0x180ea289d: imul rcx, rdx
    rcx = t396;

    // 0x180ea28a1: add rcx, rsi
    rcx = t397;

    // 0x180ea28b9: xor rax, rsi
    rax = v15507;

    // 0x180ea28c0: mov rcx, rax
    rcx = v15516;

    // 0x180ea28c7: mov r8, rax
    r8 = v15516;

    // 0x180ea28f5: mov r8, qword ptr [rbp - 0xb8]
    r8 = v9745;

    // 0x180ea28fc: mov rax, r8
    rax = v15582;

    // 0x180ea2913: mov rdi, r8
    rdi = v15582;

    // 0x180ea293f: add r15, r8
    r15 = v15582;

    // 0x180ea2942: mov rax, qword ptr [rbp - 0x88]
    rax = v9953;

    // 0x180ea2949: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12500;

    // 0x180ea294d: sub rax, rcx
    rax = v15676;

    // 0x180ea2950: imul rax, rdx
    rax = t398;

    // 0x180ea2954: add rax, rcx
    rax = v15688;

    // 0x180ea2968: mov r11, qword ptr [rbp - 0x118]
    r11 = v9255;

    // 0x180ea297f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v9840;

    // 0x180ea2986: add rsi, rcx
    rsi = t399;

    // 0x180ea2989: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9318;

    // 0x180ea298d: or r12, rdi
    r12 = v15742;

    // 0x180ea2990: mov rbx, r12
    rbx = v15744;

    // 0x180ea2993: mov r8, qword ptr [rbp - 0x20]
    r8 = v13665;

    // 0x180ea2997: or rbx, r8
    rbx = v15751;

    // 0x180ea299e: mov r10, qword ptr [rbp - 0x40]
    r10 = v13786;

    // 0x180ea29a2: mov rdx, r10
    rdx = v15773;

    // 0x180ea29a5: or rdx, rbx
    rdx = v15755;

    // 0x180ea29a8: imul rdx, rsi
    rdx = v15734;

    // 0x180ea29ac: add rcx, qword ptr [rbp - 0x68]
    rcx = t400;

    // 0x180ea29b0: sub rcx, rdx
    rcx = t401;

    // 0x180ea29b3: add rdx, rax
    rdx = t402;

    // 0x180ea29c0: add rax, rdx
    rax = t403;

    // 0x180ea29c7: add rax, rcx
    rax = v15814;

    // 0x180ea29db: mov rdx, r11
    rdx = v15713;

    // 0x180ea29de: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9968;

    // 0x180ea29e2: sub rsi, rax
    rsi = t404;

    // 0x180ea29ef: add rcx, rsi
    rcx = t405;

    // 0x180ea29f2: mov r11, qword ptr [rbp - 0x58]
    r11 = v14134;

    // 0x180ea29f6: or r12, r11
    r12 = v15744;

    // 0x180ea29f9: or r12, r8
    r12 = v15878;

    // 0x180ea29fc: mov rsi, r8
    rsi = v15753;

    // 0x180ea29ff: mov rbx, qword ptr [rbp - 0x50]
    rbx = v14276;

    // 0x180ea2a03: or r12, rbx
    r12 = v15885;

    // 0x180ea2a06: or r12, r10
    r12 = v15896;

    // 0x180ea2a10: or r12, r14
    r12 = v15903;

    // 0x180ea2a13: imul r12, rcx
    r12 = v15868;

    // 0x180ea2a24: add rcx, r12
    rcx = t406;

    // 0x180ea2a38: mov rax, qword ptr [rbp - 0x158]
    rax = v9981;

    // 0x180ea2a4c: mov r9, qword ptr [rbp - 0x160]
    r9 = v9994;

    // 0x180ea2a66: mov eax, dword ptr [rbp - 0xa0]
    rax = t407;

    // 0x180ea2a72: mov r8, qword ptr [rbp - 0x168]
    r8 = v9627;

    // 0x180ea2a79: and r8d, dword ptr [rbp - 0x9c]
    r8 = t408;

    // 0x180ea2a96: or rax, rsi
    rax = v16055;

    // 0x180ea2a99: or rax, rbx
    rax = v16062;

    // 0x180ea2a9c: or rax, r8
    rax = v16069;

    // 0x180ea2a9f: or rax, r14
    rax = v16076;

    // 0x180ea2aa2: imul r9, rax
    r9 = v16002;

    // 0x180ea2aa6: mul rdx
    rax = v15994;

    // 0x180ea2aa9: add rdx, r9
    rdx = v16090;

    // 0x180ea2ad0: mov r11, qword ptr [rbp - 0x60]
    r11 = v14230;

    // 0x180ea2b07: mov rdx, r11
    rdx = v16154;

    // 0x180ea2baa: mov rdx, qword ptr [rbp - 0x138]
    rdx = v9240;

    // 0x180ea2bb1: mov r8, qword ptr [rbp - 0x10]
    r8 = v14825;

    // 0x180ea2bb8: mov r8, qword ptr [rbp - 0x28]
    r8 = v14893;

    // 0x180ea2bc0: mov r8, qword ptr [rbp - 0x78]
    r8 = v15184;

    // 0x180ea2bcf: mov r8, qword ptr [rbp - 0x30]
    r8 = v15325;

    // 0x180ea2bda: mov r8, qword ptr [rbp - 0x80]
    r8 = v15477;

    // 0x180ea2bec: mov r8, qword ptr [rbp - 0x88]
    r8 = v15692;

    // 0x180ea2bfa: mov r8, qword ptr [rbp - 0x68]
    r8 = v15826;

    // 0x180ea2c05: mov r8, qword ptr [rbp - 0x38]
    r8 = v15942;

    // 0x180ea2c10: mov r8, qword ptr [rbp - 0x70]
    r8 = v16125;

    // 0x180ea2c22: mov r12, rdx
    r12 = v16496;

    // 0x180ea2c85: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9242;

    // 0x180ea2c8c: sub rdx, rcx
    rdx = t409;

    // 0x180ea2c8f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v14979;

    // 0x180ea2c96: imul rdi, rdx
    rdi = t410;

    // 0x180ea2c9a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v12200;

    // 0x180ea2ca4: sub rsi, rdi
    rsi = t411;

    // 0x180ea2cb1: add rsi, rax
    rsi = t412;

    // 0x180ea2cbc: lea rax, [rdi + rcx]
    rax = t413;

    // 0x180ea2cc0: mov rcx, rdx
    rcx = v16775;

    // 0x180ea2cc3: sub rcx, rdi
    rcx = t414;

    // 0x180ea2cc6: add rax, rsi
    rax = v16821;

    // 0x180ea2cc9: sub rcx, rsi
    rcx = v16825;

    // 0x180ea2ccc: mov r11, qword ptr [rbp - 0xe8]
    r11 = v15178;

    // 0x180ea2cd7: add rcx, rax
    rcx = v16833;

    // 0x180ea2cec: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v10007;

    // 0x180ea2cf3: imul rax, rdx
    rax = t415;

    // 0x180ea2d01: add rdx, rcx
    rdx = t416;

    // 0x180ea2d04: mov rsi, qword ptr [rbp - 0x18]
    rsi = v15755;

    // 0x180ea2d08: imul rsi, rdx
    rsi = v16884;

    // 0x180ea2d0c: sub rax, rsi
    rax = t417;

    // 0x180ea2d0f: add rax, rcx
    rax = t418;

    // 0x180ea2d12: mov r9, qword ptr [rbp - 0x40]
    r9 = v13786;

    // 0x180ea2d1a: sub rdx, rsi
    rdx = t419;

    // 0x180ea2d1d: sub rdx, rax
    rdx = v16920;

    // 0x180ea2d25: add rax, rsi
    rax = v16894;

    // 0x180ea2d32: add rcx, rax
    rcx = t420;

    // 0x180ea2d35: add rcx, rdx
    rcx = v16950;

    // 0x180ea2d4a: mov rcx, qword ptr [rbp - 0x140]
    rcx = v13066;

    // 0x180ea2d51: sub rax, rcx
    rax = t421;

    // 0x180ea2d54: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v13339;

    // 0x180ea2d5f: add rax, rcx
    rax = v16979;

    // 0x180ea2d62: mov rdx, qword ptr [rbp - 0x130]
    rdx = v13602;

    // 0x180ea2d69: sub rdx, rax
    rdx = t422;

    // 0x180ea2d76: add rcx, rdx
    rcx = t423;

    // 0x180ea2d79: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13665;

    // 0x180ea2d81: add rcx, rax
    rcx = v16995;

    // 0x180ea2d84: mov rdx, qword ptr [rbp - 0x128]
    rdx = v13734;

    // 0x180ea2d8b: sub rdx, rcx
    rdx = t424;

    // 0x180ea2d98: add rax, rdx
    rax = t425;

    // 0x180ea2d9f: add rax, rcx
    rax = v17029;

    // 0x180ea2da2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14757;

    // 0x180ea2da9: sub rdx, rax
    rdx = t426;

    // 0x180ea2db6: add rcx, rdx
    rcx = t427;

    // 0x180ea2dbd: add rax, qword ptr [rbp - 0xe0]
    rax = t428;

    // 0x180ea2dce: add rdx, rax
    rdx = t429;

    // 0x180ea2dd1: add rdx, rcx
    rdx = v17103;

    // 0x180ea2de6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13183;

    // 0x180ea2ded: imul rax, rdx
    rax = t430;

    // 0x180ea2dfb: imul rcx, rdx
    rcx = t431;

    // 0x180ea2e09: add rdx, rcx
    rdx = t432;

    // 0x180ea2e10: sub rcx, rdx
    rcx = v17140;

    // 0x180ea2e1d: add rsi, rcx
    rsi = t433;

    // 0x180ea2e24: sub rcx, rsi
    rcx = v17158;

    // 0x180ea2e31: lea rdi, [rcx + r8]
    rdi = t434;

    // 0x180ea2e39: sub rcx, rdi
    rcx = v17180;

    // 0x180ea2e46: add r9, rcx
    r9 = t435;

    // 0x180ea2e4e: sub rcx, r9
    rcx = v17196;

    // 0x180ea2e5b: add r10, rcx
    r10 = t436;

    // 0x180ea2e63: sub rcx, r10
    rcx = v17218;

    // 0x180ea2e66: add rcx, r8
    rcx = t437;

    // 0x180ea2e6d: add rax, qword ptr [rbp - 0xd8]
    rax = t438;

    // 0x180ea2e74: add rax, rdx
    rax = v17260;

    // 0x180ea2e77: add rax, rsi
    rax = v17268;

    // 0x180ea2e7a: add rax, rdi
    rax = v17276;

    // 0x180ea2e7d: add rax, r9
    rax = v17284;

    // 0x180ea2e80: add rax, r10
    rax = v17292;

    // 0x180ea2e83: add rax, rcx
    rax = v17300;

    // 0x180ea2e86: add rax, qword ptr [rbp - 0x10]
    rax = t439;

    // 0x180ea2e94: add rcx, rax
    rcx = t440;

    // 0x180ea2e9e: pop rbp
    rbp = v8485;

    // 0x1803c860a: mov rsp, r12
    rsp = v16648;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v16511;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8429;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16524;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15299;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8160;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v16548;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v16561;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8459;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v16585;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8494;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v16598;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v16611;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16855;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v16958;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8445;

    // 0x1803c861a: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t441;
    *(uint8_t*)0x7fff001fee4e = t442;
    *(uint8_t*)0x7fff001fee4d = t443;
    *(uint8_t*)0x7fff001fee4c = t444;
    *(uint8_t*)0x7fff001fee4b = t445;
    *(uint8_t*)0x7fff001fee4a = t446;
    *(uint8_t*)0x7fff001fee49 = t447;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t448;
    *(uint8_t*)0x7fff001fee7e = t449;
    *(uint8_t*)0x7fff001fee7d = t450;
    *(uint8_t*)0x7fff001fee7c = t451;
    *(uint8_t*)0x7fff001fee7b = t452;
    *(uint8_t*)0x7fff001fee7a = t453;
    *(uint8_t*)0x7fff001fee79 = t454;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t455;
    *(uint8_t*)0x7fff001fee26 = t456;
    *(uint8_t*)0x7fff001fee25 = t457;
    *(uint8_t*)0x7fff001fee24 = t458;
    *(uint8_t*)0x7fff001fee23 = t459;
    *(uint8_t*)0x7fff001fee22 = t460;
    *(uint8_t*)0x7fff001fee21 = t461;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t462;
    *(uint8_t*)0x7fff001feebe = t463;
    *(uint8_t*)0x7fff001feebd = t464;
    *(uint8_t*)0x7fff001feebc = t465;
    *(uint8_t*)0x7fff001feebb = t466;
    *(uint8_t*)0x7fff001feeba = t467;
    *(uint8_t*)0x7fff001feeb9 = t468;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t469;
    *(uint8_t*)0x7fff001feec6 = t470;
    *(uint8_t*)0x7fff001feec5 = t471;
    *(uint8_t*)0x7fff001feec4 = t472;
    *(uint8_t*)0x7fff001feec3 = t473;
    *(uint8_t*)0x7fff001feec2 = t474;
    *(uint8_t*)0x7fff001feec1 = t475;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t476;
    *(uint8_t*)0x7fff001feee6 = t477;
    *(uint8_t*)0x7fff001feee5 = t478;
    *(uint8_t*)0x7fff001feee4 = t479;
    *(uint8_t*)0x7fff001feee3 = t480;
    *(uint8_t*)0x7fff001feee2 = t481;
    *(uint8_t*)0x7fff001feee1 = t482;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t483;
    *(uint8_t*)0x7fff001feefe = t484;
    *(uint8_t*)0x7fff001feefd = t485;
    *(uint8_t*)0x7fff001feefc = t486;
    *(uint8_t*)0x7fff001feefb = t487;
    *(uint8_t*)0x7fff001feefa = t488;
    *(uint8_t*)0x7fff001feef9 = t489;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t490;
    *(uint8_t*)0x7fff001fef0e = t491;
    *(uint8_t*)0x7fff001fef0d = t492;
    *(uint8_t*)0x7fff001fef0c = t493;
    *(uint8_t*)0x7fff001fef0b = t494;
    *(uint8_t*)0x7fff001fef0a = t495;
    *(uint8_t*)0x7fff001fef09 = t496;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t497;
    *(uint8_t*)0x7fff001fef36 = t498;
    *(uint8_t*)0x7fff001fef35 = t499;
    *(uint8_t*)0x7fff001fef34 = t500;
    *(uint8_t*)0x7fff001fef33 = t501;
    *(uint8_t*)0x7fff001fef32 = t502;
    *(uint8_t*)0x7fff001fef31 = t503;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t504;
    *(uint8_t*)0x7fff001fef66 = t505;
    *(uint8_t*)0x7fff001fef65 = t506;
    *(uint8_t*)0x7fff001fef64 = t507;
    *(uint8_t*)0x7fff001fef63 = t508;
    *(uint8_t*)0x7fff001fef62 = t509;
    *(uint8_t*)0x7fff001fef61 = t510;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t511;
    *(uint8_t*)0x7fff001fef7e = t512;
    *(uint8_t*)0x7fff001fef7d = t513;
    *(uint8_t*)0x7fff001fef7c = t514;
    *(uint8_t*)0x7fff001fef7b = t515;
    *(uint8_t*)0x7fff001fef7a = t516;
    *(uint8_t*)0x7fff001fef79 = t517;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t518;
    *(uint8_t*)0x7fff001fefbe = t519;
    *(uint8_t*)0x7fff001fefbd = t520;
    *(uint8_t*)0x7fff001fefbc = t521;
    *(uint8_t*)0x7fff001fefbb = t522;
    *(uint8_t*)0x7fff001fefba = t523;
    *(uint8_t*)0x7fff001fefb9 = t524;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x18039bfb1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181421482: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181421493: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807c0e30: push rbp
    *(uint8_t*)0x7fff001fee37 = t518;
    *(uint8_t*)0x7fff001fee36 = t519;
    *(uint8_t*)0x7fff001fee35 = t520;
    *(uint8_t*)0x7fff001fee34 = t521;
    *(uint8_t*)0x7fff001fee33 = t522;
    *(uint8_t*)0x7fff001fee32 = t523;
    *(uint8_t*)0x7fff001fee31 = t524;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807c0e3f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1807c0e65: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2772552334ae2185;

    // 0x1807c0e78: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2772552334ae2186;

    // 0x1807c0e81: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2847;

    // 0x1807c0eb0: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xdb52e54ff86e6f2d;

    // 0x1807c0ec3: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xdb52e54ff86e6f2e;

    // 0x1807c0ecd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2924;

    // 0x1807c0ee3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2943;

    // 0x1807c0f02: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t525;
    *(uint8_t*)0x7fff001fede6 = t526;
    *(uint8_t*)0x7fff001fede5 = t527;
    *(uint8_t*)0x7fff001fede4 = t528;
    *(uint8_t*)0x7fff001fede3 = t529;
    *(uint8_t*)0x7fff001fede2 = t530;
    *(uint8_t*)0x7fff001fede1 = t531;
    *(uint64_t*)0x7fff001fede0 = v2990;

    // 0x1807c0f0c: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2939;

    // 0x1807c0f18: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t532;
    *(uint8_t*)0x7fff001fee0e = t533;
    *(uint8_t*)0x7fff001fee0d = t534;
    *(uint8_t*)0x7fff001fee0c = t535;
    *(uint8_t*)0x7fff001fee0b = t536;
    *(uint8_t*)0x7fff001fee0a = t537;
    *(uint8_t*)0x7fff001fee09 = t538;
    *(uint64_t*)0x7fff001fee08 = v3032;

    // 0x1807c0f28: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3057;

    // 0x1807c0f34: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t539;
    *(uint8_t*)0x7fff001fed26 = t540;
    *(uint8_t*)0x7fff001fed25 = t541;
    *(uint8_t*)0x7fff001fed24 = t542;
    *(uint8_t*)0x7fff001fed23 = t543;
    *(uint8_t*)0x7fff001fed22 = t544;
    *(uint8_t*)0x7fff001fed21 = t545;
    *(uint64_t*)0x7fff001fed20 = v3070;

    // 0x1807c0f43: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t546;
    *(uint8_t*)0x7fff001fed16 = t547;
    *(uint8_t*)0x7fff001fed15 = t548;
    *(uint8_t*)0x7fff001fed14 = t549;
    *(uint8_t*)0x7fff001fed13 = t550;
    *(uint8_t*)0x7fff001fed12 = t551;
    *(uint8_t*)0x7fff001fed11 = t552;
    *(uint64_t*)0x7fff001fed10 = v3083;

    // 0x1807c0f52: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t553;
    *(uint8_t*)0x7fff001fed1e = t554;
    *(uint8_t*)0x7fff001fed1d = t555;
    *(uint8_t*)0x7fff001fed1c = t556;
    *(uint8_t*)0x7fff001fed1b = t557;
    *(uint8_t*)0x7fff001fed1a = t558;
    *(uint8_t*)0x7fff001fed19 = t559;
    *(uint64_t*)0x7fff001fed18 = v3096;

    // 0x1807c0f61: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t560;
    *(uint8_t*)0x7fff001fed06 = t561;
    *(uint8_t*)0x7fff001fed05 = t562;
    *(uint8_t*)0x7fff001fed04 = t563;
    *(uint8_t*)0x7fff001fed03 = t564;
    *(uint8_t*)0x7fff001fed02 = t565;
    *(uint8_t*)0x7fff001fed01 = t566;
    *(uint64_t*)0x7fff001fed00 = v3109;

    // 0x1807c0f70: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t567;
    *(uint8_t*)0x7fff001fed0e = t568;
    *(uint8_t*)0x7fff001fed0d = t569;
    *(uint8_t*)0x7fff001fed0c = t570;
    *(uint8_t*)0x7fff001fed0b = t571;
    *(uint8_t*)0x7fff001fed0a = t572;
    *(uint8_t*)0x7fff001fed09 = t573;
    *(uint64_t*)0x7fff001fed08 = v3122;

    // 0x1807c0f7f: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3135;

    // 0x1807c0ffc: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1807c1029: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807c1061: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3239;

    // 0x1807c1071: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807c109e: mov dword ptr [rbp - 0x1c], edx
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x1807c10b7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807c10c1: mov dword ptr [rbp - 0x6c], edi
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x1807c10d7: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3286;

    // 0x1807c10e1: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v3516;

    // 0x1807c1127: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1807c11e5: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3841;

    // 0x1807c121b: cmp r12, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1807c1231: cmp r9, r12
    *(bytes<0>*)<sym> = v3941;

    // 0x1807c1278: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4067;

    // 0x1807c12d2: cmp rax, r10
    *(bytes<0>*)<sym> = v4168;

    // 0x1807c130b: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4156;

    // 0x1807c1315: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v4228;

    // 0x1807c1322: cmp r8, rax
    *(bytes<0>*)<sym> = v4292;

    // 0x1807c1329: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1807c133e: cmp rcx, r8
    *(bytes<0>*)<sym> = v4347;

    // 0x1807c1353: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v4386;

    // 0x1807c1360: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4407;

    // 0x1807c1369: cmp rsi, rax
    *(bytes<0>*)<sym> = v4230;

    // 0x1807c136f: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4440;

    // 0x1807c1379: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v4453;

    // 0x1807c148f: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4815;

    // 0x1807c14f5: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4930;

    // 0x1807c1603: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v5216;

    // 0x1807c168d: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v5381;

    // 0x1807c16c4: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v5437;

    // 0x1807c16da: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5466;

    // 0x1807c16e4: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5479;

    // 0x1807c1730: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1ba71de000b9e7cb;

    // 0x1807c1765: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5638;

    // 0x1807c1773: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v5667;

    // 0x1807c1856: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5925;

    // 0x1807c187a: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v5249;

    // 0x1807c18ad: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe8935d7764c40432;

    // 0x1807c18e2: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6092;

    // 0x1807c192d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6210;

    // 0x1807c1956: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807c195c: cmp rcx, r10
    *(bytes<0>*)<sym> = v6262;

    // 0x1807c1993: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807c199a: cmp rcx, rdi
    *(bytes<0>*)<sym> = v6355;

    // 0x1807c1a95: mov qword ptr [rbx + rcx], rdx
    *(uint64_t*)0x7fff001fed98 = v6672;

    // 0x1807c1aaf: cmp r9, rcx
    *(bytes<0>*)<sym> = t574;

    // 0x1807c1ab6: and esi, eax
    *(bytes<0>*)<sym> = t575;

    // 0x1807c1b00: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v6804;

    // 0x1807c1b15: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6832;

    // 0x1807c1b72: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6994;

    // 0x1807c1b76: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t576;
    *(uint8_t*)0x7fff001fee7e = t577;
    *(uint8_t*)0x7fff001fee7d = t578;
    *(uint8_t*)0x7fff001fee7c = t579;
    *(uint8_t*)0x7fff001fee7b = t580;
    *(uint8_t*)0x7fff001fee7a = t581;
    *(uint8_t*)0x7fff001fee79 = t582;
    *(uint64_t*)0x7fff001fee78 = v6984;

    // 0x1807c1bd9: mov qword ptr [r12 + 0x78], rcx
    *(uint64_t*)0x7fff001feeb8 = v7153;

    // 0x1807c1bfd: cmp rax, rdx
    *(bytes<0>*)<sym> = v7184;

    // 0x1807c1d00: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t583;
    *(uint8_t*)0x7fff001feec6 = t584;
    *(uint8_t*)0x7fff001feec5 = t585;
    *(uint8_t*)0x7fff001feec4 = t586;
    *(uint8_t*)0x7fff001feec3 = t587;
    *(uint8_t*)0x7fff001feec2 = t588;
    *(uint8_t*)0x7fff001feec1 = t589;
    *(uint64_t*)0x7fff001feec0 = v7549;

    // 0x1807c1db7: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t590;
    *(uint8_t*)0x7fff001fef0e = t591;
    *(uint8_t*)0x7fff001fef0d = t592;
    *(uint8_t*)0x7fff001fef0c = t593;
    *(uint8_t*)0x7fff001fef0b = t594;
    *(uint8_t*)0x7fff001fef0a = t595;
    *(uint8_t*)0x7fff001fef09 = t596;
    *(uint64_t*)0x7fff001fef08 = v7788;

    // 0x1807c1ded: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t597;
    *(uint8_t*)0x7fff001fef66 = t598;
    *(uint8_t*)0x7fff001fef65 = t599;
    *(uint8_t*)0x7fff001fef64 = t600;
    *(uint8_t*)0x7fff001fef63 = t601;
    *(uint8_t*)0x7fff001fef62 = t602;
    *(uint8_t*)0x7fff001fef61 = t603;
    *(uint64_t*)0x7fff001fef60 = v7858;

    // 0x1807c1e48: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7959;

    // 0x180002780: push r15
    *(uint8_t*)0x7fff001feff7 = t604;
    *(uint8_t*)0x7fff001feff6 = t605;
    *(uint8_t*)0x7fff001feff5 = t606;
    *(uint8_t*)0x7fff001feff4 = t607;
    *(uint8_t*)0x7fff001feff3 = t608;
    *(uint8_t*)0x7fff001feff2 = t609;
    *(uint8_t*)0x7fff001feff1 = t610;
    *(uint64_t*)0x7fff001feff0 = v8164;

    // 0x180002782: push r14
    *(uint8_t*)0x7fff001fefef = t611;
    *(uint8_t*)0x7fff001fefee = t612;
    *(uint8_t*)0x7fff001fefed = t613;
    *(uint8_t*)0x7fff001fefec = t614;
    *(uint8_t*)0x7fff001fefeb = t615;
    *(uint8_t*)0x7fff001fefea = t616;
    *(uint8_t*)0x7fff001fefe9 = t617;
    *(uint64_t*)0x7fff001fefe8 = v8168;

    // 0x180002784: push r13
    *(uint8_t*)0x7fff001fefe7 = t618;
    *(uint8_t*)0x7fff001fefe6 = t619;
    *(uint8_t*)0x7fff001fefe5 = t620;
    *(uint8_t*)0x7fff001fefe4 = t621;
    *(uint8_t*)0x7fff001fefe3 = t622;
    *(uint8_t*)0x7fff001fefe2 = t623;
    *(uint8_t*)0x7fff001fefe1 = t624;
    *(uint64_t*)0x7fff001fefe0 = v8188;

    // 0x180002786: push r12
    *(uint64_t*)0x7fff001fefd8 = v8178;

    // 0x180002788: push rsi
    *(uint8_t*)0x7fff001fefd7 = t625;
    *(uint8_t*)0x7fff001fefd6 = t626;
    *(uint8_t*)0x7fff001fefd5 = t627;
    *(uint8_t*)0x7fff001fefd4 = t628;
    *(uint8_t*)0x7fff001fefd3 = t629;
    *(uint8_t*)0x7fff001fefd2 = t630;
    *(uint8_t*)0x7fff001fefd1 = t631;
    *(uint64_t*)0x7fff001fefd0 = v8184;

    // 0x180002789: push rdi
    *(uint8_t*)0x7fff001fefcf = t632;
    *(uint8_t*)0x7fff001fefce = t633;
    *(uint8_t*)0x7fff001fefcd = t634;
    *(uint8_t*)0x7fff001fefcc = t635;
    *(uint8_t*)0x7fff001fefcb = t636;
    *(uint8_t*)0x7fff001fefca = t637;
    *(uint8_t*)0x7fff001fefc9 = t638;
    *(uint64_t*)0x7fff001fefc8 = v8142;

    // 0x18000278a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t639;
    *(uint8_t*)0x7fff001fefc6 = t640;
    *(uint8_t*)0x7fff001fefc5 = t641;
    *(uint8_t*)0x7fff001fefc4 = t642;
    *(uint8_t*)0x7fff001fefc3 = t643;
    *(uint8_t*)0x7fff001fefc2 = t644;
    *(uint8_t*)0x7fff001fefc1 = t645;
    *(uint64_t*)0x7fff001fefc0 = v8198;

    // 0x18000278b: push rbx
    *(uint8_t*)0x7fff001fefbf = t646;
    *(uint8_t*)0x7fff001fefbe = t647;
    *(uint8_t*)0x7fff001fefbd = t648;
    *(uint8_t*)0x7fff001fefbc = t649;
    *(uint8_t*)0x7fff001fefbb = t650;
    *(uint8_t*)0x7fff001fefba = t651;
    *(uint8_t*)0x7fff001fefb9 = t652;
    *(uint64_t*)0x7fff001fefb8 = v8176;

    // 0x1800027e1: cmp rbx, rbp
    *(bytes<0>*)<sym> = v8324;

    // 0x180002968: cmp rbp, r15
    *(bytes<0>*)<sym> = 0xb8316039a473545;

    // 0x180002970: mov qword ptr [r9 + 0x10], rbx
    *(uint8_t*)0x7fff001ff157 = t653;
    *(uint8_t*)0x7fff001ff156 = t654;
    *(uint8_t*)0x7fff001ff155 = t655;
    *(uint8_t*)0x7fff001ff154 = t656;
    *(uint8_t*)0x7fff001ff153 = t657;
    *(uint8_t*)0x7fff001ff152 = t658;
    *(uint8_t*)0x7fff001ff151 = t659;
    *(uint64_t*)0x7fff001ff150 = v8324;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t660;

    // 0x18000297f: mov byte ptr [rdi + rbx], 0
    *(uint8_t*)0x7fff001ff140 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t661;
    *(uint8_t*)0x7fff001fee4e = t662;
    *(uint8_t*)0x7fff001fee4d = t663;
    *(uint8_t*)0x7fff001fee4c = t664;
    *(uint8_t*)0x7fff001fee4b = t665;
    *(uint8_t*)0x7fff001fee4a = t666;
    *(uint8_t*)0x7fff001fee49 = t667;
    *(uint64_t*)0x7fff001fee48 = v8488;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t668;
    *(uint8_t*)0x7fff001fee36 = t669;
    *(uint8_t*)0x7fff001fee35 = t670;
    *(uint8_t*)0x7fff001fee34 = t671;
    *(uint8_t*)0x7fff001fee33 = t672;
    *(uint8_t*)0x7fff001fee32 = t673;
    *(uint8_t*)0x7fff001fee31 = t674;
    *(uint64_t*)0x7fff001fee30 = v8443;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8557;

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
    *(uint8_t*)0x7fff001fee7f = t675;
    *(uint8_t*)0x7fff001fee7e = t676;
    *(uint8_t*)0x7fff001fee7d = t677;
    *(uint8_t*)0x7fff001fee7c = t678;
    *(uint8_t*)0x7fff001fee7b = t679;
    *(uint8_t*)0x7fff001fee7a = t680;
    *(uint8_t*)0x7fff001fee79 = t681;
    *(uint64_t*)0x7fff001fee78 = v8429;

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
    *(uint8_t*)0x7fff001fee2f = t682;
    *(uint8_t*)0x7fff001fee2e = t683;
    *(uint8_t*)0x7fff001fee2d = t684;
    *(uint8_t*)0x7fff001fee2c = t685;
    *(uint8_t*)0x7fff001fee2b = t686;
    *(uint8_t*)0x7fff001fee2a = t687;
    *(uint8_t*)0x7fff001fee29 = t688;
    *(uint64_t*)0x7fff001fee28 = v8571;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t689;
    *(uint8_t*)0x7fff001fee26 = t690;
    *(uint8_t*)0x7fff001fee25 = t691;
    *(uint8_t*)0x7fff001fee24 = t692;
    *(uint8_t*)0x7fff001fee23 = t693;
    *(uint8_t*)0x7fff001fee22 = t694;
    *(uint8_t*)0x7fff001fee21 = t695;
    *(uint64_t*)0x7fff001fee20 = v8482;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8682;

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
    *(uint8_t*)0x7fff001feebf = t696;
    *(uint8_t*)0x7fff001feebe = t697;
    *(uint8_t*)0x7fff001feebd = t698;
    *(uint8_t*)0x7fff001feebc = t699;
    *(uint8_t*)0x7fff001feebb = t700;
    *(uint8_t*)0x7fff001feeba = t701;
    *(uint8_t*)0x7fff001feeb9 = t702;
    *(uint64_t*)0x7fff001feeb8 = v8427;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t703;
    *(uint8_t*)0x7fff001feec6 = t704;
    *(uint8_t*)0x7fff001feec5 = t705;
    *(uint8_t*)0x7fff001feec4 = t706;
    *(uint8_t*)0x7fff001feec3 = t707;
    *(uint8_t*)0x7fff001feec2 = t708;
    *(uint8_t*)0x7fff001feec1 = t709;
    *(uint64_t*)0x7fff001feec0 = v8158;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8160;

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
    *(uint8_t*)0x7fff001feee7 = t710;
    *(uint8_t*)0x7fff001feee6 = t711;
    *(uint8_t*)0x7fff001feee5 = t712;
    *(uint8_t*)0x7fff001feee4 = t713;
    *(uint8_t*)0x7fff001feee3 = t714;
    *(uint8_t*)0x7fff001feee2 = t715;
    *(uint8_t*)0x7fff001feee1 = t716;
    *(uint64_t*)0x7fff001feee0 = v8503;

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
    *(uint8_t*)0x7fff001feeff = t717;
    *(uint8_t*)0x7fff001feefe = t718;
    *(uint8_t*)0x7fff001feefd = t719;
    *(uint8_t*)0x7fff001feefc = t720;
    *(uint8_t*)0x7fff001feefb = t721;
    *(uint8_t*)0x7fff001feefa = t722;
    *(uint8_t*)0x7fff001feef9 = t723;
    *(uint64_t*)0x7fff001feef8 = v8500;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t724;
    *(uint8_t*)0x7fff001fee36 = t725;
    *(uint8_t*)0x7fff001fee35 = t726;
    *(uint8_t*)0x7fff001fee34 = t727;
    *(uint8_t*)0x7fff001fee33 = t728;
    *(uint8_t*)0x7fff001fee32 = t729;
    *(uint8_t*)0x7fff001fee31 = t730;
    *(uint64_t*)0x7fff001fee30 = v8698;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v8846;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v8459;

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
    *(uint8_t*)0x7fff001fef37 = t731;
    *(uint8_t*)0x7fff001fef36 = t732;
    *(uint8_t*)0x7fff001fef35 = t733;
    *(uint8_t*)0x7fff001fef34 = t734;
    *(uint8_t*)0x7fff001fef33 = t735;
    *(uint8_t*)0x7fff001fef32 = t736;
    *(uint8_t*)0x7fff001fef31 = t737;
    *(uint64_t*)0x7fff001fef30 = v8695;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8494;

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
    *(uint8_t*)0x7fff001fef67 = t738;
    *(uint8_t*)0x7fff001fef66 = t739;
    *(uint8_t*)0x7fff001fef65 = t740;
    *(uint8_t*)0x7fff001fef64 = t741;
    *(uint8_t*)0x7fff001fef63 = t742;
    *(uint8_t*)0x7fff001fef62 = t743;
    *(uint8_t*)0x7fff001fef61 = t744;
    *(uint64_t*)0x7fff001fef60 = v8491;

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
    *(uint8_t*)0x7fff001fef7f = t745;
    *(uint8_t*)0x7fff001fef7e = t746;
    *(uint8_t*)0x7fff001fef7d = t747;
    *(uint8_t*)0x7fff001fef7c = t748;
    *(uint8_t*)0x7fff001fef7b = t749;
    *(uint8_t*)0x7fff001fef7a = t750;
    *(uint8_t*)0x7fff001fef79 = t751;
    *(uint64_t*)0x7fff001fef78 = v8497;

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
    *(uint8_t*)0x7fff001fefb7 = t752;
    *(uint8_t*)0x7fff001fefb6 = t753;
    *(uint8_t*)0x7fff001fefb5 = t754;
    *(uint8_t*)0x7fff001fefb4 = t755;
    *(uint8_t*)0x7fff001fefb3 = t756;
    *(uint8_t*)0x7fff001fefb2 = t757;
    *(uint8_t*)0x7fff001fefb1 = t758;
    *(uint64_t*)0x7fff001fefb0 = v8859;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t759;
    *(uint8_t*)0x7fff001fefbe = t760;
    *(uint8_t*)0x7fff001fefbd = t761;
    *(uint8_t*)0x7fff001fefbc = t762;
    *(uint8_t*)0x7fff001fefbb = t763;
    *(uint8_t*)0x7fff001fefba = t764;
    *(uint8_t*)0x7fff001fefb9 = t765;
    *(uint64_t*)0x7fff001fefb8 = v8485;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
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
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8445;

    // 0x1803b41cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9125;

    // 0x1801b17b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9158;

    // 0x1801b17c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9179;

    // 0x180ea149b: push rbp
    *(uint8_t*)0x7fff001fee37 = t759;
    *(uint8_t*)0x7fff001fee36 = t760;
    *(uint8_t*)0x7fff001fee35 = t761;
    *(uint8_t*)0x7fff001fee34 = t762;
    *(uint8_t*)0x7fff001fee33 = t763;
    *(uint8_t*)0x7fff001fee32 = t764;
    *(uint8_t*)0x7fff001fee31 = t765;
    *(uint64_t*)0x7fff001fee30 = v8485;

    // 0x180ea14b1: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t766;
    *(uint8_t*)0x7fff001fed6e = t767;
    *(uint8_t*)0x7fff001fed6d = t768;
    *(uint8_t*)0x7fff001fed6c = t769;
    *(uint8_t*)0x7fff001fed6b = t770;
    *(uint8_t*)0x7fff001fed6a = t771;
    *(uint8_t*)0x7fff001fed69 = t772;
    *(uint64_t*)0x7fff001fed68 = v9242;

    // 0x180ea14ca: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5a36df5fee3bd1f3;

    // 0x180ea14cd: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180ea14dd: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcec8934502cce200;

    // 0x180ea14e3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9288;

    // 0x180ea14f6: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcec8934502cce1ff;

    // 0x180ea14fc: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v9318;

    // 0x180ea150d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5a36df5fee3bd1f4;

    // 0x180ea1514: mov esi, esi
    *(bytes<0>*)<sym> = t773;

    // 0x180ea158c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9468;

    // 0x180ea15ac: cmp rdi, rcx
    *(bytes<0>*)<sym> = t774;

    // 0x180ea15b2: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = t775;

    // 0x180ea15c5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t776;
    *(uint8_t*)0x7fff001fedd6 = t777;
    *(uint8_t*)0x7fff001fedd5 = t778;
    *(uint8_t*)0x7fff001fedd4 = t779;
    *(uint8_t*)0x7fff001fedd3 = t770;
    *(uint8_t*)0x7fff001fedd2 = t771;
    *(uint8_t*)0x7fff001fedd1 = t772;
    *(uint64_t*)0x7fff001fedd0 = v9351;

    // 0x180ea15eb: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t780;
    *(uint8_t*)0x7fff001fedde = t781;
    *(uint8_t*)0x7fff001feddd = t782;
    *(uint8_t*)0x7fff001feddc = t783;
    *(uint8_t*)0x7fff001feddb = t784;
    *(uint8_t*)0x7fff001fedda = t785;
    *(uint8_t*)0x7fff001fedd9 = t786;
    *(uint64_t*)0x7fff001fedd8 = v9462;

    // 0x180ea15fb: cmp r10, rcx
    *(bytes<0>*)<sym> = t787;

    // 0x180ea1605: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9627;

    // 0x180ea1635: and r11d, ebx
    *(bytes<0>*)<sym> = t788;

    // 0x180ea1645: cmp r10, rcx
    *(bytes<0>*)<sym> = t789;

    // 0x180ea1650: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t790;
    *(uint32_t*)0x7fff001fed94 = t791;

    // 0x180ea1656: and r11d, ecx
    *(bytes<0>*)<sym> = t792;

    // 0x180ea16a6: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v9240;

    // 0x180ea16c2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xb4;
    *(uint8_t*)0x7fff001fed56 = 0xbc;
    *(uint8_t*)0x7fff001fed55 = 0x7b;
    *(uint8_t*)0x7fff001fed54 = 0x42;
    *(uint8_t*)0x7fff001fed53 = 0x2d;
    *(uint8_t*)0x7fff001fed52 = 0x6c;
    *(uint8_t*)0x7fff001fed51 = 0xe9;
    *(uint64_t*)0x7fff001fed50 = v9849;

    // 0x180ea16cd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t793;
    *(uint8_t*)0x7fff001fee0e = t794;
    *(uint8_t*)0x7fff001fee0d = t795;
    *(uint8_t*)0x7fff001fee0c = t796;
    *(uint8_t*)0x7fff001fee0b = t797;
    *(uint8_t*)0x7fff001fee0a = t798;
    *(uint8_t*)0x7fff001fee09 = t799;
    *(uint64_t*)0x7fff001fee08 = v9862;

    // 0x180ea16d5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t800;
    *(uint8_t*)0x7fff001fee26 = t801;
    *(uint8_t*)0x7fff001fee25 = t802;
    *(uint8_t*)0x7fff001fee24 = t803;
    *(uint8_t*)0x7fff001fee23 = t804;
    *(uint8_t*)0x7fff001fee22 = t805;
    *(uint8_t*)0x7fff001fee21 = t806;
    *(uint64_t*)0x7fff001fee20 = v9875;

    // 0x180ea16dd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v9888;

    // 0x180ea16e8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t807;
    *(uint8_t*)0x7fff001fedbe = t808;
    *(uint8_t*)0x7fff001fedbd = t809;
    *(uint8_t*)0x7fff001fedbc = t810;
    *(uint8_t*)0x7fff001fedbb = t811;
    *(uint8_t*)0x7fff001fedba = t812;
    *(uint8_t*)0x7fff001fedb9 = t813;
    *(uint64_t*)0x7fff001fedb8 = v9901;

    // 0x180ea16f3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t814;
    *(uint8_t*)0x7fff001fedce = t815;
    *(uint8_t*)0x7fff001fedcd = t816;
    *(uint8_t*)0x7fff001fedcc = t817;
    *(uint8_t*)0x7fff001fedcb = t818;
    *(uint8_t*)0x7fff001fedca = t819;
    *(uint8_t*)0x7fff001fedc9 = t820;
    *(uint64_t*)0x7fff001fedc8 = v9914;

    // 0x180ea16fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t821;
    *(uint8_t*)0x7fff001fee06 = t822;
    *(uint8_t*)0x7fff001fee05 = t823;
    *(uint8_t*)0x7fff001fee04 = t824;
    *(uint8_t*)0x7fff001fee03 = t825;
    *(uint8_t*)0x7fff001fee02 = t826;
    *(uint8_t*)0x7fff001fee01 = t827;
    *(uint64_t*)0x7fff001fee00 = v9927;

    // 0x180ea1709: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t828;
    *(uint8_t*)0x7fff001fedb6 = t829;
    *(uint8_t*)0x7fff001fedb5 = t830;
    *(uint8_t*)0x7fff001fedb4 = t831;
    *(uint8_t*)0x7fff001fedb3 = t832;
    *(uint8_t*)0x7fff001fedb2 = t833;
    *(uint8_t*)0x7fff001fedb1 = t834;
    *(uint64_t*)0x7fff001fedb0 = v9940;

    // 0x180ea1714: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t835;
    *(uint8_t*)0x7fff001fedae = t836;
    *(uint8_t*)0x7fff001fedad = t837;
    *(uint8_t*)0x7fff001fedac = t838;
    *(uint8_t*)0x7fff001fedab = t839;
    *(uint8_t*)0x7fff001fedaa = t840;
    *(uint8_t*)0x7fff001feda9 = t841;
    *(uint64_t*)0x7fff001feda8 = v9953;

    // 0x180ea1729: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t842;
    *(uint8_t*)0x7fff001fedfe = t843;
    *(uint8_t*)0x7fff001fedfd = t844;
    *(uint8_t*)0x7fff001fedfc = t845;
    *(uint8_t*)0x7fff001fedfb = t846;
    *(uint8_t*)0x7fff001fedfa = t847;
    *(uint8_t*)0x7fff001fedf9 = t848;
    *(uint64_t*)0x7fff001fedf8 = v9968;

    // 0x180ea1734: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9981;

    // 0x180ea1742: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9994;

    // 0x180ea1750: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t849;
    *(uint8_t*)0x7fff001fed66 = t850;
    *(uint8_t*)0x7fff001fed65 = t851;
    *(uint8_t*)0x7fff001fed64 = t852;
    *(uint8_t*)0x7fff001fed63 = t853;
    *(uint8_t*)0x7fff001fed62 = t854;
    *(uint8_t*)0x7fff001fed61 = t855;
    *(uint64_t*)0x7fff001fed60 = v10007;

    // 0x180ea1761: mov qword ptr [rbx + rdx], r10
    *(uint8_t*)0x7fff001fecb7 = t856;
    *(uint8_t*)0x7fff001fecb6 = t857;
    *(uint8_t*)0x7fff001fecb5 = t858;
    *(uint8_t*)0x7fff001fecb4 = t859;
    *(uint8_t*)0x7fff001fecb3 = t860;
    *(uint8_t*)0x7fff001fecb2 = t861;
    *(uint8_t*)0x7fff001fecb1 = t862;
    *(uint64_t*)0x7fff001fecb0 = v9842;

    // 0x180ea17c4: mov qword ptr [r10 + rdx], rbx
    *(uint8_t*)0x7fff001fecb7 = t863;
    *(uint8_t*)0x7fff001fecb6 = t864;
    *(uint8_t*)0x7fff001fecb5 = t865;
    *(uint8_t*)0x7fff001fecb4 = t866;
    *(uint8_t*)0x7fff001fecb3 = t867;
    *(uint8_t*)0x7fff001fecb2 = t868;
    *(uint8_t*)0x7fff001fecb1 = t869;
    *(uint64_t*)0x7fff001fecb0 = v10123;

    // 0x180ea1824: mov qword ptr [r10 + rdx], rbx
    *(uint8_t*)0x7fff001fecb7 = t870;
    *(uint8_t*)0x7fff001fecb6 = t871;
    *(uint8_t*)0x7fff001fecb5 = t872;
    *(uint8_t*)0x7fff001fecb4 = t873;
    *(uint8_t*)0x7fff001fecb3 = t874;
    *(uint8_t*)0x7fff001fecb2 = t875;
    *(uint8_t*)0x7fff001fecb1 = t876;
    *(uint64_t*)0x7fff001fecb0 = v10231;

    // 0x180ea1857: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v9745;

    // 0x180ea188b: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001fecb7 = t877;
    *(uint8_t*)0x7fff001fecb6 = t878;
    *(uint8_t*)0x7fff001fecb5 = t879;
    *(uint8_t*)0x7fff001fecb4 = t880;
    *(uint8_t*)0x7fff001fecb3 = t881;
    *(uint8_t*)0x7fff001fecb2 = t882;
    *(uint8_t*)0x7fff001fecb1 = t883;
    *(uint64_t*)0x7fff001fecb0 = v10350;

    // 0x180ea194d: mov qword ptr [r10 + rcx], r15
    *(uint8_t*)0x7fff001fecb7 = t884;
    *(uint8_t*)0x7fff001fecb6 = t885;
    *(uint8_t*)0x7fff001fecb5 = t886;
    *(uint8_t*)0x7fff001fecb4 = t887;
    *(uint8_t*)0x7fff001fecb3 = t888;
    *(uint8_t*)0x7fff001fecb2 = t889;
    *(uint8_t*)0x7fff001fecb1 = t890;
    *(uint64_t*)0x7fff001fecb0 = v10548;

    // 0x180ea19cd: mov qword ptr [rbx + r10], rcx
    *(uint8_t*)0x7fff001fecb7 = t891;
    *(uint8_t*)0x7fff001fecb6 = t892;
    *(uint8_t*)0x7fff001fecb5 = t893;
    *(uint8_t*)0x7fff001fecb4 = t894;
    *(uint8_t*)0x7fff001fecb3 = t895;
    *(uint8_t*)0x7fff001fecb2 = t896;
    *(uint8_t*)0x7fff001fecb1 = t897;
    *(uint64_t*)0x7fff001fecb0 = v10715;

    // 0x180ea1a61: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001fecb7 = t898;
    *(uint8_t*)0x7fff001fecb6 = t899;
    *(uint8_t*)0x7fff001fecb5 = t900;
    *(uint8_t*)0x7fff001fecb4 = t901;
    *(uint8_t*)0x7fff001fecb3 = t902;
    *(uint8_t*)0x7fff001fecb2 = t903;
    *(uint8_t*)0x7fff001fecb1 = t904;
    *(uint64_t*)0x7fff001fecb0 = v10886;

    // 0x180ea1aee: mov qword ptr [r10 + rcx], rax
    *(uint8_t*)0x7fff001fecb7 = t905;
    *(uint8_t*)0x7fff001fecb6 = t906;
    *(uint8_t*)0x7fff001fecb5 = t907;
    *(uint8_t*)0x7fff001fecb4 = t908;
    *(uint8_t*)0x7fff001fecb3 = t909;
    *(uint8_t*)0x7fff001fecb2 = t910;
    *(uint8_t*)0x7fff001fecb1 = t911;
    *(uint64_t*)0x7fff001fecb0 = v11053;

    // 0x180ea1b7e: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecb7 = t912;
    *(uint8_t*)0x7fff001fecb6 = t913;
    *(uint8_t*)0x7fff001fecb5 = t914;
    *(uint8_t*)0x7fff001fecb4 = t915;
    *(uint8_t*)0x7fff001fecb3 = t916;
    *(uint8_t*)0x7fff001fecb2 = t917;
    *(uint8_t*)0x7fff001fecb1 = t918;
    *(uint64_t*)0x7fff001fecb0 = v11222;

    // 0x180ea1c0f: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecb7 = t919;
    *(uint8_t*)0x7fff001fecb6 = t920;
    *(uint8_t*)0x7fff001fecb5 = t921;
    *(uint8_t*)0x7fff001fecb4 = t922;
    *(uint8_t*)0x7fff001fecb3 = t923;
    *(uint8_t*)0x7fff001fecb2 = t924;
    *(uint8_t*)0x7fff001fecb1 = t925;
    *(uint64_t*)0x7fff001fecb0 = v11391;

    // 0x180ea1c88: mov ecx, edi
    *(bytes<0>*)<sym> = t926;

    // 0x180ea1c8a: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t927;
    *(uint8_t*)0x7fff001fecee = t928;
    *(uint8_t*)0x7fff001feced = t929;
    *(uint8_t*)0x7fff001fecec = t930;
    *(uint8_t*)0x7fff001feceb = t931;
    *(uint8_t*)0x7fff001fecea = t932;
    *(uint8_t*)0x7fff001fece9 = t933;
    *(uint64_t*)0x7fff001fece8 = v9840;

    // 0x180ea1cac: mov qword ptr [rdx + rax], r10
    *(uint8_t*)0x7fff001fecb7 = t934;
    *(uint8_t*)0x7fff001fecb6 = t935;
    *(uint8_t*)0x7fff001fecb5 = t936;
    *(uint8_t*)0x7fff001fecb4 = t937;
    *(uint8_t*)0x7fff001fecb3 = t938;
    *(uint8_t*)0x7fff001fecb2 = t939;
    *(uint8_t*)0x7fff001fecb1 = t940;
    *(uint64_t*)0x7fff001fecb0 = v11574;

    // 0x180ea1d4c: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fecb7 = t941;
    *(uint8_t*)0x7fff001fecb6 = t942;
    *(uint8_t*)0x7fff001fecb5 = t943;
    *(uint8_t*)0x7fff001fecb4 = t944;
    *(uint8_t*)0x7fff001fecb3 = t945;
    *(uint8_t*)0x7fff001fecb2 = t946;
    *(uint8_t*)0x7fff001fecb1 = t947;
    *(uint64_t*)0x7fff001fecb0 = v11767;

    // 0x180ea1d71: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x180ea1daf: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t948;
    *(uint8_t*)0x7fff001fedf6 = t949;
    *(uint8_t*)0x7fff001fedf5 = t950;
    *(uint8_t*)0x7fff001fedf4 = t951;
    *(uint8_t*)0x7fff001fedf3 = t952;
    *(uint8_t*)0x7fff001fedf2 = t953;
    *(uint8_t*)0x7fff001fedf1 = t954;
    *(uint64_t*)0x7fff001fedf0 = v9728;

    // 0x180ea1e10: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecb7 = t955;
    *(uint8_t*)0x7fff001fecb6 = t956;
    *(uint8_t*)0x7fff001fecb5 = t957;
    *(uint8_t*)0x7fff001fecb4 = t958;
    *(uint8_t*)0x7fff001fecb3 = t959;
    *(uint8_t*)0x7fff001fecb2 = t960;
    *(uint8_t*)0x7fff001fecb1 = t961;
    *(uint64_t*)0x7fff001fecb0 = v12004;

    // 0x180ea1e79: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xe8;
    *(uint8_t*)0x7fff001fed16 = 0xad;
    *(uint8_t*)0x7fff001fed15 = 0x6c;
    *(uint8_t*)0x7fff001fed14 = 0x42;
    *(uint8_t*)0x7fff001fed13 = 0x1c;
    *(uint8_t*)0x7fff001fed12 = 0xfa;
    *(uint8_t*)0x7fff001fed11 = 0xea;
    *(uint64_t*)0x7fff001fed10 = v12091;

    // 0x180ea1ec8: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xea;
    *(uint8_t*)0x7fff001fece6 = 0xfb;
    *(uint8_t*)0x7fff001fece5 = 0x99;
    *(uint8_t*)0x7fff001fece4 = 0x20;
    *(uint8_t*)0x7fff001fece3 = 0xc2;
    *(uint8_t*)0x7fff001fece2 = 0x70;
    *(uint8_t*)0x7fff001fece1 = 0x1a;
    *(uint64_t*)0x7fff001fece0 = v12200;

    // 0x180ea1f0d: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v12283;

    // 0x180ea1f17: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v12267;

    // 0x180ea1f1b: lea eax, [r15 + 8]
    *(bytes<0>*)<sym> = t962;

    // 0x180ea1f24: and eax, ecx
    *(bytes<0>*)<sym> = t963;

    // 0x180ea1f32: cmp eax, 8
    *(bytes<0>*)<sym> = t964;

    // 0x180ea1f38: add ecx, edx
    *(bytes<0>*)<sym> = t965;

    // 0x180ea1f4e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t966;

    // 0x180ea1f58: and r10d, edx
    *(bytes<0>*)<sym> = t967;

    // 0x180ea1f5b: add r10d, esi
    *(bytes<0>*)<sym> = t968;

    // 0x180ea1fbf: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v12279;

    // 0x180ea1fdc: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v12500;

    // 0x180ea1fe9: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x20;

    // 0x180ea2002: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea2007: mov qword ptr [rax + r13], rsi
    *(uint8_t*)0x7fff001fecb7 = t969;
    *(uint8_t*)0x7fff001fecb6 = t970;
    *(uint8_t*)0x7fff001fecb5 = t971;
    *(uint8_t*)0x7fff001fecb4 = t972;
    *(uint8_t*)0x7fff001fecb3 = t973;
    *(uint8_t*)0x7fff001fecb2 = t974;
    *(uint8_t*)0x7fff001fecb1 = t975;
    *(uint64_t*)0x7fff001fecb0 = v12468;

    // 0x180ea201e: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v12686;

    // 0x180ea2029: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12714;

    // 0x180ea204b: cmp rcx, rax
    *(bytes<0>*)<sym> = t976;

    // 0x180ea204e: adc edx, 0
    *(bytes<0>*)<sym> = t977;

    // 0x180ea2135: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13051;

    // 0x180ea213c: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t978;
    *(uint8_t*)0x7fff001fecf6 = t979;
    *(uint8_t*)0x7fff001fecf5 = t980;
    *(uint8_t*)0x7fff001fecf4 = t981;
    *(uint8_t*)0x7fff001fecf3 = t982;
    *(uint8_t*)0x7fff001fecf2 = t983;
    *(uint8_t*)0x7fff001fecf1 = t984;
    *(uint64_t*)0x7fff001fecf0 = v13066;

    // 0x180ea2191: cmp r15, rcx
    *(bytes<0>*)<sym> = t985;

    // 0x180ea219c: and ecx, ebx
    *(bytes<0>*)<sym> = t986;

    // 0x180ea21a1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t987;
    *(uint8_t*)0x7fff001fed86 = t988;
    *(uint8_t*)0x7fff001fed85 = t989;
    *(uint8_t*)0x7fff001fed84 = t990;
    *(uint8_t*)0x7fff001fed83 = t991;
    *(uint8_t*)0x7fff001fed82 = t992;
    *(uint8_t*)0x7fff001fed81 = t993;
    *(uint64_t*)0x7fff001fed80 = v13183;

    // 0x180ea2213: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x44;

    // 0x180ea2219: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x17;
    *(uint8_t*)0x7fff001fed1e = 0x66;
    *(uint8_t*)0x7fff001fed1d = 0x25;
    *(uint8_t*)0x7fff001fed1c = 0xe1;
    *(uint8_t*)0x7fff001fed1b = 0x73;
    *(uint8_t*)0x7fff001fed1a = 0x12;
    *(uint8_t*)0x7fff001fed19 = 0x46;
    *(uint64_t*)0x7fff001fed18 = v9255;

    // 0x180ea2222: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13339;

    // 0x180ea2249: cmp r10, rcx
    *(bytes<0>*)<sym> = t994;

    // 0x180ea228e: cmp r12, rcx
    *(bytes<0>*)<sym> = t995;

    // 0x180ea22d1: cmp r13, rcx
    *(bytes<0>*)<sym> = t996;

    // 0x180ea2304: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t997;
    *(uint8_t*)0x7fff001fed06 = t998;
    *(uint8_t*)0x7fff001fed05 = t999;
    *(uint8_t*)0x7fff001fed04 = t1000;
    *(uint8_t*)0x7fff001fed03 = t1001;
    *(uint8_t*)0x7fff001fed02 = t1002;
    *(uint8_t*)0x7fff001fed01 = t1003;
    *(uint64_t*)0x7fff001fed00 = v13602;

    // 0x180ea2321: and r14d, r10d
    *(bytes<0>*)<sym> = t1004;

    // 0x180ea232d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13665;

    // 0x180ea2362: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t1005;
    *(uint8_t*)0x7fff001fed0e = t1006;
    *(uint8_t*)0x7fff001fed0d = t1007;
    *(uint8_t*)0x7fff001fed0c = t1008;
    *(uint8_t*)0x7fff001fed0b = t1009;
    *(uint8_t*)0x7fff001fed0a = t1010;
    *(uint8_t*)0x7fff001fed09 = t1011;
    *(uint64_t*)0x7fff001fed08 = v13734;

    // 0x180ea238a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13786;

    // 0x180ea2404: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t1012;
    *(uint8_t*)0x7fff001fed36 = t1013;
    *(uint8_t*)0x7fff001fed35 = t1014;
    *(uint8_t*)0x7fff001fed34 = t1015;
    *(uint8_t*)0x7fff001fed33 = t1016;
    *(uint8_t*)0x7fff001fed32 = t1017;
    *(uint8_t*)0x7fff001fed31 = t1018;
    *(uint64_t*)0x7fff001fed30 = v13929;

    // 0x180ea244d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t1019;
    *(uint8_t*)0x7fff001fed3e = t1020;
    *(uint8_t*)0x7fff001fed3d = t1021;
    *(uint8_t*)0x7fff001fed3c = t1022;
    *(uint8_t*)0x7fff001fed3b = t1023;
    *(uint8_t*)0x7fff001fed3a = t1024;
    *(uint8_t*)0x7fff001fed39 = t1025;
    *(uint64_t*)0x7fff001fed38 = v14011;

    // 0x180ea2496: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t1026;
    *(uint8_t*)0x7fff001fed46 = t1027;
    *(uint8_t*)0x7fff001fed45 = t1028;
    *(uint8_t*)0x7fff001fed44 = t1029;
    *(uint8_t*)0x7fff001fed43 = t1030;
    *(uint8_t*)0x7fff001fed42 = t1031;
    *(uint8_t*)0x7fff001fed41 = t1032;
    *(uint64_t*)0x7fff001fed40 = v14093;

    // 0x180ea24c1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14134;

    // 0x180ea2530: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14276;

    // 0x180ea2537: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14230;

    // 0x180ea2563: cmp rdi, rcx
    *(bytes<0>*)<sym> = v14358;

    // 0x180ea2569: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180ea2664: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea26a1: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xae;
    *(uint8_t*)0x7fff001feda6 = 0x73;
    *(uint8_t*)0x7fff001feda5 = 0xc5;
    *(uint8_t*)0x7fff001feda4 = 0xa5;
    *(uint8_t*)0x7fff001feda3 = 0xee;
    *(uint8_t*)0x7fff001feda2 = 0xd4;
    *(uint8_t*)0x7fff001feda1 = 0x80;
    *(uint64_t*)0x7fff001feda0 = v14757;

    // 0x180ea26d9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1033;
    *(uint8_t*)0x7fff001fee26 = t1034;
    *(uint8_t*)0x7fff001fee25 = t1035;
    *(uint8_t*)0x7fff001fee24 = t1036;
    *(uint8_t*)0x7fff001fee23 = t1037;
    *(uint8_t*)0x7fff001fee22 = t1038;
    *(uint8_t*)0x7fff001fee21 = t1039;
    *(uint64_t*)0x7fff001fee20 = v14825;

    // 0x180ea26fa: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14871;

    // 0x180ea2705: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t1040;
    *(uint8_t*)0x7fff001fee0e = t1041;
    *(uint8_t*)0x7fff001fee0d = t1042;
    *(uint8_t*)0x7fff001fee0c = t1043;
    *(uint8_t*)0x7fff001fee0b = t1044;
    *(uint8_t*)0x7fff001fee0a = t1045;
    *(uint8_t*)0x7fff001fee09 = t1046;
    *(uint64_t*)0x7fff001fee08 = v14893;

    // 0x180ea270d: mov esi, r13d
    *(bytes<0>*)<sym> = t1047;

    // 0x180ea2710: and esi, 0xd633a3d6
    *(bytes<0>*)<sym> = t1048;

    // 0x180ea274c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t1049;
    *(uint8_t*)0x7fff001fed26 = t1050;
    *(uint8_t*)0x7fff001fed25 = t1051;
    *(uint8_t*)0x7fff001fed24 = t1052;
    *(uint8_t*)0x7fff001fed23 = t991;
    *(uint8_t*)0x7fff001fed22 = t992;
    *(uint8_t*)0x7fff001fed21 = t993;
    *(uint64_t*)0x7fff001fed20 = v14979;

    // 0x180ea2778: and r11d, 0x256bd8d
    *(bytes<0>*)<sym> = t1053;

    // 0x180ea277f: cmp r8, r10
    *(bytes<0>*)<sym> = t1054;

    // 0x180ea2782: adc esi, 0
    *(bytes<0>*)<sym> = t1055;

    // 0x180ea2788: cmp r8, rcx
    *(bytes<0>*)<sym> = t1056;

    // 0x180ea278b: sbb esi, r11d
    *(bytes<0>*)<sym> = t1057;

    // 0x180ea278e: add esi, 0x112b5ec6
    *(bytes<0>*)<sym> = t1058;

    // 0x180ea27ad: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v14860;

    // 0x180ea27c8: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t1059;
    *(uint8_t*)0x7fff001fedbe = t1060;
    *(uint8_t*)0x7fff001fedbd = t1061;
    *(uint8_t*)0x7fff001fedbc = t1062;
    *(uint8_t*)0x7fff001fedbb = t1063;
    *(uint8_t*)0x7fff001fedba = t1064;
    *(uint8_t*)0x7fff001fedb9 = t1065;
    *(uint64_t*)0x7fff001fedb8 = v15184;

    // 0x180ea282e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1066;
    *(uint8_t*)0x7fff001fee06 = t1067;
    *(uint8_t*)0x7fff001fee05 = t1068;
    *(uint8_t*)0x7fff001fee04 = t1069;
    *(uint8_t*)0x7fff001fee03 = t1070;
    *(uint8_t*)0x7fff001fee02 = t1071;
    *(uint8_t*)0x7fff001fee01 = t1072;
    *(uint64_t*)0x7fff001fee00 = v15325;

    // 0x180ea284b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15363;

    // 0x180ea285c: mov ecx, ebx
    *(bytes<0>*)<sym> = t1073;

    // 0x180ea286f: movzx edx, dl
    *(bytes<0>*)<sym> = t1074;
    *(bytes<0>*)<sym> = t1075;

    // 0x180ea28a4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t1076;
    *(uint8_t*)0x7fff001fedb6 = t1077;
    *(uint8_t*)0x7fff001fedb5 = t1078;
    *(uint8_t*)0x7fff001fedb4 = t1079;
    *(uint8_t*)0x7fff001fedb3 = t1080;
    *(uint8_t*)0x7fff001fedb2 = t1081;
    *(uint8_t*)0x7fff001fedb1 = t1082;
    *(uint64_t*)0x7fff001fedb0 = v15477;

    // 0x180ea291e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffa78;

    // 0x180ea2957: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t1083;
    *(uint8_t*)0x7fff001fedae = t1084;
    *(uint8_t*)0x7fff001fedad = t1085;
    *(uint8_t*)0x7fff001fedac = t1086;
    *(uint8_t*)0x7fff001fedab = t1087;
    *(uint8_t*)0x7fff001fedaa = t1088;
    *(uint8_t*)0x7fff001feda9 = t1089;
    *(uint64_t*)0x7fff001feda8 = v15692;

    // 0x180ea299a: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15755;

    // 0x180ea29ca: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1090;
    *(uint8_t*)0x7fff001fedce = t1091;
    *(uint8_t*)0x7fff001fedcd = t1092;
    *(uint8_t*)0x7fff001fedcc = t1093;
    *(uint8_t*)0x7fff001fedcb = t1094;
    *(uint8_t*)0x7fff001fedca = t1095;
    *(uint8_t*)0x7fff001fedc9 = t1096;
    *(uint64_t*)0x7fff001fedc8 = v15826;

    // 0x180ea2a09: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v15178;

    // 0x180ea2a27: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1097;
    *(uint8_t*)0x7fff001fedfe = t1098;
    *(uint8_t*)0x7fff001fedfd = t1099;
    *(uint8_t*)0x7fff001fedfc = t1100;
    *(uint8_t*)0x7fff001fedfb = t1101;
    *(uint8_t*)0x7fff001fedfa = t1102;
    *(uint8_t*)0x7fff001fedf9 = t1103;
    *(uint64_t*)0x7fff001fedf8 = v15942;

    // 0x180ea2a66: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t775;

    // 0x180ea2a79: and r8d, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t1104;

    // 0x180ea2abf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v16125;

    // 0x180ea2b1a: cmp esi, edi
    *(bytes<0>*)<sym> = 0x640f9b;

    // 0x180ea2b21: cmp eax, 0x42ad2b
    *(bytes<0>*)<sym> = 0xffe40f9b;

    // 0x180ea2b4f: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xffffe5ea;

    // 0x180ea2b75: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x436f1e;

    // 0x180ea2b7e: cmp edx, 0xedf43
    *(bytes<0>*)<sym> = 0x436f1f;

    // 0x180ea2b89: cmp r10d, 0x3c90e2
    *(bytes<0>*)<sym> = 0xffc36f1f;

    // 0x180ea2ba7: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfffb61fb;

    // 0x180ea2bb5: mov qword ptr [rdx], r8
    *(uint8_t*)0x7fff001fee47 = t1105;
    *(uint8_t*)0x7fff001fee46 = t1106;
    *(uint8_t*)0x7fff001fee45 = t1107;
    *(uint8_t*)0x7fff001fee44 = t1108;
    *(uint8_t*)0x7fff001fee43 = t1109;
    *(uint8_t*)0x7fff001fee42 = t1110;
    *(uint8_t*)0x7fff001fee41 = t1111;
    *(uint64_t*)0x7fff001fee40 = v16498;

    // 0x180ea2bbc: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t1112;
    *(uint8_t*)0x7fff001fee4e = t1113;
    *(uint8_t*)0x7fff001fee4d = t1114;
    *(uint8_t*)0x7fff001fee4c = t1115;
    *(uint8_t*)0x7fff001fee4b = t1116;
    *(uint8_t*)0x7fff001fee4a = t1117;
    *(uint8_t*)0x7fff001fee49 = t1118;
    *(uint64_t*)0x7fff001fee48 = v16511;

    // 0x180ea2bc4: mov qword ptr [rdx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t1119;
    *(uint8_t*)0x7fff001feebe = t1120;
    *(uint8_t*)0x7fff001feebd = t1121;
    *(uint8_t*)0x7fff001feebc = t1122;
    *(uint8_t*)0x7fff001feebb = t1123;
    *(uint8_t*)0x7fff001feeba = t1124;
    *(uint8_t*)0x7fff001feeb9 = t1125;
    *(uint64_t*)0x7fff001feeb8 = v16524;

    // 0x180ea2bc8: mov qword ptr [rdx + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t1126;
    *(uint8_t*)0x7fff001feec6 = t1127;
    *(uint8_t*)0x7fff001feec5 = t1128;
    *(uint8_t*)0x7fff001feec4 = t1129;
    *(uint8_t*)0x7fff001feec3 = t1130;
    *(uint8_t*)0x7fff001feec2 = t1131;
    *(uint8_t*)0x7fff001feec1 = t1132;
    *(uint64_t*)0x7fff001feec0 = v15299;

    // 0x180ea2bd3: mov qword ptr [rdx + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t1133;
    *(uint8_t*)0x7fff001feee6 = t1134;
    *(uint8_t*)0x7fff001feee5 = t1135;
    *(uint8_t*)0x7fff001feee4 = t1136;
    *(uint8_t*)0x7fff001feee3 = t1137;
    *(uint8_t*)0x7fff001feee2 = t1138;
    *(uint8_t*)0x7fff001feee1 = t1139;
    *(uint64_t*)0x7fff001feee0 = v16548;

    // 0x180ea2bde: mov qword ptr [rdx + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t1140;
    *(uint8_t*)0x7fff001feefe = t1141;
    *(uint8_t*)0x7fff001feefd = t1142;
    *(uint8_t*)0x7fff001feefc = t1143;
    *(uint8_t*)0x7fff001feefb = t1144;
    *(uint8_t*)0x7fff001feefa = t1145;
    *(uint8_t*)0x7fff001feef9 = t1146;
    *(uint64_t*)0x7fff001feef8 = v16561;

    // 0x180ea2be5: mov qword ptr [rdx + 0xc0], r15
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v15668;

    // 0x180ea2bf3: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1147;
    *(uint8_t*)0x7fff001fef36 = t1148;
    *(uint8_t*)0x7fff001fef35 = t1149;
    *(uint8_t*)0x7fff001fef34 = t1150;
    *(uint8_t*)0x7fff001fef33 = t1151;
    *(uint8_t*)0x7fff001fef32 = t1152;
    *(uint8_t*)0x7fff001fef31 = t1153;
    *(uint64_t*)0x7fff001fef30 = v16585;

    // 0x180ea2bfe: mov qword ptr [rdx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t1154;
    *(uint8_t*)0x7fff001fef66 = t1155;
    *(uint8_t*)0x7fff001fef65 = t1156;
    *(uint8_t*)0x7fff001fef64 = t1157;
    *(uint8_t*)0x7fff001fef63 = t1158;
    *(uint8_t*)0x7fff001fef62 = t1159;
    *(uint8_t*)0x7fff001fef61 = t1160;
    *(uint64_t*)0x7fff001fef60 = v16598;

    // 0x180ea2c09: mov qword ptr [rdx + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t1161;
    *(uint8_t*)0x7fff001fef7e = t1162;
    *(uint8_t*)0x7fff001fef7d = t1163;
    *(uint8_t*)0x7fff001fef7c = t1164;
    *(uint8_t*)0x7fff001fef7b = t1165;
    *(uint8_t*)0x7fff001fef7a = t1166;
    *(uint8_t*)0x7fff001fef79 = t1167;
    *(uint64_t*)0x7fff001fef78 = v16611;

    // 0x180ea2c14: mov qword ptr [rdx + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v16624;

    // 0x180ea2c1b: mov qword ptr [rdx + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v16146;

    // 0x180ea2cda: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1168;
    *(uint8_t*)0x7fff001fefb6 = t1169;
    *(uint8_t*)0x7fff001fefb5 = t1170;
    *(uint8_t*)0x7fff001fefb4 = t1171;
    *(uint8_t*)0x7fff001fefb3 = t1172;
    *(uint8_t*)0x7fff001fefb2 = t1173;
    *(uint8_t*)0x7fff001fefb1 = t1174;
    *(uint64_t*)0x7fff001fefb0 = v16855;

    // 0x180ea2d38: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t1175;
    *(uint8_t*)0x7fff001fefbe = t1176;
    *(uint8_t*)0x7fff001fefbd = t1177;
    *(uint8_t*)0x7fff001fefbc = t1178;
    *(uint8_t*)0x7fff001fefbb = t1179;
    *(uint8_t*)0x7fff001fefba = t1180;
    *(uint8_t*)0x7fff001fefb9 = t1181;
    *(uint64_t*)0x7fff001fefb8 = v16958;

    // 0x180ea2dd4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1182;
    *(uint8_t*)0x7fff001fefde = t1183;
    *(uint8_t*)0x7fff001fefdd = t1184;
    *(uint8_t*)0x7fff001fefdc = t1185;
    *(uint8_t*)0x7fff001fefdb = t1186;
    *(uint8_t*)0x7fff001fefda = t1187;
    *(uint8_t*)0x7fff001fefd9 = t1188;
    *(uint64_t*)0x7fff001fefd8 = v17111;

    // 0x1803c860d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x1803c8612;

    // 0x1803c861a: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x1803c861c;

    // 0x5a0f0ed4c11460f0: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1189;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1189;

    // 0x5a0f0ed4c11460f2: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1190;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1190;

    // 0x5a0f0ed4c11460f4: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1191;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1191;

    // 0x5a0f0ed4c11460f6: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1192;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1192;

    // 0x5a0f0ed4c11460f8: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1193;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1193;

    // 0x5a0f0ed4c11460fa: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1194;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1194;

    // 0x5a0f0ed4c11460fc: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1195;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1195;

    // 0x5a0f0ed4c11460fe: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1196;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1196;

    // 0x5a0f0ed4c1146100: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1197;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1197;

    // 0x5a0f0ed4c1146102: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1198;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1198;

    // 0x5a0f0ed4c1146104: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1199;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1199;

    // 0x5a0f0ed4c1146106: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1200;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1200;

    // 0x5a0f0ed4c1146108: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1201;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1201;

    // 0x5a0f0ed4c114610a: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1202;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1202;

    // 0x5a0f0ed4c114610c: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1203;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1203;

    // 0x5a0f0ed4c114610e: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1204;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1204;

    // 0x5a0f0ed4c1146110: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1205;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1205;

    // 0x5a0f0ed4c1146112: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1206;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1206;

    // 0x5a0f0ed4c1146114: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1207;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1207;

    // 0x5a0f0ed4c1146116: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1208;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1208;

    // 0x5a0f0ed4c1146118: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1209;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1209;

    // 0x5a0f0ed4c114611a: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1210;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1210;

    // 0x5a0f0ed4c114611c: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1211;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1211;

    // 0x5a0f0ed4c114611e: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1212;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1212;

    // 0x5a0f0ed4c1146120: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1213;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1213;

    // 0x5a0f0ed4c1146122: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1214;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1214;

    // 0x5a0f0ed4c1146124: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1215;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1215;

    // 0x5a0f0ed4c1146126: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1216;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1216;

    // 0x5a0f0ed4c1146128: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1217;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1217;

    // 0x5a0f0ed4c114612a: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1218;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1218;

    // 0x5a0f0ed4c114612c: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1219;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1219;

    // 0x5a0f0ed4c114612e: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1220;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1220;

    // 0x5a0f0ed4c1146130: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1221;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1221;

    // 0x5a0f0ed4c1146132: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1222;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1222;

    // 0x5a0f0ed4c1146134: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1223;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1223;

    // 0x5a0f0ed4c1146136: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1224;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1224;

    // 0x5a0f0ed4c1146138: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1225;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1225;

    // 0x5a0f0ed4c114613a: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1226;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1226;

    // 0x5a0f0ed4c114613c: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1227;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1227;

    // 0x5a0f0ed4c114613e: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1228;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1228;

    // 0x5a0f0ed4c1146140: add byte ptr [rax], al
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1229;
    *(uint8_t*)0x5a0f0ed4c11460f0 = t1229;
```

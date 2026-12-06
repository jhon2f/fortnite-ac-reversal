# Devirtualized pseudocode — chain bdll_1803f416c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f416c` |
| seed | `0xfc225f4b89108cb2` |
| insns_emulated | `4000` |
| expected_insns | `2249` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1801c82e9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3535 |
| raw mem_writes | 3101 |
| stmts after lifting | 6636 |
| constant-only writes before fold | 4407 |
| constant-only writes after fold  | 4407 |
| byte-stores coalesced | 314 |
| stmts killed by DCE | 3564 |
| CSE duplicate RHS avoided | 44 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x89bf66b92cadeed0
   rcx = 0xa
   rdx = 0xaead68dc76a5289d
   r12 = 0x6b206c3c2fec906
   r13 = 0x18843a50a18d0248
   rsp = 0x7fff001fed20
   rip = 0x1801c82ec
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2833)
    t2 = zext<?>(v2836)
    t3 = zext<?>(v2853)
    t4 = zext<?>(v2856)
    t5 = (v2864 >> 0x17)
    t6 = zext<?>(v2886)
    t7 = zext<?>(v2900)
    t8 = concat(0x0, ((v2924 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2932)
   t10 = (v2935 << 0x17)
   t11 = (v2857 | v2937)
   t12 = (v2951 >> 0x2e)
   t13 = concat(0x0, ((v2985 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v2989)
   t15 = zext<?>(v2997)
   t16 = (v2998 << 0x2e)
   t17 = (v2944 & v3013)
   t18 = (v3015 | v3006)
   t19 = (v3176 - v3022)
   t20 = (v3203 * v3190)
   t21 = (v3233 * v3220)
   t22 = (v4071 + v4075)
   t23 = (v4004 + v4094)
   t24 = zext<?>(v4134)
   t25 = zext<?>(v4139)
   t26 = zext<?>(v4159)
   t27 = zext<?>(v4162)
   t28 = (v4163 << 0x17)
   t29 = (v4140 | v4173)
   t30 = zext<?>(v4187)
   t31 = zext<?>(v4207)
   t32 = zext<?>(v4210)
   t33 = (v4211 << 0x2e)
   t34 = (v4180 & v4042)
   t35 = (v4226 | v4219)
   t36 = (v4242 - v4233)
   t37 = (v4075 >> 0x6)
   t38 = zext<?>(v4293)
   t39 = zext<?>(v4298)
   t40 = zext<?>(v4314)
   t41 = zext<?>(v4317)
   t42 = (v4318 << 0x17)
   t43 = (v4299 | v4328)
   t44 = zext<?>(v4342)
   t45 = zext<?>(v4360)
   t46 = zext<?>(v4363)
   t47 = (v4364 << 0x2e)
   t48 = (v4335 & v4042)
   t49 = (v4379 | v4372)
   t50 = (v4404 - v4386)
   t51 = zext<?>(v4712)
   t52 = zext<?>(v4721)
   t53 = zext<?>(v4739)
   t54 = (v4740 << 0x17)
   t55 = (v4722 | v4750)
   t56 = zext<?>(v4764)
   t57 = zext<?>(v4782)
   t58 = (v4783 << 0x2e)
   t59 = (v4757 & v4694)
   t60 = (v4798 | v4791)
   t61 = (v4812 - v4805)
   t62 = zext<?>(v5194)
   t63 = zext<?>(v5199)
   t64 = zext<?>(v5217)
   t65 = (v5218 << 0x17)
   t66 = (v5200 | v5228)
   t67 = zext<?>(v5242)
   t68 = zext<?>(v5262)
   t69 = (v5263 << 0x2e)
   t70 = (v5235 & v5165)
   t71 = (v5278 | v5271)
   t72 = (v5292 - v5285)
   t73 = zext<?>(v5635)
   t74 = zext<?>(v5640)
   t75 = concat(0x0, ((v5657 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v5667)
   t77 = (v5676 << 0x17)
   t78 = (v5641 | v5678)
   t79 = concat(0x0, ((v5704 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v5708)
   t81 = zext<?>(v5716)
   t82 = (v5717 << 0x2e)
   t83 = (v5685 & v5606)
   t84 = (v5732 | v5725)
   t85 = (v5746 - v5739)
   t86 = (v6051 - v5192)
   t87 = zext<?>(v6637)
   t88 = zext<?>(v6640)
   t89 = concat(0x0, ((v6657 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v6667)
   t91 = (v6670 << 0x17)
   t92 = (v6641 | v6672)
   t93 = concat(0x0, ((v6698 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v6702)
   t95 = zext<?>(v6712)
   t96 = (v6713 << 0x2e)
   t97 = (v6679 & v6617)
   t98 = (v6728 | v6721)
   t99 = (v6779 - v6735)
  t100 = zext<?>(v6832)
  t101 = zext<?>(v6835)
  t102 = concat(0x0, ((v6852 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v6860)
  t104 = (v6863 << 0x17)
  t105 = (v6836 | v6865)
  t106 = concat(0x0, ((v6891 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v6895)
  t108 = zext<?>(v6903)
  t109 = (v6904 << 0x2e)
  t110 = (v6872 & v6617)
  t111 = (v6919 | v6912)
  t112 = (v6944 - v6926)
  t113 = zext<?>(v7285)
  t114 = zext<?>(v7288)
  t115 = concat(0x0, ((v7305 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v7315)
  t117 = (v7318 << 0x17)
  t118 = (v7289 | v7320)
  t119 = concat(0x0, ((v7346 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v7350)
  t121 = zext<?>(v7358)
  t122 = (v7359 << 0x2e)
  t123 = (v7327 & v7269)
  t124 = (v7374 | v7367)
  t125 = (v7388 - v7381)
  t126 = zext<?>(v7778)
  t127 = zext<?>(v7783)
  t128 = concat(0x0, ((v7800 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v7810)
  t130 = (v7813 << 0x17)
  t131 = (v7784 | v7815)
  t132 = concat(0x0, ((v7841 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v7845)
  t134 = zext<?>(v7855)
  t135 = (v7856 << 0x2e)
  t136 = (v7822 & v7747)
  t137 = (v7871 | v7864)
  t138 = (v7885 - v7878)
  t139 = zext<?>(v8192)
  t140 = zext<?>(v8197)
  t141 = concat(0x0, ((v8214 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v8222)
  t143 = (v8225 << 0x17)
  t144 = (v8198 | v8227)
  t145 = concat(0x0, ((v8253 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v8257)
  t147 = zext<?>(v8265)
  t148 = (v8266 << 0x2e)
  t149 = (v8234 & v8165)
  t150 = (v8281 | v8274)
  t151 = (v8295 - v8288)
  t152 = zext<?>(v8639)
  t153 = zext<?>(v8648)
  t154 = zext<?>(v8666)
  t155 = (v8667 << 0x17)
  t156 = (v8649 | v8677)
  t157 = zext<?>(v8691)
  t158 = zext<?>(v8709)
  t159 = (v8710 << 0x2e)
  t160 = (v8684 & v8610)
  t161 = (v8725 | v8718)
  t162 = (v8739 - v8732)
  t163 = zext<?>(v9085)
  t164 = zext<?>(v9090)
  t165 = concat(0x0, ((v9107 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v9117)
  t167 = (v9120 << 0x17)
  t168 = (v9091 | v9122)
  t169 = concat(0x0, ((v9148 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v9152)
  t171 = zext<?>(v9162)
  t172 = (v9163 << 0x2e)
  t173 = (v9129 & v9056)
  t174 = (v9178 | v9171)
  t175 = (v9194 - v9187)
  t176 = zext<?>(v9491)
  t177 = zext<?>(v9494)
  t178 = concat(0x0, ((v9511 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v9519)
  t180 = (v9522 << 0x17)
  t181 = (v9495 | v9524)
  t182 = concat(0x0, ((v9550 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v9554)
  t184 = zext<?>(v9562)
  t185 = (v9563 << 0x2e)
  t186 = (v9531 & v9185)
  t187 = (v9578 | v9571)
  t188 = (v9672 - v9585)
  t189 = zext<?>(v10031)
  t190 = zext<?>(v10036)
  t191 = concat(0x0, ((v10053 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v10063)
  t193 = (v10072 << 0x17)
  t194 = (v10037 | v10074)
  t195 = concat(0x0, ((v10100 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v10104)
  t197 = zext<?>(v10112)
  t198 = (v10113 << 0x2e)
  t199 = (v10081 & v10002)
  t200 = (v10128 | v10121)
  t201 = (v10142 - v10135)
  t202 = (v10209 + v10029)
  t203 = (v10216 - v10135)
  t204 = (v10224 - v10152)
  t205 = (v10240 + v10232)
  t206 = (v10152 + v10135)
  t207 = (v10544 - v10542)
  t208 = (v10535 + v10546)
  t209 = (v10564 + v10554)
  t210 = (v10576 + v10562)
  t211 = (v10591 + v10583)
  t212 = (v10610 - v10542)
  t213 = (v10612 + v10603)
  t214 = (v10630 + v10622)
  t215 = (v12494 - v12471)
  t216 = (v12496 & v12483)
  t217 = (v12535 >> 0x27)
  t218 = zext<?>(v12563)
  t219 = zext<?>(v12580)
  t220 = (v12589 << 0x27)
  t221 = (v12597 | v12504)
  t222 = (v12613 ^ v12611)
  t223 = (v12615 * v12611)
  t224 = (v12626 >> 0x3c)
  t225 = (v12635 >> 0x20)
  t226 = (v12637 >> (zext<64>(extract<7:0>(v12628)) & 0x3f))
  t227 = (v12644 ^ v12622)
  t228 = (v12651 * v12611)
  t229 = (v12664 ^ v12662)
  t230 = (v12666 * v12662)
  t231 = (v12677 >> 0x3c)
  t232 = (v12686 >> 0x20)
  t233 = (v12688 >> (zext<64>(extract<7:0>(v12679)) & 0x3f))
  t234 = (v12695 ^ v12673)
  t235 = (v12702 * v12662)
  t236 = (v12658 ^ v12709)
  t237 = (v12722 ^ v12720)
  t238 = (v12724 * v12720)
  t239 = (v12735 >> 0x3c)
  t240 = (v12744 >> 0x20)
  t241 = (v12746 >> (zext<64>(extract<7:0>(v12737)) & 0x3f))
  t242 = (v12760 ^ v12713)
  t243 = (v12753 ^ v12731)
  t244 = (v12769 * v12720)
  t245 = (v12776 ^ v12709)
  t246 = (v12787 ^ v12780)
  t247 = (v12789 | v12762)
  t248 = concat(extract<63:8>(v12796), ((v12801 == 1) ? 0x1 : 0x0))
  t249 = (v12807 ^ v12805)
  t250 = (v12809 * v12805)
  t251 = (v12820 >> 0x3c)
  t252 = (v12829 >> 0x20)
  t253 = (v12831 >> (zext<64>(extract<7:0>(v12822)) & 0x3f))
  t254 = (v12838 ^ v12816)
  t255 = (v12845 * v12805)
  t256 = (v12852 ^ v12709)
  t257 = concat(0x0, ((v12887 == 1) ? 0x1 : 0x0))
  t258 = (v12604 ^ v12891)
  t259 = (v12893 * v12891)
  t260 = (v12904 >> 0x3c)
  t261 = (v12913 >> 0x20)
  t262 = (v12915 >> (zext<64>(extract<7:0>(v12906)) & 0x3f))
  t263 = (v12922 ^ v12900)
  t264 = (v12938 * v12891)
  t265 = (v12945 ^ v12709)
  t266 = (v12964 + v12949)
  t267 = (v12966 + v12974)
  t268 = (v13064 - v13066)
  t269 = (v13122 + v3220)
  t270 = (v13155 * v13151)
  t271 = (v13143 ^ v12537)
  t272 = (v13163 + v13157)
  t273 = (v13184 * v13153)
  t274 = (v13186 - v13180)
  t275 = (v13212 * v13153)
  t276 = (v13219 - v13204)
  t277 = (v13124 - v13225)
  t278 = (v13114 + v13225)
  t279 = (v13279 - v13225)
  t280 = (v13319 + v13204)
  t281 = (v13157 - v13204)
  t282 = (v13345 + v13353)
  t283 = (v13161 - v13375)
  t284 = (v13389 - v13375)
  t285 = (v13490 - v13492)
  t286 = (v13622 + v13492)
  t287 = (v13741 + v2827)
  t288 = (v13743 + v13734)
  t289 = concat(extract<63:8>(v13421), 0x1)
  t290 = zext<?>(v13842)
  t291 = (v13751 >> 0x8)
  t292 = (v13897 + v13881)
  t293 = concat(extract<63:8>(v13843), extract<7:0>(v13842))
  t294 = zext<?>(v13994)
  t295 = concat(extract<63:16>(v13995), 0x0)
  t296 = concat(extract<63:8>(v13997), 0x15)
  t297 = concat(extract<63:8>(v14029), 0x0)
  t298 = concat(extract<63:8>(v14029), 0xad)
  t299 = (v14830 * v14828)
  t300 = (v14836 >> 0x20)
  t301 = (v14845 >> 0x3c)
  t302 = (v14838 >> (zext<64>(extract<7:0>(v14847)) & 0x3f))
  t303 = (v17360 ^ v17358)
  t304 = (v17362 * v17358)
  t305 = (v17373 >> 0x3c)
  t306 = (v17382 >> 0x20)
  t307 = (v17384 >> (zext<64>(extract<7:0>(v17375)) & 0x3f))
  t308 = (v17391 ^ v17369)
  t309 = (v17407 ^ v17405)
  t310 = (v17409 * v17405)
  t311 = (v17420 >> 0x3c)
  t312 = (v17440 >> 0x20)
  t313 = (v17442 >> (zext<64>(extract<7:0>(v17422)) & 0x3f))
  t314 = (v17398 * v17358)
  t315 = (v17449 ^ v17416)
  t316 = (v17460 * v17405)
  t317 = (v17456 ^ v17467)
  t318 = concat(0x0, ((v17553 == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v17557)
  t320 = (v17569 ^ v17567)
  t321 = (v17571 * v17567)
  t322 = (v17582 >> 0x3c)
  t323 = (v17591 >> 0x20)
  t324 = (v17593 >> (zext<64>(extract<7:0>(v17584)) & 0x3f))
  t325 = (v17600 ^ v17578)
  t326 = (v17607 * v17567)
  t327 = (v17614 ^ v17467)
  t328 = concat(0x0, ((v17640 == 1) ? 0x1 : 0x0))
  t329 = (v17653 ^ v17651)
  t330 = (v17666 * v17651)
  t331 = (v17677 >> 0x3c)
  t332 = (v17686 >> 0x20)
  t333 = (v17688 >> (zext<64>(extract<7:0>(v17679)) & 0x3f))
  t334 = (v17695 ^ v17673)
  t335 = (v17702 * v17651)
  t336 = (v17709 ^ v17467)
  t337 = concat(0x0, ((v17728 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v17741)
  t339 = zext<?>(v17744)
  t340 = zext<?>(v17752)
  t341 = (v17356 ^ v17782)
  t342 = (v17784 * v17782)
  t343 = (v17795 >> 0x3c)
  t344 = (v17804 >> 0x20)
  t345 = (v17806 >> (zext<64>(extract<7:0>(v17797)) & 0x3f))
  t346 = (v17813 ^ v17791)
  t347 = (v17820 * v17782)
  t348 = (v17827 ^ v17467)
  t349 = (v17925 + v17875)
  t350 = (v18923 * v17356)
  t351 = concat(extract<63:8>(v18931), 0x45)
  t352 = concat(extract<63:8>(v18931), 0xba)
  t353 = (v18935 - v18939)
  t354 = (v19015 + v18980)
  t355 = (v18937 - v18980)
  t356 = (v19083 + v18980)
  t357 = zext<?>(v19324)
  t358 = concat(extract<63:8>(v19325), (((v17553 == 1) ? 0x1 : 0x0) & v17648))
  t359 = zext<?>(v19334)
  t360 = concat(extract<63:8>(v19335), 0x0)
  t361 = zext<?>(v19603)
  t362 = zext<?>(v19608)
  t363 = concat(extract<63:8>(v19606), (((v17553 == 1) ? 0x1 : 0x0) & ((v17728 == 1) ? 0x1 : 0x0)))
  t364 = zext<?>(v19618)
  t365 = concat(extract<63:8>(v19606), ((((v17553 == 1) ? 0x1 : 0x0) & ((v17728 == 1) ? 0x1 : 0x0)) & ((v17640 == 1) ? 0x1 : 0x0)))
  t366 = zext<?>(v19629)
  t367 = zext<?>(v19849)
  t368 = concat(extract<63:8>(v19850), 0x0)
  t369 = (v21040 + v17831)
  t370 = zext<?>(v21056)
  t371 = concat(extract<63:8>(v21057), (extract<7:0>(v21048) - 0xfd))
  t372 = zext<?>(v21085)
  t373 = concat(extract<63:16>(v21086), 0x0)
  t374 = zext<?>(v21092)
  t375 = zext<?>(v21198)
  t376 = zext<?>(v21201)
  t377 = zext<?>(v21209)
  t378 = (v21048 >> 0x20)
  t379 = zext<?>(v21301)
  t380 = (v21468 + v21462)
  t381 = (v21506 - v21496)
  t382 = (v21516 + v21508)
  t383 = (v21528 ^ v21526)
  t384 = (v21530 * v21526)
  t385 = (v21541 >> 0x3c)
  t386 = (v21550 >> 0x20)
  t387 = (v21552 >> (zext<64>(extract<7:0>(v21543)) & 0x3f))
  t388 = (v21566 + v21496)
  t389 = (v21559 ^ v21537)
  t390 = (v21602 * v21526)
  t391 = (v21615 ^ v21613)
  t392 = (v21617 * v21613)
  t393 = (v21628 >> 0x3c)
  t394 = (v21637 >> 0x20)
  t395 = (v21639 >> (zext<64>(extract<7:0>(v21630)) & 0x3f))
  t396 = (v21655 ^ v21653)
  t397 = (v21657 * v21653)
  t398 = (v21668 >> 0x3c)
  t399 = (v21677 >> 0x20)
  t400 = (v21679 >> (zext<64>(extract<7:0>(v21670)) & 0x3f))
  t401 = (v21646 ^ v21624)
  t402 = (v21693 * v21613)
  t403 = (v21686 ^ v21664)
  t404 = (v21704 * v21653)
  t405 = (v21717 ^ v21715)
  t406 = (v21719 * v21715)
  t407 = (v21730 >> 0x3c)
  t408 = (v21739 >> 0x20)
  t409 = (v21741 >> (zext<64>(extract<7:0>(v21732)) & 0x3f))
  t410 = (v21700 ^ v21609)
  t411 = (v21711 ^ v21609)
  t412 = (v21748 ^ v21726)
  t413 = (v21769 * v21715)
  t414 = (v21776 ^ v21609)
  t415 = concat(0x0, ((v21809 == 0) ? 0x1 : 0x0))
  t416 = concat(0x0, ((v21809 == 1) ? 0x1 : 0x0))
  t417 = (v21826 ^ v21762)
  t418 = concat(0x0, ((v21840 == 0) ? 0x1 : 0x0))
  t419 = (v21855 ^ v21755)
  t420 = concat(0x0, ((v21869 == 0) ? 0x1 : 0x0))
  t421 = (v21864 | v21835)
  t422 = concat(0x0, ((v21896 == 1) ? 0x1 : 0x0))
  t423 = zext<?>(v21900)
  t424 = (v21919 * v21901)
  t425 = (v21921 + v15080)
  t426 = (v21946 + v21953)
  t427 = (v21504 - v21977)
  t428 = (v21985 + v21993)
  t429 = (v21462 + v22055)
  t430 = (v22059 & v22057)
  t431 = (v21462 >> 0x21)
  t432 = zext<?>(v22083)
  t433 = (v22084 << 0x21)
  t434 = (v22061 - v21977)
  t435 = (v22099 + v22092)
  t436 = (v22107 - v22005)
  t437 = (v22115 + v21993)
  t438 = (v21995 - v22005)
  t439 = (v22005 + v21977)
  t440 = (v22178 - v22131)
  t441 = (v22186 + v22131)
  t442 = (v21460 ^ v22210)
  t443 = (v22212 * v22210)
  t444 = (v22223 >> 0x3c)
  t445 = (v22232 >> 0x20)
  t446 = (v22234 >> (zext<64>(extract<7:0>(v22225)) & 0x3f))
  t447 = (v22241 ^ v22219)
  t448 = (v22278 * v22210)
  t449 = (v22322 ^ v21609)
  t450 = (v22678 + v22333)
  t451 = (v22680 * v21901)
  t452 = (v22712 - v22688)
  t453 = concat(extract<63:8>(v22333), 0x0)
  t454 = (v23249 ^ v23247)
  t455 = (v23251 * v23247)
  t456 = (v23262 >> 0x3c)
  t457 = (v23271 >> 0x20)
  t458 = (v23273 >> (zext<64>(extract<7:0>(v23264)) & 0x3f))
  t459 = (v22722 + v22688)
  t460 = (v23280 ^ v23258)
  t461 = (v23295 * v23247)
  t462 = (v23308 ^ v23306)
  t463 = (v23312 * v23306)
  t464 = (v23323 >> 0x3c)
  t465 = (v23332 >> 0x20)
  t466 = (v23334 >> (zext<64>(extract<7:0>(v23325)) & 0x3f))
  t467 = (v23341 ^ v23319)
  t468 = (v23348 * v23306)
  t469 = (v23302 ^ v23355)
  t470 = (v23245 ^ v23366)
  t471 = (v23368 * v23366)
  t472 = (v23379 >> 0x3c)
  t473 = (v23388 >> 0x20)
  t474 = (v23390 >> (zext<64>(extract<7:0>(v23381)) & 0x3f))
  t475 = (v23404 ^ v23359)
  t476 = (v23397 ^ v23375)
  t477 = (v23426 * v23366)
  t478 = (v23433 ^ v23355)
  t479 = (v23446 ^ v23444)
  t480 = (v23459 * v23444)
  t481 = (v23470 >> 0x3c)
  t482 = (v23479 >> 0x20)
  t483 = (v23481 >> (zext<64>(extract<7:0>(v23472)) & 0x3f))
  t484 = (v23495 ^ v23437)
  t485 = (v23488 ^ v23466)
  t486 = (v23515 * v23444)
  t487 = (v23522 ^ v23355)
  t488 = (v23533 ^ v23526)
  t489 = (v23591 - v23287)
  t490 = (v23618 - v23616)
  t491 = -(v23616)
  t492 = (v23653 | v23413)
  t493 = (v23655 | v23542)
  t494 = concat(0x0, ((v23674 == 1) ? 0x1 : 0x0))
  t495 = (v23680 ^ v23678)
  t496 = (v23682 * v23678)
  t497 = (v23693 >> 0x3c)
  t498 = (v23702 >> 0x20)
  t499 = (v23704 >> (zext<64>(extract<7:0>(v23695)) & 0x3f))
  t500 = (v23711 ^ v23689)
  t501 = (v23718 * v23678)
  t502 = (v23725 ^ v23355)
  t503 = (v23729 - v23287)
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
  t588 = extract<31:0>(v2827)
  t589 = (v2833 & 0x7fffff)
  t590 = extract<31:24>(v2836)
  t591 = extract<23:16>(v2836)
  t592 = extract<15:8>(v2836)
  t593 = extract<7:0>(v2836)
  t594 = extract<31:0>((v2827 + v2851))
  t595 = (v2853 & 0x7fffff)
  t596 = extract<63:56>(v2827)
  t597 = extract<55:48>(v2827)
  t598 = extract<47:40>(v2827)
  t599 = extract<39:32>(v2827)
  t600 = extract<31:24>(v2827)
  t601 = extract<23:16>(v2827)
  t602 = extract<15:8>(v2827)
  t603 = extract<31:0>(v2879)
  t604 = extract<63:56>(v2879)
  t605 = extract<55:48>(v2879)
  t606 = extract<47:40>(v2879)
  t607 = extract<39:32>(v2879)
  t608 = extract<31:24>(v2879)
  t609 = extract<23:16>(v2879)
  t610 = extract<15:8>(v2879)
  t611 = (v2886 & 0x7fffff)
  t612 = extract<31:24>(v2900)
  t613 = extract<23:16>(v2900)
  t614 = extract<15:8>(v2900)
  t615 = extract<7:0>(v2900)
  t616 = (v2856 - 0x200)
  t617 = extract<31:0>((v2930 + v2879))
  t618 = extract<63:56>(v2953)
  t619 = extract<55:48>(v2953)
  t620 = extract<47:40>(v2953)
  t621 = extract<39:32>(v2953)
  t622 = extract<31:24>(v2953)
  t623 = extract<23:16>(v2953)
  t624 = extract<15:8>(v2953)
  t625 = (v2932 & 0x7fffff)
  t626 = (extract<31:0>(v2987) & extract<31:0>(v2930))
  t627 = (v2989 + extract<31:0>(v2960))
  t628 = extract<63:56>(v3190)
  t629 = extract<55:48>(v3190)
  t630 = extract<47:40>(v3190)
  t631 = extract<39:32>(v3190)
  t632 = extract<31:24>(v3190)
  t633 = extract<23:16>(v3190)
  t634 = extract<15:8>(v3190)
  t635 = extract<63:56>(v3205)
  t636 = extract<55:48>(v3205)
  t637 = extract<47:40>(v3205)
  t638 = extract<39:32>(v3205)
  t639 = extract<31:24>(v3205)
  t640 = extract<23:16>(v3205)
  t641 = extract<15:8>(v3205)
  t642 = extract<63:56>(v3220)
  t643 = extract<55:48>(v3220)
  t644 = extract<47:40>(v3220)
  t645 = extract<39:32>(v3220)
  t646 = extract<31:24>(v3220)
  t647 = extract<23:16>(v3220)
  t648 = extract<15:8>(v3220)
  t649 = extract<63:56>(v3235)
  t650 = extract<55:48>(v3235)
  t651 = extract<47:40>(v3235)
  t652 = extract<39:32>(v3235)
  t653 = extract<31:24>(v3235)
  t654 = extract<23:16>(v3235)
  t655 = extract<15:8>(v3235)
  t656 = extract<63:56>(v3874)
  t657 = extract<55:48>(v3874)
  t658 = extract<47:40>(v3874)
  t659 = extract<39:32>(v3874)
  t660 = extract<31:24>(v3874)
  t661 = extract<23:16>(v3874)
  t662 = extract<15:8>(v3874)
  t663 = extract<63:56>(v3900)
  t664 = extract<55:48>(v3900)
  t665 = extract<47:40>(v3900)
  t666 = extract<39:32>(v3900)
  t667 = extract<31:24>(v3900)
  t668 = extract<23:16>(v3900)
  t669 = extract<15:8>(v3900)
  t670 = extract<63:56>(v3913)
  t671 = extract<55:48>(v3913)
  t672 = extract<47:40>(v3913)
  t673 = extract<39:32>(v3913)
  t674 = extract<31:24>(v3913)
  t675 = extract<23:16>(v3913)
  t676 = extract<15:8>(v3913)
  t677 = extract<63:56>(v3926)
  t678 = extract<55:48>(v3926)
  t679 = extract<47:40>(v3926)
  t680 = extract<39:32>(v3926)
  t681 = extract<31:24>(v3926)
  t682 = extract<23:16>(v3926)
  t683 = extract<15:8>(v3926)
  t684 = extract<63:56>(v3952)
  t685 = extract<55:48>(v3952)
  t686 = extract<47:40>(v3952)
  t687 = extract<39:32>(v3952)
  t688 = extract<31:24>(v3952)
  t689 = extract<23:16>(v3952)
  t690 = extract<15:8>(v3952)
  t691 = extract<63:56>(v3965)
  t692 = extract<55:48>(v3965)
  t693 = extract<47:40>(v3965)
  t694 = extract<39:32>(v3965)
  t695 = extract<31:24>(v3965)
  t696 = extract<23:16>(v3965)
  t697 = extract<15:8>(v3965)
  t698 = extract<63:56>(v4006)
  t699 = extract<55:48>(v4006)
  t700 = extract<47:40>(v4006)
  t701 = extract<39:32>(v4006)
  t702 = extract<31:24>(v4006)
  t703 = extract<23:16>(v4006)
  t704 = extract<15:8>(v4006)
  t705 = extract<63:56>(v4113)
  t706 = extract<55:48>(v4113)
  t707 = extract<47:40>(v4113)
  t708 = extract<39:32>(v4113)
  t709 = extract<31:24>(v4113)
  t710 = extract<23:16>(v4113)
  t711 = extract<15:8>(v4113)
  t712 = extract<31:0>((0x1f8 + v4132))
  t713 = (v4134 & 0x7fffff)
  t714 = (v4139 - v2836)
  t715 = extract<31:0>(v4157)
  t716 = (v4159 + zext<?>(v4151))
  t717 = (v4162 & 0x7fffff)
  t718 = (v4187 - v2900)
  t719 = extract<31:0>(v4205)
  t720 = (v4207 + zext<?>(v4199))
  t721 = extract<63:56>(v4275)
  t722 = extract<55:48>(v4275)
  t723 = extract<47:40>(v4275)
  t724 = extract<39:32>(v4275)
  t725 = extract<31:24>(v4275)
  t726 = extract<23:16>(v4275)
  t727 = extract<15:8>(v4275)
  t728 = extract<31:0>((0x170 + v4132))
  t729 = (v4293 & 0x7fffff)
  t730 = (v4298 - v2836)
  t731 = (v4314 + zext<?>(v4308))
  t732 = (v4317 & 0x7fffff)
  t733 = (v4342 - v2900)
  t734 = (v4360 + zext<?>(v4352))
  t735 = extract<63:56>(v4386)
  t736 = extract<55:48>(v4386)
  t737 = extract<47:40>(v4386)
  t738 = extract<39:32>(v4386)
  t739 = extract<31:24>(v4386)
  t740 = extract<23:16>(v4386)
  t741 = extract<15:8>(v4386)
  t742 = (extract<31:0>(v4710) + 0x180)
  t743 = (v4712 & 0x7fffff)
  t744 = (v4721 - v2836)
  t745 = (extract<31:0>(v4737) + zext<?>(v4731))
  t746 = (v4739 & 0x7fffff)
  t747 = (v4764 - v2900)
  t748 = (extract<31:0>(v4780) + zext<?>(v4774))
  t749 = extract<31:0>((0x208 + v5192))
  t750 = (v5194 & 0x7fffff)
  t751 = (v5199 - v2836)
  t752 = (extract<31:0>(v5215) + zext<?>(v5209))
  t753 = (v5217 & 0x7fffff)
  t754 = (v5242 - v2900)
  t755 = (extract<31:0>(v5260) + zext<?>(v5254))
  t756 = extract<31:0>((v5633 + v5192))
  t757 = (v5635 & 0x7fffff)
  t758 = (v5640 - 0xf0)
  t759 = (extract<31:0>(v5665) + extract<31:0>(v5663))
  t760 = (v5667 & 0x7fffff)
  t761 = (extract<31:0>(v5706) & extract<31:0>(v5663))
  t762 = (v5708 + extract<31:0>(v2953))
  t763 = extract<63:56>(v5758)
  t764 = extract<55:48>(v5758)
  t765 = extract<47:40>(v5758)
  t766 = extract<39:32>(v5758)
  t767 = extract<31:24>(v5758)
  t768 = extract<23:16>(v5758)
  t769 = extract<15:8>(v5758)
  t770 = extract<63:56>(v6061)
  t771 = extract<55:48>(v6061)
  t772 = extract<47:40>(v6061)
  t773 = extract<39:32>(v6061)
  t774 = extract<31:24>(v6061)
  t775 = extract<23:16>(v6061)
  t776 = extract<15:8>(v6061)
  t777 = extract<31:0>((v6635 + v6633))
  t778 = (v6637 & 0x7fffff)
  t779 = (v6640 - 0xf8)
  t780 = extract<31:0>((v6663 + v6665))
  t781 = (v6667 & 0x7fffff)
  t782 = (extract<31:0>(v6700) & extract<31:0>(v6663))
  t783 = (v6702 + extract<31:0>(v6710))
  t784 = extract<63:56>(v6791)
  t785 = extract<55:48>(v6791)
  t786 = extract<47:40>(v6791)
  t787 = extract<39:32>(v6791)
  t788 = extract<31:24>(v6791)
  t789 = extract<23:16>(v6791)
  t790 = extract<15:8>(v6791)
  t791 = extract<31:0>((0x10 + v6635))
  t792 = (v6832 & 0x7fffff)
  t793 = (v6835 - 0x10)
  t794 = extract<31:0>((v6858 + v6665))
  t795 = (v6860 & 0x7fffff)
  t796 = (extract<31:0>(v6893) & extract<31:0>(v6858))
  t797 = (v6895 + extract<31:0>(v6710))
  t798 = extract<63:56>(v6926)
  t799 = extract<55:48>(v6926)
  t800 = extract<47:40>(v6926)
  t801 = extract<39:32>(v6926)
  t802 = extract<31:24>(v6926)
  t803 = extract<23:16>(v6926)
  t804 = extract<15:8>(v6926)
  t805 = extract<63:56>(v6954)
  t806 = extract<55:48>(v6954)
  t807 = extract<47:40>(v6954)
  t808 = extract<39:32>(v6954)
  t809 = extract<31:24>(v6954)
  t810 = extract<23:16>(v6954)
  t811 = extract<15:8>(v6954)
  t812 = extract<31:0>((0x8 + v7231))
  t813 = (v7285 & 0x7fffff)
  t814 = (v7288 - 0x8)
  t815 = extract<31:0>((v7311 + v7313))
  t816 = (v7315 & 0x7fffff)
  t817 = (extract<31:0>(v7348) & extract<31:0>(v7311))
  t818 = (v7350 + extract<31:0>(v2953))
  t819 = extract<31:0>((v7776 + v7774))
  t820 = (v7778 & 0x7fffff)
  t821 = (v7783 - 0x210)
  t822 = extract<31:0>((v7806 + v7808))
  t823 = (v7810 & 0x7fffff)
  t824 = (extract<31:0>(v7843) & extract<31:0>(v7806))
  t825 = (v7845 + extract<31:0>(v7853))
  t826 = extract<31:0>((0x18 + v7776))
  t827 = (v8192 & 0x7fffff)
  t828 = (v8197 - 0x18)
  t829 = extract<31:0>((v8220 + v7808))
  t830 = (v8222 & 0x7fffff)
  t831 = (extract<31:0>(v8255) & extract<31:0>(v8220))
  t832 = (v8257 + extract<31:0>(v7853))
  t833 = (extract<31:0>(v8637) + 0x20)
  t834 = (v8639 & 0x7fffff)
  t835 = (v8648 - v2836)
  t836 = (extract<31:0>(v8664) + zext<?>(v8658))
  t837 = (v8666 & 0x7fffff)
  t838 = (v8691 - v2900)
  t839 = (extract<31:0>(v8707) + zext<?>(v8701))
  t840 = extract<31:0>((0x28 + v9083))
  t841 = (v9085 & 0x7fffff)
  t842 = (v9090 - 0x28)
  t843 = extract<31:0>((v9113 + v9115))
  t844 = (v9117 & 0x7fffff)
  t845 = (extract<31:0>(v9150) & extract<31:0>(v9113))
  t846 = (v9152 + extract<31:0>(v9160))
  t847 = extract<31:0>((0x48 + v9083))
  t848 = (v9491 & 0x7fffff)
  t849 = (v9494 - 0x48)
  t850 = extract<31:0>((v9517 + v9115))
  t851 = (v9519 & 0x7fffff)
  t852 = (extract<31:0>(v9552) & extract<31:0>(v9517))
  t853 = (v9554 + extract<31:0>(v9160))
  t854 = extract<31:0>((0x40 + v10029))
  t855 = (v10031 & 0x7fffff)
  t856 = (v10036 - 0x40)
  t857 = (extract<31:0>(v10061) + extract<31:0>(v10059))
  t858 = (v10063 & 0x7fffff)
  t859 = (extract<31:0>(v10102) & extract<31:0>(v10059))
  t860 = (v10104 + extract<31:0>(v2953))
  t861 = (v12504 - v12485)
  t862 = (extract<31:0>(v12539) + zext<?>(v12557))
  t863 = (v12563 + 0xffffffff)
  t864 = (v12865 - v12872)
  t865 = extract<63:56>(v13089)
  t866 = extract<55:48>(v13089)
  t867 = extract<47:40>(v13089)
  t868 = extract<39:32>(v13089)
  t869 = extract<31:24>(v13089)
  t870 = extract<23:16>(v13089)
  t871 = extract<15:8>(v13089)
  t872 = extract<63:56>(v13533)
  t873 = extract<55:48>(v13533)
  t874 = extract<47:40>(v13533)
  t875 = extract<39:32>(v13533)
  t876 = extract<31:24>(v13533)
  t877 = extract<23:16>(v13533)
  t878 = extract<15:8>(v13533)
  t879 = extract<63:56>(v13317)
  t880 = extract<55:48>(v13317)
  t881 = extract<47:40>(v13317)
  t882 = extract<39:32>(v13317)
  t883 = extract<31:24>(v13317)
  t884 = extract<23:16>(v13317)
  t885 = extract<15:8>(v13317)
  t886 = extract<63:56>(v13367)
  t887 = extract<55:48>(v13367)
  t888 = extract<47:40>(v13367)
  t889 = extract<39:32>(v13367)
  t890 = extract<31:24>(v13367)
  t891 = extract<23:16>(v13367)
  t892 = extract<15:8>(v13367)
  t893 = extract<63:56>(v13421)
  t894 = extract<55:48>(v13421)
  t895 = extract<47:40>(v13421)
  t896 = extract<39:32>(v13421)
  t897 = extract<31:24>(v13421)
  t898 = extract<23:16>(v13421)
  t899 = extract<15:8>(v13421)
  t900 = extract<63:56>(v13626)
  t901 = extract<55:48>(v13626)
  t902 = extract<47:40>(v13626)
  t903 = extract<39:32>(v13626)
  t904 = extract<31:24>(v13626)
  t905 = extract<23:16>(v13626)
  t906 = extract<15:8>(v13626)
  t907 = (0x66cefc53 + extract<31:0>(v13751))
  t908 = extract<31:0>(v13986)
  t909 = extract<63:56>(v14664)
  t910 = extract<55:48>(v14664)
  t911 = extract<47:40>(v14664)
  t912 = extract<39:32>(v14664)
  t913 = extract<31:24>(v14664)
  t914 = extract<23:16>(v14664)
  t915 = extract<15:8>(v14664)
  t916 = extract<63:56>(v14668)
  t917 = extract<55:48>(v14668)
  t918 = extract<47:40>(v14668)
  t919 = extract<31:24>(v14668)
  t920 = extract<23:16>(v14668)
  t921 = extract<15:8>(v14668)
  t922 = extract<63:56>(v14688)
  t923 = extract<55:48>(v14688)
  t924 = extract<47:40>(v14688)
  t925 = extract<31:24>(v14688)
  t926 = extract<23:16>(v14688)
  t927 = extract<15:8>(v14688)
  t928 = extract<63:56>(v14684)
  t929 = extract<55:48>(v14684)
  t930 = extract<47:40>(v14684)
  t931 = extract<39:32>(v14684)
  t932 = extract<31:24>(v14684)
  t933 = extract<23:16>(v14684)
  t934 = extract<15:8>(v14684)
  t935 = extract<63:56>(v14642)
  t936 = extract<55:48>(v14642)
  t937 = extract<47:40>(v14642)
  t938 = extract<39:32>(v14642)
  t939 = extract<31:24>(v14642)
  t940 = extract<23:16>(v14642)
  t941 = extract<15:8>(v14642)
  t942 = extract<63:56>(v14698)
  t943 = extract<55:48>(v14698)
  t944 = extract<47:40>(v14698)
  t945 = extract<39:32>(v14698)
  t946 = extract<31:24>(v14698)
  t947 = extract<23:16>(v14698)
  t948 = extract<15:8>(v14698)
  t949 = extract<63:56>(v14676)
  t950 = extract<55:48>(v14676)
  t951 = extract<47:40>(v14676)
  t952 = extract<39:32>(v14676)
  t953 = extract<31:24>(v14676)
  t954 = extract<23:16>(v14676)
  t955 = extract<15:8>(v14676)
  t956 = extract<63:56>(v14886)
  t957 = extract<55:48>(v14886)
  t958 = extract<47:40>(v14886)
  t959 = extract<39:32>(v14886)
  t960 = extract<31:24>(v14886)
  t961 = extract<23:16>(v14886)
  t962 = extract<15:8>(v14886)
  t963 = extract<63:56>(v14648)
  t964 = extract<55:48>(v14648)
  t965 = extract<47:40>(v14648)
  t966 = extract<39:32>(v14648)
  t967 = extract<31:24>(v14648)
  t968 = extract<23:16>(v14648)
  t969 = extract<15:8>(v14648)
  t970 = extract<63:56>(v14880)
  t971 = extract<55:48>(v14880)
  t972 = extract<47:40>(v14880)
  t973 = extract<39:32>(v14880)
  t974 = extract<31:24>(v14880)
  t975 = extract<23:16>(v14880)
  t976 = extract<15:8>(v14880)
  t977 = extract<63:56>(v14847)
  t978 = extract<55:48>(v14847)
  t979 = extract<47:40>(v14847)
  t980 = extract<39:32>(v14847)
  t981 = extract<31:24>(v14847)
  t982 = extract<23:16>(v14847)
  t983 = extract<15:8>(v14847)
  t984 = extract<63:56>(v14854)
  t985 = extract<55:48>(v14854)
  t986 = extract<47:40>(v14854)
  t987 = extract<39:32>(v14854)
  t988 = extract<31:24>(v14854)
  t989 = extract<23:16>(v14854)
  t990 = extract<15:8>(v14854)
  t991 = extract<63:56>(v14824)
  t992 = extract<55:48>(v14824)
  t993 = extract<47:40>(v14824)
  t994 = extract<39:32>(v14824)
  t995 = extract<31:24>(v14824)
  t996 = extract<23:16>(v14824)
  t997 = extract<15:8>(v14824)
  t998 = extract<63:56>(v14901)
  t999 = extract<55:48>(v14901)
  t1000 = extract<47:40>(v14901)
  t1001 = extract<39:32>(v14901)
  t1002 = extract<31:24>(v14901)
  t1003 = extract<23:16>(v14901)
  t1004 = extract<15:8>(v14901)
  t1005 = extract<63:56>(v14898)
  t1006 = extract<55:48>(v14898)
  t1007 = extract<47:40>(v14898)
  t1008 = extract<39:32>(v14898)
  t1009 = extract<31:24>(v14898)
  t1010 = extract<23:16>(v14898)
  t1011 = extract<15:8>(v14898)
  t1012 = extract<63:56>(v15093)
  t1013 = extract<55:48>(v15093)
  t1014 = extract<47:40>(v15093)
  t1015 = extract<39:32>(v15093)
  t1016 = extract<31:24>(v15093)
  t1017 = extract<23:16>(v15093)
  t1018 = extract<15:8>(v15093)
  t1019 = extract<63:56>(v14889)
  t1020 = extract<55:48>(v14889)
  t1021 = extract<47:40>(v14889)
  t1022 = extract<39:32>(v14889)
  t1023 = extract<31:24>(v14889)
  t1024 = extract<23:16>(v14889)
  t1025 = extract<15:8>(v14889)
  t1026 = extract<63:56>(v14895)
  t1027 = extract<55:48>(v14895)
  t1028 = extract<47:40>(v14895)
  t1029 = extract<39:32>(v14895)
  t1030 = extract<31:24>(v14895)
  t1031 = extract<23:16>(v14895)
  t1032 = extract<15:8>(v14895)
  t1033 = extract<63:56>(v14883)
  t1034 = extract<55:48>(v14883)
  t1035 = extract<47:40>(v14883)
  t1036 = extract<39:32>(v14883)
  t1037 = extract<31:24>(v14883)
  t1038 = extract<23:16>(v14883)
  t1039 = extract<15:8>(v14883)
  t1040 = (v17531 - v17538)
  t1041 = extract<31:0>(v17555)
  t1042 = ((v17553 == 1) ? 0x1 : 0x0)
  t1043 = (v17618 - v17625)
  t1044 = extract<31:0>(v17642)
  t1045 = extract<63:56>(v17356)
  t1046 = extract<55:48>(v17356)
  t1047 = extract<47:40>(v17356)
  t1048 = extract<39:32>(v17356)
  t1049 = extract<31:24>(v17356)
  t1050 = extract<23:16>(v17356)
  t1051 = extract<15:8>(v17356)
  t1052 = (v17713 - v17720)
  t1053 = ((v17728 == 1) ? 0x1 : 0x0)
  t1054 = extract<31:0>(v17732)
  t1055 = (v17741 & v17557)
  t1056 = extract<63:56>(v17831)
  t1057 = extract<55:48>(v17831)
  t1058 = extract<47:40>(v17831)
  t1059 = extract<39:32>(v17831)
  t1060 = extract<31:24>(v17831)
  t1061 = extract<23:16>(v17831)
  t1062 = extract<15:8>(v17831)
  t1063 = extract<63:56>(v18931)
  t1064 = extract<55:48>(v18931)
  t1065 = extract<47:40>(v18931)
  t1066 = extract<39:32>(v18931)
  t1067 = extract<31:24>(v18931)
  t1068 = extract<23:16>(v18931)
  t1069 = extract<15:8>(v18931)
  t1070 = extract<63:56>(v19019)
  t1071 = extract<55:48>(v19019)
  t1072 = extract<47:40>(v19019)
  t1073 = extract<39:32>(v19019)
  t1074 = extract<31:24>(v19019)
  t1075 = extract<23:16>(v19019)
  t1076 = extract<15:8>(v19019)
  t1077 = extract<63:56>(v19087)
  t1078 = extract<55:48>(v19087)
  t1079 = extract<47:40>(v19087)
  t1080 = extract<39:32>(v19087)
  t1081 = extract<31:24>(v19087)
  t1082 = extract<23:16>(v19087)
  t1083 = extract<15:8>(v19087)
  t1084 = ((((v17553 == 1) ? 0x1 : 0x0) & ((v17728 == 1) ? 0x1 : 0x0)) & ((v17640 == 1) ? 0x1 : 0x0))
  t1085 = zext<?>(v19628)
  t1086 = (v19608 & v19618)
  t1087 = extract<31:0>(v21048)
  t1088 = extract<31:0>(v21077)
  t1089 = extract<31:0>(v21088)
  t1090 = (v21198 >> 0x8)
  t1091 = (v21201 - 0xdf4018)
  t1092 = (extract<31:0>(v21294) - 0xc3a5cff3)
  t1093 = extract<63:56>(v21433)
  t1094 = extract<55:48>(v21433)
  t1095 = extract<47:40>(v21433)
  t1096 = extract<39:32>(v21433)
  t1097 = extract<31:24>(v21433)
  t1098 = extract<23:16>(v21433)
  t1099 = extract<15:8>(v21433)
  t1100 = extract<63:56>(v21583)
  t1101 = extract<55:48>(v21583)
  t1102 = extract<47:40>(v21583)
  t1103 = extract<39:32>(v21583)
  t1104 = extract<31:24>(v21583)
  t1105 = extract<23:16>(v21583)
  t1106 = extract<15:8>(v21583)
  t1107 = (v21780 - v21787)
  t1108 = (extract<31:0>(v21824) & extract<31:0>(v21898))
  t1109 = extract<63:56>(v21901)
  t1110 = extract<55:48>(v21901)
  t1111 = extract<47:40>(v21901)
  t1112 = extract<39:32>(v21901)
  t1113 = extract<31:24>(v21900)
  t1114 = extract<23:16>(v21900)
  t1115 = extract<15:8>(v21900)
  t1116 = extract<63:56>(v21925)
  t1117 = extract<55:48>(v21925)
  t1118 = extract<47:40>(v21925)
  t1119 = extract<39:32>(v21925)
  t1120 = extract<31:24>(v21925)
  t1121 = extract<23:16>(v21925)
  t1122 = extract<15:8>(v21925)
  t1123 = extract<63:56>(v21953)
  t1124 = extract<55:48>(v21953)
  t1125 = extract<47:40>(v21953)
  t1126 = extract<39:32>(v21953)
  t1127 = extract<31:24>(v21953)
  t1128 = extract<23:16>(v21953)
  t1129 = extract<15:8>(v21953)
  t1130 = (v22061 - v22055)
  t1131 = (extract<31:0>(v22068) + zext<?>(v22077))
  t1132 = extract<63:56>(v22252)
  t1133 = extract<55:48>(v22252)
  t1134 = extract<47:40>(v22252)
  t1135 = extract<39:32>(v22252)
  t1136 = extract<31:24>(v22252)
  t1137 = extract<23:16>(v22252)
  t1138 = extract<15:8>(v22252)
  t1139 = extract<63:56>(v22326)
  t1140 = extract<55:48>(v22326)
  t1141 = extract<47:40>(v22326)
  t1142 = extract<39:32>(v22326)
  t1143 = extract<31:24>(v22326)
  t1144 = extract<23:16>(v22326)
  t1145 = extract<15:8>(v22326)
  t1146 = extract<63:56>(v23406)
  t1147 = extract<55:48>(v23406)
  t1148 = extract<47:40>(v23406)
  t1149 = extract<39:32>(v23406)
  t1150 = extract<31:24>(v23406)
  t1151 = extract<23:16>(v23406)
  t1152 = extract<15:8>(v23406)
  t1153 = extract<63:56>(v23310)
  t1154 = extract<55:48>(v23310)
  t1155 = extract<47:40>(v23310)
  t1156 = extract<39:32>(v23310)
  t1157 = extract<31:24>(v23310)
  t1158 = extract<23:16>(v23310)
  t1159 = extract<15:8>(v23310)
  t1160 = extract<63:56>(v23497)
  t1161 = extract<55:48>(v23497)
  t1162 = extract<47:40>(v23497)
  t1163 = extract<39:32>(v23497)
  t1164 = extract<31:24>(v23497)
  t1165 = extract<23:16>(v23497)
  t1166 = extract<15:8>(v23497)
  t1167 = extract<63:56>(v23535)
  t1168 = extract<55:48>(v23535)
  t1169 = extract<47:40>(v23535)
  t1170 = extract<39:32>(v23535)
  t1171 = extract<31:24>(v23535)
  t1172 = extract<23:16>(v23535)
  t1173 = extract<15:8>(v23535)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b4a19a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d34305: mov rbp, rsp
    rbp = v2803;

    // 0x180d3430f: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180d34317: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180d3431f: mov r9, qword ptr [r12 + 0x1ac]
    r9 = v2764;

    // 0x180d3432c: mov eax, ecx
    rax = t1;

    // 0x180d3432e: and eax, ebx
    rax = t2;

    // 0x180d34338: lea r14d, [rcx + rax]
    r14 = t3;

    // 0x180d3433c: and r14d, ebx
    r14 = t4;

    // 0x180d3433f: mov rdx, rcx
    rdx = v2827;

    // 0x180d34342: mov r8, rcx
    r8 = v2827;

    // 0x180d34349: shr rdx, 0x17
    rdx = t5;

    // 0x180d3434d: mov ecx, edx
    rcx = t6;

    // 0x180d34353: and ecx, ebx
    rcx = t7;

    // 0x180d3435d: setb cl
    rcx = t8;

    // 0x180d34360: lea eax, [rcx + rdx]
    rax = t9;

    // 0x180d34363: mov rdx, rax
    rdx = v2933;

    // 0x180d34366: shl rdx, 0x17
    rdx = t10;

    // 0x180d3436a: or r14, rdx
    r14 = t11;

    // 0x180d3436d: mov rdx, r8
    rdx = v2866;

    // 0x180d34370: shr rdx, 0x2e
    rdx = t12;

    // 0x180d34374: mov r8, rdx
    r8 = v2953;

    // 0x180d34382: sete dl
    rdx = t13;

    // 0x180d34385: and edx, ecx
    rdx = t14;

    // 0x180d34387: add edx, r8d
    rdx = t15;

    // 0x180d3438a: shl rdx, 0x2e
    rdx = t16;

    // 0x180d34398: and r14, rax
    r14 = t17;

    // 0x180d3439b: or r14, rdx
    r14 = t18;

    // 0x180d343b7: mov r10, rcx
    r10 = v3057;

    // 0x180d343c8: mov rdx, rdi
    rdx = v2825;

    // 0x180d343cb: xor rdx, rax
    rdx = v3072;

    // 0x180d343d2: mov rcx, rdx
    rcx = v3083;

    // 0x180d343d9: mov rsi, rdx
    rsi = v3083;

    // 0x180d343ea: mov r8, rsi
    r8 = v3119;

    // 0x180d343f7: mov rdx, rdi
    rdx = v2825;

    // 0x180d343fa: xor rdx, rax
    rdx = v3125;

    // 0x180d34401: mov rcx, rdx
    rcx = v3136;

    // 0x180d34408: mov rsi, rdx
    rsi = v3136;

    // 0x180d3441d: sub r11, r14
    r11 = t19;

    // 0x180d34420: imul r11, r10
    r11 = v3178;

    // 0x180d34424: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180d3443d: imul rax, rcx
    rax = t20;

    // 0x180d34448: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180d3445e: imul rax, rcx
    rax = t21;

    // 0x180d34486: mov r13, rdi
    r13 = v2825;

    // 0x180d34499: mov r15, rdi
    r15 = v2825;

    // 0x180d344a4: mov rax, rdi
    rax = v2825;

    // 0x180d344af: mov rax, rdi
    rax = v2825;

    // 0x180d344b2: mov rdx, rdi
    rdx = v2825;

    // 0x180d344bd: mov rax, r8
    rax = v3123;

    // 0x180d344dd: xor rdi, rsi
    rdi = v3411;

    // 0x180d344e4: mov rcx, rdi
    rcx = v3420;

    // 0x180d344eb: mov r8, rdi
    r8 = v3420;

    // 0x180d34521: mov r8, rdx
    r8 = v3370;

    // 0x180d34524: xor r8, rdi
    r8 = v3490;

    // 0x180d3452b: mov rcx, r8
    rcx = v3501;

    // 0x180d34532: mov r9, r8
    r9 = v3501;

    // 0x180d345d5: mov r9, qword ptr [rbp - 0x28]
    r9 = v3372;

    // 0x180d34606: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3350;

    // 0x180d3460d: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x180d34618: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x180d34624: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180d34630: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180d3463f: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180d3464e: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180d3466c: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x180d3467b: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x180d34699: mov rdi, qword ptr [r12 + 0x1a4]
    rdi = v2749;

    // 0x180d346a8: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x180d346ad: mov r8, qword ptr [rbp - 0x110]
    r8 = v3205;

    // 0x180d346e9: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3235;

    // 0x180d346f0: lea rax, [rcx + r10]
    rax = t22;

    // 0x180d34703: sub rcx, rax
    rcx = v4071;

    // 0x180d3470d: add rdi, rcx
    rdi = t23;

    // 0x180d34717: mov r11, qword ptr [rbp - 0x78]
    r11 = v2827;

    // 0x180d3471b: lea edx, [r11 + 0x1f8]
    rdx = t24;

    // 0x180d34727: and edx, eax
    rdx = t25;

    // 0x180d34729: mov r9d, dword ptr [rbp - 0x54]
    r9 = t2;

    // 0x180d34730: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2879;

    // 0x180d34734: mov ecx, edi
    rcx = t26;

    // 0x180d34736: adc ecx, 0
    rcx = t27;

    // 0x180d34739: mov esi, ecx
    rsi = t27;

    // 0x180d3473b: shl rcx, 0x17
    rcx = t28;

    // 0x180d3473f: or rdx, rcx
    rdx = t29;

    // 0x180d34742: and esi, eax
    rsi = t30;

    // 0x180d34744: mov ebx, dword ptr [rbp - 0x64]
    rbx = t7;

    // 0x180d34749: mov r8, qword ptr [rbp - 0x20]
    r8 = v2953;

    // 0x180d3474d: mov ecx, r8d
    rcx = t31;

    // 0x180d34750: adc ecx, 0
    rcx = t32;

    // 0x180d34753: shl rcx, 0x2e
    rcx = t33;

    // 0x180d34757: and rdx, r13
    rdx = t34;

    // 0x180d3475a: or rdx, rcx
    rdx = t35;

    // 0x180d34761: mov rsi, rax
    rsi = v4240;

    // 0x180d34764: sub rsi, rdx
    rsi = t36;

    // 0x180d34767: mov r15, qword ptr [rbp - 0x18]
    r15 = v3057;

    // 0x180d3476b: imul rsi, r15
    rsi = v4244;

    // 0x180d3476f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2829;

    // 0x180d3477c: shr r10, cl
    r10 = t37;

    // 0x180d34783: lea esi, [r11 + 0x170]
    rsi = t38;

    // 0x180d34790: and esi, r10d
    rsi = t39;

    // 0x180d34796: mov ecx, edi
    rcx = t40;

    // 0x180d34798: adc ecx, 0
    rcx = t41;

    // 0x180d3479b: mov edx, ecx
    rdx = t41;

    // 0x180d3479d: shl rcx, 0x17
    rcx = t42;

    // 0x180d347a1: or rsi, rcx
    rsi = t43;

    // 0x180d347a4: and edx, r10d
    rdx = t44;

    // 0x180d347a9: mov r11d, ebx
    r11 = t7;

    // 0x180d347ac: mov ecx, r8d
    rcx = t45;

    // 0x180d347af: adc ecx, 0
    rcx = t46;

    // 0x180d347b2: shl rcx, 0x2e
    rcx = t47;

    // 0x180d347b6: and rsi, r13
    rsi = t48;

    // 0x180d347b9: or rsi, rcx
    rsi = t49;

    // 0x180d347c3: mov rcx, rax
    rcx = v4240;

    // 0x180d347c6: sub rcx, rsi
    rcx = t50;

    // 0x180d347c9: imul rcx, r15
    rcx = v4406;

    // 0x180d347cd: mov rax, qword ptr [rbp - 0x10]
    rax = v3370;

    // 0x180d347d9: mov r14, qword ptr [rbp - 0x70]
    r14 = v3274;

    // 0x180d34800: mov rax, qword ptr [rbp - 0x48]
    rax = v3330;

    // 0x180d34817: mov r15, qword ptr [rbp - 8]
    r15 = v3294;

    // 0x180d3483a: mov r8, qword ptr [rbp - 0x28]
    r8 = v3372;

    // 0x180d3486f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3350;

    // 0x180d34893: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2827;

    // 0x180d34897: add esi, 0x180
    rsi = t51;

    // 0x180d3489d: and esi, r13d
    rsi = t52;

    // 0x180d348a3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2879;

    // 0x180d348a7: adc edi, 0
    rdi = t53;

    // 0x180d348aa: mov ebx, edi
    rbx = t53;

    // 0x180d348ac: shl rdi, 0x17
    rdi = t54;

    // 0x180d348b0: or rsi, rdi
    rsi = t55;

    // 0x180d348b3: and ebx, r13d
    rbx = t56;

    // 0x180d348b9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2953;

    // 0x180d348bd: adc edi, 0
    rdi = t57;

    // 0x180d348c0: shl rdi, 0x2e
    rdi = t58;

    // 0x180d348c4: and rsi, r8
    rsi = t59;

    // 0x180d348c7: or rsi, rdi
    rsi = t60;

    // 0x180d348ce: sub rdi, rsi
    rdi = t61;

    // 0x180d348d1: imul rdi, qword ptr [rbp - 0x18]
    rdi = v4814;

    // 0x180d348dc: mov r9, qword ptr [rbp - 0x10]
    r9 = v3370;

    // 0x180d34951: mov rax, qword ptr [rbp - 0x28]
    rax = v3372;

    // 0x180d34983: mov r10, qword ptr [rbp - 0x90]
    r10 = v4386;

    // 0x180d349a7: mov r12, qword ptr [rbp - 0x40]
    r12 = v3350;

    // 0x180d349d0: mov r13, qword ptr [rbp - 0x78]
    r13 = v2827;

    // 0x180d349d4: lea eax, [r13 + 0x208]
    rax = t62;

    // 0x180d349e0: and eax, esi
    rax = t63;

    // 0x180d349e5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2879;

    // 0x180d349e9: adc ecx, 0
    rcx = t64;

    // 0x180d349ec: mov edx, ecx
    rdx = t64;

    // 0x180d349ee: shl rcx, 0x17
    rcx = t65;

    // 0x180d349f2: or rax, rcx
    rax = t66;

    // 0x180d349f5: and edx, esi
    rdx = t67;

    // 0x180d34a00: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2953;

    // 0x180d34a04: adc ecx, 0
    rcx = t68;

    // 0x180d34a07: shl rcx, 0x2e
    rcx = t69;

    // 0x180d34a0b: and rax, r9
    rax = t70;

    // 0x180d34a0e: or rax, rcx
    rax = t71;

    // 0x180d34a15: sub rcx, rax
    rcx = t72;

    // 0x180d34a18: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5294;

    // 0x180d34a1d: mov r8, qword ptr [rbp - 0x10]
    r8 = v3370;

    // 0x180d34a2a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3274;

    // 0x180d34a4b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3330;

    // 0x180d34a66: mov r9, qword ptr [rbp - 8]
    r9 = v3294;

    // 0x180d34a97: mov r10, qword ptr [rbp - 0x28]
    r10 = v3372;

    // 0x180d34b03: lea r10d, [rax + r13]
    r10 = t73;

    // 0x180d34b0c: and r10d, edi
    r10 = t74;

    // 0x180d34b14: setb cl
    rcx = t75;

    // 0x180d34b17: mov rax, qword ptr [rbp - 0x50]
    rax = v2879;

    // 0x180d34b1b: add eax, ecx
    rax = t76;

    // 0x180d34b1d: mov rdx, rax
    rdx = v5668;

    // 0x180d34b20: shl rdx, 0x17
    rdx = t77;

    // 0x180d34b24: or r10, rdx
    r10 = t78;

    // 0x180d34b2e: sete dl
    rdx = t79;

    // 0x180d34b31: and edx, ecx
    rdx = t80;

    // 0x180d34b33: add edx, dword ptr [rbp - 0x20]
    rdx = t81;

    // 0x180d34b36: shl rdx, 0x2e
    rdx = t82;

    // 0x180d34b3a: and r10, rsi
    r10 = t83;

    // 0x180d34b3d: or r10, rdx
    r10 = t84;

    // 0x180d34b44: sub rax, r10
    rax = t85;

    // 0x180d34b47: mov r15, qword ptr [rbp - 0x18]
    r15 = v3057;

    // 0x180d34b4b: imul rax, r15
    rax = v5748;

    // 0x180d34b5b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3370;

    // 0x180d34b63: mov r12, qword ptr [rbp - 0x70]
    r12 = v3274;

    // 0x180d34b82: mov r14, qword ptr [rbp - 0x48]
    r14 = v3330;

    // 0x180d34b9d: mov r11, qword ptr [rbp - 8]
    r11 = v3294;

    // 0x180d34bbb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3372;

    // 0x180d34be3: mov rax, qword ptr [rbp - 0x40]
    rax = v3350;

    // 0x180d34c09: sub rax, r13
    rax = t86;

    // 0x180d34c0c: imul rax, r15
    rax = v6053;

    // 0x180d34c17: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3370;

    // 0x180d34c29: mov rdx, rcx
    rdx = v6076;

    // 0x180d34c96: mov rax, qword ptr [rbp - 0x28]
    rax = v3372;

    // 0x180d34ca4: mov rax, qword ptr [rbp - 0x40]
    rax = v3350;

    // 0x180d34ce2: mov r15, qword ptr [rbp - 0x88]
    r15 = v5758;

    // 0x180d34d92: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2827;

    // 0x180d34d96: lea edx, [rbx + rax]
    rdx = t87;

    // 0x180d34d99: and edx, r15d
    rdx = t88;

    // 0x180d34da0: setb sil
    rsi = t89;

    // 0x180d34da4: mov r8, qword ptr [rbp - 0x50]
    r8 = v2879;

    // 0x180d34da8: lea eax, [rsi + r8]
    rax = t90;

    // 0x180d34dac: mov rdi, rax
    rdi = v6668;

    // 0x180d34daf: shl rdi, 0x17
    rdi = t91;

    // 0x180d34db3: or rdx, rdi
    rdx = t92;

    // 0x180d34dbd: sete dil
    rdi = t93;

    // 0x180d34dc1: and edi, esi
    rdi = t94;

    // 0x180d34dc3: mov r11, qword ptr [rbp - 0x20]
    r11 = v2953;

    // 0x180d34dc7: add edi, r11d
    rdi = t95;

    // 0x180d34dca: shl rdi, 0x2e
    rdi = t96;

    // 0x180d34dce: and rdx, r9
    rdx = t97;

    // 0x180d34dd1: or rdx, rdi
    rdx = t98;

    // 0x180d34de9: mov rax, r10
    rax = v6777;

    // 0x180d34dec: sub rax, rdx
    rax = t99;

    // 0x180d34def: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3057;

    // 0x180d34df3: imul rax, rsi
    rax = v6781;

    // 0x180d34dfe: mov rax, qword ptr [rbp - 0x98]
    rax = v2829;

    // 0x180d34e10: lea ecx, [rbx + 0x10]
    rcx = t100;

    // 0x180d34e13: and ecx, r15d
    rcx = t101;

    // 0x180d34e1b: setb al
    rax = t102;

    // 0x180d34e1e: lea edi, [rax + r8]
    rdi = t103;

    // 0x180d34e22: mov r8, rdi
    r8 = v6861;

    // 0x180d34e25: shl r8, 0x17
    r8 = t104;

    // 0x180d34e29: or rcx, r8
    rcx = t105;

    // 0x180d34e35: sete r8b
    r8 = t106;

    // 0x180d34e39: and r8d, eax
    r8 = t107;

    // 0x180d34e3c: add r8d, r11d
    r8 = t108;

    // 0x180d34e3f: shl r8, 0x2e
    r8 = t109;

    // 0x180d34e43: and rcx, r9
    rcx = t110;

    // 0x180d34e46: or rcx, r8
    rcx = t111;

    // 0x180d34e50: mov rax, r10
    rax = v6777;

    // 0x180d34e53: sub rax, rcx
    rax = t112;

    // 0x180d34e56: imul rax, rsi
    rax = v6946;

    // 0x180d34e67: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3370;

    // 0x180d34e70: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3274;

    // 0x180d34e94: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3330;

    // 0x180d34eae: mov rax, qword ptr [rbp - 8]
    rax = v3294;

    // 0x180d34ed2: mov rax, qword ptr [rbp - 0x28]
    rax = v3372;

    // 0x180d34f0e: mov r8, qword ptr [rbp - 0x40]
    r8 = v3350;

    // 0x180d34f16: mov rax, qword ptr [rbp - 0x78]
    rax = v2827;

    // 0x180d34f1a: mov r9, qword ptr [rbp - 0x90]
    r9 = v6061;

    // 0x180d34f43: lea r15d, [rax + 8]
    r15 = t113;

    // 0x180d34f47: and r15d, r13d
    r15 = t114;

    // 0x180d34f51: setb r8b
    r8 = t115;

    // 0x180d34f55: mov rax, qword ptr [rbp - 0x50]
    rax = v2879;

    // 0x180d34f59: lea r9d, [r8 + rax]
    r9 = t116;

    // 0x180d34f5d: mov r10, r9
    r10 = v7316;

    // 0x180d34f60: shl r10, 0x17
    r10 = t117;

    // 0x180d34f64: or r15, r10
    r15 = t118;

    // 0x180d34f71: sete r10b
    r10 = t119;

    // 0x180d34f75: and r10d, r8d
    r10 = t120;

    // 0x180d34f78: add r10d, dword ptr [rbp - 0x20]
    r10 = t121;

    // 0x180d34f7c: shl r10, 0x2e
    r10 = t122;

    // 0x180d34f80: and r15, r11
    r15 = t123;

    // 0x180d34f83: or r15, r10
    r15 = t124;

    // 0x180d34f8a: sub r12, r15
    r12 = t125;

    // 0x180d34f8d: imul r12, qword ptr [rbp - 0x18]
    r12 = v7390;

    // 0x180d34f92: mov rax, qword ptr [rbp - 0x10]
    rax = v3370;

    // 0x180d34fe2: mov rax, qword ptr [rbp - 0xa0]
    rax = v6791;

    // 0x180d34fed: mov rax, qword ptr [rbp - 8]
    rax = v3294;

    // 0x180d3501c: mov rax, qword ptr [rbp - 0x28]
    rax = v3372;

    // 0x180d3505f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6926;

    // 0x180d35066: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6954;

    // 0x180d3509e: mov r14, qword ptr [rbp - 0x78]
    r14 = v2827;

    // 0x180d350a2: lea r11d, [r14 + rcx]
    r11 = t126;

    // 0x180d350ac: and r11d, r10d
    r11 = t127;

    // 0x180d350b4: setb dl
    rdx = t128;

    // 0x180d350b7: mov r12, qword ptr [rbp - 0x50]
    r12 = v2879;

    // 0x180d350bb: lea ecx, [rdx + r12]
    rcx = t129;

    // 0x180d350bf: mov rsi, rcx
    rsi = v7811;

    // 0x180d350c2: shl rsi, 0x17
    rsi = t130;

    // 0x180d350c6: or r11, rsi
    r11 = t131;

    // 0x180d350d1: sete sil
    rsi = t132;

    // 0x180d350d5: and esi, edx
    rsi = t133;

    // 0x180d350d7: mov r15, qword ptr [rbp - 0x20]
    r15 = v2953;

    // 0x180d350db: add esi, r15d
    rsi = t134;

    // 0x180d350de: shl rsi, 0x2e
    rsi = t135;

    // 0x180d350e2: and r11, rax
    r11 = t136;

    // 0x180d350e5: or r11, rsi
    r11 = t137;

    // 0x180d350ec: sub rcx, r11
    rcx = t138;

    // 0x180d350ef: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7887;

    // 0x180d350f9: mov rax, qword ptr [rbp - 0x10]
    rax = v3370;

    // 0x180d35101: mov r13, qword ptr [rbp - 0x70]
    r13 = v3274;

    // 0x180d3511c: mov rax, qword ptr [rbp - 0x48]
    rax = v3330;

    // 0x180d35133: mov rax, qword ptr [rbp - 8]
    rax = v3294;

    // 0x180d35155: mov rax, qword ptr [rbp - 0x28]
    rax = v3372;

    // 0x180d35185: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3350;

    // 0x180d351ad: lea eax, [r14 + 0x18]
    rax = t139;

    // 0x180d351b7: and eax, r8d
    rax = t140;

    // 0x180d351bf: setb cl
    rcx = t141;

    // 0x180d351c2: lea edx, [rcx + r12]
    rdx = t142;

    // 0x180d351c6: mov rsi, rdx
    rsi = v8223;

    // 0x180d351c9: shl rsi, 0x17
    rsi = t143;

    // 0x180d351cd: or rax, rsi
    rax = t144;

    // 0x180d351d8: sete sil
    rsi = t145;

    // 0x180d351dc: and esi, ecx
    rsi = t146;

    // 0x180d351de: add esi, r15d
    rsi = t147;

    // 0x180d351e1: shl rsi, 0x2e
    rsi = t148;

    // 0x180d351e5: and rax, rdi
    rax = t149;

    // 0x180d351e8: or rax, rsi
    rax = t150;

    // 0x180d351ef: sub rcx, rax
    rcx = t151;

    // 0x180d351f2: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8297;

    // 0x180d351fc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3370;

    // 0x180d3521c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3330;

    // 0x180d35237: mov r9, qword ptr [rbp - 8]
    r9 = v3294;

    // 0x180d3526e: mov r9, qword ptr [rbp - 0x28]
    r9 = v3372;

    // 0x180d352b0: mov r13, qword ptr [rbp - 0x40]
    r13 = v3350;

    // 0x180d352d9: mov rax, qword ptr [rbp - 0x78]
    rax = v2827;

    // 0x180d352dd: add eax, 0x20
    rax = t152;

    // 0x180d352e0: and eax, r12d
    rax = t153;

    // 0x180d352e6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2879;

    // 0x180d352ea: adc ecx, 0
    rcx = t154;

    // 0x180d352ed: mov edx, ecx
    rdx = t154;

    // 0x180d352ef: shl rcx, 0x17
    rcx = t155;

    // 0x180d352f3: or rax, rcx
    rax = t156;

    // 0x180d352f6: and edx, r12d
    rdx = t157;

    // 0x180d352fc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2953;

    // 0x180d35300: adc ecx, 0
    rcx = t158;

    // 0x180d35303: shl rcx, 0x2e
    rcx = t159;

    // 0x180d35307: and rax, rsi
    rax = t160;

    // 0x180d3530a: or rax, rcx
    rax = t161;

    // 0x180d35311: sub rcx, rax
    rcx = t162;

    // 0x180d35314: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8741;

    // 0x180d35319: mov r8, qword ptr [rbp - 0x10]
    r8 = v3370;

    // 0x180d35326: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3274;

    // 0x180d35347: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3330;

    // 0x180d35362: mov r9, qword ptr [rbp - 8]
    r9 = v3294;

    // 0x180d35393: mov r12, qword ptr [rbp - 0x28]
    r12 = v3372;

    // 0x180d353ff: mov r14, qword ptr [rbp - 0x78]
    r14 = v2827;

    // 0x180d35403: lea ecx, [r14 + 0x28]
    rcx = t163;

    // 0x180d3540c: and ecx, eax
    rcx = t164;

    // 0x180d35413: setb al
    rax = t165;

    // 0x180d35416: mov r15, qword ptr [rbp - 0x50]
    r15 = v2879;

    // 0x180d3541a: lea edx, [rax + r15]
    rdx = t166;

    // 0x180d3541e: mov rsi, rdx
    rsi = v9118;

    // 0x180d35421: shl rsi, 0x17
    rsi = t167;

    // 0x180d35425: or rcx, rsi
    rcx = t168;

    // 0x180d35430: sete sil
    rsi = t169;

    // 0x180d35434: and esi, eax
    rsi = t170;

    // 0x180d35436: mov r11, qword ptr [rbp - 0x20]
    r11 = v2953;

    // 0x180d3543a: add esi, r11d
    rsi = t171;

    // 0x180d3543d: shl rsi, 0x2e
    rsi = t172;

    // 0x180d35441: and rcx, rdi
    rcx = t173;

    // 0x180d35444: mov rdx, rdi
    rdx = v9056;

    // 0x180d35447: or rcx, rsi
    rcx = t174;

    // 0x180d3544e: sub r13, rcx
    r13 = t175;

    // 0x180d35451: imul r13, qword ptr [rbp - 0x18]
    r13 = v9196;

    // 0x180d35456: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3370;

    // 0x180d35461: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3274;

    // 0x180d3548a: mov rax, qword ptr [rbp - 0x48]
    rax = v3330;

    // 0x180d354a3: mov rax, qword ptr [rbp - 8]
    rax = v3294;

    // 0x180d354fb: mov rax, qword ptr [rbp - 0x40]
    rax = v3350;

    // 0x180d35513: lea edi, [r14 + 0x48]
    rdi = t176;

    // 0x180d35517: and edi, r12d
    rdi = t177;

    // 0x180d3551f: setb al
    rax = t178;

    // 0x180d35522: lea r8d, [rax + r15]
    r8 = t179;

    // 0x180d35526: mov r9, r8
    r9 = v9520;

    // 0x180d35529: shl r9, 0x17
    r9 = t180;

    // 0x180d3552d: or rdi, r9
    rdi = t181;

    // 0x180d3553a: sete r9b
    r9 = t182;

    // 0x180d3553e: and r9d, eax
    r9 = t183;

    // 0x180d35541: add r9d, r11d
    r9 = t184;

    // 0x180d35544: shl r9, 0x2e
    r9 = t185;

    // 0x180d35548: and rdi, rdx
    rdi = t186;

    // 0x180d3554b: or rdi, r9
    rdi = t187;

    // 0x180d35554: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3370;

    // 0x180d3555d: mov r8, qword ptr [rbp - 0x70]
    r8 = v3274;

    // 0x180d3558f: sub r15, rdi
    r15 = t188;

    // 0x180d35592: imul r15, qword ptr [rbp - 0x18]
    r15 = v9674;

    // 0x180d355bc: mov r14, r11
    r14 = v9745;

    // 0x180d355c3: or r8, r14
    r8 = v9702;

    // 0x180d355c6: mov r14, qword ptr [rbp - 8]
    r14 = v3294;

    // 0x180d355ec: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3330;

    // 0x180d3565c: or r8, rcx
    r8 = v10004;

    // 0x180d35663: mov r12, qword ptr [rbp - 0x78]
    r12 = v2827;

    // 0x180d35667: lea esi, [r12 + 0x40]
    rsi = t189;

    // 0x180d35671: and esi, ecx
    rsi = t190;

    // 0x180d35678: setb cl
    rcx = t191;

    // 0x180d3567b: mov r8, qword ptr [rbp - 0x50]
    r8 = v2879;

    // 0x180d3567f: add r8d, ecx
    r8 = t192;

    // 0x180d35682: mov rdi, r8
    rdi = v10064;

    // 0x180d35685: shl rdi, 0x17
    rdi = t193;

    // 0x180d35689: or rsi, rdi
    rsi = t194;

    // 0x180d35695: sete dil
    rdi = t195;

    // 0x180d35699: and edi, ecx
    rdi = t196;

    // 0x180d3569b: add edi, dword ptr [rbp - 0x20]
    rdi = t197;

    // 0x180d3569e: shl rdi, 0x2e
    rdi = t198;

    // 0x180d356a2: and rsi, r10
    rsi = t199;

    // 0x180d356a5: or rsi, rdi
    rsi = t200;

    // 0x180d356ac: sub rdi, rsi
    rdi = t201;

    // 0x180d356af: imul rdi, qword ptr [rbp - 0x18]
    rdi = v10144;

    // 0x180d356c1: mov r15, qword ptr [rbp - 0x98]
    r15 = v2829;

    // 0x180d356f4: add rcx, r12
    rcx = t202;

    // 0x180d356f7: sub rcx, rsi
    rcx = t203;

    // 0x180d356fa: sub rcx, rdi
    rcx = t204;

    // 0x180d35707: add r8, rcx
    r8 = t205;

    // 0x180d35717: mov r11, qword ptr [rbp - 0x48]
    r11 = v3330;

    // 0x180d35726: mov r10, qword ptr [rbp - 8]
    r10 = v3294;

    // 0x180d35737: mov r14, r11
    r14 = v10273;

    // 0x180d35753: mov r11, qword ptr [rbp - 0x28]
    r11 = v3372;

    // 0x180d35768: mov rbx, r14
    rbx = v10308;

    // 0x180d3576f: mov r14, rbx
    r14 = v10385;

    // 0x180d3578a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3350;

    // 0x180d357b0: lea rcx, [rdi + rsi]
    rcx = t206;

    // 0x180d357b4: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3939;

    // 0x180d357c2: add rdx, rax
    rdx = v10489;

    // 0x180d357d3: mov rbx, r15
    rbx = v10165;

    // 0x180d357dd: mov rax, qword ptr [rbp - 0xb0]
    rax = v3965;

    // 0x180d357e4: sub rax, r15
    rax = t207;

    // 0x180d357e7: add rcx, rax
    rcx = t208;

    // 0x180d357ea: mov rdx, rax
    rdx = v10546;

    // 0x180d357f7: add rax, rcx
    rax = t209;

    // 0x180d35807: add rcx, rdx
    rcx = t210;

    // 0x180d35814: add rdx, rcx
    rdx = t211;

    // 0x180d35824: mov rsi, r12
    rsi = v10029;

    // 0x180d35827: sub rsi, r15
    rsi = t212;

    // 0x180d3582a: mov r12, r15
    r12 = v10542;

    // 0x180d3582d: add rsi, rcx
    rsi = t213;

    // 0x180d3583a: add r15, rsi
    r15 = t214;

    // 0x180d35847: mov r14, qword ptr [rbp - 0x10]
    r14 = v3370;

    // 0x180d3584b: mov rdi, r14
    rdi = v10642;

    // 0x180d3584e: xor rdi, rsi
    rdi = v10640;

    // 0x180d35855: mov rcx, rdi
    rcx = v10653;

    // 0x180d3585c: mov r8, rdi
    r8 = v10653;

    // 0x180d35882: mov r9, r14
    r9 = v10642;

    // 0x180d35885: xor r9, rdi
    r9 = v10711;

    // 0x180d3588c: mov rcx, r9
    rcx = v10722;

    // 0x180d35893: mov rsi, r9
    rsi = v10722;

    // 0x180d358aa: mov r10, r14
    r10 = v10642;

    // 0x180d358ad: xor r10, r9
    r10 = v10758;

    // 0x180d358b4: mov rcx, r10
    rcx = v10769;

    // 0x180d358bb: mov r11, r10
    r11 = v10769;

    // 0x180d358e0: mov rax, qword ptr [rax + r12]
    rax = v10512;

    // 0x180d3590b: mov rdx, rbx
    rdx = v10533;

    // 0x180d35910: mov r8, qword ptr [rbp - 0x18]
    r8 = v3057;

    // 0x180d35925: sub rax, rdi
    rax = v10906;

    // 0x180d35928: imul rax, rcx
    rax = v10908;

    // 0x180d3594c: mov r10, r14
    r10 = v10642;

    // 0x180d3594f: xor r10, r9
    r10 = v10943;

    // 0x180d35956: mov rcx, r10
    rcx = v10954;

    // 0x180d3595d: mov r11, r10
    r11 = v10954;

    // 0x180d35990: mov r10, r14
    r10 = v10642;

    // 0x180d35993: xor r10, r9
    r10 = v11017;

    // 0x180d3599a: mov rcx, r10
    rcx = v11028;

    // 0x180d359a1: mov r11, r10
    r11 = v11028;

    // 0x180d359e3: mov r10, r14
    r10 = v10642;

    // 0x180d359e6: xor r10, r9
    r10 = v11117;

    // 0x180d359ed: mov rcx, r10
    rcx = v11128;

    // 0x180d359f4: mov r8, r10
    r8 = v11128;

    // 0x180d35a0f: add rax, rdi
    rax = v10916;

    // 0x180d35a12: mov rcx, r8
    rcx = v11168;

    // 0x180d35a6d: mov r10, qword ptr [rbp - 0x100]
    r10 = v3978;

    // 0x180d35a74: mov r9, r10
    r9 = v11291;

    // 0x180d35a7e: mov rcx, r9
    rcx = v11302;

    // 0x180d35a85: mov rsi, r9
    rsi = v11302;

    // 0x180d35a99: mov rbx, r10
    rbx = v11291;

    // 0x180d35aa3: mov rcx, rbx
    rcx = v11342;

    // 0x180d35aaa: mov r14, rbx
    r14 = v11342;

    // 0x180d35aec: mov r9, r10
    r9 = v11291;

    // 0x180d35af6: mov rcx, r9
    rcx = v11437;

    // 0x180d35afd: mov r11, r9
    r11 = v11437;

    // 0x180d35b40: mov r9, r10
    r9 = v11291;

    // 0x180d35b4a: mov rcx, r9
    rcx = v11531;

    // 0x180d35b51: mov r11, r9
    r11 = v11531;

    // 0x180d35b91: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3991;

    // 0x180d35b98: mov r11, r8
    r11 = v11615;

    // 0x180d35ba2: mov rcx, r11
    rcx = v11626;

    // 0x180d35ba9: mov rdi, r11
    rdi = v11626;

    // 0x180d35bb3: add r13, rax
    r13 = v11186;

    // 0x180d35bc7: mov r11, r8
    r11 = v11615;

    // 0x180d35bd1: mov rcx, r11
    rcx = v11685;

    // 0x180d35bd8: mov rax, r11
    rax = v11685;

    // 0x180d35bf6: mov r11, r8
    r11 = v11615;

    // 0x180d35c00: mov rcx, r11
    rcx = v11743;

    // 0x180d35c07: mov rbx, r11
    rbx = v11743;

    // 0x180d35c4d: mov rsi, r13
    rsi = v11655;

    // 0x180d35c7c: mov r9, r8
    r9 = v11615;

    // 0x180d35c86: mov rcx, r9
    rcx = v11899;

    // 0x180d35c8d: mov rbx, r9
    rbx = v11899;

    // 0x180d35cb7: mov rcx, qword ptr [rbp - 8]
    rcx = v10828;

    // 0x180d35cbb: mov rcx, qword ptr [rcx + r9]
    rcx = v10512;

    // 0x180d35cdf: mov rcx, r8
    rcx = v12007;

    // 0x180d35ce6: mov rsi, r8
    rsi = v12007;

    // 0x180d35cf0: mov r11, qword ptr [r15 + r9]
    r11 = v10512;

    // 0x180d35cfe: mov rax, rsi
    rax = v12049;

    // 0x180d35d12: mov r8, r11
    r8 = v12036;

    // 0x180d35d1c: mov rcx, r8
    rcx = v12080;

    // 0x180d35d23: mov rsi, r8
    rsi = v12080;

    // 0x180d35d37: mov r15, r11
    r15 = v12036;

    // 0x180d35d41: mov rcx, r15
    rcx = v12120;

    // 0x180d35d48: mov rdx, r15
    rdx = v12120;

    // 0x180d35d81: mov rdi, r11
    rdi = v12036;

    // 0x180d35d92: mov rcx, rdi
    rcx = v12220;

    // 0x180d35d99: mov r8, rdi
    r8 = v12220;

    // 0x180d35daa: mov r15, r13
    r15 = v11857;

    // 0x180d35dad: sub r15, r14
    r15 = v12260;

    // 0x180d35e01: mov rcx, r11
    rcx = v12364;

    // 0x180d35e08: mov r12, r11
    r12 = v12364;

    // 0x180d35e0f: shr r12, cl
    r12 = v12379;

    // 0x180d35e34: mov rsi, rax
    rsi = v12441;

    // 0x180d35e37: add r14, r9
    r14 = v12315;

    // 0x180d35e3a: sub r13, r14
    r13 = v11857;

    // 0x180d35e4a: mov r10, qword ptr [rbp - 0x60]
    r10 = v11974;

    // 0x180d35e4e: mov rax, r10
    rax = v12471;

    // 0x180d35e61: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3926;

    // 0x180d35e68: mov rdx, rdi
    rdx = v12492;

    // 0x180d35e6b: sub rdx, r10
    rdx = t215;

    // 0x180d35e6e: and rdx, rcx
    rdx = t216;

    // 0x180d35e71: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10205;

    // 0x180d35e7f: mov rsi, rdi
    rsi = v12492;

    // 0x180d35e82: mov r13, rdi
    r13 = v12492;

    // 0x180d35e85: shr rsi, 0x27
    rsi = t217;

    // 0x180d35e89: mov rcx, r10
    rcx = v12471;

    // 0x180d35e93: adc esi, 0
    rsi = t218;

    // 0x180d35e9a: adc esi, -1
    rsi = t219;

    // 0x180d35e9d: sub esi, ecx
    rsi = t219;

    // 0x180d35e9f: shl rsi, 0x27
    rsi = t220;

    // 0x180d35ea3: or rsi, rdx
    rsi = t221;

    // 0x180d35eb0: mov r10, rsi
    r10 = v12604;

    // 0x180d35eb3: xor r10, rdx
    r10 = t222;

    // 0x180d35eb6: imul r10, rdx
    r10 = t223;

    // 0x180d35eba: mov rcx, r10
    rcx = v12622;

    // 0x180d35ebd: shr rcx, 0x3c
    rcx = t224;

    // 0x180d35ec1: mov rax, r10
    rax = v12622;

    // 0x180d35ec4: shr rax, 0x20
    rax = t225;

    // 0x180d35ec8: shr rax, cl
    rax = t226;

    // 0x180d35ecb: xor rax, r10
    rax = t227;

    // 0x180d35ece: imul rax, rdx
    rax = t228;

    // 0x180d35edc: mov r12, rsi
    r12 = v12604;

    // 0x180d35edf: xor r12, r10
    r12 = t229;

    // 0x180d35ee2: imul r12, r10
    r12 = t230;

    // 0x180d35ee6: mov rcx, r12
    rcx = v12673;

    // 0x180d35ee9: shr rcx, 0x3c
    rcx = t231;

    // 0x180d35eed: mov rdi, r12
    rdi = v12673;

    // 0x180d35ef0: shr rdi, 0x20
    rdi = t232;

    // 0x180d35ef4: shr rdi, cl
    rdi = t233;

    // 0x180d35ef7: xor rdi, r12
    rdi = t234;

    // 0x180d35efa: imul rdi, r10
    rdi = t235;

    // 0x180d35efe: xor rax, rdi
    rax = t236;

    // 0x180d35f0b: mov rdx, rsi
    rdx = v12604;

    // 0x180d35f0e: xor rdx, r10
    rdx = t237;

    // 0x180d35f11: imul rdx, r10
    rdx = t238;

    // 0x180d35f15: mov rcx, rdx
    rcx = v12731;

    // 0x180d35f18: shr rcx, 0x3c
    rcx = t239;

    // 0x180d35f1c: mov r12, rdx
    r12 = v12731;

    // 0x180d35f1f: shr r12, 0x20
    r12 = t240;

    // 0x180d35f23: shr r12, cl
    r12 = t241;

    // 0x180d35f30: xor rcx, rax
    rcx = t242;

    // 0x180d35f33: xor r12, rdx
    r12 = t243;

    // 0x180d35f36: imul r12, r10
    r12 = t244;

    // 0x180d35f3a: xor r12, rdi
    r12 = t245;

    // 0x180d35f47: xor rax, r12
    rax = t246;

    // 0x180d35f4a: or rax, rcx
    rax = t247;

    // 0x180d35f4d: sete al
    rax = t248;

    // 0x180d35f5a: mov r10, rsi
    r10 = v12604;

    // 0x180d35f5d: xor r10, rdx
    r10 = t249;

    // 0x180d35f60: imul r10, rdx
    r10 = t250;

    // 0x180d35f64: mov rcx, r10
    rcx = v12816;

    // 0x180d35f67: shr rcx, 0x3c
    rcx = t251;

    // 0x180d35f6b: mov r12, r10
    r12 = v12816;

    // 0x180d35f6e: shr r12, 0x20
    r12 = t252;

    // 0x180d35f72: shr r12, cl
    r12 = t253;

    // 0x180d35f75: xor r12, r10
    r12 = t254;

    // 0x180d35f78: imul r12, rdx
    r12 = t255;

    // 0x180d35f7c: mov r10, rbx
    r10 = v12511;

    // 0x180d35f82: xor r12, rdi
    r12 = t256;

    // 0x180d35f94: sete bl
    rbx = t257;

    // 0x180d35fa1: xor rsi, rax
    rsi = t258;

    // 0x180d35fa4: imul rsi, rax
    rsi = t259;

    // 0x180d35fa8: mov rcx, rsi
    rcx = v12900;

    // 0x180d35fab: shr rcx, 0x3c
    rcx = t260;

    // 0x180d35faf: mov rdx, rsi
    rdx = v12900;

    // 0x180d35fb2: shr rdx, 0x20
    rdx = t261;

    // 0x180d35fb6: shr rdx, cl
    rdx = t262;

    // 0x180d35fbf: xor rdx, rsi
    rdx = t263;

    // 0x180d35fc2: imul rdx, rax
    rdx = t264;

    // 0x180d35fc6: xor rdx, rdi
    rdx = t265;

    // 0x180d35fc9: sub r15, r9
    r15 = v12262;

    // 0x180d35fd6: add rax, rdx
    rax = t266;

    // 0x180d35fd9: sub r15, r8
    r15 = v12956;

    // 0x180d35fdc: add rax, r15
    rax = t267;

    // 0x180d35fdf: mov rcx, qword ptr [rbp - 0x140]
    rcx = v11655;

    // 0x180d35fed: add rcx, r14
    rcx = v12992;

    // 0x180d35ff0: add rcx, r8
    rcx = v13000;

    // 0x180d35ff3: mov rdx, rcx
    rdx = v13008;

    // 0x180d36003: mov r12, rbx
    r12 = v12931;

    // 0x180d3600e: add rcx, rax
    rcx = v13020;

    // 0x180d36015: mov rax, qword ptr [rbp - 0xd8]
    rax = v3900;

    // 0x180d3601c: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3874;

    // 0x180d36023: sub rax, rcx
    rax = t268;

    // 0x180d36026: mov rbx, qword ptr [rbp - 8]
    rbx = v12513;

    // 0x180d3602a: or r12, rbx
    r12 = v13076;

    // 0x180d36031: add rax, rcx
    rax = v13066;

    // 0x180d3604d: add rdx, qword ptr [rbp - 0x168]
    rdx = v13110;

    // 0x180d36054: mov r14, qword ptr [rbp - 0x108]
    r14 = v4094;

    // 0x180d3605b: add r14, qword ptr [rbp - 0x198]
    r14 = t269;

    // 0x180d3608a: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v3190;

    // 0x180d36091: mov rcx, r9
    rcx = v13153;

    // 0x180d36094: imul rcx, rsi
    rcx = t270;

    // 0x180d36098: mov rax, r13
    rax = v12537;

    // 0x180d3609b: xor r8, r13
    r8 = t271;

    // 0x180d3609e: add r8, rcx
    r8 = t272;

    // 0x180d360a1: mov r10, qword ptr [rbp - 0x28]
    r10 = v10888;

    // 0x180d360a5: imul r8, r10
    r8 = v13170;

    // 0x180d360b3: imul rdi, r9
    rdi = t273;

    // 0x180d360b7: sub rdi, r8
    rdi = t274;

    // 0x180d360ba: mov r15, qword ptr [rbp - 0x40]
    r15 = v11216;

    // 0x180d360c2: add rdi, r8
    rdi = v13180;

    // 0x180d360c8: imul rsi, r9
    rsi = t275;

    // 0x180d360cc: mov r9, qword ptr [rbp - 0x180]
    r9 = v4113;

    // 0x180d360d3: imul r9, r10
    r9 = v13223;

    // 0x180d360d7: mov r8, qword ptr [rbp - 0x10]
    r8 = v11826;

    // 0x180d360db: mov r10, qword ptr [rbp - 0x48]
    r10 = v12297;

    // 0x180d360df: or r8, r10
    r8 = v13231;

    // 0x180d360e2: sub rsi, rdi
    rsi = t276;

    // 0x180d360e9: or r8, r15
    r8 = v13198;

    // 0x180d360ec: sub r14, r9
    r14 = t277;

    // 0x180d360f3: add rdx, r9
    rdx = t278;

    // 0x180d360f6: mov r15, qword ptr [rbp - 0x90]
    r15 = v10845;

    // 0x180d360fd: sub r15, r9
    r15 = t279;

    // 0x180d36100: add rdx, r14
    rdx = v13271;

    // 0x180d36103: sub r15, r14
    r15 = v13281;

    // 0x180d3610a: add r15, rdx
    r15 = v13289;

    // 0x180d3610d: mov r8, r15
    r8 = v13309;

    // 0x180d36110: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3205;

    // 0x180d36117: add rdx, rdi
    rdx = t280;

    // 0x180d3611a: sub rcx, rdi
    rcx = t281;

    // 0x180d3611d: add rdx, rsi
    rdx = v13321;

    // 0x180d36120: sub rcx, rsi
    rcx = v13329;

    // 0x180d36123: mov r9, qword ptr [rbp - 0x128]
    r9 = v12036;

    // 0x180d3612a: add rcx, r9
    rcx = t282;

    // 0x180d36131: add rcx, rdx
    rcx = v13337;

    // 0x180d36134: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3913;

    // 0x180d3613b: sub rax, rdx
    rax = t283;

    // 0x180d36142: mov rbx, qword ptr [rbp - 0x60]
    rbx = v11974;

    // 0x180d36146: sub rbx, rdx
    rbx = t284;

    // 0x180d36149: add rdx, rax
    rdx = v13375;

    // 0x180d3614c: sub rbx, rax
    rbx = v13391;

    // 0x180d3614f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v12931;

    // 0x180d36157: add rbx, rdx
    rbx = v13399;

    // 0x180d3615a: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3939;

    // 0x180d36170: mov r11, qword ptr [rbp - 0x138]
    r11 = v12342;

    // 0x180d3617a: or r11, qword ptr [rbp - 0x70]
    r11 = v10175;

    // 0x180d3617e: or r11, rdi
    r11 = v13464;

    // 0x180d36181: imul r11, rsi
    r11 = v13431;

    // 0x180d36188: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3952;

    // 0x180d3618f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3978;

    // 0x180d36196: sub rsi, rdi
    rsi = t285;

    // 0x180d3619b: mov r9, qword ptr [rbp - 0x148]
    r9 = v11589;

    // 0x180d361a9: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2673;

    // 0x180d361b0: mov rax, qword ptr [rbp - 0x20]
    rax = v13045;

    // 0x180d361b7: mov rax, qword ptr [rbp - 0xd8]
    rax = v13089;

    // 0x180d361de: mov rcx, qword ptr [rbp - 0x150]
    rcx = v11501;

    // 0x180d361e7: or rcx, qword ptr [rbp - 0x88]
    rcx = v11255;

    // 0x180d361ee: or rcx, r10
    rcx = v13601;

    // 0x180d361f1: or rcx, r12
    rcx = v13608;

    // 0x180d361f4: imul rcx, rsi
    rcx = v13494;

    // 0x180d361f8: add rcx, rdi
    rcx = t286;

    // 0x180d3620e: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3861;

    // 0x180d36215: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3887;

    // 0x180d3623a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3057;

    // 0x180d36278: add r10, qword ptr [rbp - 0x78]
    r10 = t287;

    // 0x180d3627c: add r10, rcx
    r10 = t288;

    // 0x180d3629b: mov bl, byte ptr [rbp - 0xa8]
    rbx = t289;

    // 0x180d362a3: or bl, r9b
    rbx = t289;

    // 0x180d362a6: or bl, dl
    rbx = t289;

    // 0x180d362c6: add edx, r10d
    rdx = t290;

    // 0x180d362da: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3587;

    // 0x180d362e9: sub r11, rsi
    r11 = v13858;

    // 0x180d362ef: shr r10, 8
    r10 = t291;

    // 0x180d362f3: add r10, r11
    r10 = t292;

    // 0x180d362f6: mov r12, qword ptr [rbp - 0x40]
    r12 = v11216;

    // 0x180d362fe: sub r10, r8
    r10 = v13904;

    // 0x180d36301: add r8, rsi
    r8 = v13870;

    // 0x180d36308: add r8, r10
    r8 = v13934;

    // 0x180d36315: sub rsi, r8
    rsi = v13946;

    // 0x180d36322: add r10, r8
    r10 = v13956;

    // 0x180d36325: mov r11, qword ptr [rbp - 0x48]
    r11 = v12297;

    // 0x180d3632d: add r10, rsi
    r10 = v13958;

    // 0x180d36335: sub dl, al
    rdx = t293;

    // 0x180d36337: mov eax, edx
    rax = t294;

    // 0x180d36339: mul cl
    rax = t295;

    // 0x180d36344: mov al, 0x15
    rax = t296;

    // 0x180d36346: sub al, bl
    rax = t296;

    // 0x180d36348: mul dl
    rax = t295;

    // 0x180d3634a: add al, bl
    rax = t297;

    // 0x180d3634c: add al, 0xad
    rax = t298;

    // 0x180d36355: mov rax, r10
    rax = v13972;

    // 0x180d363a5: sub rax, r8
    rax = v14118;

    // 0x180d363b2: add rdi, r8
    rdi = v14128;

    // 0x180d363b9: add rdi, rax
    rdi = v14130;

    // 0x180d363d4: mov rax, rdi
    rax = v14142;

    // 0x180d36401: mov rax, qword ptr [rbp - 0xc0]
    rax = v12049;

    // 0x180d36408: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3861;

    // 0x180d3641f: mov rsi, rax
    rsi = v14244;

    // 0x180d3643d: add rsi, rax
    rsi = v14278;

    // 0x180d36440: mov rax, rsi
    rax = v14280;

    // 0x180d36483: mov rax, rsi
    rax = v14322;

    // 0x180d36491: mov rax, rsi
    rax = v14322;

    // 0x180d364d1: add rcx, rdx
    rcx = v14416;

    // 0x180d364d4: imul rcx, qword ptr [rbp - 0x28]
    rcx = v14418;

    // 0x180d364ed: sub rdx, rsi
    rdx = v14430;

    // 0x180d36502: sub rdx, rdi
    rdx = v14452;

    // 0x180d36516: sub rdx, r8
    rdx = v14474;

    // 0x180d3652b: sub rdx, r9
    rdx = v14496;

    // 0x180d36540: add rax, qword ptr [rbp - 0x120]
    rax = v3887;

    // 0x180d3654a: add rax, rsi
    rax = v14548;

    // 0x180d3654d: add rax, rdi
    rax = v14556;

    // 0x180d36550: add rax, r8
    rax = v14564;

    // 0x180d36553: add rax, r9
    rax = v14572;

    // 0x180d36556: add rax, r10
    rax = v14580;

    // 0x180d3656a: mov r12, r15
    r12 = v13518;

    // 0x180d36574: pop rbp
    rbp = v2057;

    // 0x180394483: mov rsp, r12
    rsp = v14614;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13533;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13317;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13367;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13421;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13482;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13626;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1802071a6: mov r11, rdx
    r11 = v14658;

    // 0x1802071a9: mov rdi, rcx
    rdi = v14656;

    // 0x1802071b6: mov r12, rdx
    r12 = v14658;

    // 0x1802071b9: imul r12, rax
    r12 = t299;

    // 0x1802071bd: mov rdx, r12
    rdx = v14832;

    // 0x1802071c0: shr rdx, 0x20
    rdx = t300;

    // 0x1802071c4: mov rcx, r12
    rcx = v14832;

    // 0x1802071c7: shr rcx, 0x3c
    rcx = t301;

    // 0x1802071cb: shr rdx, cl
    rdx = t302;

    // 0x180207340: pop rbx
    rbx = v14676;

    // 0x180207341: pop rbp
    rbp = v14698;

    // 0x180207342: pop rdi
    rdi = v14642;

    // 0x180207343: pop rsi
    rsi = v14684;

    // 0x180207344: pop r12
    r12 = v14678;

    // 0x180207346: pop r13
    r13 = v14688;

    // 0x180207348: pop r14
    r14 = v14668;

    // 0x18020734a: pop r15
    r15 = v14664;

    // 0x180390143: pop rax
    rax = v14828;

    // 0x18039025e: pop rbx
    rbx = v14880;

    // 0x18039025f: pop rax
    rax = v14969;

    // 0x1803901b4: pop rax
    rax = v15096;

    // 0x18013ea59: mov rax, qword ptr [r12]
    rax = v15523;

    // 0x180611159: mov rax, qword ptr [r12 + 0x170]
    rax = v15257;

    // 0x18061116b: mov rdi, rax
    rdi = v15675;

    // 0x180611175: mov rcx, rdi
    rcx = v15688;

    // 0x18061117c: mov rsi, rdi
    rsi = v15688;

    // 0x180611197: mov rdi, rax
    rdi = v15675;

    // 0x1806111a1: mov rcx, rdi
    rcx = v15739;

    // 0x1806111a8: mov r8, rdi
    r8 = v15739;

    // 0x1806111bc: mov r10, r8
    r10 = v15779;

    // 0x1806111db: mov r8, rax
    r8 = v15675;

    // 0x1806111e5: mov rcx, r8
    rcx = v15812;

    // 0x1806111ec: mov r9, r8
    r9 = v15812;

    // 0x180611226: mov r8, rax
    r8 = v15675;

    // 0x180611230: mov rcx, r8
    rcx = v15906;

    // 0x180611237: mov r10, r8
    r10 = v15906;

    // 0x180611241: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v15601;

    // 0x180611249: mov rbp, qword ptr [r12 + 0x1b0]
    rbp = v15616;

    // 0x180611282: mov rcx, rax
    rcx = v15982;

    // 0x180611289: mov r8, rax
    r8 = v15982;

    // 0x180611302: mov rdi, r11
    rdi = v15935;

    // 0x18061130c: mov rcx, rdi
    rcx = v16145;

    // 0x180611313: mov r8, rdi
    r8 = v16145;

    // 0x18061132e: mov r10, r11
    r10 = v15935;

    // 0x180611331: mov r15, r11
    r15 = v15935;

    // 0x18061133b: mov rcx, r10
    rcx = v16198;

    // 0x180611342: mov rdi, r10
    rdi = v16198;

    // 0x18061136a: sub r9, rdx
    r9 = v16260;

    // 0x180611394: mov r10, r11
    r10 = v15935;

    // 0x18061139e: mov rcx, r10
    rcx = v16318;

    // 0x1806113a5: mov r11, r10
    r11 = v16318;

    // 0x1806113d9: mov r10, r15
    r10 = v16189;

    // 0x1806113e3: mov rcx, r10
    rcx = v16402;

    // 0x1806113ea: mov r11, r10
    r11 = v16402;

    // 0x180611420: mov r10, r15
    r10 = v16189;

    // 0x18061142a: mov rcx, r10
    rcx = v16493;

    // 0x180611431: mov r8, r10
    r8 = v16493;

    // 0x18061144c: mov r11, r15
    r11 = v16189;

    // 0x180611456: mov rcx, r11
    rcx = v16544;

    // 0x18061145d: mov rdi, r11
    rdi = v16544;

    // 0x18061147b: mov r11, r15
    r11 = v16189;

    // 0x180611485: mov rcx, r11
    rcx = v16602;

    // 0x18061148c: mov r14, r11
    r14 = v16602;

    // 0x1806114e0: mov r11, r15
    r11 = v16189;

    // 0x1806114ea: mov rcx, r11
    rcx = v16721;

    // 0x1806114f1: mov rbx, r11
    rbx = v16721;

    // 0x180611527: mov r11, r15
    r11 = v16189;

    // 0x180611531: mov rcx, r11
    rcx = v16807;

    // 0x180611538: mov rdi, r11
    rdi = v16807;

    // 0x180611542: add r9, rdx
    r9 = v16079;

    // 0x180611556: mov r10, r15
    r10 = v16189;

    // 0x180611559: mov rax, r15
    rax = v16189;

    // 0x180611563: mov rcx, r10
    rcx = v16868;

    // 0x18061156a: mov r11, r10
    r11 = v16868;

    // 0x180611587: mov rdx, r14
    rdx = v16678;

    // 0x1806115a6: sub r14, r9
    r14 = v16958;

    // 0x1806115d2: mov r11, r15
    r11 = v16189;

    // 0x1806115dc: mov rcx, r11
    rcx = v17018;

    // 0x1806115e3: mov r15, r11
    r15 = v17018;

    // 0x18061161a: mov r8, rax
    r8 = v16859;

    // 0x18061161d: mov r11, rax
    r11 = v16859;

    // 0x180611627: mov rcx, r11
    rcx = v17111;

    // 0x18061162e: mov r15, r11
    r15 = v17111;

    // 0x18061165f: mov rax, rdx
    rax = v17186;

    // 0x180611674: mov r11, r8
    r11 = v17100;

    // 0x18061167e: mov rcx, r11
    rcx = v17217;

    // 0x180611685: mov rdx, r11
    rdx = v17217;

    // 0x1806116a1: mov rcx, rdx
    rcx = v17257;

    // 0x1806116a4: sub rcx, r9
    rcx = v17275;

    // 0x1806116a7: sub rcx, r14
    rcx = v17277;

    // 0x1806116e8: mov rax, qword ptr [r12 + 8]
    rax = v14886;

    // 0x1806116f7: mov r11, rax
    r11 = v17356;

    // 0x1806116fa: xor r11, r10
    r11 = t303;

    // 0x1806116fd: imul r11, r10
    r11 = t304;

    // 0x180611701: mov rcx, r11
    rcx = v17369;

    // 0x180611704: shr rcx, 0x3c
    rcx = t305;

    // 0x180611708: mov rbx, r11
    rbx = v17369;

    // 0x18061170b: shr rbx, 0x20
    rbx = t306;

    // 0x18061170f: shr rbx, cl
    rbx = t307;

    // 0x180611712: xor rbx, r11
    rbx = t308;

    // 0x18061171f: mov r13, rax
    r13 = v17356;

    // 0x180611722: xor r13, r11
    r13 = t309;

    // 0x180611725: imul r13, r11
    r13 = t310;

    // 0x180611729: mov rcx, r13
    rcx = v17416;

    // 0x18061172c: shr rcx, 0x3c
    rcx = t311;

    // 0x180611735: mov r12, r13
    r12 = v17416;

    // 0x180611738: shr r12, 0x20
    r12 = t312;

    // 0x18061173c: shr r12, cl
    r12 = t313;

    // 0x18061173f: imul rbx, r10
    rbx = t314;

    // 0x180611743: xor r12, r13
    r12 = t315;

    // 0x180611746: imul r12, r11
    r12 = t316;

    // 0x180611779: sub r10, r11
    r10 = v17517;

    // 0x180611780: xor rbx, r12
    rbx = t317;

    // 0x180611792: sete dl
    rdx = t318;

    // 0x180611795: mov esi, edx
    rsi = t319;

    // 0x1806117a5: mov r13, rax
    r13 = v17356;

    // 0x1806117a8: xor r13, rbx
    r13 = t320;

    // 0x1806117ab: imul r13, rbx
    r13 = t321;

    // 0x1806117af: mov rcx, r13
    rcx = v17578;

    // 0x1806117b2: shr rcx, 0x3c
    rcx = t322;

    // 0x1806117b6: mov rbp, r13
    rbp = v17578;

    // 0x1806117b9: shr rbp, 0x20
    rbp = t323;

    // 0x1806117bd: shr rbp, cl
    rbp = t324;

    // 0x1806117c0: xor rbp, r13
    rbp = t325;

    // 0x1806117c3: imul rbp, rbx
    rbp = t326;

    // 0x1806117c7: xor rbp, r12
    rbp = t327;

    // 0x1806117d9: sete dl
    rdx = t328;

    // 0x1806117ea: mov r13, rax
    r13 = v17356;

    // 0x1806117f2: xor r13, rbx
    r13 = t329;

    // 0x1806117f5: imul r13, rbx
    r13 = t330;

    // 0x1806117f9: mov rcx, r13
    rcx = v17673;

    // 0x1806117fc: shr rcx, 0x3c
    rcx = t331;

    // 0x180611800: mov rbp, r13
    rbp = v17673;

    // 0x180611803: shr rbp, 0x20
    rbp = t332;

    // 0x180611807: shr rbp, cl
    rbp = t333;

    // 0x18061180a: xor rbp, r13
    rbp = t334;

    // 0x18061180d: imul rbp, rbx
    rbp = t335;

    // 0x180611811: xor rbp, r12
    rbp = t336;

    // 0x180611826: sete bl
    rbx = t337;

    // 0x18061182d: mov ecx, edx
    rcx = t338;

    // 0x18061182f: and ecx, esi
    rcx = t339;

    // 0x180611831: mov edx, ebx
    rdx = t340;

    // 0x180611837: mov rsi, rdx
    rsi = v17762;

    // 0x180611849: xor rax, r13
    rax = t341;

    // 0x18061184c: imul rax, r13
    rax = t342;

    // 0x180611850: mov rcx, rax
    rcx = v17791;

    // 0x180611853: shr rcx, 0x3c
    rcx = t343;

    // 0x180611857: mov rdx, rax
    rdx = v17791;

    // 0x18061185a: shr rdx, 0x20
    rdx = t344;

    // 0x18061185e: shr rdx, cl
    rdx = t345;

    // 0x180611861: xor rdx, rax
    rdx = t346;

    // 0x180611864: imul rdx, r13
    rdx = t347;

    // 0x180611868: xor rdx, r12
    rdx = t348;

    // 0x180611873: mov r13, rdx
    r13 = v17831;

    // 0x180611876: sub r13, r9
    r13 = v17849;

    // 0x180611879: sub r13, r14
    r13 = v17851;

    // 0x18061187c: sub r13, r15
    r13 = v17859;

    // 0x18061187f: sub r13, r10
    r13 = v17867;

    // 0x18061188c: mov rdi, r8
    rdi = v17100;

    // 0x18061188f: mov rbp, r8
    rbp = v17100;

    // 0x180611899: mov rcx, rbp
    rcx = v17896;

    // 0x1806118a0: mov r12, rbp
    r12 = v17896;

    // 0x1806118b4: add r14, r13
    r14 = t349;

    // 0x1806118c8: mov rbp, r8
    rbp = v17100;

    // 0x1806118d2: mov rcx, rbp
    rcx = v17957;

    // 0x1806118d9: mov r15, rbp
    r15 = v17957;

    // 0x180611917: mov r13, rdi
    r13 = v17885;

    // 0x180611921: mov rcx, r13
    rcx = v18045;

    // 0x180611928: mov rbp, r13
    rbp = v18045;

    // 0x18061192f: shr rbp, cl
    rbp = v18060;

    // 0x18061195f: mov r13, rdi
    r13 = v17885;

    // 0x180611969: mov rcx, r13
    rcx = v18129;

    // 0x180611970: mov rbp, r13
    rbp = v18129;

    // 0x1806119a8: mov r13, rdi
    r13 = v17885;

    // 0x1806119b2: mov rcx, r13
    rcx = v18213;

    // 0x1806119b9: mov r15, r13
    r15 = v18213;

    // 0x1806119cd: mov rdx, rdi
    rdx = v17885;

    // 0x1806119d7: mov rcx, rdx
    rcx = v18253;

    // 0x1806119de: mov rax, rdx
    rax = v18253;

    // 0x180611a22: mov rsi, rdi
    rsi = v17885;

    // 0x180611a2d: mov rdx, rdi
    rdx = v17885;

    // 0x180611a37: mov rcx, rdx
    rcx = v18375;

    // 0x180611a3e: mov r12, rdx
    r12 = v18375;

    // 0x180611a77: mov rdx, rsi
    rdx = v18353;

    // 0x180611a81: mov rcx, rdx
    rcx = v18461;

    // 0x180611a88: mov r12, rdx
    r12 = v18461;

    // 0x180611ab4: add r11, r10
    r11 = v17527;

    // 0x180611ab7: add r11, r14
    r11 = v17997;

    // 0x180611ac4: sub rdx, r11
    rdx = v18552;

    // 0x180611ac7: mov r13, qword ptr [rsp + 0x60]
    r13 = v15519;

    // 0x180611acc: mov rax, qword ptr [r13]
    rax = v15556;

    // 0x180611ad8: add r9, rax
    r9 = v18564;

    // 0x180611adb: add r9, qword ptr [rsp + 0x68]
    r9 = v18577;

    // 0x180611ae0: add r9, r10
    r9 = v18585;

    // 0x180611ae3: add r9, r14
    r9 = v18593;

    // 0x180611b00: add rax, rdx
    rax = v18611;

    // 0x180611b03: mov r11, rax
    r11 = v18644;

    // 0x180611b18: mov rdx, qword ptr [rsp + 0x80]
    rdx = v16061;

    // 0x180611b2e: add rax, rbx
    rax = v18673;

    // 0x180611b31: mov rsi, qword ptr [rsp + 0x30]
    rsi = v16243;

    // 0x180611b3f: sub rbx, rax
    rbx = v18669;

    // 0x180611b4c: lea rdi, [rbx + rax]
    rdi = v18708;

    // 0x180611b50: mov r8, qword ptr [rsp + 0x58]
    r8 = v16940;

    // 0x180611b61: sub rbx, rdi
    rbx = v18700;

    // 0x180611b6e: add rdi, rbx
    rdi = v18737;

    // 0x180611b71: mov r9, qword ptr [rsp + 0xf8]
    r9 = v17186;

    // 0x180611b85: sub rbx, rdi
    rbx = v18729;

    // 0x180611b92: add r10, rbx
    r10 = v18772;

    // 0x180611b95: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v17489;

    // 0x180611ba9: sub rbx, r10
    rbx = v18764;

    // 0x180611bb6: add r14, rbx
    r14 = v18807;

    // 0x180611bb9: mov r10, qword ptr [rsp + 0x70]
    r10 = v17762;

    // 0x180611bca: sub rbx, r14
    rbx = v18799;

    // 0x180611bcd: add rbx, rax
    rbx = v18708;

    // 0x180611bdc: or rcx, r10
    rcx = v18817;

    // 0x180611bdf: mov rax, rsi
    rax = v18683;

    // 0x180611be2: or rax, rdi
    rax = v18782;

    // 0x180611be5: mov rbx, rdi
    rbx = v18782;

    // 0x180611be8: or rax, rdx
    rax = v18667;

    // 0x180611beb: or rax, r9
    rax = v18747;

    // 0x180611bee: mov r10, r9
    r10 = v18747;

    // 0x180611bf1: or rax, r8
    rax = v18712;

    // 0x180611bf4: mov r9, r8
    r9 = v18712;

    // 0x180611bf7: or rax, rcx
    rax = v18865;

    // 0x180611c12: add rax, rdx
    rax = v18921;

    // 0x180611c15: imul rax, qword ptr [rsp + 0x78]
    rax = t350;

    // 0x180611c1b: mov rsi, qword ptr [r13 + 0x78]
    rsi = v14847;

    // 0x180611c1f: mov r8, qword ptr [r13 + 0x80]
    r8 = v14854;

    // 0x180611c26: mov rdi, qword ptr [r13 + 0x198]
    rdi = v15575;

    // 0x180611c2d: mov rdx, qword ptr [r13 + 0x1a0]
    rdx = v15588;

    // 0x180611c41: mov al, byte ptr [rsp + 0xb]
    rax = t351;

    // 0x180611c45: not al
    rax = t352;

    // 0x180611c47: mov rdx, rdi
    rdx = v18939;

    // 0x180611c4a: sub rsi, rdi
    rsi = t353;

    // 0x180611c53: mov rdi, qword ptr [rsp + 0xf0]
    rdi = v17324;

    // 0x180611c5b: or rdi, rax
    rdi = v18999;

    // 0x180611c5e: or rdi, rcx
    rdi = v19001;

    // 0x180611c61: imul rdi, rsi
    rdi = v18982;

    // 0x180611c65: add rdi, rdx
    rdi = t354;

    // 0x180611c6c: mov rsi, qword ptr [rsp + 0x38]
    rsi = v16100;

    // 0x180611c71: or rsi, rax
    rsi = v19038;

    // 0x180611c74: or rsi, rbx
    rsi = v19040;

    // 0x180611c77: or rsi, r10
    rsi = v19047;

    // 0x180611c7a: or rsi, r9
    rsi = v19054;

    // 0x180611c7d: or rsi, rcx
    rsi = v19061;

    // 0x180611c80: sub r8, rdx
    r8 = t355;

    // 0x180611c83: imul rsi, r8
    rsi = v19075;

    // 0x180611c87: add rsi, rdx
    rsi = t356;

    // 0x180611c8a: mov r10, rdx
    r10 = v18980;

    // 0x180611d49: mov eax, dword ptr [rsp + 0x14]
    rax = t357;

    // 0x180611d4d: and al, byte ptr [rsp + 0x48]
    rax = t358;

    // 0x180611d51: mov r8d, dword ptr [rsp + 0x44]
    r8 = t359;

    // 0x180611d5b: and r8b, r13b
    r8 = t360;

    // 0x180611d5e: and r8b, al
    r8 = t360;

    // 0x180611d9c: mov rax, qword ptr [rsp + 0x60]
    rax = v15519;

    // 0x180611e0e: mov r14d, dword ptr [rsp + 0x14]
    r14 = t361;

    // 0x180611e13: mov r8d, r14d
    r8 = t361;

    // 0x180611e16: mov r11d, dword ptr [rsp + 0x44]
    r11 = t362;

    // 0x180611e1b: and r8b, r11b
    r8 = t363;

    // 0x180611e1e: mov r9d, dword ptr [rsp + 0x48]
    r9 = t364;

    // 0x180611e23: and r8b, r9b
    r8 = t365;

    // 0x180611e26: movzx ecx, r8b
    rcx = t366;

    // 0x180611e31: mov rbp, qword ptr [rsp + 0x70]
    rbp = v18980;

    // 0x180611e74: mov rcx, qword ptr [rsp + 0x60]
    rcx = v15519;

    // 0x180611eb8: and r11d, r9d
    r11 = t367;

    // 0x180611edb: mov r12, qword ptr [rsp + 0x80]
    r12 = v16061;

    // 0x180611f2f: mov r13, qword ptr [rsp + 0x60]
    r13 = v15519;

    // 0x180611f3b: mov r9, qword ptr [rsp + 0x38]
    r9 = v19212;

    // 0x180611f57: mov r11b, byte ptr [rsp + 0x24]
    r11 = t368;

    // 0x180611f64: mov rbx, qword ptr [rsp + 0x78]
    rbx = v18941;

    // 0x180611fc8: mov r9, rbx
    r9 = v20077;

    // 0x18061200e: mov rcx, r12
    rcx = v19903;

    // 0x18061206d: mov rcx, qword ptr [rsp + 0x38]
    rcx = v19212;

    // 0x18061208c: mov r11, qword ptr [rsp + 0xe8]
    r11 = v17885;

    // 0x1806120cd: mov r14, qword ptr [rsp + 0xd8]
    r14 = v18564;

    // 0x180612144: mov r12, r13
    r12 = v20024;

    // 0x180612147: mov rax, rsi
    rax = v20572;

    // 0x18061214e: mov r10, qword ptr [rsp + 0x80]
    r10 = v16061;

    // 0x18061219a: mov rax, r11
    rax = v20829;

    // 0x1806121ac: mov rcx, rax
    rcx = v20857;

    // 0x1806121ba: mov r9, r10
    r9 = v20752;

    // 0x1806121fb: mov rax, qword ptr [rsp + 0x38]
    rax = v19212;

    // 0x18061220e: mov rdi, r8
    rdi = v20784;

    // 0x180612237: add rdi, qword ptr [rsp + 0x100]
    rdi = t369;

    // 0x18061223f: mov ebx, edi
    rbx = t370;

    // 0x180612241: sub bl, cl
    rbx = t371;

    // 0x180612243: sub bl, dl
    rbx = t371;

    // 0x180612249: sub bl, al
    rbx = t371;

    // 0x18061224b: mov eax, ebx
    rax = t372;

    // 0x18061224d: mul byte ptr [rsp + 0x20]
    rax = t373;

    // 0x180612251: mov edx, eax
    rdx = t374;

    // 0x180612286: mov ecx, edi
    rcx = t375;

    // 0x180612288: shr ecx, 8
    rcx = t376;

    // 0x18061228b: sub ecx, edx
    rcx = t377;

    // 0x180612290: sub ecx, r8d
    rcx = t377;

    // 0x1806122c1: mov rcx, r9
    rcx = v20887;

    // 0x1806122c8: shr rdi, 0x20
    rdi = t378;

    // 0x1806122cc: sub edi, r15d
    rdi = t379;

    // 0x1806122cf: sub edi, r10d
    rdi = t379;

    // 0x1806122f2: add rax, qword ptr [r12 + 0x50]
    rax = v15080;

    // 0x1806122f7: add rax, qword ptr [rsp + 0x68]
    rax = v21351;

    // 0x1806122fc: add rax, qword ptr [rsp + 0xd0]
    rax = v21359;

    // 0x180612304: add rax, qword ptr [rsp + 0xc8]
    rax = v21367;

    // 0x18061230c: add rax, qword ptr [rsp + 0xc0]
    rax = v21375;

    // 0x180612314: add rax, qword ptr [rsp + 0xb8]
    rax = v21383;

    // 0x18061231c: add rax, qword ptr [rsp + 0xb0]
    rax = v21391;

    // 0x180612340: pop rbp
    rbp = v14883;

    // 0x1801c7b58: mov rbp, rsp
    rbp = v21438;

    // 0x1801c7b5b: sub rsp, 0x110
    rsp = 0x7fff001fed20;

    // 0x1801c7b62: mov rax, qword ptr [r12 + 0x120]
    rax = v14889;

    // 0x1801c7b6a: mov rdi, qword ptr [r12 + 0x178]
    rdi = v14883;

    // 0x1801c7b9a: mov r11, rsi
    r11 = v21492;

    // 0x1801c7b9d: add r8, rdi
    r8 = t380;

    // 0x1801c7ba7: mov rcx, rsi
    rcx = v21504;

    // 0x1801c7baa: sub rcx, r8
    rcx = t381;

    // 0x1801c7bb7: add rbx, rcx
    rbx = t382;

    // 0x1801c7bc4: mov r10, rax
    r10 = v21460;

    // 0x1801c7bc7: xor r10, r9
    r10 = t383;

    // 0x1801c7bca: imul r10, r9
    r10 = t384;

    // 0x1801c7bce: mov rcx, r10
    rcx = v21537;

    // 0x1801c7bd1: shr rcx, 0x3c
    rcx = t385;

    // 0x1801c7bd5: mov rdx, r10
    rdx = v21537;

    // 0x1801c7bd8: shr rdx, 0x20
    rdx = t386;

    // 0x1801c7bdc: shr rdx, cl
    rdx = t387;

    // 0x1801c7bdf: imul rbx, r11
    rbx = v21518;

    // 0x1801c7be3: mov r13, r11
    r13 = v21494;

    // 0x1801c7bed: add rbx, r8
    rbx = t388;

    // 0x1801c7bf4: xor rdx, r10
    rdx = t389;

    // 0x1801c7bf7: imul rdx, r9
    rdx = t390;

    // 0x1801c7c05: mov r11, rax
    r11 = v21460;

    // 0x1801c7c08: xor r11, r10
    r11 = t391;

    // 0x1801c7c0b: imul r11, r10
    r11 = t392;

    // 0x1801c7c0f: mov rcx, r11
    rcx = v21624;

    // 0x1801c7c12: shr rcx, 0x3c
    rcx = t393;

    // 0x1801c7c16: mov r8, r11
    r8 = v21624;

    // 0x1801c7c19: shr r8, 0x20
    r8 = t394;

    // 0x1801c7c1d: shr r8, cl
    r8 = t395;

    // 0x1801c7c2a: mov r14, rax
    r14 = v21460;

    // 0x1801c7c2d: xor r14, rbx
    r14 = t396;

    // 0x1801c7c30: imul r14, rbx
    r14 = t397;

    // 0x1801c7c34: mov rcx, r14
    rcx = v21664;

    // 0x1801c7c37: shr rcx, 0x3c
    rcx = t398;

    // 0x1801c7c3b: mov r9, r14
    r9 = v21664;

    // 0x1801c7c3e: shr r9, 0x20
    r9 = t399;

    // 0x1801c7c42: shr r9, cl
    r9 = t400;

    // 0x1801c7c45: xor r8, r11
    r8 = t401;

    // 0x1801c7c48: imul r8, r10
    r8 = t402;

    // 0x1801c7c4c: xor r9, r14
    r9 = t403;

    // 0x1801c7c4f: imul r9, rbx
    r9 = t404;

    // 0x1801c7c5d: mov r11, rax
    r11 = v21460;

    // 0x1801c7c60: xor r11, r10
    r11 = t405;

    // 0x1801c7c63: imul r11, r10
    r11 = t406;

    // 0x1801c7c67: mov rcx, r11
    rcx = v21726;

    // 0x1801c7c6a: shr rcx, 0x3c
    rcx = t407;

    // 0x1801c7c6e: mov rbx, r11
    rbx = v21726;

    // 0x1801c7c71: shr rbx, 0x20
    rbx = t408;

    // 0x1801c7c75: shr rbx, cl
    rbx = t409;

    // 0x1801c7c78: xor r8, rdx
    r8 = t410;

    // 0x1801c7c7b: xor r9, rdx
    r9 = t411;

    // 0x1801c7c7e: xor rbx, r11
    rbx = t412;

    // 0x1801c7c81: imul rbx, r10
    rbx = t413;

    // 0x1801c7c85: xor rbx, rdx
    rbx = t414;

    // 0x1801c7c9b: setne r11b
    r11 = t415;

    // 0x1801c7ca6: sete r10b
    r10 = t416;

    // 0x1801c7cb7: xor rcx, r9
    rcx = t417;

    // 0x1801c7cba: setne r11b
    r11 = t418;

    // 0x1801c7ccf: xor r9, r8
    r9 = t419;

    // 0x1801c7cd2: setne r11b
    r11 = t420;

    // 0x1801c7cdc: or r9, rcx
    r9 = t421;

    // 0x1801c7cdf: sete bl
    rbx = t422;

    // 0x1801c7ce2: and r10d, ebx
    r10 = t423;

    // 0x1801c7cf6: imul rcx, r10
    rcx = t424;

    // 0x1801c7cfa: add rcx, qword ptr [r12 + 0x50]
    rcx = t425;

    // 0x1801c7d13: mov r8, qword ptr [r12 + 0xf0]
    r8 = v15093;

    // 0x1801c7d26: add rcx, r8
    rcx = t426;

    // 0x1801c7d29: sub rsi, rcx
    rsi = t427;

    // 0x1801c7d36: add rsi, r8
    rsi = t428;

    // 0x1801c7d39: mov r14, r13
    r14 = v21570;

    // 0x1801c7d3c: imul r14, rsi
    r14 = v21995;

    // 0x1801c7d65: mov rbx, r10
    rbx = v22040;

    // 0x1801c7d75: lea r11, [rdi + r10]
    r11 = t429;

    // 0x1801c7d83: and r9, r11
    r9 = t430;

    // 0x1801c7d86: shr rdi, 0x21
    rdi = t431;

    // 0x1801c7d8d: adc edi, 0
    rdi = t432;

    // 0x1801c7d90: shl rdi, 0x21
    rdi = t433;

    // 0x1801c7d94: sub r9, rcx
    r9 = t434;

    // 0x1801c7d97: add r9, rdi
    r9 = t435;

    // 0x1801c7d9a: sub r9, r14
    r9 = t436;

    // 0x1801c7d9d: add r9, r8
    r9 = t437;

    // 0x1801c7da0: imul r9, rbx
    r9 = v22123;

    // 0x1801c7dbc: mov r10, r8
    r10 = v22163;

    // 0x1801c7dc3: sub rsi, r14
    rsi = t438;

    // 0x1801c7dc6: add r14, rcx
    r14 = t439;

    // 0x1801c7dc9: sub rsi, r9
    rsi = t440;

    // 0x1801c7dcc: add r14, r9
    r14 = t441;

    // 0x1801c7dd9: xor rax, rdi
    rax = t442;

    // 0x1801c7ddc: imul rax, rdi
    rax = t443;

    // 0x1801c7de0: mov rcx, rax
    rcx = v22219;

    // 0x1801c7de3: shr rcx, 0x3c
    rcx = t444;

    // 0x1801c7de7: mov r8, rax
    r8 = v22219;

    // 0x1801c7dea: shr r8, 0x20
    r8 = t445;

    // 0x1801c7dee: shr r8, cl
    r8 = t446;

    // 0x1801c7df5: add r14, rsi
    r14 = v22202;

    // 0x1801c7dfc: xor r8, rax
    r8 = t447;

    // 0x1801c7dff: mov r9, r8
    r9 = v22271;

    // 0x1801c7e02: mov r12, qword ptr [r12 + 0x1a8]
    r12 = 0x6b206c3c2fec906;

    // 0x1801c7e14: mov r8, r12
    r8 = v22280;

    // 0x1801c7e1e: mov rcx, r8
    rcx = v22293;

    // 0x1801c7e25: mov rax, r8
    rax = v22293;

    // 0x1801c7e2f: imul r9, rdi
    r9 = t448;

    // 0x1801c7e33: xor r9, rdx
    r9 = t449;

    // 0x1801c7e36: mov r14, r9
    r14 = v22326;

    // 0x1801c7e51: mov rdi, r12
    rdi = v22280;

    // 0x1801c7e5b: mov rcx, rdi
    rcx = v22368;

    // 0x1801c7e62: mov rdx, rdi
    rdx = v22368;

    // 0x1801c7e80: mov rdi, r12
    rdi = v22280;

    // 0x1801c7e8a: mov rcx, rdi
    rcx = v22426;

    // 0x1801c7e91: mov r8, rdi
    r8 = v22426;

    // 0x1801c7ecc: mov rdi, r12
    rdi = v22280;

    // 0x1801c7ed6: mov rcx, rdi
    rcx = v22509;

    // 0x1801c7edd: mov r8, rdi
    r8 = v22509;

    // 0x1801c7f0c: mov rsi, r12
    rsi = v22280;

    // 0x1801c7f16: mov rcx, rsi
    rcx = v22587;

    // 0x1801c7f1d: mov r9, rsi
    r9 = v22587;

    // 0x1801c7f31: mov r11, r12
    r11 = v22280;

    // 0x1801c7f3b: mov rcx, r11
    rcx = v22627;

    // 0x1801c7f42: mov rbx, r11
    rbx = v22627;

    // 0x1801c7f64: add r10, r14
    r10 = t450;

    // 0x1801c7f67: imul r10, qword ptr [rbp - 0xb8]
    r10 = t451;

    // 0x1801c7f89: sub r15, r10
    r15 = t452;

    // 0x1801c7f8c: imul r15, rax
    r15 = v22714;

    // 0x1801c7fa0: sete r14b
    r14 = t453;

    // 0x1801c7fb2: mov r11, r12
    r11 = v22280;

    // 0x1801c7fbc: mov rcx, r11
    rcx = v22760;

    // 0x1801c7fc3: mov rbx, r11
    rbx = v22760;

    // 0x1801c7ff4: mov r11, r12
    r11 = v22280;

    // 0x1801c7ffe: mov rcx, r11
    rcx = v22834;

    // 0x1801c8005: mov rbx, r11
    rbx = v22834;

    // 0x1801c802f: mov r8, qword ptr [rbp - 0x28]
    r8 = v20741;

    // 0x1801c8044: mov r11, rsi
    r11 = v22906;

    // 0x1801c804e: mov rcx, r11
    rcx = v22919;

    // 0x1801c8055: mov r9, r11
    r9 = v22919;

    // 0x1801c806c: mov rbx, rsi
    rbx = v22906;

    // 0x1801c8076: mov rcx, rbx
    rcx = v22966;

    // 0x1801c807d: mov r14, rbx
    r14 = v22966;

    // 0x1801c80be: mov r11, rsi
    r11 = v22906;

    // 0x1801c80c8: mov rcx, r11
    rcx = v23066;

    // 0x1801c80cf: mov rbx, r11
    rbx = v23066;

    // 0x1801c8109: mov rcx, rsi
    rcx = v23138;

    // 0x1801c8110: mov rbx, rsi
    rbx = v23138;

    // 0x1801c814d: mov r9, qword ptr [r8 + 0xa0]
    r9 = v14901;

    // 0x1801c815e: mov rdx, r9
    rdx = v23245;

    // 0x1801c8161: xor rdx, rax
    rdx = t454;

    // 0x1801c8164: imul rdx, rax
    rdx = t455;

    // 0x1801c8168: mov rcx, rdx
    rcx = v23258;

    // 0x1801c816b: shr rcx, 0x3c
    rcx = t456;

    // 0x1801c816f: mov rdi, rdx
    rdi = v23258;

    // 0x1801c8172: shr rdi, 0x20
    rdi = t457;

    // 0x1801c8176: shr rdi, cl
    rdi = t458;

    // 0x1801c8179: add r15, r10
    r15 = t459;

    // 0x1801c817c: xor rdi, rdx
    rdi = t460;

    // 0x1801c817f: imul rdi, rax
    rdi = t461;

    // 0x1801c818d: mov rsi, r9
    rsi = v23245;

    // 0x1801c8190: mov r10, r9
    r10 = v23245;

    // 0x1801c8193: xor rsi, rdx
    rsi = t462;

    // 0x1801c8196: imul rsi, rdx
    rsi = t463;

    // 0x1801c819a: mov rcx, rsi
    rcx = v23319;

    // 0x1801c819d: shr rcx, 0x3c
    rcx = t464;

    // 0x1801c81a1: mov rax, rsi
    rax = v23319;

    // 0x1801c81a4: shr rax, 0x20
    rax = t465;

    // 0x1801c81a8: shr rax, cl
    rax = t466;

    // 0x1801c81ab: xor rax, rsi
    rax = t467;

    // 0x1801c81ae: imul rax, rdx
    rax = t468;

    // 0x1801c81b2: xor rdi, rax
    rdi = t469;

    // 0x1801c81bf: xor r9, rdx
    r9 = t470;

    // 0x1801c81c2: imul r9, rdx
    r9 = t471;

    // 0x1801c81c6: mov rcx, r9
    rcx = v23375;

    // 0x1801c81c9: shr rcx, 0x3c
    rcx = t472;

    // 0x1801c81cd: mov rsi, r9
    rsi = v23375;

    // 0x1801c81d0: shr rsi, 0x20
    rsi = t473;

    // 0x1801c81d4: shr rsi, cl
    rsi = t474;

    // 0x1801c81e1: xor rcx, rdi
    rcx = t475;

    // 0x1801c81e4: mov r13, rcx
    r13 = v23406;

    // 0x1801c81eb: xor rsi, r9
    rsi = t476;

    // 0x1801c81ee: imul rsi, rdx
    rsi = t477;

    // 0x1801c81f2: xor rsi, rax
    rsi = t478;

    // 0x1801c81ff: mov rdi, r10
    rdi = v23310;

    // 0x1801c8209: xor rdi, rdx
    rdi = t479;

    // 0x1801c820c: imul rdi, rdx
    rdi = t480;

    // 0x1801c8210: mov rcx, rdi
    rcx = v23466;

    // 0x1801c8213: shr rcx, 0x3c
    rcx = t481;

    // 0x1801c8217: mov r9, rdi
    r9 = v23466;

    // 0x1801c821a: shr r9, 0x20
    r9 = t482;

    // 0x1801c821e: shr r9, cl
    r9 = t483;

    // 0x1801c822b: xor r14, rsi
    r14 = t484;

    // 0x1801c8232: xor r9, rdi
    r9 = t485;

    // 0x1801c8235: imul r9, rdx
    r9 = t486;

    // 0x1801c8239: xor r9, rax
    r9 = t487;

    // 0x1801c8246: xor rcx, r9
    rcx = t488;

    // 0x1801c8249: mov rdi, rcx
    rdi = v23535;

    // 0x1801c8272: sub r9, r15
    r9 = t489;

    // 0x1801c8275: imul r9, rdx
    r9 = 0x0;

    // 0x1801c8279: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v22040;

    // 0x1801c8285: lea rbx, [r15 + r9]
    rbx = v23287;

    // 0x1801c8293: sub r8, rbx
    r8 = t490;

    // 0x1801c8296: neg rbx
    rbx = t491;

    // 0x1801c82a3: imul r8, rcx
    r8 = v23620;

    // 0x1801c82a7: mov rcx, r14
    rcx = v23497;

    // 0x1801c82aa: or rcx, r13
    rcx = t492;

    // 0x1801c82b0: or rcx, rdi
    rcx = t493;

    // 0x1801c82b3: sete r14b
    r14 = t494;

    // 0x1801c82b7: movabs rdx, 0xaead68dc76a5289d
    rdx = 0xaead68dc76a5289d;

    // 0x1801c82c1: mov rdi, r10
    rdi = v23310;

    // 0x1801c82c4: xor rdi, rdx
    rdi = t495;

    // 0x1801c82c7: imul rdi, rdx
    rdi = t496;

    // 0x1801c82cb: mov rcx, rdi
    rcx = v23689;

    // 0x1801c82ce: shr rcx, 0x3c
    rcx = t497;

    // 0x1801c82d2: mov r11, rdi
    r11 = v23689;

    // 0x1801c82d5: shr r11, 0x20
    r11 = t498;

    // 0x1801c82d9: shr r11, cl
    r11 = t499;

    // 0x1801c82dc: xor r11, rdi
    r11 = t500;

    // 0x1801c82df: imul r11, rdx
    r11 = t501;

    // 0x1801c82e3: xor r11, rax
    r11 = t502;

    // 0x1801c82e6: sub r11, r15
    r11 = t503;

    // 0x1801c82e9: sub r11, r9
    r11 = v23736;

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
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t511;
    *(uint8_t*)0x7fff001fee7e = t512;
    *(uint8_t*)0x7fff001fee7d = t513;
    *(uint8_t*)0x7fff001fee7c = t514;
    *(uint8_t*)0x7fff001fee7b = t515;
    *(uint8_t*)0x7fff001fee7a = t516;
    *(uint8_t*)0x7fff001fee79 = t517;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee90 = v2234;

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

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t539;
    *(uint8_t*)0x7fff001feee6 = t540;
    *(uint8_t*)0x7fff001feee5 = t541;
    *(uint8_t*)0x7fff001feee4 = t542;
    *(uint8_t*)0x7fff001feee3 = t543;
    *(uint8_t*)0x7fff001feee2 = t544;
    *(uint8_t*)0x7fff001feee1 = t545;
    *(uint64_t*)0x7fff001feee0 = v2055;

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

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t560;
    *(uint8_t*)0x7fff001fef36 = t561;
    *(uint8_t*)0x7fff001fef35 = t562;
    *(uint8_t*)0x7fff001fef34 = t563;
    *(uint8_t*)0x7fff001fef33 = t564;
    *(uint8_t*)0x7fff001fef32 = t565;
    *(uint8_t*)0x7fff001fef31 = t566;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t567;
    *(uint8_t*)0x7fff001fef66 = t568;
    *(uint8_t*)0x7fff001fef65 = t569;
    *(uint8_t*)0x7fff001fef64 = t570;
    *(uint8_t*)0x7fff001fef63 = t571;
    *(uint8_t*)0x7fff001fef62 = t572;
    *(uint8_t*)0x7fff001fef61 = t573;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t574;
    *(uint8_t*)0x7fff001fef7e = t575;
    *(uint8_t*)0x7fff001fef7d = t576;
    *(uint8_t*)0x7fff001fef7c = t577;
    *(uint8_t*)0x7fff001fef7b = t578;
    *(uint8_t*)0x7fff001fef7a = t579;
    *(uint8_t*)0x7fff001fef79 = t580;
    *(uint64_t*)0x7fff001fef78 = v2053;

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

    // 0x1803f4183: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b4a1ab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b4a1af: mov dword ptr [r12 + 0x198], 0x65006b99
    *(uint32_t*)0x7fff001fefd8 = 0x65006b99;

    // 0x180b4a1c5: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x180b4a1d7: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x180b4a1ec: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x180d34304: push rbp
    *(uint8_t*)0x7fff001fee37 = t581;
    *(uint8_t*)0x7fff001fee36 = t582;
    *(uint8_t*)0x7fff001fee35 = t583;
    *(uint8_t*)0x7fff001fee34 = t584;
    *(uint8_t*)0x7fff001fee33 = t585;
    *(uint8_t*)0x7fff001fee32 = t586;
    *(uint8_t*)0x7fff001fee31 = t587;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d3432c: mov eax, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x180d3432e: and eax, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x180d34330: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = t590;
    *(uint8_t*)0x7fff001fedde = t591;
    *(uint8_t*)0x7fff001feddd = t592;
    *(uint8_t*)0x7fff001feddc = t593;
    *(uint32_t*)0x7fff001feddc = v2836;

    // 0x180d34338: lea r14d, [rcx + rax]
    *(bytes<0>*)<sym> = t594;

    // 0x180d3433c: and r14d, ebx
    *(bytes<0>*)<sym> = t595;

    // 0x180d34345: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t596;
    *(uint8_t*)0x7fff001fedbe = t597;
    *(uint8_t*)0x7fff001fedbd = t598;
    *(uint8_t*)0x7fff001fedbc = t599;
    *(uint8_t*)0x7fff001fedbb = t600;
    *(uint8_t*)0x7fff001fedba = t601;
    *(uint8_t*)0x7fff001fedb9 = t602;
    *(uint64_t*)0x7fff001fedb8 = v2827;

    // 0x180d3434d: mov ecx, edx
    *(bytes<0>*)<sym> = t603;

    // 0x180d3434f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t604;
    *(uint8_t*)0x7fff001fede6 = t605;
    *(uint8_t*)0x7fff001fede5 = t606;
    *(uint8_t*)0x7fff001fede4 = t607;
    *(uint8_t*)0x7fff001fede3 = t608;
    *(uint8_t*)0x7fff001fede2 = t609;
    *(uint8_t*)0x7fff001fede1 = t610;
    *(uint64_t*)0x7fff001fede0 = v2879;

    // 0x180d34353: and ecx, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x180d34355: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = t612;
    *(uint8_t*)0x7fff001fedce = t613;
    *(uint8_t*)0x7fff001fedcd = t614;
    *(uint8_t*)0x7fff001fedcc = t615;
    *(uint32_t*)0x7fff001fedcc = v2900;

    // 0x180d3435a: cmp r14d, eax
    *(bytes<0>*)<sym> = t616;

    // 0x180d34360: lea eax, [rcx + rdx]
    *(bytes<0>*)<sym> = t617;

    // 0x180d34377: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t618;
    *(uint8_t*)0x7fff001fee16 = t619;
    *(uint8_t*)0x7fff001fee15 = t620;
    *(uint8_t*)0x7fff001fee14 = t621;
    *(uint8_t*)0x7fff001fee13 = t622;
    *(uint8_t*)0x7fff001fee12 = t623;
    *(uint8_t*)0x7fff001fee11 = t624;
    *(uint64_t*)0x7fff001fee10 = v2953;

    // 0x180d3437d: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t625;

    // 0x180d34385: and edx, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x180d34387: add edx, r8d
    *(bytes<0>*)<sym> = t627;

    // 0x180d343aa: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2d1ef4fcb917e122;

    // 0x180d343ad: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v2829;

    // 0x180d343ba: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3057;

    // 0x180d3442c: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t628;
    *(uint8_t*)0x7fff001fec96 = t629;
    *(uint8_t*)0x7fff001fec95 = t630;
    *(uint8_t*)0x7fff001fec94 = t631;
    *(uint8_t*)0x7fff001fec93 = t632;
    *(uint8_t*)0x7fff001fec92 = t633;
    *(uint8_t*)0x7fff001fec91 = t634;
    *(uint64_t*)0x7fff001fec90 = v3190;

    // 0x180d34441: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t635;
    *(uint8_t*)0x7fff001fed26 = t636;
    *(uint8_t*)0x7fff001fed25 = t637;
    *(uint8_t*)0x7fff001fed24 = t638;
    *(uint8_t*)0x7fff001fed23 = t639;
    *(uint8_t*)0x7fff001fed22 = t640;
    *(uint8_t*)0x7fff001fed21 = t641;
    *(uint64_t*)0x7fff001fed20 = v3205;

    // 0x180d3444d: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t642;
    *(uint8_t*)0x7fff001fec9e = t643;
    *(uint8_t*)0x7fff001fec9d = t644;
    *(uint8_t*)0x7fff001fec9c = t645;
    *(uint8_t*)0x7fff001fec9b = t646;
    *(uint8_t*)0x7fff001fec9a = t647;
    *(uint8_t*)0x7fff001fec99 = t648;
    *(uint64_t*)0x7fff001fec98 = v3220;

    // 0x180d34462: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t649;
    *(uint8_t*)0x7fff001fed6e = t650;
    *(uint8_t*)0x7fff001fed6d = t651;
    *(uint8_t*)0x7fff001fed6c = t652;
    *(uint8_t*)0x7fff001fed6b = t653;
    *(uint8_t*)0x7fff001fed6a = t654;
    *(uint8_t*)0x7fff001fed69 = t655;
    *(uint64_t*)0x7fff001fed68 = v3235;

    // 0x180d34482: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3274;

    // 0x180d34490: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3294;

    // 0x180d34496: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180d344a0: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3330;

    // 0x180d344ab: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3350;

    // 0x180d344b9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3372;

    // 0x180d344cd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xd20b7d4203fa496d;

    // 0x180d344ff: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3390;

    // 0x180d34510: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7f73fd5a44943044;

    // 0x180d34553: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc2e1a87155e7bf3c;

    // 0x180d34573: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3587;

    // 0x180d3457f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3370;

    // 0x180d345ab: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d345b1: cmp ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x2182dd;

    // 0x180d345e5: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d345f2: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34603: cmp edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x326fd7;

    // 0x180d34611: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v3861;

    // 0x180d3461d: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t656;
    *(uint8_t*)0x7fff001fecbe = t657;
    *(uint8_t*)0x7fff001fecbd = t658;
    *(uint8_t*)0x7fff001fecbc = t659;
    *(uint8_t*)0x7fff001fecbb = t660;
    *(uint8_t*)0x7fff001fecba = t661;
    *(uint8_t*)0x7fff001fecb9 = t662;
    *(uint64_t*)0x7fff001fecb8 = v3874;

    // 0x180d34629: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v3887;

    // 0x180d34638: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t663;
    *(uint8_t*)0x7fff001fed5e = t664;
    *(uint8_t*)0x7fff001fed5d = t665;
    *(uint8_t*)0x7fff001fed5c = t666;
    *(uint8_t*)0x7fff001fed5b = t667;
    *(uint8_t*)0x7fff001fed5a = t668;
    *(uint8_t*)0x7fff001fed59 = t669;
    *(uint64_t*)0x7fff001fed58 = v3900;

    // 0x180d34647: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t670;
    *(uint8_t*)0x7fff001fecae = t671;
    *(uint8_t*)0x7fff001fecad = t672;
    *(uint8_t*)0x7fff001fecac = t673;
    *(uint8_t*)0x7fff001fecab = t674;
    *(uint8_t*)0x7fff001fecaa = t675;
    *(uint8_t*)0x7fff001feca9 = t676;
    *(uint64_t*)0x7fff001feca8 = v3913;

    // 0x180d34656: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t677;
    *(uint8_t*)0x7fff001fecd6 = t678;
    *(uint8_t*)0x7fff001fecd5 = t679;
    *(uint8_t*)0x7fff001fecd4 = t680;
    *(uint8_t*)0x7fff001fecd3 = t681;
    *(uint8_t*)0x7fff001fecd2 = t682;
    *(uint8_t*)0x7fff001fecd1 = t683;
    *(uint64_t*)0x7fff001fecd0 = v3926;

    // 0x180d34665: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3939;

    // 0x180d34674: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t684;
    *(uint8_t*)0x7fff001feca6 = t685;
    *(uint8_t*)0x7fff001feca5 = t686;
    *(uint8_t*)0x7fff001feca4 = t687;
    *(uint8_t*)0x7fff001feca3 = t688;
    *(uint8_t*)0x7fff001feca2 = t689;
    *(uint8_t*)0x7fff001feca1 = t690;
    *(uint64_t*)0x7fff001feca0 = v3952;

    // 0x180d34683: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t691;
    *(uint8_t*)0x7fff001fed86 = t692;
    *(uint8_t*)0x7fff001fed85 = t693;
    *(uint8_t*)0x7fff001fed84 = t694;
    *(uint8_t*)0x7fff001fed83 = t695;
    *(uint8_t*)0x7fff001fed82 = t696;
    *(uint8_t*)0x7fff001fed81 = t697;
    *(uint64_t*)0x7fff001fed80 = v3965;

    // 0x180d34692: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v3978;

    // 0x180d346a1: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3991;

    // 0x180d346b4: mov qword ptr [r11 + r14], r8
    *(uint8_t*)0x7fff001fee07 = t698;
    *(uint8_t*)0x7fff001fee06 = t699;
    *(uint8_t*)0x7fff001fee05 = t700;
    *(uint8_t*)0x7fff001fee04 = t701;
    *(uint8_t*)0x7fff001fee03 = t702;
    *(uint8_t*)0x7fff001fee02 = t703;
    *(uint8_t*)0x7fff001fee01 = t704;
    *(uint64_t*)0x7fff001fee00 = v4006;

    // 0x180d346d4: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x1e;
    *(uint8_t*)0x7fff001fecc6 = 0x9a;
    *(uint8_t*)0x7fff001fecc5 = 0x99;
    *(uint8_t*)0x7fff001fecc4 = 0x37;
    *(uint8_t*)0x7fff001fecc3 = 0xeb;
    *(uint8_t*)0x7fff001fecc2 = 0xa1;
    *(uint8_t*)0x7fff001fecc1 = 0x82;
    *(uint64_t*)0x7fff001fecc0 = v4051;

    // 0x180d346fc: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4079;

    // 0x180d34706: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4094;

    // 0x180d34710: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t705;
    *(uint8_t*)0x7fff001fecb6 = t706;
    *(uint8_t*)0x7fff001fecb5 = t707;
    *(uint8_t*)0x7fff001fecb4 = t708;
    *(uint8_t*)0x7fff001fecb3 = t709;
    *(uint8_t*)0x7fff001fecb2 = t710;
    *(uint8_t*)0x7fff001fecb1 = t711;
    *(uint64_t*)0x7fff001fecb0 = v4113;

    // 0x180d3471b: lea edx, [r11 + 0x1f8]
    *(bytes<0>*)<sym> = t712;

    // 0x180d34727: and edx, eax
    *(bytes<0>*)<sym> = t713;

    // 0x180d3472d: cmp edx, r9d
    *(bytes<0>*)<sym> = t714;

    // 0x180d34734: mov ecx, edi
    *(bytes<0>*)<sym> = t715;

    // 0x180d34736: adc ecx, 0
    *(bytes<0>*)<sym> = t716;

    // 0x180d34742: and esi, eax
    *(bytes<0>*)<sym> = t717;

    // 0x180d34747: cmp esi, ebx
    *(bytes<0>*)<sym> = t718;

    // 0x180d3474d: mov ecx, r8d
    *(bytes<0>*)<sym> = t719;

    // 0x180d34750: adc ecx, 0
    *(bytes<0>*)<sym> = t720;

    // 0x180d3477f: mov qword ptr [rsi + rdx], r10
    *(uint8_t*)0x7fff001fee07 = t721;
    *(uint8_t*)0x7fff001fee06 = t722;
    *(uint8_t*)0x7fff001fee05 = t723;
    *(uint8_t*)0x7fff001fee04 = t724;
    *(uint8_t*)0x7fff001fee03 = t725;
    *(uint8_t*)0x7fff001fee02 = t726;
    *(uint8_t*)0x7fff001fee01 = t727;
    *(uint64_t*)0x7fff001fee00 = v4275;

    // 0x180d34783: lea esi, [r11 + 0x170]
    *(bytes<0>*)<sym> = t728;

    // 0x180d34790: and esi, r10d
    *(bytes<0>*)<sym> = t729;

    // 0x180d34793: cmp esi, r9d
    *(bytes<0>*)<sym> = t730;

    // 0x180d34796: mov ecx, edi
    *(bytes<0>*)<sym> = t715;

    // 0x180d34798: adc ecx, 0
    *(bytes<0>*)<sym> = t731;

    // 0x180d347a4: and edx, r10d
    *(bytes<0>*)<sym> = t732;

    // 0x180d347a7: cmp edx, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x180d347ac: mov ecx, r8d
    *(bytes<0>*)<sym> = t719;

    // 0x180d347af: adc ecx, 0
    *(bytes<0>*)<sym> = t734;

    // 0x180d347bc: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t735;
    *(uint8_t*)0x7fff001feda6 = t736;
    *(uint8_t*)0x7fff001feda5 = t737;
    *(uint8_t*)0x7fff001feda4 = t738;
    *(uint8_t*)0x7fff001feda3 = t739;
    *(uint8_t*)0x7fff001feda2 = t740;
    *(uint8_t*)0x7fff001feda1 = t741;
    *(uint64_t*)0x7fff001feda0 = v4386;

    // 0x180d3480e: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34814: cmp edi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x6485d6;

    // 0x180d3484b: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34859: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3486c: cmp edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x65b70d;

    // 0x180d34897: add esi, 0x180
    *(bytes<0>*)<sym> = t742;

    // 0x180d3489d: and esi, r13d
    *(bytes<0>*)<sym> = t743;

    // 0x180d348a0: cmp esi, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t744;

    // 0x180d348a7: adc edi, 0
    *(bytes<0>*)<sym> = t745;

    // 0x180d348b3: and ebx, r13d
    *(bytes<0>*)<sym> = t746;

    // 0x180d348b6: cmp ebx, r11d
    *(bytes<0>*)<sym> = t747;

    // 0x180d348bd: adc edi, 0
    *(bytes<0>*)<sym> = t748;

    // 0x180d3490e: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34917: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3491d: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x180d34961: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3496a: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3497d: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3498a: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fee00 = v4703;

    // 0x180d34996: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d349cc: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001fee00 = v5174;

    // 0x180d349d4: lea eax, [r13 + 0x208]
    *(bytes<0>*)<sym> = t749;

    // 0x180d349e0: and eax, esi
    *(bytes<0>*)<sym> = t750;

    // 0x180d349e2: cmp eax, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t751;

    // 0x180d349e9: adc ecx, 0
    *(bytes<0>*)<sym> = t752;

    // 0x180d349f5: and edx, esi
    *(bytes<0>*)<sym> = t753;

    // 0x180d349fd: cmp edx, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t754;

    // 0x180d34a04: adc ecx, 0
    *(bytes<0>*)<sym> = t755;

    // 0x180d34a58: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34a60: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34aa5: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34aaf: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34ac3: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34afa: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fee00 = v5615;

    // 0x180d34b03: lea r10d, [rax + r13]
    *(bytes<0>*)<sym> = t756;

    // 0x180d34b0c: and r10d, edi
    *(bytes<0>*)<sym> = t757;

    // 0x180d34b11: cmp r10d, eax
    *(bytes<0>*)<sym> = t758;

    // 0x180d34b1b: add eax, ecx
    *(bytes<0>*)<sym> = t759;

    // 0x180d34b29: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t760;

    // 0x180d34b31: and edx, ecx
    *(bytes<0>*)<sym> = t761;

    // 0x180d34b33: add edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t762;

    // 0x180d34b4f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t763;
    *(uint8_t*)0x7fff001fedae = t764;
    *(uint8_t*)0x7fff001fedad = t765;
    *(uint8_t*)0x7fff001fedac = t766;
    *(uint8_t*)0x7fff001fedab = t767;
    *(uint8_t*)0x7fff001fedaa = t768;
    *(uint8_t*)0x7fff001feda9 = t769;
    *(uint64_t*)0x7fff001feda8 = v5758;

    // 0x180d34b91: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34b9a: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x1c9468;

    // 0x180d34bd6: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34be0: cmp eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x4a034b;

    // 0x180d34c10: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t770;
    *(uint8_t*)0x7fff001feda6 = t771;
    *(uint8_t*)0x7fff001feda5 = t772;
    *(uint8_t*)0x7fff001feda4 = t773;
    *(uint8_t*)0x7fff001feda3 = t774;
    *(uint8_t*)0x7fff001feda2 = t775;
    *(uint8_t*)0x7fff001feda1 = t776;
    *(uint64_t*)0x7fff001feda0 = v6061;

    // 0x180d34c4e: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x7ecb98;

    // 0x180d34c6b: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xfffecb98;

    // 0x180d34c7a: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34c90: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x180d34cdc: cmp edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x62db8d;

    // 0x180d34ce9: mov qword ptr [r15 + r10], rsi
    *(uint64_t*)0x7fff001fee00 = v6044;

    // 0x180d34cf0: cmp r8d, 0x1d2473
    *(bytes<0>*)<sym> = 0xffe2db8e;

    // 0x180d34d13: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xffe2db8e;

    // 0x180d34d2a: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34d48: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34d51: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34d96: lea edx, [rbx + rax]
    *(bytes<0>*)<sym> = t777;

    // 0x180d34d99: and edx, r15d
    *(bytes<0>*)<sym> = t778;

    // 0x180d34d9e: cmp edx, eax
    *(bytes<0>*)<sym> = t779;

    // 0x180d34da8: lea eax, [rsi + r8]
    *(bytes<0>*)<sym> = t780;

    // 0x180d34db8: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t781;

    // 0x180d34dc1: and edi, esi
    *(bytes<0>*)<sym> = t782;

    // 0x180d34dc7: add edi, r11d
    *(bytes<0>*)<sym> = t783;

    // 0x180d34df7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t784;
    *(uint8_t*)0x7fff001fed96 = t785;
    *(uint8_t*)0x7fff001fed95 = t786;
    *(uint8_t*)0x7fff001fed94 = t787;
    *(uint8_t*)0x7fff001fed93 = t788;
    *(uint8_t*)0x7fff001fed92 = t789;
    *(uint8_t*)0x7fff001fed91 = t790;
    *(uint64_t*)0x7fff001fed90 = v6791;

    // 0x180d34e10: lea ecx, [rbx + 0x10]
    *(bytes<0>*)<sym> = t791;

    // 0x180d34e13: and ecx, r15d
    *(bytes<0>*)<sym> = t792;

    // 0x180d34e18: cmp ecx, 0x10
    *(bytes<0>*)<sym> = t793;

    // 0x180d34e1e: lea edi, [rax + r8]
    *(bytes<0>*)<sym> = t794;

    // 0x180d34e2f: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t795;

    // 0x180d34e39: and r8d, eax
    *(bytes<0>*)<sym> = t796;

    // 0x180d34e3c: add r8d, r11d
    *(bytes<0>*)<sym> = t797;

    // 0x180d34e49: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t798;
    *(uint8_t*)0x7fff001fedae = t799;
    *(uint8_t*)0x7fff001fedad = t800;
    *(uint8_t*)0x7fff001fedac = t801;
    *(uint8_t*)0x7fff001fedab = t802;
    *(uint8_t*)0x7fff001fedaa = t803;
    *(uint8_t*)0x7fff001feda9 = t804;
    *(uint64_t*)0x7fff001feda8 = v6926;

    // 0x180d34e5a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t805;
    *(uint8_t*)0x7fff001fed8e = t806;
    *(uint8_t*)0x7fff001fed8d = t807;
    *(uint8_t*)0x7fff001fed8c = t808;
    *(uint8_t*)0x7fff001fed8b = t809;
    *(uint8_t*)0x7fff001fed8a = t810;
    *(uint8_t*)0x7fff001fed89 = t811;
    *(uint64_t*)0x7fff001fed88 = v6954;

    // 0x180d34ea4: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34eaa: cmp r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x303a63;

    // 0x180d34ee6: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34ef6: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34f0a: cmp r8d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x7c3371;

    // 0x180d34f21: mov qword ptr [r9 + rax], r12
    *(uint64_t*)0x7fff001fee00 = v6626;

    // 0x180d34f43: lea r15d, [rax + 8]
    *(bytes<0>*)<sym> = t812;

    // 0x180d34f47: and r15d, r13d
    *(bytes<0>*)<sym> = t813;

    // 0x180d34f4d: cmp r15d, 8
    *(bytes<0>*)<sym> = t814;

    // 0x180d34f59: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t815;

    // 0x180d34f6a: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t816;

    // 0x180d34f75: and r10d, r8d
    *(bytes<0>*)<sym> = t817;

    // 0x180d34f78: add r10d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t818;

    // 0x180d34fd3: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34fdc: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d34fe9: mov qword ptr [rax + rdx], r14
    *(uint64_t*)0x7fff001fee00 = v6825;

    // 0x180d3502c: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3503a: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3504b: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d35059: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3506d: mov qword ptr [rdi + rdx], rcx
    *(uint64_t*)0x7fff001fee00 = v7278;

    // 0x180d35095: mov qword ptr [r12 + r15], r8
    *(uint64_t*)0x7fff001fee00 = v7756;

    // 0x180d350a2: lea r11d, [r14 + rcx]
    *(bytes<0>*)<sym> = t819;

    // 0x180d350ac: and r11d, r10d
    *(bytes<0>*)<sym> = t820;

    // 0x180d350b1: cmp r11d, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x180d350bb: lea ecx, [rdx + r12]
    *(bytes<0>*)<sym> = t822;

    // 0x180d350cb: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t823;

    // 0x180d350d5: and esi, edx
    *(bytes<0>*)<sym> = t824;

    // 0x180d350db: add esi, r15d
    *(bytes<0>*)<sym> = t825;

    // 0x180d3512a: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d35130: cmp edi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x331de2;

    // 0x180d35169: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d35182: cmp edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x4a2eec;

    // 0x180d351a9: mov qword ptr [rcx + r11], rdx
    *(uint64_t*)0x7fff001fee00 = v8174;

    // 0x180d351ad: lea eax, [r14 + 0x18]
    *(bytes<0>*)<sym> = t826;

    // 0x180d351b7: and eax, r8d
    *(bytes<0>*)<sym> = t827;

    // 0x180d351bc: cmp eax, 0x18
    *(bytes<0>*)<sym> = t828;

    // 0x180d351c2: lea edx, [rcx + r12]
    *(bytes<0>*)<sym> = t829;

    // 0x180d351d2: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t830;

    // 0x180d351dc: and esi, ecx
    *(bytes<0>*)<sym> = t831;

    // 0x180d351de: add esi, r15d
    *(bytes<0>*)<sym> = t832;

    // 0x180d35229: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d35231: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3527c: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3528d: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3529a: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d352d5: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fee00 = v8619;

    // 0x180d352dd: add eax, 0x20
    *(bytes<0>*)<sym> = t833;

    // 0x180d352e0: and eax, r12d
    *(bytes<0>*)<sym> = t834;

    // 0x180d352e3: cmp eax, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t835;

    // 0x180d352ea: adc ecx, 0
    *(bytes<0>*)<sym> = t836;

    // 0x180d352f6: and edx, r12d
    *(bytes<0>*)<sym> = t837;

    // 0x180d352f9: cmp edx, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t838;

    // 0x180d35300: adc ecx, 0
    *(bytes<0>*)<sym> = t839;

    // 0x180d35354: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3535c: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d353a4: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d353b5: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d353cd: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d353fb: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fee00 = v9065;

    // 0x180d35403: lea ecx, [r14 + 0x28]
    *(bytes<0>*)<sym> = t840;

    // 0x180d3540c: and ecx, eax
    *(bytes<0>*)<sym> = t841;

    // 0x180d35410: cmp ecx, 0x28
    *(bytes<0>*)<sym> = t842;

    // 0x180d3541a: lea edx, [rax + r15]
    *(bytes<0>*)<sym> = t843;

    // 0x180d3542a: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t844;

    // 0x180d35434: and esi, eax
    *(bytes<0>*)<sym> = t845;

    // 0x180d3543a: add esi, r11d
    *(bytes<0>*)<sym> = t846;

    // 0x180d35498: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3549f: cmp r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x62a3e5;

    // 0x180d354dc: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d354eb: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d354f8: cmp eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x3137f4;

    // 0x180d35513: lea edi, [r14 + 0x48]
    *(bytes<0>*)<sym> = t847;

    // 0x180d35517: and edi, r12d
    *(bytes<0>*)<sym> = t848;

    // 0x180d3551c: cmp edi, 0x48
    *(bytes<0>*)<sym> = t849;

    // 0x180d35522: lea r8d, [rax + r15]
    *(bytes<0>*)<sym> = t850;

    // 0x180d35533: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t851;

    // 0x180d3553e: and r9d, eax
    *(bytes<0>*)<sym> = t852;

    // 0x180d35541: add r9d, r11d
    *(bytes<0>*)<sym> = t853;

    // 0x180d355a7: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x3d0836;

    // 0x180d355b0: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xffc28001;

    // 0x180d355e0: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d355e7: mov qword ptr [r13 + rcx], rsi
    *(uint64_t*)0x7fff001fee00 = v9484;

    // 0x180d35600: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d35616: cmp r13d, 0x7fffd1
    *(bytes<0>*)<sym> = 0xff80002f;

    // 0x180d3562a: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xffffffd1;

    // 0x180d3563b: cmp esi, 0x2f
    *(bytes<0>*)<sym> = 0xffffffd1;

    // 0x180d3565f: mov qword ptr [r15 + rdi], r8
    *(uint64_t*)0x7fff001fee00 = v10011;

    // 0x180d35667: lea esi, [r12 + 0x40]
    *(bytes<0>*)<sym> = t854;

    // 0x180d35671: and esi, ecx
    *(bytes<0>*)<sym> = t855;

    // 0x180d35675: cmp esi, 0x40
    *(bytes<0>*)<sym> = t856;

    // 0x180d3567f: add r8d, ecx
    *(bytes<0>*)<sym> = t857;

    // 0x180d3568e: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t858;

    // 0x180d35699: and edi, ecx
    *(bytes<0>*)<sym> = t859;

    // 0x180d3569b: add edi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t860;

    // 0x180d356c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9dbcd193da0f0571;

    // 0x180d356cf: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v10175;

    // 0x180d356e0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9dbcd193da0f0572;

    // 0x180d35722: cmp r14d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x3d0836;

    // 0x180d35761: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d35774: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d35786: cmp r10d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x22c82f;

    // 0x180d357c5: mov qword ptr [r8 + rcx], rdx
    *(uint64_t*)0x7fff001fee00 = v10512;

    // 0x180d35874: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v10693;

    // 0x180d358d0: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v10205;

    // 0x180d358dc: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v10828;

    // 0x180d358eb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda3 = 0x30;
    *(uint8_t*)0x7fff001feda2 = 0x52;
    *(uint8_t*)0x7fff001feda1 = 0x19;
    *(uint64_t*)0x7fff001feda0 = v10845;

    // 0x180d35917: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v10888;

    // 0x180d35939: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc371772e2947722d;

    // 0x180d3597b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x65de8afa7dbf6b64;

    // 0x180d359c8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb4a4b8ee6e665cdc;

    // 0x180d359d2: mov dword ptr [rbp - 0xb0], r8d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180d35a08: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v11168;

    // 0x180d35a2b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v11216;

    // 0x180d35a3f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf0d8677fe930a7d1;

    // 0x180d35a46: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v11255;

    // 0x180d35a59: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf0d8677fe930a7d2;

    // 0x180d35ad2: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xe4;
    *(uint8_t*)0x7fff001fecde = 0xda;
    *(uint8_t*)0x7fff001fecdd = 0x7b;
    *(uint8_t*)0x7fff001fecdc = 0x3c;
    *(uint8_t*)0x7fff001fecdb = 0x78;
    *(uint8_t*)0x7fff001fecda = 0xe2;
    *(uint8_t*)0x7fff001fecd9 = 0xbf;
    *(uint64_t*)0x7fff001fecd8 = v11402;

    // 0x180d35b1d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb130e34fef4cd5f6;

    // 0x180d35b24: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11501;

    // 0x180d35b78: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xb4;
    *(uint8_t*)0x7fff001fecee = 0x17;
    *(uint8_t*)0x7fff001feced = 0x83;
    *(uint8_t*)0x7fff001fecec = 0xc3;
    *(uint8_t*)0x7fff001feceb = 0xe7;
    *(uint8_t*)0x7fff001fecea = 0x2d;
    *(uint8_t*)0x7fff001fece9 = 0x56;
    *(uint64_t*)0x7fff001fece8 = v11589;

    // 0x180d35c49: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11826;

    // 0x180d35c50: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x33;
    *(uint8_t*)0x7fff001fecf6 = 0x3a;
    *(uint8_t*)0x7fff001fecf5 = 0xf7;
    *(uint8_t*)0x7fff001fecf4 = 0xab;
    *(uint8_t*)0x7fff001fecf3 = 0x73;
    *(uint8_t*)0x7fff001fecf2 = 0x41;
    *(uint8_t*)0x7fff001fecf1 = 0xe2;
    *(uint64_t*)0x7fff001fecf0 = v11655;

    // 0x180d35cb0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7fdaf491afd0f621;

    // 0x180d35cbf: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11974;

    // 0x180d35cc8: mov dword ptr [rbp - 0xe4], eax
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x180d35d01: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v12049;

    // 0x180d35d70: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x78;
    *(uint8_t*)0x7fff001fed06 = 0xdf;
    *(uint8_t*)0x7fff001fed05 = 0x11;
    *(uint8_t*)0x7fff001fed04 = 0x6e;
    *(uint8_t*)0x7fff001fed03 = 0xea;
    *(uint8_t*)0x7fff001fed02 = 0x5c;
    *(uint8_t*)0x7fff001fed01 = 0x19;
    *(uint64_t*)0x7fff001fed00 = v12180;

    // 0x180d35d84: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x5;
    *(uint8_t*)0x7fff001fed0a = 0xb4;
    *(uint8_t*)0x7fff001fed09 = 0xba;
    *(uint64_t*)0x7fff001fed08 = v12036;

    // 0x180d35dcc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12297;

    // 0x180d35de9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12342;

    // 0x180d35e77: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v12513;

    // 0x180d35e90: cmp rdx, rax
    *(bytes<0>*)<sym> = t861;

    // 0x180d35e93: adc esi, 0
    *(bytes<0>*)<sym> = t862;

    // 0x180d35e96: cmp rax, 1
    *(bytes<0>*)<sym> = 0x7ffa4b4574;

    // 0x180d35e9a: adc esi, -1
    *(bytes<0>*)<sym> = t863;

    // 0x180d35f91: cmp r12, rax
    *(bytes<0>*)<sym> = t864;

    // 0x180d36006: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v12931;

    // 0x180d36011: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v13045;

    // 0x180d36034: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t865;
    *(uint8_t*)0x7fff001fed5e = t866;
    *(uint8_t*)0x7fff001fed5d = t867;
    *(uint8_t*)0x7fff001fed5c = t868;
    *(uint8_t*)0x7fff001fed5b = t869;
    *(uint8_t*)0x7fff001fed5a = t870;
    *(uint8_t*)0x7fff001fed59 = t871;
    *(uint64_t*)0x7fff001fed58 = v13089;

    // 0x180d361b4: mov qword ptr [r15], rax
    *(uint64_t*)0x7fff001fee40 = v13520;

    // 0x180d361be: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t872;
    *(uint8_t*)0x7fff001fee7e = t873;
    *(uint8_t*)0x7fff001fee7d = t874;
    *(uint8_t*)0x7fff001fee7c = t875;
    *(uint8_t*)0x7fff001fee7b = t876;
    *(uint8_t*)0x7fff001fee7a = t877;
    *(uint8_t*)0x7fff001fee79 = t878;
    *(uint64_t*)0x7fff001fee78 = v13533;

    // 0x180d361c2: mov qword ptr [r15 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t879;
    *(uint8_t*)0x7fff001feebe = t880;
    *(uint8_t*)0x7fff001feebd = t881;
    *(uint8_t*)0x7fff001feebc = t882;
    *(uint8_t*)0x7fff001feebb = t883;
    *(uint8_t*)0x7fff001feeba = t884;
    *(uint8_t*)0x7fff001feeb9 = t885;
    *(uint64_t*)0x7fff001feeb8 = v13317;

    // 0x180d361c6: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t886;
    *(uint8_t*)0x7fff001feec6 = t887;
    *(uint8_t*)0x7fff001feec5 = t888;
    *(uint8_t*)0x7fff001feec4 = t889;
    *(uint8_t*)0x7fff001feec3 = t890;
    *(uint8_t*)0x7fff001feec2 = t891;
    *(uint8_t*)0x7fff001feec1 = t892;
    *(uint64_t*)0x7fff001feec0 = v13367;

    // 0x180d361cd: mov qword ptr [r15 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t893;
    *(uint8_t*)0x7fff001fef0e = t894;
    *(uint8_t*)0x7fff001fef0d = t895;
    *(uint8_t*)0x7fff001fef0c = t896;
    *(uint8_t*)0x7fff001fef0b = t897;
    *(uint8_t*)0x7fff001fef0a = t898;
    *(uint8_t*)0x7fff001fef09 = t899;
    *(uint64_t*)0x7fff001fef08 = v13421;

    // 0x180d361d4: mov qword ptr [r15 + 0xf8], r11
    *(uint64_t*)0x7fff001fef38 = v13482;

    // 0x180d361fb: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t900;
    *(uint8_t*)0x7fff001fef66 = t901;
    *(uint8_t*)0x7fff001fef65 = t902;
    *(uint8_t*)0x7fff001fef64 = t903;
    *(uint8_t*)0x7fff001fef63 = t904;
    *(uint8_t*)0x7fff001fef62 = t905;
    *(uint8_t*)0x7fff001fef61 = t906;
    *(uint64_t*)0x7fff001fef60 = v13626;

    // 0x180d36245: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v13696;

    // 0x180d362c6: add edx, r10d
    *(bytes<0>*)<sym> = t907;

    // 0x180d36337: mov eax, edx
    *(bytes<0>*)<sym> = t908;

    // 0x180d36363: mov dword ptr [r15 + 0x199], r10d
    *(uint32_t*)0x7fff001fefd9 = 0x914386af;

    // 0x180d3636e: mov word ptr [r15 + 0x19d], r10w
    *(uint16_t*)0x7fff001fefdd = 0x948b;

    // 0x180d363e2: mov dword ptr [r15 + 0x1a1], edi
    *(uint32_t*)0x7fff001fefe1 = 0x51787257;

    // 0x180d363ed: mov word ptr [r15 + 0x1a5], di
    *(uint16_t*)0x7fff001fefe5 = 0xfca;

    // 0x180d3644e: mov dword ptr [r15 + 0x1a9], esi
    *(uint32_t*)0x7fff001fefe9 = 0x2a791a38;

    // 0x180d36459: mov word ptr [r15 + 0x1ad], si
    *(uint16_t*)0x7fff001fefed = 0x38c7;

    // 0x180d3649c: mov word ptr [r15 + 0x1b5], si
    *(uint16_t*)0x7fff001feff5 = 0x37fa;

    // 0x180d364a4: mov dword ptr [r15 + 0x1b1], eax
    *(uint32_t*)0x7fff001feff1 = 0x5b579678;

    // 0x180394493: call 0x180207196
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x180394498;

    // 0x180207196: push r15
    *(uint8_t*)0x7fff001feff7 = t909;
    *(uint8_t*)0x7fff001feff6 = t910;
    *(uint8_t*)0x7fff001feff5 = t911;
    *(uint8_t*)0x7fff001feff4 = t912;
    *(uint8_t*)0x7fff001feff3 = t913;
    *(uint8_t*)0x7fff001feff2 = t914;
    *(uint8_t*)0x7fff001feff1 = t915;
    *(uint64_t*)0x7fff001feff0 = v14664;

    // 0x180207198: push r14
    *(uint8_t*)0x7fff001fefef = t916;
    *(uint8_t*)0x7fff001fefee = t917;
    *(uint8_t*)0x7fff001fefed = t918;
    *(uint8_t*)0x7fff001fefeb = t919;
    *(uint8_t*)0x7fff001fefea = t920;
    *(uint8_t*)0x7fff001fefe9 = t921;
    *(uint64_t*)0x7fff001fefe8 = v14668;

    // 0x18020719a: push r13
    *(uint8_t*)0x7fff001fefe7 = t922;
    *(uint8_t*)0x7fff001fefe6 = t923;
    *(uint8_t*)0x7fff001fefe5 = t924;
    *(uint8_t*)0x7fff001fefe3 = t925;
    *(uint8_t*)0x7fff001fefe2 = t926;
    *(uint8_t*)0x7fff001fefe1 = t927;
    *(uint64_t*)0x7fff001fefe0 = v14688;

    // 0x18020719c: push r12
    *(uint64_t*)0x7fff001fefd8 = v14678;

    // 0x18020719e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t928;
    *(uint8_t*)0x7fff001fefd6 = t929;
    *(uint8_t*)0x7fff001fefd5 = t930;
    *(uint8_t*)0x7fff001fefd4 = t931;
    *(uint8_t*)0x7fff001fefd3 = t932;
    *(uint8_t*)0x7fff001fefd2 = t933;
    *(uint8_t*)0x7fff001fefd1 = t934;
    *(uint64_t*)0x7fff001fefd0 = v14684;

    // 0x18020719f: push rdi
    *(uint8_t*)0x7fff001fefcf = t935;
    *(uint8_t*)0x7fff001fefce = t936;
    *(uint8_t*)0x7fff001fefcd = t937;
    *(uint8_t*)0x7fff001fefcc = t938;
    *(uint8_t*)0x7fff001fefcb = t939;
    *(uint8_t*)0x7fff001fefca = t940;
    *(uint8_t*)0x7fff001fefc9 = t941;
    *(uint64_t*)0x7fff001fefc8 = v14642;

    // 0x1802071a0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t942;
    *(uint8_t*)0x7fff001fefc6 = t943;
    *(uint8_t*)0x7fff001fefc5 = t944;
    *(uint8_t*)0x7fff001fefc4 = t945;
    *(uint8_t*)0x7fff001fefc3 = t946;
    *(uint8_t*)0x7fff001fefc2 = t947;
    *(uint8_t*)0x7fff001fefc1 = t948;
    *(uint64_t*)0x7fff001fefc0 = v14698;

    // 0x1802071a1: push rbx
    *(uint8_t*)0x7fff001fefbf = t949;
    *(uint8_t*)0x7fff001fefbe = t950;
    *(uint8_t*)0x7fff001fefbd = t951;
    *(uint8_t*)0x7fff001fefbc = t952;
    *(uint8_t*)0x7fff001fefbb = t953;
    *(uint8_t*)0x7fff001fefba = t954;
    *(uint8_t*)0x7fff001fefb9 = t955;
    *(uint64_t*)0x7fff001fefb8 = v14676;

    // 0x1802071d2: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1803944a0: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x1803944a5;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t956;
    *(uint8_t*)0x7fff001fee4e = t957;
    *(uint8_t*)0x7fff001fee4d = t958;
    *(uint8_t*)0x7fff001fee4c = t959;
    *(uint8_t*)0x7fff001fee4b = t960;
    *(uint8_t*)0x7fff001fee4a = t961;
    *(uint8_t*)0x7fff001fee49 = t962;
    *(uint64_t*)0x7fff001fee48 = v14886;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v14828;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v14955;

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
    *(uint8_t*)0x7fff001fee7f = t963;
    *(uint8_t*)0x7fff001fee7e = t964;
    *(uint8_t*)0x7fff001fee7d = t965;
    *(uint8_t*)0x7fff001fee7c = t966;
    *(uint8_t*)0x7fff001fee7b = t967;
    *(uint8_t*)0x7fff001fee7a = t968;
    *(uint8_t*)0x7fff001fee79 = t969;
    *(uint64_t*)0x7fff001fee78 = v14648;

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
    *(uint64_t*)0x7fff001fee28 = v14969;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t970;
    *(uint8_t*)0x7fff001fee26 = t971;
    *(uint8_t*)0x7fff001fee25 = t972;
    *(uint8_t*)0x7fff001fee24 = t973;
    *(uint8_t*)0x7fff001fee23 = t974;
    *(uint8_t*)0x7fff001fee22 = t975;
    *(uint8_t*)0x7fff001fee21 = t976;
    *(uint64_t*)0x7fff001fee20 = v14880;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v15080;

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
    *(uint8_t*)0x7fff001feebf = t977;
    *(uint8_t*)0x7fff001feebe = t978;
    *(uint8_t*)0x7fff001feebd = t979;
    *(uint8_t*)0x7fff001feebc = t980;
    *(uint8_t*)0x7fff001feebb = t981;
    *(uint8_t*)0x7fff001feeba = t982;
    *(uint8_t*)0x7fff001feeb9 = t983;
    *(uint64_t*)0x7fff001feeb8 = v14847;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t984;
    *(uint8_t*)0x7fff001feec6 = t985;
    *(uint8_t*)0x7fff001feec5 = t986;
    *(uint8_t*)0x7fff001feec4 = t987;
    *(uint8_t*)0x7fff001feec3 = t988;
    *(uint8_t*)0x7fff001feec2 = t989;
    *(uint8_t*)0x7fff001feec1 = t990;
    *(uint64_t*)0x7fff001feec0 = v14854;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t991;
    *(uint8_t*)0x7fff001feece = t992;
    *(uint8_t*)0x7fff001feecd = t993;
    *(uint8_t*)0x7fff001feecc = t994;
    *(uint8_t*)0x7fff001feecb = t995;
    *(uint8_t*)0x7fff001feeca = t996;
    *(uint8_t*)0x7fff001feec9 = t997;
    *(uint64_t*)0x7fff001feec8 = v14824;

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
    *(uint8_t*)0x7fff001feee7 = t998;
    *(uint8_t*)0x7fff001feee6 = t999;
    *(uint8_t*)0x7fff001feee5 = t1000;
    *(uint8_t*)0x7fff001feee4 = t1001;
    *(uint8_t*)0x7fff001feee3 = t1002;
    *(uint8_t*)0x7fff001feee2 = t1003;
    *(uint8_t*)0x7fff001feee1 = t1004;
    *(uint64_t*)0x7fff001feee0 = v14901;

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
    *(uint8_t*)0x7fff001feeff = t1005;
    *(uint8_t*)0x7fff001feefe = t1006;
    *(uint8_t*)0x7fff001feefd = t1007;
    *(uint8_t*)0x7fff001feefc = t1008;
    *(uint8_t*)0x7fff001feefb = t1009;
    *(uint8_t*)0x7fff001feefa = t1010;
    *(uint8_t*)0x7fff001feef9 = t1011;
    *(uint64_t*)0x7fff001feef8 = v14898;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v15096;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v15244;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v14861;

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
    *(uint8_t*)0x7fff001fef37 = t1012;
    *(uint8_t*)0x7fff001fef36 = t1013;
    *(uint8_t*)0x7fff001fef35 = t1014;
    *(uint8_t*)0x7fff001fef34 = t1015;
    *(uint8_t*)0x7fff001fef33 = t1016;
    *(uint8_t*)0x7fff001fef32 = t1017;
    *(uint8_t*)0x7fff001fef31 = t1018;
    *(uint64_t*)0x7fff001fef30 = v15093;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v14892;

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
    *(uint8_t*)0x7fff001fef67 = t1019;
    *(uint8_t*)0x7fff001fef66 = t1020;
    *(uint8_t*)0x7fff001fef65 = t1021;
    *(uint8_t*)0x7fff001fef64 = t1022;
    *(uint8_t*)0x7fff001fef63 = t1023;
    *(uint8_t*)0x7fff001fef62 = t1024;
    *(uint8_t*)0x7fff001fef61 = t1025;
    *(uint64_t*)0x7fff001fef60 = v14889;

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
    *(uint8_t*)0x7fff001fef7f = t1026;
    *(uint8_t*)0x7fff001fef7e = t1027;
    *(uint8_t*)0x7fff001fef7d = t1028;
    *(uint8_t*)0x7fff001fef7c = t1029;
    *(uint8_t*)0x7fff001fef7b = t1030;
    *(uint8_t*)0x7fff001fef7a = t1031;
    *(uint8_t*)0x7fff001fef79 = t1032;
    *(uint64_t*)0x7fff001fef78 = v14895;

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
    *(uint8_t*)0x7fff001fefb7 = 0x94;
    *(uint8_t*)0x7fff001fefb6 = 0xd0;
    *(uint8_t*)0x7fff001fefb5 = 0x49;
    *(uint8_t*)0x7fff001fefb4 = 0xbb;
    *(uint8_t*)0x7fff001fefb3 = 0x13;
    *(uint8_t*)0x7fff001fefb2 = 0x31;
    *(uint8_t*)0x7fff001fefb1 = 0x11;
    *(uint64_t*)0x7fff001fefb0 = v15257;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1033;
    *(uint8_t*)0x7fff001fefbe = t1034;
    *(uint8_t*)0x7fff001fefbd = t1035;
    *(uint8_t*)0x7fff001fefbc = t1036;
    *(uint8_t*)0x7fff001fefbb = t1037;
    *(uint8_t*)0x7fff001fefba = t1038;
    *(uint8_t*)0x7fff001fefb9 = t1039;
    *(uint64_t*)0x7fff001fefb8 = v14883;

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
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v14702;

    // 0x1803944af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v15523;

    // 0x18013ea6a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v15556;

    // 0x18013ea78: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15575;

    // 0x18013ea8a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v15588;

    // 0x18013ea9c: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v15601;

    // 0x18013eab1: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v15616;

    // 0x180611151: push rbp
    *(uint8_t*)0x7fff001fee37 = t1033;
    *(uint8_t*)0x7fff001fee36 = t1034;
    *(uint8_t*)0x7fff001fee35 = t1035;
    *(uint8_t*)0x7fff001fee34 = t1036;
    *(uint8_t*)0x7fff001fee33 = t1037;
    *(uint8_t*)0x7fff001fee32 = t1038;
    *(uint8_t*)0x7fff001fee31 = t1039;
    *(uint64_t*)0x7fff001fee30 = v14883;

    // 0x1806111bf: mov qword ptr [rsp + 0x110], r8
    *(uint8_t*)0x7fff001fee2f = 0x27;
    *(uint8_t*)0x7fff001fee2e = 0xda;
    *(uint8_t*)0x7fff001fee2c = 0x8f;
    *(uint8_t*)0x7fff001fee2b = 0xdb;
    *(uint8_t*)0x7fff001fee2a = 0x28;
    *(uint64_t*)0x7fff001fee28 = v15779;

    // 0x18061120f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x75c7c81dccc02f67;

    // 0x180611265: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe47990326befbdda;

    // 0x1806112a7: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6c3cd929183301e7;

    // 0x1806112c0: mov qword ptr [rsp + 0x80], rax
    *(uint64_t*)0x7fff001fed98 = v16061;

    // 0x1806112d8: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xfc770a78f430d623;

    // 0x1806112de: mov qword ptr [rsp + 0x38], rcx
    *(uint64_t*)0x7fff001fed50 = v16100;

    // 0x1806112ef: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xfc770a78f430d624;

    // 0x180611357: mov qword ptr [rsp + 0x30], rcx
    *(uint64_t*)0x7fff001fed48 = v16243;

    // 0x180611380: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfe458fc0a3a4582e;

    // 0x1806113c5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa44e5d634c84e76;

    // 0x1806113cb: mov dword ptr [rsp + 0x54], ebx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x18061140c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6601781f96a1c964;

    // 0x180611412: mov dword ptr [rsp + 0x50], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1806114d2: mov dword ptr [rsp + 0x24], eax
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x180611511: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa5ba694387ecf8a8;

    // 0x180611519: mov dword ptr [rsp + 0x20], eax
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x180611580: mov dword ptr [rsp + 0xa4], ecx
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x18061158c: mov dword ptr [rsp + 0xa0], r13d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180611597: mov qword ptr [rsp + 0x58], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v16940;

    // 0x1806115bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe778b127374ab9d;

    // 0x180611606: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x62c0b15462b8efc7;

    // 0x18061164c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfc160dd6b1d33379;

    // 0x180611657: mov dword ptr [rsp + 0x4c], ecx
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x180611662: mov qword ptr [rsp + 0xf8], rdx
    *(uint64_t*)0x7fff001fee10 = v17186;

    // 0x180611699: mov qword ptr [rsp + 0x108], rdx
    *(uint8_t*)0x7fff001fee21 = 0x80;
    *(uint64_t*)0x7fff001fee20 = v17257;

    // 0x1806116c7: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xef4faeace3b0c44d;

    // 0x1806116cd: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee08 = v17324;

    // 0x1806116e1: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xef4faeace3b0c44e;

    // 0x180611730: mov qword ptr [rsp + 0x60], r12
    *(uint64_t*)0x7fff001fed78 = v15519;

    // 0x18061174a: mov byte ptr [rsp + 0xb], bpl
    *(uint8_t*)0x7fff001fed23 = 0x45;

    // 0x180611752: mov dword ptr [rsp + 0x40], edi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18061175a: mov qword ptr [rsp + 0xe0], rcx
    *(uint64_t*)0x7fff001fedf8 = v17489;

    // 0x180611766: mov qword ptr [rsp + 0x68], rdx
    *(uint64_t*)0x7fff001fed80 = v17502;

    // 0x18061178f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t1040;

    // 0x180611795: mov esi, edx
    *(bytes<0>*)<sym> = t1041;

    // 0x180611797: mov dword ptr [rsp + 0x14], edx
    *(uint8_t*)0x7fff001fed2c = t1042;
    *(uint32_t*)0x7fff001fed2c = t1041;

    // 0x1806117d6: cmp rbp, rcx
    *(bytes<0>*)<sym> = t1043;

    // 0x1806117dc: mov dword ptr [rsp + 0x48], edx
    *(uint32_t*)0x7fff001fed60 = t1044;

    // 0x1806117ed: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fed97 = t1045;
    *(uint8_t*)0x7fff001fed96 = t1046;
    *(uint8_t*)0x7fff001fed95 = t1047;
    *(uint8_t*)0x7fff001fed94 = t1048;
    *(uint8_t*)0x7fff001fed93 = t1049;
    *(uint8_t*)0x7fff001fed92 = t1050;
    *(uint8_t*)0x7fff001fed91 = t1051;
    *(uint64_t*)0x7fff001fed90 = v17356;

    // 0x18061181e: cmp rbp, rcx
    *(bytes<0>*)<sym> = t1052;

    // 0x180611829: mov dword ptr [rsp + 0x44], ebx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = t1053;
    *(uint32_t*)0x7fff001fed5c = t1054;

    // 0x18061182d: mov ecx, edx
    *(bytes<0>*)<sym> = t1044;

    // 0x18061182f: and ecx, esi
    *(bytes<0>*)<sym> = t1055;

    // 0x180611831: mov edx, ebx
    *(bytes<0>*)<sym> = t1054;

    // 0x18061183a: mov qword ptr [rsp + 0x70], rdx
    *(uint64_t*)0x7fff001fed88 = v17762;

    // 0x18061186b: mov qword ptr [rsp + 0x100], rdx
    *(uint8_t*)0x7fff001fee1f = t1056;
    *(uint8_t*)0x7fff001fee1e = t1057;
    *(uint8_t*)0x7fff001fee1d = t1058;
    *(uint8_t*)0x7fff001fee1c = t1059;
    *(uint8_t*)0x7fff001fee1b = t1060;
    *(uint8_t*)0x7fff001fee1a = t1061;
    *(uint8_t*)0x7fff001fee19 = t1062;
    *(uint64_t*)0x7fff001fee18 = v17831;

    // 0x1806118fe: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xeb45de4a1d778b7;

    // 0x180611905: mov dword ptr [rsp + 0x94], r8d
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x180611948: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xa3ce811214841976;

    // 0x18061194e: mov dword ptr [rsp + 0x98], ebx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180611990: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xc77c7c62cba48653;

    // 0x180611997: mov dword ptr [rsp + 0x90], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1806119fb: mov dword ptr [rsp + 0x9c], ebx
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x180611a11: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xdbd197e65b362e0c;

    // 0x180611a25: mov qword ptr [rsp + 0xe8], rdi
    *(uint8_t*)0x7fff001fee07 = 0xb;
    *(uint8_t*)0x7fff001fee06 = 0xc3;
    *(uint8_t*)0x7fff001fee05 = 0xd2;
    *(uint8_t*)0x7fff001fee04 = 0x1f;
    *(uint8_t*)0x7fff001fee03 = 0x61;
    *(uint8_t*)0x7fff001fee02 = 0xb;
    *(uint8_t*)0x7fff001fee01 = 0xe1;
    *(uint64_t*)0x7fff001fee00 = v17885;

    // 0x180611a5e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xffe4af731449116f;

    // 0x180611a66: mov dword ptr [rsp + 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180611aad: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd1e75f8dd5edf696;

    // 0x180611ad0: mov qword ptr [rsp + 0xd8], rax
    *(uint64_t*)0x7fff001fedf0 = v18564;

    // 0x180611b06: mov qword ptr [rsp + 0xa8], rax
    *(uint64_t*)0x7fff001fedc0 = v18644;

    // 0x180611b3a: mov qword ptr [rsp + 0x68], rax
    *(uint64_t*)0x7fff001fed80 = v18685;

    // 0x180611b59: mov qword ptr [rsp + 0xd0], rdi
    *(uint64_t*)0x7fff001fede8 = v18714;

    // 0x180611b7d: mov qword ptr [rsp + 0xc8], rdi
    *(uint64_t*)0x7fff001fede0 = v18749;

    // 0x180611ba1: mov qword ptr [rsp + 0xc0], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18784;

    // 0x180611bc2: mov qword ptr [rsp + 0xb8], r14
    *(uint64_t*)0x7fff001fedd0 = v18819;

    // 0x180611bd4: mov qword ptr [rsp + 0xb0], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18850;

    // 0x180611c34: mov qword ptr [rsp + 0x78], rdx
    *(uint64_t*)0x7fff001fed90 = v18941;

    // 0x180611c39: mov qword ptr [r13], r11
    *(uint8_t*)0x7fff001fee47 = 0x9b;
    *(uint8_t*)0x7fff001fee46 = 0x1d;
    *(uint8_t*)0x7fff001fee45 = 0x7e;
    *(uint8_t*)0x7fff001fee44 = 0x38;
    *(uint8_t*)0x7fff001fee43 = 0x95;
    *(uint8_t*)0x7fff001fee42 = 0x33;
    *(uint8_t*)0x7fff001fee41 = 0x84;
    *(uint64_t*)0x7fff001fee40 = v18652;

    // 0x180611c3d: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1063;
    *(uint8_t*)0x7fff001fee4e = t1064;
    *(uint8_t*)0x7fff001fee4d = t1065;
    *(uint8_t*)0x7fff001fee4c = t1066;
    *(uint8_t*)0x7fff001fee4b = t1067;
    *(uint8_t*)0x7fff001fee4a = t1068;
    *(uint8_t*)0x7fff001fee49 = t1069;
    *(uint64_t*)0x7fff001fee48 = v18931;

    // 0x180611c68: mov qword ptr [r13 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t1070;
    *(uint8_t*)0x7fff001feebe = t1071;
    *(uint8_t*)0x7fff001feebd = t1072;
    *(uint8_t*)0x7fff001feebc = t1073;
    *(uint8_t*)0x7fff001feebb = t1074;
    *(uint8_t*)0x7fff001feeba = t1075;
    *(uint8_t*)0x7fff001feeb9 = t1076;
    *(uint64_t*)0x7fff001feeb8 = v19019;

    // 0x180611c8d: mov qword ptr [rsp + 0x70], rdx
    *(uint64_t*)0x7fff001fed88 = v18980;

    // 0x180611c92: mov qword ptr [r13 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t1077;
    *(uint8_t*)0x7fff001feec6 = t1078;
    *(uint8_t*)0x7fff001feec5 = t1079;
    *(uint8_t*)0x7fff001feec4 = t1080;
    *(uint8_t*)0x7fff001feec3 = t1081;
    *(uint8_t*)0x7fff001feec2 = t1082;
    *(uint8_t*)0x7fff001feec1 = t1083;
    *(uint64_t*)0x7fff001feec0 = v19087;

    // 0x180611ceb: mov qword ptr [rsp + 0x38], rax
    *(uint64_t*)0x7fff001fed50 = v19212;

    // 0x180611d15: mov dword ptr [rsp + 0x2c], eax
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x180611d49: mov eax, dword ptr [rsp + 0x14]
    *(bytes<0>*)<sym> = t1041;

    // 0x180611d51: mov r8d, dword ptr [rsp + 0x44]
    *(bytes<0>*)<sym> = t1054;

    // 0x180611ddd: mov dword ptr [rsp + 0xc], ebx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x180611df2: mov dword ptr [rsp + 0x1c], r12d
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x180611e0e: mov r14d, dword ptr [rsp + 0x14]
    *(bytes<0>*)<sym> = t1041;

    // 0x180611e16: mov r11d, dword ptr [rsp + 0x44]
    *(bytes<0>*)<sym> = t1054;

    // 0x180611e1e: mov r9d, dword ptr [rsp + 0x48]
    *(bytes<0>*)<sym> = t1044;

    // 0x180611e26: movzx ecx, r8b
    *(bytes<0>*)<sym> = t1084;
    *(bytes<0>*)<sym> = t1085;

    // 0x180611e2d: mov dword ptr [rsp + 0x10], ecx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180611e66: mov dword ptr [rsp + 0x28], ecx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180611e79: mov word ptr [rcx + 0x199], ax
    *(uint8_t*)0x7fff001fefda = 0x2e;
    *(uint8_t*)0x7fff001fefd9 = 0x86;
    *(uint16_t*)0x7fff001fefd9 = 0x2e86;

    // 0x180611e83: mov byte ptr [rcx + 0x19b], al
    *(uint8_t*)0x7fff001fefdb = 0xac;

    // 0x180611ea3: mov dword ptr [rsp + 0x18], eax
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180611eb4: mov dword ptr [rsp + 4], ecx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x180611eb8: and r11d, r9d
    *(bytes<0>*)<sym> = t1086;

    // 0x180611ec1: mov dword ptr [rsp + 0x14], r14d
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180611ed7: mov dword ptr [rsp + 0x30], eax
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180611f34: mov dword ptr [r13 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = 0xce;
    *(uint8_t*)0x7fff001fefde = 0x4c;
    *(uint8_t*)0x7fff001fefdd = 0xef;
    *(uint32_t*)0x7fff001fefdc = 0xce4cef00;

    // 0x180611ffc: mov word ptr [r13 + 0x1a1], ax
    *(uint8_t*)0x7fff001fefe2 = 0xb5;
    *(uint8_t*)0x7fff001fefe1 = 0x8e;
    *(uint16_t*)0x7fff001fefe1 = 0xb58e;

    // 0x180612007: mov byte ptr [r13 + 0x1a3], al
    *(uint8_t*)0x7fff001fefe3 = 0x7f;

    // 0x180612066: mov dword ptr [r13 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0x1d;
    *(uint8_t*)0x7fff001fefe6 = 0x65;
    *(uint8_t*)0x7fff001fefe5 = 0x4e;
    *(uint32_t*)0x7fff001fefe4 = 0x1d654e20;

    // 0x180612132: mov word ptr [r13 + 0x1a9], ax
    *(uint8_t*)0x7fff001fefea = 0xfe;
    *(uint8_t*)0x7fff001fefe9 = 0xc9;
    *(uint16_t*)0x7fff001fefe9 = 0xfec9;

    // 0x18061213d: mov byte ptr [r13 + 0x1ab], al
    *(uint8_t*)0x7fff001fefeb = 0xc2;

    // 0x1806121cb: mov dword ptr [r12 + 0x1ac], eax
    *(uint8_t*)0x7fff001fefef = 0x6;
    *(uint8_t*)0x7fff001fefee = 0xb2;
    *(uint8_t*)0x7fff001fefed = 0x6;
    *(uint32_t*)0x7fff001fefec = 0x6b206c3;

    // 0x18061223f: mov ebx, edi
    *(bytes<0>*)<sym> = t1087;

    // 0x18061224b: mov eax, ebx
    *(bytes<0>*)<sym> = t1088;

    // 0x180612251: mov edx, eax
    *(bytes<0>*)<sym> = t1089;

    // 0x180612286: mov ecx, edi
    *(bytes<0>*)<sym> = t1087;

    // 0x180612288: shr ecx, 8
    *(bytes<0>*)<sym> = t1090;

    // 0x18061228b: sub ecx, edx
    *(bytes<0>*)<sym> = t1091;

    // 0x1806122a2: mov word ptr [r12 + 0x1b1], cx
    *(uint8_t*)0x7fff001feff2 = 0x40;
    *(uint8_t*)0x7fff001feff1 = 0x18;
    *(uint16_t*)0x7fff001feff1 = 0x4018;

    // 0x1806122ae: mov byte ptr [r12 + 0x1b3], cl
    *(uint8_t*)0x7fff001feff3 = 0xdf;

    // 0x1806122cc: sub edi, r15d
    *(bytes<0>*)<sym> = t1092;

    // 0x1806122dc: mov dword ptr [r12 + 0x1b4], edi
    *(uint8_t*)0x7fff001feff7 = 0xc3;
    *(uint8_t*)0x7fff001feff6 = 0xa5;
    *(uint8_t*)0x7fff001feff5 = 0xcf;
    *(uint8_t*)0x7fff001feff4 = 0xf3;
    *(uint32_t*)0x7fff001feff4 = 0xc3a5cff3;

    // 0x1801c7b57: push rbp
    *(uint8_t*)0x7fff001fee37 = t1093;
    *(uint8_t*)0x7fff001fee36 = t1094;
    *(uint8_t*)0x7fff001fee35 = t1095;
    *(uint8_t*)0x7fff001fee34 = t1096;
    *(uint8_t*)0x7fff001fee33 = t1097;
    *(uint8_t*)0x7fff001fee32 = t1098;
    *(uint8_t*)0x7fff001fee31 = t1099;
    *(uint64_t*)0x7fff001fee30 = v21433;

    // 0x1801c7b93: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5cc5e59060ce25ce;

    // 0x1801c7be6: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v21494;

    // 0x1801c7bf0: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t1100;
    *(uint8_t*)0x7fff001fedc6 = t1101;
    *(uint8_t*)0x7fff001fedc5 = t1102;
    *(uint8_t*)0x7fff001fedc4 = t1103;
    *(uint8_t*)0x7fff001fedc3 = t1104;
    *(uint8_t*)0x7fff001fedc2 = t1105;
    *(uint8_t*)0x7fff001fedc1 = t1106;
    *(uint64_t*)0x7fff001fedc0 = v21583;

    // 0x1801c7c98: cmp rbx, rcx
    *(bytes<0>*)<sym> = t1107;

    // 0x1801c7c9f: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21811;

    // 0x1801c7cbe: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21842;

    // 0x1801c7cd6: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21871;

    // 0x1801c7ce2: and r10d, ebx
    *(bytes<0>*)<sym> = t1108;

    // 0x1801c7ce5: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t1109;
    *(uint8_t*)0x7fff001fed7e = t1110;
    *(uint8_t*)0x7fff001fed7d = t1111;
    *(uint8_t*)0x7fff001fed7c = t1112;
    *(uint8_t*)0x7fff001fed7b = t1113;
    *(uint8_t*)0x7fff001fed7a = t1114;
    *(uint8_t*)0x7fff001fed79 = t1115;
    *(uint64_t*)0x7fff001fed78 = v21901;

    // 0x1801c7cff: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t1116;
    *(uint8_t*)0x7fff001fed2e = t1117;
    *(uint8_t*)0x7fff001fed2d = t1118;
    *(uint8_t*)0x7fff001fed2c = t1119;
    *(uint8_t*)0x7fff001fed2b = t1120;
    *(uint8_t*)0x7fff001fed2a = t1121;
    *(uint8_t*)0x7fff001fed29 = t1122;
    *(uint64_t*)0x7fff001fed28 = v21925;

    // 0x1801c7d1b: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v20741;

    // 0x1801c7d1f: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t1123;
    *(uint8_t*)0x7fff001fed36 = t1124;
    *(uint8_t*)0x7fff001fed35 = t1125;
    *(uint8_t*)0x7fff001fed34 = t1126;
    *(uint8_t*)0x7fff001fed33 = t1127;
    *(uint8_t*)0x7fff001fed32 = t1128;
    *(uint8_t*)0x7fff001fed31 = t1129;
    *(uint64_t*)0x7fff001fed30 = v21953;

    // 0x1801c7d4a: cmp r15, r9
    *(bytes<0>*)<sym> = 0xc0a864b4da27bfb;

    // 0x1801c7d5e: cmp r15, r9
    *(bytes<0>*)<sym> = 0xc0a864b4da27bfc;

    // 0x1801c7d68: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22040;

    // 0x1801c7d8a: cmp r9, r10
    *(bytes<0>*)<sym> = t1130;

    // 0x1801c7d8d: adc edi, 0
    *(bytes<0>*)<sym> = t1131;

    // 0x1801c7db1: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xdcb75e8acd28477a;

    // 0x1801c7db4: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xc3;
    *(uint8_t*)0x7fff001fedfe = 0xa5;
    *(uint8_t*)0x7fff001fedfd = 0xcf;
    *(uint8_t*)0x7fff001fedfc = 0xf3;
    *(uint8_t*)0x7fff001fedfb = 0xdf;
    *(uint8_t*)0x7fff001fedfa = 0x40;
    *(uint8_t*)0x7fff001fedf9 = 0x18;
    *(uint64_t*)0x7fff001fedf8 = v21464;

    // 0x1801c7dbf: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22163;

    // 0x1801c7df8: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t1132;
    *(uint8_t*)0x7fff001fedd6 = t1133;
    *(uint8_t*)0x7fff001fedd5 = t1134;
    *(uint8_t*)0x7fff001fedd4 = t1135;
    *(uint8_t*)0x7fff001fedd3 = t1136;
    *(uint8_t*)0x7fff001fedd2 = t1137;
    *(uint8_t*)0x7fff001fedd1 = t1138;
    *(uint64_t*)0x7fff001fedd0 = v22252;

    // 0x1801c7e39: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t1139;
    *(uint8_t*)0x7fff001fed3e = t1140;
    *(uint8_t*)0x7fff001fed3d = t1141;
    *(uint8_t*)0x7fff001fed3c = t1142;
    *(uint8_t*)0x7fff001fed3b = t1143;
    *(uint8_t*)0x7fff001fed3a = t1144;
    *(uint8_t*)0x7fff001fed39 = t1145;
    *(uint64_t*)0x7fff001fed38 = v22326;

    // 0x1801c7efe: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v22558;

    // 0x1801c7f78: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22694;

    // 0x1801c7f9d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf92c01b66d9be9e3;

    // 0x1801c7fa4: mov byte ptr [rbp - 0xe], r14b
    *(uint8_t*)0x7fff001fee22 = 0x0;

    // 0x1801c7fe1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x714aec840a5a0d5b;

    // 0x1801c7fe7: mov byte ptr [rbp - 0xd], al
    *(uint8_t*)0x7fff001fee23 = 0x0;

    // 0x1801c8026: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd880299df90cc47;

    // 0x1801c802c: mov byte ptr [rbp - 0xc], dl
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x1801c8094: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1801c80a4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4dc8b7535df84d7;

    // 0x1801c80aa: mov byte ptr [rbp - 0xa], al
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x1801c80b7: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xce;
    *(uint8_t*)0x7fff001fed46 = 0x4c;
    *(uint8_t*)0x7fff001fed45 = 0xef;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xac;
    *(uint8_t*)0x7fff001fed42 = 0x2e;
    *(uint8_t*)0x7fff001fed41 = 0x86;
    *(uint64_t*)0x7fff001fed40 = v22906;

    // 0x1801c80ed: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8b5efd471f9d2bfd;

    // 0x1801c80f4: mov byte ptr [rbp - 0xb], dil
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x1801c8132: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb5b1db61ad8f100f;

    // 0x1801c8138: mov byte ptr [rbp - 9], al
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x1801c8140: mov byte ptr [rbp - 7], dl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1801c8143: or qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xdf;
    *(uint8_t*)0x7fff001fee1a = 0xf7;
    *(uint8_t*)0x7fff001fee19 = 0xcb;
    *(uint64_t*)0x7fff001fee18 = 0xffff7fffdff7cb7f;

    // 0x1801c81e7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t1146;
    *(uint8_t*)0x7fff001fedee = t1147;
    *(uint8_t*)0x7fff001feded = t1148;
    *(uint8_t*)0x7fff001fedec = t1149;
    *(uint8_t*)0x7fff001fedeb = t1150;
    *(uint8_t*)0x7fff001fedea = t1151;
    *(uint8_t*)0x7fff001fede9 = t1152;
    *(uint64_t*)0x7fff001fede8 = v23406;

    // 0x1801c8202: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t1153;
    *(uint8_t*)0x7fff001fed4e = t1154;
    *(uint8_t*)0x7fff001fed4d = t1155;
    *(uint8_t*)0x7fff001fed4c = t1156;
    *(uint8_t*)0x7fff001fed4b = t1157;
    *(uint8_t*)0x7fff001fed4a = t1158;
    *(uint8_t*)0x7fff001fed49 = t1159;
    *(uint64_t*)0x7fff001fed48 = v23310;

    // 0x1801c822e: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t1160;
    *(uint8_t*)0x7fff001fede6 = t1161;
    *(uint8_t*)0x7fff001fede5 = t1162;
    *(uint8_t*)0x7fff001fede4 = t1163;
    *(uint8_t*)0x7fff001fede3 = t1164;
    *(uint8_t*)0x7fff001fede2 = t1165;
    *(uint8_t*)0x7fff001fede1 = t1166;
    *(uint64_t*)0x7fff001fede0 = v23497;

    // 0x1801c824c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t1167;
    *(uint8_t*)0x7fff001fedf6 = t1168;
    *(uint8_t*)0x7fff001fedf5 = t1169;
    *(uint8_t*)0x7fff001fedf4 = t1170;
    *(uint8_t*)0x7fff001fedf3 = t1171;
    *(uint8_t*)0x7fff001fedf2 = t1172;
    *(uint8_t*)0x7fff001fedf1 = t1173;
    *(uint64_t*)0x7fff001fedf0 = v23535;

    // 0x1801c8261: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v23573;

    // 0x1801c829c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v23636;
```

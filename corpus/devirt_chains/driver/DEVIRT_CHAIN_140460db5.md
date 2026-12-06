# Devirtualized pseudocode — chain driver_140460db5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140460db5` |
| seed | `0xa531e970472674b5` |
| insns_emulated | `4000` |
| expected_insns | `3028` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd24ce4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2826 |
| raw mem_writes | 3935 |
| stmts after lifting | 5095 |
| constant-only writes before fold | 3132 |
| constant-only writes after fold  | 3132 |
| byte-stores coalesced | 222 |
| stmts killed by DCE | 2493 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.26 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x7fff001ff045
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd24ce6
```

## CSE common sub-expressions

```
    t1 = (v2946 + v2938)
    t2 = (v2938 + v2049)
    t3 = (v9751 * v9753)
    t4 = (v9785 * v9753)
    t5 = (v9753 * v9765)
    t6 = (v9787 + v2818)
    t7 = (v9773 + v9839)
    t8 = (v9811 - v9839)
    t9 = (v9803 - v9839)
   t10 = (v10879 + v10905)
   t11 = (v10903 - v10905)
   t12 = (v10925 + v10909)
   t13 = (v10989 + v10979)
   t14 = (v11175 + v10979)
   t15 = (v11541 * v2403)
   t16 = zext<?>(v12116)
   t17 = zext<?>(v12119)
   t18 = zext<?>(v12129)
   t19 = zext<?>(v12138)
   t20 = (v12168 >> 0x1a)
   t21 = zext<?>(v12177)
   t22 = zext<?>(v12180)
   t23 = zext<?>(v12213)
   t24 = (v12214 << 0x1a)
   t25 = (v12139 | v12224)
   t26 = (v11568 >> 0x34)
   t27 = zext<?>(v12254)
   t28 = zext<?>(v12263)
   t29 = (v12318 << 0x34)
   t30 = (v12231 & v12333)
   t31 = (v12335 | v12326)
   t32 = (v12351 ^ v12349)
   t33 = (v12353 * v12349)
   t34 = (v12364 >> 0x3c)
   t35 = (v12373 >> 0x20)
   t36 = (v12375 >> (zext<64>(extract<7:0>(v12366)) & 0x3f))
   t37 = (v12391 ^ v12389)
   t38 = (v12393 * v12389)
   t39 = (v12404 >> 0x3c)
   t40 = (v12413 >> 0x20)
   t41 = (v12415 >> (zext<64>(extract<7:0>(v12406)) & 0x3f))
   t42 = (v12382 ^ v12360)
   t43 = (v12429 * v12349)
   t44 = (v12422 ^ v12400)
   t45 = (v12440 * v12389)
   t46 = (v12447 ^ v12436)
   t47 = (v12458 ^ v12451)
   t48 = (v12469 ^ v12467)
   t49 = (v12471 * v12467)
   t50 = (v12482 >> 0x3c)
   t51 = (v12491 >> 0x20)
   t52 = (v12493 >> (zext<64>(extract<7:0>(v12484)) & 0x3f))
   t53 = (v12500 ^ v12478)
   t54 = (v12507 * v12467)
   t55 = (v12514 ^ v12436)
   t56 = (v12525 ^ v12518)
   t57 = (v12527 | v12460)
   t58 = (v12342 ^ v12541)
   t59 = (v12543 * v12541)
   t60 = (v12554 >> 0x3c)
   t61 = (v12563 >> 0x20)
   t62 = (v12565 >> (zext<64>(extract<7:0>(v12556)) & 0x3f))
   t63 = (v12572 ^ v12550)
   t64 = (v12579 * v12541)
   t65 = (v12586 ^ v12436)
   t66 = (v12597 ^ v12590)
   t67 = (v12599 | v12534)
   t68 = concat(extract<63:8>(v12556), ((v12611 == 0) ? 0x1 : 0x0))
   t69 = zext<?>(v12623)
   t70 = concat(extract<63:8>(v12624), ((v12611 == 0) ? 0x1 : 0x0))
   t71 = concat(extract<63:8>(v12634), ((v12639 == 0) ? 0x1 : 0x0))
   t72 = zext<?>(v12643)
   t73 = concat(extract<63:8>(v12644), (((v12611 == 0) ? 0x1 : 0x0) - ((v12639 == 0) ? 0x1 : 0x0)))
   t74 = concat(extract<63:8>(v12634), 0x0)
   t75 = concat(extract<63:8>(v12644), ((((v12611 == 0) ? 0x1 : 0x0) - ((v12639 == 0) ? 0x1 : 0x0)) & 0x7))
   t76 = zext<?>(v12679)
   t77 = concat(extract<63:8>(v12680), -(zext<?>(v12673)))
   t78 = zext<?>(v12690)
   t79 = concat(extract<63:8>(v12691), (extract<7:0>((v12682 * 0x8)) | ((((v12611 == 0) ? 0x1 : 0x0) - ((v12639 == 0) ? 0x1 : 0x0)) & 0x7)))
   t80 = concat(extract<63:8>(v12624), (((~(v12702) & ~(v12706)) == 1) ? 0x1 : 0x0))
   t81 = (v12733 ^ v12731)
   t82 = (v12735 * v12731)
   t83 = (v12746 >> 0x3c)
   t84 = (v12755 >> 0x20)
   t85 = (v12757 >> (zext<64>(extract<7:0>(v12748)) & 0x3f))
   t86 = (v12764 ^ v12742)
   t87 = (v12781 * v12731)
   t88 = (v12794 ^ v12792)
   t89 = (v12796 * v12792)
   t90 = (v12807 >> 0x3c)
   t91 = (v12816 >> 0x20)
   t92 = (v12818 >> (zext<64>(extract<7:0>(v12809)) & 0x3f))
   t93 = (v12825 ^ v12803)
   t94 = (v12832 * v12792)
   t95 = (v12839 ^ v12788)
   t96 = (v12852 ^ v12850)
   t97 = (v12854 * v12850)
   t98 = (v12865 >> 0x3c)
   t99 = (v12874 >> 0x20)
  t100 = (v12876 >> (zext<64>(extract<7:0>(v12867)) & 0x3f))
  t101 = (v12890 ^ v12843)
  t102 = (v12883 ^ v12861)
  t103 = (v12899 * v12850)
  t104 = (v12906 ^ v12788)
  t105 = (v11663 ^ v12917)
  t106 = (v12919 * v12917)
  t107 = (v12930 >> 0x3c)
  t108 = (v12939 >> 0x20)
  t109 = (v12941 >> (zext<64>(extract<7:0>(v12932)) & 0x3f))
  t110 = (v12955 ^ v12910)
  t111 = (v12957 | v12892)
  t112 = (v12948 ^ v12926)
  t113 = (v12971 * v12917)
  t114 = (v12978 ^ v12788)
  t115 = (v12989 ^ v12982)
  t116 = concat(extract<63:8>(v12691), ((extract<7:0>((v12682 * 0x8)) | ((((v12611 == 0) ? 0x1 : 0x0) - ((v12639 == 0) ? 0x1 : 0x0)) & 0x7)) & 0x3f))
  t117 = concat(extract<63:8>(v12624), ((((~(v12702) & ~(v12706)) == 1) ? 0x1 : 0x0) << 0x6))
  t118 = concat(extract<63:8>(v12691), (((extract<7:0>((v12682 * 0x8)) | ((((v12611 == 0) ? 0x1 : 0x0) - ((v12639 == 0) ? 0x1 : 0x0)) & 0x7)) & 0x3f) - ((((~(v12702) & ~(v12706)) == 1) ? 0x1 : 0x0) << 0x6)))
  t119 = (v12991 | v12964)
  t120 = (v13071 ^ v13067)
  t121 = (v13073 * v13067)
  t122 = (v13084 >> 0x3c)
  t123 = (v13093 >> 0x20)
  t124 = (v13095 >> (zext<64>(extract<7:0>(v13086)) & 0x3f))
  t125 = (v13102 ^ v13080)
  t126 = (v13119 * v13067)
  t127 = (v13132 ^ v13130)
  t128 = (v13134 * v13130)
  t129 = (v13145 >> 0x3c)
  t130 = (v13154 >> 0x20)
  t131 = (v13156 >> (zext<64>(extract<7:0>(v13147)) & 0x3f))
  t132 = (v13163 ^ v13141)
  t133 = (v13170 * v13130)
  t134 = (v13177 ^ v13126)
  t135 = (v13190 ^ v13188)
  t136 = (v13192 * v13188)
  t137 = (v13203 >> 0x3c)
  t138 = (v13212 >> 0x20)
  t139 = (v13214 >> (zext<64>(extract<7:0>(v13205)) & 0x3f))
  t140 = (v13228 ^ v13181)
  t141 = (v13221 ^ v13199)
  t142 = (v13237 * v13188)
  t143 = (v13244 ^ v13126)
  t144 = (v13069 ^ v13255)
  t145 = (v13257 * v13255)
  t146 = (v13268 >> 0x3c)
  t147 = (v13277 >> 0x20)
  t148 = (v13279 >> (zext<64>(extract<7:0>(v13270)) & 0x3f))
  t149 = (v13293 ^ v13248)
  t150 = (v13295 | v13230)
  t151 = (v13286 ^ v13264)
  t152 = (v13309 * v13255)
  t153 = (v13316 ^ v13126)
  t154 = (v13327 ^ v13320)
  t155 = (v13329 | v13302)
  t156 = (v14652 ^ v14648)
  t157 = (v14654 * v14648)
  t158 = (v14665 >> 0x3c)
  t159 = (v14674 >> 0x20)
  t160 = (v14676 >> (zext<64>(extract<7:0>(v14667)) & 0x3f))
  t161 = (v14683 ^ v14661)
  t162 = (v14709 * v14648)
  t163 = (v14722 ^ v14720)
  t164 = (v14726 * v14720)
  t165 = (v14737 >> 0x3c)
  t166 = (v14746 >> 0x20)
  t167 = (v14748 >> (zext<64>(extract<7:0>(v14739)) & 0x3f))
  t168 = (v14755 ^ v14733)
  t169 = (v14650 ^ v14771)
  t170 = (v14773 * v14771)
  t171 = (v14784 >> 0x3c)
  t172 = (v14793 >> 0x20)
  t173 = (v14795 >> (zext<64>(extract<7:0>(v14786)) & 0x3f))
  t174 = (v14769 * v14720)
  t175 = (v14802 ^ v14780)
  t176 = (v14813 * v14771)
  t177 = (v14820 ^ v14716)
  t178 = (v14833 ^ v14831)
  t179 = (v14835 * v14831)
  t180 = (v14846 >> 0x3c)
  t181 = (v14855 >> 0x20)
  t182 = (v14857 >> (zext<64>(extract<7:0>(v14848)) & 0x3f))
  t183 = (v14871 ^ v14824)
  t184 = (v14864 ^ v14842)
  t185 = (v14893 * v14831)
  t186 = (v14900 ^ v14716)
  t187 = (v14911 ^ v14904)
  t188 = (v14935 ^ v14933)
  t189 = (v14937 * v14933)
  t190 = (v14948 >> 0x3c)
  t191 = (v14957 >> 0x20)
  t192 = (v14959 >> (zext<64>(extract<7:0>(v14950)) & 0x3f))
  t193 = (v14966 ^ v14944)
  t194 = (v14973 * v14933)
  t195 = (v14809 ^ v14716)
  t196 = (v14980 ^ v14716)
  t197 = (v15009 ^ v15002)
  t198 = (v15127 + v14984)
  t199 = (v15143 | v14880)
  t200 = (v15145 | v15018)
  t201 = concat(0x0, ((v15164 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v15210)
  t203 = (v15135 * v15218)
  t204 = (v15117 - v15378)
  t205 = (v15399 + v15391)
  t206 = (v15620 - v15422)
  t207 = (v15630 + v15622)
  t208 = (v15632 + v15613)
  t209 = (v15652 - v15422)
  t210 = (v15716 + v15662)
  t211 = (v15391 + v16047)
  t212 = (v16065 - v15422)
  t213 = (v16073 - v15897)
  t214 = (v16097 + v16089)
  t215 = (v16117 + v15378)
  t216 = (v16125 + v15422)
  t217 = (v16141 + v15897)
  t218 = (v16157 + v16193)
  t219 = (v16232 | v15211)
  t220 = (v16272 * v16254)
  t221 = -(v16308)
  t222 = (v16274 + v16326)
  t223 = (v16224 - v16330)
  t224 = (v16308 + v16326)
  t225 = (v16378 - v16326)
  t226 = (v16386 - v16326)
  t227 = (v16426 + v16452)
  t228 = (v16442 - v16452)
  t229 = (v16497 - v16499)
  t230 = (v16564 | v14913)
  t231 = (v16566 | v14873)
  t232 = concat(0x0, ((v16607 == 0) ? 0x1 : 0x0))
  t233 = zext<?>(v16621)
  t234 = (v16647 * v16495)
  t235 = (v16649 - v16499)
  t236 = (v16675 - v16671)
  t237 = (v16706 + v16499)
  t238 = (v16745 | v16324)
  t239 = (v16754 * v16737)
  t240 = (v16794 - v16765)
  t241 = (v16784 + v16800)
  t242 = (v16796 - v16765)
  t243 = (v16820 - v16816)
  t244 = (v16836 + v16828)
  t245 = (v16816 + v16765)
  t246 = zext<?>(v16883)
  t247 = zext<?>(v16891)
  t248 = zext<?>(v16922)
  t249 = zext<?>(v16927)
  t250 = zext<?>(v16935)
  t251 = (v16952 >> 0x1a)
  t252 = zext<?>(v16961)
  t253 = zext<?>(v16964)
  t254 = zext<?>(v16983)
  t255 = zext<?>(v16986)
  t256 = concat(0x0, (((~(v17020) & ~(v17024)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v17038)
  t258 = zext<?>(v17054)
  t259 = zext<?>(v17063)
  t260 = (v17055 << 0x1a)
  t261 = (v17085 >> 0x34)
  t262 = zext<?>(v17105)
  t263 = concat(0x0, (((~(v17177) & ~(v17181)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v17202)
  t265 = zext<?>(v17211)
  t266 = concat(0x0, ((v17232 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v17236)
  t268 = zext<?>(v17244)
  t269 = zext<?>(v17252)
  t270 = zext<?>(v17261)
  t271 = zext<?>(v17278)
  t272 = (v17078 & v17287)
  t273 = (v17279 << 0x34)
  t274 = (v17289 | v17296)
  t275 = (v17321 - v16881)
  t276 = (v17335 * v17303)
  t277 = (v17337 - v16881)
  t278 = (v17341 - v17331)
  t279 = (v17331 + v16881)
  t280 = (v17402 & v17400)
  t281 = (v17390 & v17400)
  t282 = (v17427 >> 0x21)
  t283 = zext<?>(v17438)
  t284 = zext<?>(v17454)
  t285 = zext<?>(v17478)
  t286 = (v17479 << 0x21)
  t287 = (v17501 - v17494)
  t288 = (v17522 * v17503)
  t289 = (v17494 + v17524)
  t290 = zext<?>(v17560)
  t291 = (v17595 >> 0x1c)
  t292 = zext<?>(v17604)
  t293 = zext<?>(v17607)
  t294 = concat(0x0, (((~(v17624) & ~(v17628)) == 1) ? 0x1 : 0x0))
  t295 = concat(0x0, (((~(v17641) & ~(v17645)) == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v17651)
  t297 = zext<?>(v17662)
  t298 = zext<?>(v17670)
  t299 = zext<?>(v17679)
  t300 = zext<?>(v17688)
  t301 = (v17680 << 0x1c)
  t302 = (v16881 >> 0x38)
  t303 = concat(0x0, extract<7:0>(v17721))
  t304 = concat(0x0, (((~(v17757) & ~(v17761)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v17782)
  t306 = concat(extract<63:8>(v17783), ((v17796 == 1) ? 0x1 : 0x0))
  t307 = concat(0x0, ((((~(v17624) & ~(v17628)) == 1) ? 0x1 : 0x0) & ((v17796 == 1) ? 0x1 : 0x0)))
  t308 = concat(0x0, (((((~(v17624) & ~(v17628)) == 1) ? 0x1 : 0x0) & ((v17796 == 1) ? 0x1 : 0x0)) | (((~(v17757) & ~(v17761)) == 1) ? 0x1 : 0x0)))
  t309 = concat(extract<63:8>(v17783), (((~(v17816) & ~(v17820)) == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v17889)
  t311 = zext<?>(v17898)
  t312 = concat(extract<63:8>(v17863), ((v17912 == 1) ? 0x1 : 0x0))
  t313 = concat(0x0, v17736)
  t314 = concat(0x0, (v17736 + (((((~(v17624) & ~(v17628)) == 1) ? 0x1 : 0x0) & ((v17796 == 1) ? 0x1 : 0x0)) | (((~(v17757) & ~(v17761)) == 1) ? 0x1 : 0x0))))
  t315 = concat(0x0, ((((~(v17641) & ~(v17645)) == 1) ? 0x1 : 0x0) & ((v17912 == 1) ? 0x1 : 0x0)))
  t316 = concat(0x0, (((((~(v17641) & ~(v17645)) == 1) ? 0x1 : 0x0) & ((v17912 == 1) ? 0x1 : 0x0)) | (((~(v17816) & ~(v17820)) == 1) ? 0x1 : 0x0)))
  t317 = concat(0x0, ((((((~(v17641) & ~(v17645)) == 1) ? 0x1 : 0x0) & ((v17912 == 1) ? 0x1 : 0x0)) | (((~(v17816) & ~(v17820)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v17721)))
  t318 = concat(0x0, ((v17736 + (((((~(v17624) & ~(v17628)) == 1) ? 0x1 : 0x0) & ((v17796 == 1) ? 0x1 : 0x0)) | (((~(v17757) & ~(v17761)) == 1) ? 0x1 : 0x0))) - ((((((~(v17641) & ~(v17645)) == 1) ? 0x1 : 0x0) & ((v17912 == 1) ? 0x1 : 0x0)) | (((~(v17816) & ~(v17820)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v17721))))
  t319 = (v17962 & v17703)
  t320 = zext<?>(v17972)
  t321 = (v17973 << 0x38)
  t322 = (v17964 - v17539)
  t323 = (v17982 + v17975)
  t324 = (v18004 + v18000)
  t325 = (v18014 - v18006)
  t326 = (v18032 * v18034)
  t327 = (v18034 - v17539)
  t328 = (v18048 - v18000)
  t329 = (v18036 - v17539)
  t330 = (v18072 - v18000)
  t331 = (v18000 + v17539)
  t332 = (v18080 - v18106)
  t333 = (v18096 + v18106)
  t334 = (v18163 | v18172)
  t335 = zext<?>(v18233)
  t336 = (v18243 * v18236)
  t337 = (v18257 - v18265)
  t338 = -(v18379)
  t339 = (v18379 + v18389)
  t340 = (v18393 - v18389)
  t341 = (v18461 * v18172)
  t342 = (v18473 - v18469)
  t343 = (v18483 + v18475)
  t344 = (v18469 + v18449)
  t345 = (v18501 + v18493)
  t346 = (v18534 + v14984)
  t347 = (v18536 * v15211)
  t348 = (v18562 + v18544)
  t349 = (v18615 * v18172)
  t350 = -(v18623)
  t351 = (v18635 + v18627)
  t352 = (v18627 - v18645)
  t353 = (v18657 + v18649)
  t354 = (v18679 + v18671)
  t355 = (v18671 - v18689)
  t356 = (v18703 + v18701)
  t357 = (v18717 + v18623)
  t358 = (v18725 + v18645)
  t359 = (v18741 + v18689)
  t360 = (v18765 + v18757)
  t361 = (v18767 + v17824)
  t362 = (v18951 * v18949)
  t363 = (v18957 >> 0x20)
  t364 = (v18966 >> 0x3c)
  t365 = (v18959 >> (zext<64>(extract<7:0>(v18968)) & 0x3f))
  t366 = (v18975 ^ v18953)
  t367 = (v18984 * v18949)
  t368 = (v18991 ^ v18945)
  t369 = (v18947 << 0x30)
  t370 = (v19002 | v18841)
  t371 = (v19016 * v18995)
  t372 = -(v19018)
  t373 = (v19034 * v18995)
  t374 = (v19040 ^ v18945)
  t375 = (v19042 ^ v19036)
  t376 = (v19056 * v18995)
  t377 = (v19062 - v19058)
  t378 = extract<63:56>(v2048)
  t379 = extract<55:48>(v2048)
  t380 = extract<47:40>(v2048)
  t381 = extract<39:32>(v2048)
  t382 = extract<31:24>(v2048)
  t383 = extract<23:16>(v2048)
  t384 = extract<15:8>(v2048)
  t385 = extract<63:56>(v2050)
  t386 = extract<55:48>(v2050)
  t387 = extract<47:40>(v2050)
  t388 = extract<39:32>(v2050)
  t389 = extract<31:24>(v2050)
  t390 = extract<23:16>(v2050)
  t391 = extract<15:8>(v2050)
  t392 = extract<63:56>(v2054)
  t393 = extract<55:48>(v2054)
  t394 = extract<47:40>(v2054)
  t395 = extract<39:32>(v2054)
  t396 = extract<31:24>(v2054)
  t397 = extract<23:16>(v2054)
  t398 = extract<15:8>(v2054)
  t399 = extract<63:56>(v2058)
  t400 = extract<55:48>(v2058)
  t401 = extract<47:40>(v2058)
  t402 = extract<39:32>(v2058)
  t403 = extract<31:24>(v2058)
  t404 = extract<23:16>(v2058)
  t405 = extract<15:8>(v2058)
  t406 = extract<63:56>(v2056)
  t407 = extract<55:48>(v2056)
  t408 = extract<47:40>(v2056)
  t409 = extract<39:32>(v2056)
  t410 = extract<31:24>(v2056)
  t411 = extract<23:16>(v2056)
  t412 = extract<15:8>(v2056)
  t413 = extract<63:56>(v2051)
  t414 = extract<55:48>(v2051)
  t415 = extract<47:40>(v2051)
  t416 = extract<39:32>(v2051)
  t417 = extract<31:24>(v2051)
  t418 = extract<23:16>(v2051)
  t419 = extract<15:8>(v2051)
  t420 = extract<63:56>(v2053)
  t421 = extract<55:48>(v2053)
  t422 = extract<47:40>(v2053)
  t423 = extract<39:32>(v2053)
  t424 = extract<31:24>(v2053)
  t425 = extract<23:16>(v2053)
  t426 = extract<15:8>(v2053)
  t427 = extract<63:56>(v2055)
  t428 = extract<55:48>(v2055)
  t429 = extract<47:40>(v2055)
  t430 = extract<39:32>(v2055)
  t431 = extract<31:24>(v2055)
  t432 = extract<23:16>(v2055)
  t433 = extract<15:8>(v2055)
  t434 = extract<63:56>(v2057)
  t435 = extract<55:48>(v2057)
  t436 = extract<47:40>(v2057)
  t437 = extract<39:32>(v2057)
  t438 = extract<31:24>(v2057)
  t439 = extract<23:16>(v2057)
  t440 = extract<15:8>(v2057)
  t441 = extract<63:56>(v2403)
  t442 = extract<55:48>(v2403)
  t443 = extract<47:40>(v2403)
  t444 = extract<39:32>(v2403)
  t445 = extract<31:24>(v2403)
  t446 = extract<23:16>(v2403)
  t447 = extract<15:8>(v2403)
  t448 = extract<63:56>(v2059)
  t449 = extract<55:48>(v2059)
  t450 = extract<47:40>(v2059)
  t451 = extract<39:32>(v2059)
  t452 = extract<31:24>(v2059)
  t453 = extract<23:16>(v2059)
  t454 = extract<15:8>(v2059)
  t455 = extract<63:56>(v2049)
  t456 = extract<55:48>(v2049)
  t457 = extract<47:40>(v2049)
  t458 = extract<39:32>(v2049)
  t459 = extract<31:24>(v2049)
  t460 = extract<23:16>(v2049)
  t461 = extract<15:8>(v2049)
  t462 = extract<63:56>(v2805)
  t463 = extract<55:48>(v2805)
  t464 = extract<47:40>(v2805)
  t465 = extract<39:32>(v2805)
  t466 = extract<31:24>(v2805)
  t467 = extract<23:16>(v2805)
  t468 = extract<15:8>(v2805)
  t469 = extract<63:56>(v2831)
  t470 = extract<55:48>(v2831)
  t471 = extract<47:40>(v2831)
  t472 = extract<39:32>(v2831)
  t473 = extract<31:24>(v2831)
  t474 = extract<23:16>(v2831)
  t475 = extract<15:8>(v2831)
  t476 = extract<63:56>(v2948)
  t477 = extract<55:48>(v2948)
  t478 = extract<47:40>(v2948)
  t479 = extract<39:32>(v2948)
  t480 = extract<31:24>(v2948)
  t481 = extract<23:16>(v2948)
  t482 = extract<15:8>(v2948)
  t483 = extract<63:56>(v2967)
  t484 = extract<55:48>(v2967)
  t485 = extract<47:40>(v2967)
  t486 = extract<39:32>(v2967)
  t487 = extract<31:24>(v2967)
  t488 = extract<23:16>(v2967)
  t489 = extract<15:8>(v2967)
  t490 = extract<63:56>(v2999)
  t491 = extract<55:48>(v2999)
  t492 = extract<47:40>(v2999)
  t493 = extract<39:32>(v2999)
  t494 = extract<31:24>(v2999)
  t495 = extract<23:16>(v2999)
  t496 = extract<15:8>(v2999)
  t497 = extract<63:56>(v9843)
  t498 = extract<55:48>(v9843)
  t499 = extract<47:40>(v9843)
  t500 = extract<39:32>(v9843)
  t501 = extract<31:24>(v9843)
  t502 = extract<23:16>(v9843)
  t503 = extract<15:8>(v9843)
  t504 = extract<63:56>(v9862)
  t505 = extract<55:48>(v9862)
  t506 = extract<47:40>(v9862)
  t507 = extract<39:32>(v9862)
  t508 = extract<31:24>(v9862)
  t509 = extract<23:16>(v9862)
  t510 = extract<15:8>(v9862)
  t511 = extract<63:56>(v10929)
  t512 = extract<55:48>(v10929)
  t513 = extract<47:40>(v10929)
  t514 = extract<39:32>(v10929)
  t515 = extract<31:24>(v10929)
  t516 = extract<23:16>(v10929)
  t517 = extract<15:8>(v10929)
  t518 = extract<63:56>(v10993)
  t519 = extract<55:48>(v10993)
  t520 = extract<47:40>(v10993)
  t521 = extract<39:32>(v10993)
  t522 = extract<31:24>(v10993)
  t523 = extract<23:16>(v10993)
  t524 = extract<15:8>(v10993)
  t525 = extract<63:56>(v11070)
  t526 = extract<55:48>(v11070)
  t527 = extract<47:40>(v11070)
  t528 = extract<39:32>(v11070)
  t529 = extract<31:24>(v11070)
  t530 = extract<23:16>(v11070)
  t531 = extract<15:8>(v11070)
  t532 = extract<63:56>(v11101)
  t533 = extract<55:48>(v11101)
  t534 = extract<47:40>(v11101)
  t535 = extract<39:32>(v11101)
  t536 = extract<31:24>(v11101)
  t537 = extract<23:16>(v11101)
  t538 = extract<15:8>(v11101)
  t539 = extract<63:56>(v11179)
  t540 = extract<55:48>(v11179)
  t541 = extract<47:40>(v11179)
  t542 = extract<39:32>(v11179)
  t543 = extract<31:24>(v11179)
  t544 = extract<23:16>(v11179)
  t545 = extract<15:8>(v11179)
  t546 = extract<63:56>(v11370)
  t547 = extract<55:48>(v11370)
  t548 = extract<47:40>(v11370)
  t549 = extract<39:32>(v11370)
  t550 = extract<31:24>(v11370)
  t551 = extract<23:16>(v11370)
  t552 = extract<15:8>(v11370)
  t553 = extract<63:56>(v11410)
  t554 = extract<55:48>(v11410)
  t555 = extract<47:40>(v11410)
  t556 = extract<39:32>(v11410)
  t557 = extract<31:24>(v11410)
  t558 = extract<23:16>(v11410)
  t559 = extract<15:8>(v11410)
  t560 = extract<63:56>(v11423)
  t561 = extract<55:48>(v11423)
  t562 = extract<47:40>(v11423)
  t563 = extract<39:32>(v11423)
  t564 = extract<31:24>(v11423)
  t565 = extract<23:16>(v11423)
  t566 = extract<15:8>(v11423)
  t567 = extract<63:56>(v11572)
  t568 = extract<55:48>(v11572)
  t569 = extract<47:40>(v11572)
  t570 = extract<39:32>(v11572)
  t571 = extract<31:24>(v11572)
  t572 = extract<23:16>(v11572)
  t573 = extract<15:8>(v11572)
  t574 = extract<63:56>(v11585)
  t575 = extract<55:48>(v11585)
  t576 = extract<47:40>(v11585)
  t577 = extract<39:32>(v11585)
  t578 = extract<31:24>(v11585)
  t579 = extract<23:16>(v11585)
  t580 = extract<15:8>(v11585)
  t581 = extract<63:56>(v11611)
  t582 = extract<55:48>(v11611)
  t583 = extract<47:40>(v11611)
  t584 = extract<39:32>(v11611)
  t585 = extract<31:24>(v11611)
  t586 = extract<23:16>(v11611)
  t587 = extract<15:8>(v11611)
  t588 = extract<63:56>(v11637)
  t589 = extract<55:48>(v11637)
  t590 = extract<47:40>(v11637)
  t591 = extract<39:32>(v11637)
  t592 = extract<31:24>(v11637)
  t593 = extract<23:16>(v11637)
  t594 = extract<15:8>(v11637)
  t595 = extract<63:56>(v11650)
  t596 = extract<55:48>(v11650)
  t597 = extract<47:40>(v11650)
  t598 = extract<39:32>(v11650)
  t599 = extract<31:24>(v11650)
  t600 = extract<23:16>(v11650)
  t601 = extract<15:8>(v11650)
  t602 = extract<63:56>(v11665)
  t603 = extract<55:48>(v11665)
  t604 = extract<47:40>(v11665)
  t605 = extract<39:32>(v11665)
  t606 = extract<31:24>(v11665)
  t607 = extract<23:16>(v11665)
  t608 = extract<15:8>(v11665)
  t609 = extract<31:0>(v11568)
  t610 = (v12116 & 0x3ffffff)
  t611 = (v12129 & 0x3ffffff)
  t612 = extract<31:0>(v12170)
  t613 = (v12177 & 0x3ffffff)
  t614 = extract<31:0>(v12247)
  t615 = (v12213 & 0x3ffffff)
  t616 = extract<31:0>(v12613)
  t617 = extract<31:0>(v12626)
  t618 = (((v12611 == 0) ? 0x1 : 0x0) - ((((v12611 == 0) ? 0x1 : 0x0) - ((v12639 == 0) ? 0x1 : 0x0)) & 0x7))
  t619 = extract<31:0>(v12662)
  t620 = extract<31:0>((v12682 * 0x8))
  t621 = -(zext<?>(v12673))
  t622 = extract<31:24>((v12682 * 0x8))
  t623 = extract<23:16>((v12682 * 0x8))
  t624 = extract<15:8>((v12682 * 0x8))
  t625 = (((extract<7:0>((v12682 * 0x8)) | ((((v12611 == 0) ? 0x1 : 0x0) - ((v12639 == 0) ? 0x1 : 0x0)) & 0x7)) & 0x3f) - ((((~(v12702) & ~(v12706)) == 1) ? 0x1 : 0x0) << 0x6))
  t626 = extract<31:0>(v13012)
  t627 = ((v13038 == 1) ? 0x1 : 0x0)
  t628 = ((v13347 == 1) ? 0x1 : 0x0)
  t629 = extract<63:56>(v14873)
  t630 = extract<55:48>(v14873)
  t631 = extract<47:40>(v14873)
  t632 = extract<39:32>(v14873)
  t633 = extract<31:24>(v14873)
  t634 = extract<23:16>(v14873)
  t635 = extract<15:8>(v14873)
  t636 = extract<63:56>(v14913)
  t637 = extract<55:48>(v14913)
  t638 = extract<47:40>(v14913)
  t639 = extract<39:32>(v14913)
  t640 = extract<31:24>(v14913)
  t641 = extract<23:16>(v14913)
  t642 = extract<15:8>(v14913)
  t643 = extract<63:56>(v14984)
  t644 = extract<55:48>(v14984)
  t645 = extract<47:40>(v14984)
  t646 = extract<39:32>(v14984)
  t647 = extract<31:24>(v14984)
  t648 = extract<23:16>(v14984)
  t649 = extract<15:8>(v14984)
  t650 = extract<63:56>(v15011)
  t651 = extract<55:48>(v15011)
  t652 = extract<47:40>(v15011)
  t653 = extract<39:32>(v15011)
  t654 = extract<31:24>(v15011)
  t655 = extract<23:16>(v15011)
  t656 = extract<15:8>(v15011)
  t657 = (extract<31:0>(v15166) & 0x1)
  t658 = extract<63:56>(v15211)
  t659 = extract<55:48>(v15211)
  t660 = extract<47:40>(v15211)
  t661 = extract<39:32>(v15211)
  t662 = extract<31:24>(v15210)
  t663 = extract<23:16>(v15210)
  t664 = extract<15:8>(v15210)
  t665 = extract<63:56>(v16203)
  t666 = extract<55:48>(v16203)
  t667 = extract<47:40>(v16203)
  t668 = extract<39:32>(v16203)
  t669 = extract<31:24>(v16203)
  t670 = extract<23:16>(v16203)
  t671 = extract<15:8>(v16203)
  t672 = extract<63:56>(v16234)
  t673 = extract<55:48>(v16234)
  t674 = extract<47:40>(v16234)
  t675 = extract<39:32>(v16234)
  t676 = extract<31:24>(v16234)
  t677 = extract<23:16>(v16234)
  t678 = extract<15:8>(v16234)
  t679 = extract<63:56>(v16254)
  t680 = extract<55:48>(v16254)
  t681 = extract<47:40>(v16254)
  t682 = extract<39:32>(v16254)
  t683 = extract<31:24>(v16254)
  t684 = extract<23:16>(v16254)
  t685 = extract<15:8>(v16254)
  t686 = extract<63:56>(v16476)
  t687 = extract<55:48>(v16476)
  t688 = extract<47:40>(v16476)
  t689 = extract<39:32>(v16476)
  t690 = extract<31:24>(v16476)
  t691 = extract<23:16>(v16476)
  t692 = extract<15:8>(v16476)
  t693 = ((v16607 == 0) ? 0x1 : 0x0)
  t694 = zext<?>(v16620)
  t695 = extract<63:56>(v16714)
  t696 = extract<55:48>(v16714)
  t697 = extract<47:40>(v16714)
  t698 = extract<39:32>(v16714)
  t699 = extract<31:24>(v16714)
  t700 = extract<23:16>(v16714)
  t701 = extract<15:8>(v16714)
  t702 = extract<63:56>(v16858)
  t703 = extract<55:48>(v16858)
  t704 = extract<47:40>(v16858)
  t705 = extract<39:32>(v16858)
  t706 = extract<31:24>(v16858)
  t707 = extract<23:16>(v16858)
  t708 = extract<15:8>(v16858)
  t709 = extract<31:0>(v16881)
  t710 = extract<31:24>(v16881)
  t711 = extract<23:16>(v16881)
  t712 = extract<15:8>(v16881)
  t713 = (v16922 & 0x3ffffff)
  t714 = (v16891 & 0x3ffffff)
  t715 = extract<31:0>(v16954)
  t716 = (v16961 & 0x3ffffff)
  t717 = -(v16935)
  t718 = (v16983 & 0x3ffffff)
  t719 = -(extract<31:0>(v17026))
  t720 = (0x3ffffff & v17054)
  t721 = extract<31:0>(v17087)
  t722 = (v17063 - v17038)
  t723 = (v16986 + extract<31:0>(v17026))
  t724 = -(v17202)
  t725 = (v17211 & 0x3ffffff)
  t726 = (extract<31:0>(v17234) & extract<31:0>(v17026))
  t727 = (v17236 | extract<31:0>(v17200))
  t728 = (v17244 + v17105)
  t729 = (v17261 - v17252)
  t730 = extract<63:56>(v17303)
  t731 = extract<55:48>(v17303)
  t732 = extract<47:40>(v17303)
  t733 = extract<39:32>(v17303)
  t734 = extract<31:24>(v17303)
  t735 = extract<23:16>(v17303)
  t736 = extract<15:8>(v17303)
  t737 = extract<31:0>(v17429)
  t738 = (v17411 - v17404)
  t739 = (extract<31:0>(v17429) + zext<?>(v17448))
  t740 = (v17454 - (v17438 + zext<?>(v17472)))
  t741 = extract<63:56>(v17503)
  t742 = extract<55:48>(v17503)
  t743 = extract<47:40>(v17503)
  t744 = extract<39:32>(v17503)
  t745 = extract<31:24>(v17503)
  t746 = extract<23:16>(v17503)
  t747 = extract<15:8>(v17503)
  t748 = extract<63:56>(v17524)
  t749 = extract<55:48>(v17524)
  t750 = extract<47:40>(v17524)
  t751 = extract<39:32>(v17524)
  t752 = extract<31:24>(v17524)
  t753 = extract<23:16>(v17524)
  t754 = extract<15:8>(v17524)
  t755 = (v16891 & 0xfffffff)
  t756 = extract<31:0>(v17597)
  t757 = -(v17560)
  t758 = (v17604 + extract<31:0>(v17630))
  t759 = (v17651 & 0xfffffff)
  t760 = (v17651 - v17607)
  t761 = (v17670 - extract<31:0>(v17649))
  t762 = (0xfffffff & v17679)
  t763 = extract<63:56>(v17703)
  t764 = extract<55:48>(v17703)
  t765 = extract<47:40>(v17703)
  t766 = extract<39:32>(v17703)
  t767 = extract<31:24>(v17703)
  t768 = extract<23:16>(v17703)
  t769 = extract<15:8>(v17703)
  t770 = extract<63:56>(v17721)
  t771 = extract<55:48>(v17721)
  t772 = extract<47:40>(v17721)
  t773 = extract<39:32>(v17721)
  t774 = extract<31:24>(v17721)
  t775 = extract<23:16>(v17721)
  t776 = extract<15:8>(v17721)
  t777 = -(v17662)
  t778 = (extract<31:0>(v17597) + extract<31:0>(v17630))
  t779 = (v17782 & 0xfffffff)
  t780 = (v17688 - v17662)
  t781 = extract<63:56>(v17824)
  t782 = extract<55:48>(v17824)
  t783 = extract<47:40>(v17824)
  t784 = extract<39:32>(v17824)
  t785 = extract<31:24>(v17824)
  t786 = extract<23:16>(v17824)
  t787 = extract<15:8>(v17824)
  t788 = extract<63:56>(v17837)
  t789 = extract<55:48>(v17837)
  t790 = extract<47:40>(v17837)
  t791 = extract<39:32>(v17837)
  t792 = extract<31:24>(v17837)
  t793 = extract<23:16>(v17837)
  t794 = extract<15:8>(v17837)
  t795 = extract<63:56>(v17850)
  t796 = extract<55:48>(v17850)
  t797 = extract<47:40>(v17850)
  t798 = extract<39:32>(v17850)
  t799 = extract<31:24>(v17850)
  t800 = extract<23:16>(v17850)
  t801 = extract<15:8>(v17850)
  t802 = extract<63:56>(v17863)
  t803 = extract<55:48>(v17863)
  t804 = extract<47:40>(v17863)
  t805 = extract<39:32>(v17863)
  t806 = extract<31:24>(v17863)
  t807 = extract<23:16>(v17863)
  t808 = extract<15:8>(v17863)
  t809 = extract<63:56>(v17369)
  t810 = extract<55:48>(v17369)
  t811 = extract<47:40>(v17369)
  t812 = extract<39:32>(v17369)
  t813 = extract<31:24>(v17369)
  t814 = extract<23:16>(v17369)
  t815 = extract<15:8>(v17369)
  t816 = (v17607 + extract<31:0>(v17649))
  t817 = -(v17889)
  t818 = (v17898 & 0xfffffff)
  t819 = ((v17736 + (((((~(v17624) & ~(v17628)) == 1) ? 0x1 : 0x0) & ((v17796 == 1) ? 0x1 : 0x0)) | (((~(v17757) & ~(v17761)) == 1) ? 0x1 : 0x0))) - ((((((~(v17641) & ~(v17645)) == 1) ? 0x1 : 0x0) & ((v17912 == 1) ? 0x1 : 0x0)) | (((~(v17816) & ~(v17820)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v17721)))
  t820 = zext<?>(v17971)
  t821 = extract<63:56>(v18132)
  t822 = extract<55:48>(v18132)
  t823 = extract<47:40>(v18132)
  t824 = extract<39:32>(v18132)
  t825 = extract<31:24>(v18132)
  t826 = extract<23:16>(v18132)
  t827 = extract<15:8>(v18132)
  t828 = zext<?>(v13024)
  t829 = extract<63:56>(v18289)
  t830 = extract<55:48>(v18289)
  t831 = extract<47:40>(v18289)
  t832 = extract<39:32>(v18289)
  t833 = extract<31:24>(v18233)
  t834 = extract<23:16>(v18233)
  t835 = extract<15:8>(v18233)
  t836 = extract<63:56>(v18352)
  t837 = extract<55:48>(v18352)
  t838 = extract<47:40>(v18352)
  t839 = extract<39:32>(v18352)
  t840 = extract<31:24>(v18352)
  t841 = extract<23:16>(v18352)
  t842 = extract<15:8>(v18352)
  t843 = extract<63:56>(v18421)
  t844 = extract<55:48>(v18421)
  t845 = extract<47:40>(v18421)
  t846 = extract<39:32>(v18421)
  t847 = extract<31:24>(v18421)
  t848 = extract<23:16>(v18421)
  t849 = extract<15:8>(v18421)
  t850 = extract<63:56>(v18515)
  t851 = extract<55:48>(v18515)
  t852 = extract<47:40>(v18515)
  t853 = extract<39:32>(v18515)
  t854 = extract<31:24>(v18515)
  t855 = extract<23:16>(v18515)
  t856 = extract<15:8>(v18515)
  t857 = extract<63:56>(v18570)
  t858 = extract<55:48>(v18570)
  t859 = extract<47:40>(v18570)
  t860 = extract<39:32>(v18570)
  t861 = extract<31:24>(v18570)
  t862 = extract<23:16>(v18570)
  t863 = extract<15:8>(v18570)
  t864 = extract<63:56>(v18823)
  t865 = extract<55:48>(v18823)
  t866 = extract<47:40>(v18823)
  t867 = extract<39:32>(v18823)
  t868 = extract<31:24>(v18823)
  t869 = extract<23:16>(v18823)
  t870 = extract<15:8>(v18823)
  t871 = extract<63:56>(v18831)
  t872 = extract<55:48>(v18831)
  t873 = extract<47:40>(v18831)
  t874 = extract<39:32>(v18831)
  t875 = extract<31:24>(v18831)
  t876 = extract<23:16>(v18831)
  t877 = extract<15:8>(v18831)
  t878 = extract<63:56>(v18863)
  t879 = extract<55:48>(v18863)
  t880 = extract<47:40>(v18863)
  t881 = extract<39:32>(v18863)
  t882 = extract<31:24>(v18863)
  t883 = extract<23:16>(v18863)
  t884 = extract<15:8>(v18863)
  t885 = extract<63:56>(v18861)
  t886 = extract<55:48>(v18861)
  t887 = extract<47:40>(v18861)
  t888 = extract<39:32>(v18861)
  t889 = extract<31:24>(v18861)
  t890 = extract<23:16>(v18861)
  t891 = extract<15:8>(v18861)
  t892 = extract<7:0>(v19009)
  t893 = (0x2 * extract<7:0>(v19009))
  t894 = (0x3 * extract<7:0>(v19009))
  t895 = (0x4 * extract<7:0>(v19009))
  t896 = (0x5 * extract<7:0>(v19009))
  t897 = (0x6 * extract<7:0>(v19009))
  t898 = (0x7 * extract<7:0>(v19009))
  t899 = (0x8 * extract<7:0>(v19009))
  t900 = (0x9 * extract<7:0>(v19009))
  t901 = (0xa * extract<7:0>(v19009))
  t902 = (0xb * extract<7:0>(v19009))
  t903 = (0xc * extract<7:0>(v19009))
  t904 = (0xd * extract<7:0>(v19009))
  t905 = (0xe * extract<7:0>(v19009))
  t906 = (0xf * extract<7:0>(v19009))
  t907 = (0x10 * extract<7:0>(v19009))
  t908 = (0x11 * extract<7:0>(v19009))
  t909 = (0x12 * extract<7:0>(v19009))
  t910 = (0x13 * extract<7:0>(v19009))
  t911 = (0x14 * extract<7:0>(v19009))
  t912 = (0x15 * extract<7:0>(v19009))
  t913 = (0x16 * extract<7:0>(v19009))
  t914 = (0x17 * extract<7:0>(v19009))
  t915 = (0x18 * extract<7:0>(v19009))
  t916 = (0x19 * extract<7:0>(v19009))
  t917 = (0x1a * extract<7:0>(v19009))
  t918 = (0x1b * extract<7:0>(v19009))
  t919 = (0x1c * extract<7:0>(v19009))
  t920 = (0x1d * extract<7:0>(v19009))
  t921 = (0x1e * extract<7:0>(v19009))
  t922 = (0x1f * extract<7:0>(v19009))
  t923 = (0x20 * extract<7:0>(v19009))
  t924 = (0x21 * extract<7:0>(v19009))
  t925 = (0x22 * extract<7:0>(v19009))
  t926 = (0x23 * extract<7:0>(v19009))
  t927 = (0x24 * extract<7:0>(v19009))
  t928 = (0x25 * extract<7:0>(v19009))
  t929 = (0x26 * extract<7:0>(v19009))
  t930 = (0x27 * extract<7:0>(v19009))
  t931 = (0x28 * extract<7:0>(v19009))
  t932 = (0x29 * extract<7:0>(v19009))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14277bdb2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140afb9e6: mov rbp, rsp
    rbp = v2770;

    // 0x140afb9f0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140afb9fb: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140afba13: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140afba1f: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140afba27: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140afba4e: mov rsi, rdx
    rsi = v2874;

    // 0x140afba58: mov rcx, rdx
    rcx = v2878;

    // 0x140afba5b: mov r8, rdx
    r8 = v2878;

    // 0x140afba6e: imul rdx, rsi
    rdx = v2894;

    // 0x140afba72: mov rdi, rsi
    rdi = v2876;

    // 0x140afba99: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140afba9e: add rcx, rax
    rcx = t1;

    // 0x140afbaa8: add rax, qword ptr [r12 + 0x170]
    rax = t2;

    // 0x140afbab7: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140afbac6: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140afbad5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140afbaff: mov rcx, r8
    rcx = v2882;

    // 0x140afbb12: imul rdx, rsi
    rdx = v3061;

    // 0x140afbb33: mov rcx, r8
    rcx = v2882;

    // 0x140afbb36: mov rbx, r8
    rbx = v2882;

    // 0x140afbb49: imul rdx, rdi
    rdx = v3108;

    // 0x140afbb6a: mov rcx, r8
    rcx = v2882;

    // 0x140afbb7d: mov r8, rdi
    r8 = v2906;

    // 0x140afbb80: imul r9, rdi
    r9 = v3153;

    // 0x140afbb94: mov rcx, rbx
    rcx = v3096;

    // 0x140afbba7: imul rdi, r8
    rdi = v3196;

    // 0x140afbbbb: mov rcx, rbx
    rcx = v3096;

    // 0x140afbbce: imul r11, r8
    r11 = v3237;

    // 0x140afbbe9: mov rcx, rbx
    rcx = v3277;

    // 0x140afbc0d: mov r15, r14
    r15 = v2844;

    // 0x140afbc46: mov rax, rbx
    rax = v3277;

    // 0x140afbc59: imul rcx, r8
    rcx = v3409;

    // 0x140afbc7c: mov rax, rbx
    rax = v3277;

    // 0x140afbc8f: imul rcx, r8
    rcx = v3491;

    // 0x140afbca9: mov rbx, rdx
    rbx = v3130;

    // 0x140afbcb6: mov r15, r14
    r15 = v3532;

    // 0x140afbcc3: mov rax, qword ptr [rbp - 0x10]
    rax = v3297;

    // 0x140afbcc7: imul rax, r8
    rax = v3585;

    // 0x140afbcf1: mov rdx, rsi
    rdx = v3083;

    // 0x140afbdf2: mov rax, qword ptr [rbp - 8]
    rax = v3328;

    // 0x140afbdf6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3587;

    // 0x140afbdfa: mov r10, qword ptr [rbp - 0x48]
    r10 = v3358;

    // 0x140afbe24: mov rax, qword ptr [rbp - 0xd0]
    rax = v3130;

    // 0x140afbe30: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3083;

    // 0x140afbe3a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3532;

    // 0x140afbe4c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3758;

    // 0x140afbefc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2846;

    // 0x140afbf03: mov rax, qword ptr [rbp - 0x20]
    rax = v3277;

    // 0x140afbf17: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4418;

    // 0x140afbf45: mov rax, qword ptr [rbp - 8]
    rax = v3328;

    // 0x140afbf56: mov rax, qword ptr [rbp - 0x58]
    rax = v3828;

    // 0x140afbf60: mov r8, rax
    r8 = v4504;

    // 0x140afc029: mov rax, qword ptr [rbp - 0x58]
    rax = v3828;

    // 0x140afc034: mov rax, qword ptr [rbp - 0x48]
    rax = v4498;

    // 0x140afc0f0: mov rax, qword ptr [rbp - 0x20]
    rax = v3277;

    // 0x140afc104: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5186;

    // 0x140afc114: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3843;

    // 0x140afc11d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3027;

    // 0x140afc126: mov rdi, rdx
    rdi = v5225;

    // 0x140afc133: mov r15, rsi
    r15 = v5229;

    // 0x140afc1eb: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3027;

    // 0x140afc29a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2846;

    // 0x140afc2a1: mov rax, qword ptr [rbp - 0x20]
    rax = v3277;

    // 0x140afc2b5: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5885;

    // 0x140afc2ba: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3326;

    // 0x140afc2f3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3858;

    // 0x140afc300: mov r9, rax
    r9 = v5962;

    // 0x140afc311: mov r10, rsi
    r10 = v5968;

    // 0x140afc3c8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3858;

    // 0x140afc3d6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5962;

    // 0x140afc451: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3440;

    // 0x140afc47f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2846;

    // 0x140afc4a3: imul r8, qword ptr [rbp - 0x18]
    r8 = v6617;

    // 0x140afc4e2: imul rcx, rsi
    rcx = v6686;

    // 0x140afc50a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3511;

    // 0x140afc517: mov rax, qword ptr [rbp - 0x20]
    rax = v3277;

    // 0x140afc521: mov rdx, rax
    rdx = v6751;

    // 0x140afc538: imul rax, rsi
    rax = v6763;

    // 0x140afc548: mov r9, qword ptr [rbp - 0x60]
    r9 = v3012;

    // 0x140afc54c: mov r10, r9
    r10 = v6812;

    // 0x140afc571: mov r12, r11
    r12 = v6857;

    // 0x140afc583: add r12, rax
    r12 = v6870;

    // 0x140afc58d: mov rdx, rsi
    rdx = v6893;

    // 0x140afc594: add rdx, r12
    rdx = v6885;

    // 0x140afc5d3: mov rcx, rdx
    rcx = v6906;

    // 0x140afc638: mov r10, qword ptr [rbp - 0x60]
    r10 = v3012;

    // 0x140afc662: mov rsi, rdi
    rsi = v6923;

    // 0x140afc67e: mov r10, qword ptr [rbp - 0x80]
    r10 = v4438;

    // 0x140afc6e9: mov r8, rax
    r8 = v7434;

    // 0x140afc6f0: mov r13, qword ptr [rbp - 0x60]
    r13 = v3012;

    // 0x140afc6f4: mov rcx, r13
    rcx = v7454;

    // 0x140afc705: mov rax, rcx
    rax = v7458;

    // 0x140afc70b: mov rsi, rax
    rsi = v7469;

    // 0x140afc720: mov r12, qword ptr [rbp - 0x10]
    r12 = v6839;

    // 0x140afc72b: imul r11, qword ptr [rbp - 0x18]
    r11 = v7500;

    // 0x140afc74a: add rax, rsi
    rax = v7474;

    // 0x140afc759: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5206;

    // 0x140afc793: mov rsi, rax
    rsi = v7522;

    // 0x140afc79e: mov r9, rax
    r9 = v7522;

    // 0x140afc7d2: mov r14, rax
    r14 = v7522;

    // 0x140afc84e: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6646;

    // 0x140afc859: add rax, rcx
    rax = v7937;

    // 0x140afc866: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3843;

    // 0x140afc86d: mov rdi, rsi
    rdi = v7961;

    // 0x140afc870: xor rdi, rdx
    rdi = v7959;

    // 0x140afc877: mov rcx, rdi
    rcx = v7972;

    // 0x140afc87e: mov r10, rdi
    r10 = v7972;

    // 0x140afc892: mov r9, rsi
    r9 = v7961;

    // 0x140afc895: mov r11, rsi
    r11 = v7961;

    // 0x140afc898: xor r9, r8
    r9 = v8001;

    // 0x140afc89f: mov rcx, r9
    rcx = v8014;

    // 0x140afc8a6: mov rsi, r9
    rsi = v8014;

    // 0x140afc8c8: mov r8, r11
    r8 = v8005;

    // 0x140afc8cb: xor r8, rdi
    r8 = v8065;

    // 0x140afc8d2: mov rcx, r8
    rcx = v8076;

    // 0x140afc8d9: mov rdx, r8
    rdx = v8076;

    // 0x140afc8f7: mov r8, r11
    r8 = v8005;

    // 0x140afc8fa: xor r8, rdi
    r8 = v8123;

    // 0x140afc901: mov rcx, r8
    rcx = v8134;

    // 0x140afc908: mov r9, r8
    r9 = v8134;

    // 0x140afc960: mov r9, r11
    r9 = v8005;

    // 0x140afc963: xor r9, r8
    r9 = v8243;

    // 0x140afc96a: mov rcx, r9
    rcx = v8254;

    // 0x140afc971: mov r10, r9
    r10 = v8254;

    // 0x140afc998: mov r10, rsi
    r10 = v8318;

    // 0x140afc9a5: mov r9, r13
    r9 = v7454;

    // 0x140afc9a8: xor r9, rsi
    r9 = v8322;

    // 0x140afc9af: mov rcx, r9
    rcx = v8333;

    // 0x140afc9b6: mov r8, r9
    r8 = v8333;

    // 0x140afc9ca: mov r11, qword ptr [rbp - 0x78]
    r11 = v5907;

    // 0x140afc9d8: mov r11, r10
    r11 = v8375;

    // 0x140afc9f0: mov r9, r13
    r9 = v7454;

    // 0x140afc9f3: xor r9, rdi
    r9 = v8406;

    // 0x140afc9fa: mov rcx, r9
    rcx = v8417;

    // 0x140afca01: mov rsi, r9
    rsi = v8417;

    // 0x140afca1f: mov r9, r13
    r9 = v7454;

    // 0x140afca22: xor r9, rdi
    r9 = v8464;

    // 0x140afca29: mov rcx, r9
    rcx = v8475;

    // 0x140afca30: mov r10, r9
    r10 = v8475;

    // 0x140afca62: mov r9, qword ptr [rbp - 0x18]
    r9 = v3161;

    // 0x140afca69: mov r11, qword ptr [rbp - 0x30]
    r11 = v2846;

    // 0x140afca7a: sub rdi, rdx
    rdi = v8557;

    // 0x140afca85: imul rdi, r10
    rdi = v8559;

    // 0x140afca9c: mov r9, r13
    r9 = v7454;

    // 0x140afca9f: xor r9, r8
    r9 = v8600;

    // 0x140afcaa6: mov rcx, r9
    rcx = v8611;

    // 0x140afcaad: mov r10, r9
    r10 = v8611;

    // 0x140afcad5: mov r10, r8
    r10 = v8675;

    // 0x140afcae2: mov r9, r13
    r9 = v7454;

    // 0x140afcae5: xor r9, r8
    r9 = v8679;

    // 0x140afcaec: mov rcx, r9
    rcx = v8690;

    // 0x140afcaf3: mov r15, r9
    r15 = v8690;

    // 0x140afcb15: add rdi, rdx
    rdi = v8580;

    // 0x140afcb18: mov rcx, r15
    rcx = v8750;

    // 0x140afcb2f: add r12, rdi
    r12 = v8768;

    // 0x140afcb3c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2818;

    // 0x140afcb43: mov rdi, r10
    rdi = v8810;

    // 0x140afcb4d: mov rcx, rdi
    rcx = v8821;

    // 0x140afcb54: mov rdx, rdi
    rdx = v8821;

    // 0x140afcb6b: mov r9, r10
    r9 = v8810;

    // 0x140afcb75: mov rcx, r9
    rcx = v8868;

    // 0x140afcb7c: mov rdi, r9
    rdi = v8868;

    // 0x140afcb9e: mov r8, r10
    r8 = v8810;

    // 0x140afcba1: mov r15, r10
    r15 = v8810;

    // 0x140afcbab: mov rcx, r8
    rcx = v8932;

    // 0x140afcbb2: mov r9, r8
    r9 = v8932;

    // 0x140afcbe3: mov r10, r11
    r10 = v8548;

    // 0x140afcbe6: mov r11, r14
    r11 = v7945;

    // 0x140afcc01: imul rbx, rdi
    rbx = v9012;

    // 0x140afcc16: mov r8, r15
    r8 = v8923;

    // 0x140afcc20: mov rcx, r8
    rcx = v9057;

    // 0x140afcc27: mov r9, r8
    r9 = v9057;

    // 0x140afcc3b: mov r14, qword ptr [rbp - 0x38]
    r14 = v6791;

    // 0x140afcc6b: mov r11, rcx
    r11 = v9142;

    // 0x140afcc7c: mov rdi, r15
    rdi = v8923;

    // 0x140afcc86: mov rcx, rdi
    rcx = v9173;

    // 0x140afcc8d: mov rsi, rdi
    rsi = v9173;

    // 0x140afccb1: mov r8, r13
    r8 = v7454;

    // 0x140afccb4: xor r8, rdi
    r8 = v9236;

    // 0x140afccbb: mov rcx, r8
    rcx = v9247;

    // 0x140afccc2: mov rdx, r8
    rdx = v9247;

    // 0x140afccc9: shr rdx, cl
    rdx = v9262;

    // 0x140afccea: mov r8, r13
    r8 = v7454;

    // 0x140afcced: xor r8, rdi
    r8 = v9297;

    // 0x140afccf4: mov rcx, r8
    rcx = v9308;

    // 0x140afccfb: mov rsi, r8
    rsi = v9308;

    // 0x140afcd19: mov r8, r13
    r8 = v7454;

    // 0x140afcd1c: xor r8, rdi
    r8 = v9355;

    // 0x140afcd23: mov rcx, r8
    rcx = v9366;

    // 0x140afcd2a: mov r9, r8
    r9 = v9366;

    // 0x140afcd5c: mov rdi, r10
    rdi = v8999;

    // 0x140afcd5f: mov r11, qword ptr [rbp - 0x88]
    r11 = v6715;

    // 0x140afcd71: lea rdi, [rbx + rax]
    rdi = v9033;

    // 0x140afcd85: imul r8, r9
    r8 = v9471;

    // 0x140afcd9a: mov r10, r13
    r10 = v7454;

    // 0x140afcd9d: xor r10, rsi
    r10 = v9492;

    // 0x140afcda4: mov rcx, r10
    rcx = v9503;

    // 0x140afcdab: mov r14, r10
    r14 = v9503;

    // 0x140afcdd5: mov r11, rsi
    r11 = v9574;

    // 0x140afcde2: mov r14, r13
    r14 = v7454;

    // 0x140afcde5: xor r14, r10
    r14 = v9578;

    // 0x140afcdec: mov rcx, r14
    rcx = v9589;

    // 0x140afcdf3: mov rsi, r14
    rsi = v9589;

    // 0x140afce12: mov rcx, rsi
    rcx = v9649;

    // 0x140afce1b: sub rcx, rax
    rcx = v9666;

    // 0x140afce49: add rcx, rax
    rcx = v9718;

    // 0x140afce5e: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2805;

    // 0x140afce65: imul rcx, r15
    rcx = t3;

    // 0x140afce69: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8375;

    // 0x140afce7b: mov r8, rdx
    r8 = v9761;

    // 0x140afce82: add r8, rcx
    r8 = v9755;

    // 0x140afce8d: imul r13, r15
    r13 = t4;

    // 0x140afce91: imul r15, rdi
    r15 = t5;

    // 0x140afce95: add r13, qword ptr [rbp - 0xa8]
    r13 = t6;

    // 0x140afce9c: add r13, rdx
    r13 = v9795;

    // 0x140afce9f: add r15, rdx
    r15 = v9791;

    // 0x140afcea2: mov rax, qword ptr [rbp - 0x18]
    rax = v9020;

    // 0x140afceaa: mov rax, r13
    rax = v9803;

    // 0x140afcead: imul rax, qword ptr [rbp - 8]
    rax = v9837;

    // 0x140afceb2: add r8, rax
    r8 = t7;

    // 0x140afcebc: sub r15, rax
    r15 = t8;

    // 0x140afcec6: sub r13, rax
    r13 = t9;

    // 0x140afcec9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3828;

    // 0x140afcecd: mov rax, rcx
    rax = v9889;

    // 0x140afced0: mov r12, qword ptr [rbp - 0x50]
    r12 = v3027;

    // 0x140afced4: add rax, r12
    rax = v9893;

    // 0x140afced9: mov r10, rcx
    r10 = v9889;

    // 0x140afcedc: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3083;

    // 0x140afcee6: add rdx, rdx
    rdx = v9909;

    // 0x140afcee9: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3130;

    // 0x140afcef0: mov rcx, r9
    rcx = v9924;

    // 0x140afcef3: add rcx, r11
    rcx = v9907;

    // 0x140afcf08: mov r14, r9
    r14 = v9924;

    // 0x140afcf18: mov r9, qword ptr [rbp - 0x98]
    r9 = v3858;

    // 0x140afcf22: add r10, r10
    r10 = v9995;

    // 0x140afcf2e: mov r10, r9
    r10 = v9993;

    // 0x140afcf42: add rcx, rcx
    rcx = v10038;

    // 0x140afcf49: mov r9, qword ptr [rbp - 0x90]
    r9 = v3843;

    // 0x140afcf53: add r9, r10
    r9 = v10028;

    // 0x140afcf56: add r9, r8
    r9 = v9954;

    // 0x140afcf59: sub r9, rdx
    r9 = v10118;

    // 0x140afcf5c: mov r8, qword ptr [rbp - 0x40]
    r8 = v5962;

    // 0x140afcf63: add rdx, r9
    rdx = v10136;

    // 0x140afcf66: add rax, rax
    rax = v10103;

    // 0x140afcf75: sub rdx, rdi
    rdx = v10138;

    // 0x140afcf78: sub rdx, rcx
    rdx = v10185;

    // 0x140afcf7b: sub rdx, rax
    rdx = v10193;

    // 0x140afcf7e: add r9, r9
    r9 = v10178;

    // 0x140afcf81: sub rdx, r9
    rdx = v10201;

    // 0x140afcf86: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4498;

    // 0x140afcfc3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3012;

    // 0x140afcfca: or rcx, rax
    rcx = v10299;

    // 0x140afcfe2: lea rcx, [rax + rbx]
    rcx = v10337;

    // 0x140afcfea: mov r14, qword ptr [rbp - 0x10]
    r14 = v8375;

    // 0x140afcff2: sub rax, rcx
    rax = v10337;

    // 0x140afcff5: mov r8, rcx
    r8 = v10356;

    // 0x140afcff8: mov r9, qword ptr [rbp - 0x20]
    r9 = v7434;

    // 0x140afd015: mov r10, qword ptr [rbp - 0x28]
    r10 = v7893;

    // 0x140afd01c: add rbx, rax
    rbx = v10360;

    // 0x140afd01f: mov rdi, qword ptr [rbp - 8]
    rdi = v8567;

    // 0x140afd023: imul rcx, rdi
    rcx = v10372;

    // 0x140afd027: add r8, rcx
    r8 = v10412;

    // 0x140afd034: mov r8, r10
    r8 = v10443;

    // 0x140afd04b: mov rcx, r14
    rcx = v10354;

    // 0x140afd04e: mov rax, r14
    rax = v10354;

    // 0x140afd055: mov r14, qword ptr [rbp - 0x80]
    r14 = v8750;

    // 0x140afd059: sub r14, rax
    r14 = v10479;

    // 0x140afd069: mov r12, qword ptr [rbp - 0x78]
    r12 = v8721;

    // 0x140afd071: sub r10, rax
    r10 = v10463;

    // 0x140afd074: add rax, rdx
    rax = v10501;

    // 0x140afd07b: sub r10, rdx
    r10 = v10505;

    // 0x140afd0a0: mov r11, qword ptr [rbp - 0x70]
    r11 = v9446;

    // 0x140afd0a4: mov r14, r11
    r14 = v10564;

    // 0x140afd0b4: add rdx, rsi
    rdx = v10575;

    // 0x140afd0b7: imul rdx, rdi
    rdx = v10577;

    // 0x140afd0bb: mov rdi, qword ptr [rbp - 0x68]
    rdi = v9620;

    // 0x140afd0bf: or r14, rdi
    r14 = v10568;

    // 0x140afd0c2: mov rcx, r9
    rcx = v10435;

    // 0x140afd0cd: mov r9, r8
    r9 = v10451;

    // 0x140afd0d0: sub r9, rcx
    r9 = v10615;

    // 0x140afd0d3: mov r8, qword ptr [rbp - 0x38]
    r8 = v9819;

    // 0x140afd0df: mov rax, rbx
    rax = v10453;

    // 0x140afd0e2: sub rax, rcx
    rax = v10642;

    // 0x140afd0e5: sub rax, r9
    rax = v10644;

    // 0x140afd0e8: imul rax, r11
    rax = v10652;

    // 0x140afd0f0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v10341;

    // 0x140afd0f8: sub rbx, rcx
    rbx = v10677;

    // 0x140afd0fb: sub rbx, r9
    rbx = v10685;

    // 0x140afd101: mov rcx, rdi
    rcx = v10589;

    // 0x140afd116: sub rdi, qword ptr [rbp - 0x50]
    rdi = v10726;

    // 0x140afd11a: imul rdi, r11
    rdi = v10728;

    // 0x140afd11e: mov rax, r11
    rax = v10564;

    // 0x140afd14c: mov rbx, r12
    rbx = v10499;

    // 0x140afd14f: sub rsi, r11
    rsi = v10769;

    // 0x140afd15f: imul r11, r8
    r11 = v10808;

    // 0x140afd169: imul r9, rax
    r9 = v10828;

    // 0x140afd181: or rcx, rax
    rcx = v10740;

    // 0x140afd184: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9862;

    // 0x140afd18b: mov rax, r15
    rax = v10869;

    // 0x140afd192: mov r12, qword ptr [rbp - 0x88]
    r12 = v9843;

    // 0x140afd199: add r12, rax
    r12 = v10877;

    // 0x140afd19c: sub r13, rax
    r13 = v9881;

    // 0x140afd19f: sub r15, rax
    r15 = v10869;

    // 0x140afd1a2: mov rax, r15
    rax = v10895;

    // 0x140afd1a5: imul r13, r8
    r13 = v10887;

    // 0x140afd1a9: add r12, r13
    r12 = t10;

    // 0x140afd1ac: sub rax, r13
    rax = t11;

    // 0x140afd1af: imul rax, rcx
    rax = v10917;

    // 0x140afd1b3: add rax, r12
    rax = t12;

    // 0x140afd1b6: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x140afd1bd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9730;

    // 0x140afd1cd: or r14, rbx
    r14 = v10963;

    // 0x140afd1e1: mov rax, qword ptr [rbp - 0xe8]
    rax = v2948;

    // 0x140afd1e8: imul rax, r14
    rax = v10987;

    // 0x140afd1ec: add rax, r13
    rax = t13;

    // 0x140afd1f4: mov rax, r14
    rax = v10970;

    // 0x140afd1f7: mov r8, qword ptr [rbp - 0x10]
    r8 = v8375;

    // 0x140afd1fb: or rax, r8
    rax = v11012;

    // 0x140afd208: imul rcx, rax
    rcx = v11023;

    // 0x140afd219: imul r15, qword ptr [rbp - 0xa8]
    r15 = v2818;

    // 0x140afd230: imul rcx, rax
    rcx = v11054;

    // 0x140afd241: imul r15, qword ptr [rbp - 0x110]
    r15 = v2831;

    // 0x140afd258: imul rcx, rax
    rcx = v11085;

    // 0x140afd269: imul rax, qword ptr [rbp - 0xf8]
    rax = v2999;

    // 0x140afd28f: add rax, qword ptr [rbp - 0x20]
    rax = v11122;

    // 0x140afd293: add rax, qword ptr [rbp - 0x28]
    rax = v11130;

    // 0x140afd29b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10711;

    // 0x140afd29f: add rcx, rax
    rcx = v11146;

    // 0x140afd2aa: imul r14, qword ptr [rbp - 0x100]
    r14 = v2967;

    // 0x140afd2b2: add r14, r13
    r14 = t14;

    // 0x140afd2bd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2792;

    // 0x140afd2c4: mov rax, qword ptr [rbp - 0x50]
    rax = v10513;

    // 0x140afd2c8: add rax, rcx
    rax = v11198;

    // 0x140afd2ce: mov rdi, rax
    rdi = v11210;

    // 0x140afd2de: add rax, r10
    rax = v11222;

    // 0x140afd2e9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8199;

    // 0x140afd300: add rax, qword ptr [rbp - 0x90]
    rax = v11261;

    // 0x140afd30f: mov rax, r8
    rax = v11014;

    // 0x140afd320: add rax, qword ptr [rbp - 0x108]
    rax = v2986;

    // 0x140afd32a: add rdx, qword ptr [rbp - 8]
    rdx = v11304;

    // 0x140afd334: add rdx, rsi
    rdx = v11328;

    // 0x140afd34f: pop rbp
    rbp = v2057;

    // 0x141bbc4ed: mov rbp, rsp
    rbp = v11375;

    // 0x141bbc4f7: mov rax, qword ptr [r12]
    rax = v10939;

    // 0x141bbc502: mov rax, qword ptr [r12 + 8]
    rax = v10929;

    // 0x141bbc50b: mov rax, qword ptr [r12 + 0x30]
    rax = v10993;

    // 0x141bbc514: mov rax, qword ptr [r12 + 0x48]
    rax = v11039;

    // 0x141bbc51d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141bbc529: mov r9, qword ptr [r12 + 0x198]
    r9 = v11230;

    // 0x141bbc559: mov rax, rdi
    rax = v11449;

    // 0x141bbc562: mov r8, rax
    r8 = v11496;

    // 0x141bbc572: imul rcx, r14
    rcx = v11516;

    // 0x141bbc580: mov rax, r9
    rax = v11462;

    // 0x141bbc595: mov rdx, rax
    rdx = v11530;

    // 0x141bbc5a4: imul r9, qword ptr [r12 + 0x150]
    r9 = t15;

    // 0x141bbc5ad: mov rax, qword ptr [r12 + 0x50]
    rax = v11070;

    // 0x141bbc5b9: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141bbc5c5: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141bbc5d4: mov rax, qword ptr [r12 + 0xe8]
    rax = v11101;

    // 0x141bbc5e3: mov rax, qword ptr [r12 + 0xf0]
    rax = v11156;

    // 0x141bbc5f2: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141bbc601: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141bbc60d: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141bbc615: mov rax, qword ptr [r12 + 0x170]
    rax = v11179;

    // 0x141bbc658: mov rdx, r8
    rdx = v11512;

    // 0x141bbc66c: imul r10, r14
    r10 = v11715;

    // 0x141bbc67e: mov rbx, rax
    rbx = v11767;

    // 0x141bbc681: xor rbx, r11
    rbx = v11769;

    // 0x141bbc688: mov rcx, rbx
    rcx = v11780;

    // 0x141bbc68f: mov r10, rbx
    r10 = v11780;

    // 0x141bbc6aa: mov r12, rax
    r12 = v11767;

    // 0x141bbc6ad: xor r12, r15
    r12 = v11809;

    // 0x141bbc6b4: mov rcx, r12
    rcx = v11831;

    // 0x141bbc6bb: mov r13, r12
    r13 = v11831;

    // 0x141bbc6ed: mov r15, rax
    r15 = v11767;

    // 0x141bbc6f0: xor r15, rbx
    r15 = v11898;

    // 0x141bbc6f7: mov rcx, r15
    rcx = v11909;

    // 0x141bbc6fe: mov r12, r15
    r12 = v11909;

    // 0x141bbc729: mov r12, rax
    r12 = v11767;

    // 0x141bbc72c: xor r12, r15
    r12 = v11965;

    // 0x141bbc733: mov rcx, r12
    rcx = v11976;

    // 0x141bbc73a: mov r13, r12
    r13 = v11976;

    // 0x141bbc75f: imul r8, r14
    r8 = v11755;

    // 0x141bbc763: mov rcx, rbx
    rcx = v11958;

    // 0x141bbc766: or rcx, r11
    rcx = v11891;

    // 0x141bbc769: or rcx, r10
    rcx = v12025;

    // 0x141bbc77b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11551;

    // 0x141bbc792: or r10, r11
    r10 = v11891;

    // 0x141bbc795: or r10, rbx
    r10 = v11958;

    // 0x141bbc798: imul r8, r14
    r8 = v12088;

    // 0x141bbc7a1: mov r12d, r9d
    r12 = t16;

    // 0x141bbc7a4: and r12d, edx
    r12 = t17;

    // 0x141bbc7a7: mov r11, rax
    r11 = v11767;

    // 0x141bbc7aa: add eax, r9d
    rax = t18;

    // 0x141bbc7ad: and eax, edx
    rax = t19;

    // 0x141bbc7af: mov rcx, r11
    rcx = v12127;

    // 0x141bbc7b2: mov rbx, r11
    rbx = v12127;

    // 0x141bbc7c0: mov r13, r9
    r13 = v11568;

    // 0x141bbc7c3: shr r13, 0x1a
    r13 = t20;

    // 0x141bbc7c7: mov r15d, r13d
    r15 = t21;

    // 0x141bbc7ca: and r15d, edx
    r15 = t22;

    // 0x141bbc7da: add r13d, ecx
    r13 = t23;

    // 0x141bbc7dd: mov r12d, r13d
    r12 = t23;

    // 0x141bbc7e0: shl r13, 0x1a
    r13 = t24;

    // 0x141bbc7e4: or rax, r13
    rax = t25;

    // 0x141bbc7e7: mov r13, rbx
    r13 = v12148;

    // 0x141bbc7ee: shr r9, 0x34
    r9 = t26;

    // 0x141bbc7f2: add r9d, r13d
    r9 = t27;

    // 0x141bbc7f5: and r12d, edx
    r12 = t28;

    // 0x141bbc815: add r15d, r9d
    r15 = t27;

    // 0x141bbc818: shl r15, 0x34
    r15 = t29;

    // 0x141bbc826: and rax, rcx
    rax = t30;

    // 0x141bbc829: or rax, r15
    rax = t31;

    // 0x141bbc836: mov r15, rax
    r15 = v12342;

    // 0x141bbc839: xor r15, r11
    r15 = t32;

    // 0x141bbc83c: imul r15, r11
    r15 = t33;

    // 0x141bbc840: mov rcx, r15
    rcx = v12360;

    // 0x141bbc843: shr rcx, 0x3c
    rcx = t34;

    // 0x141bbc847: mov r9, r15
    r9 = v12360;

    // 0x141bbc84a: shr r9, 0x20
    r9 = t35;

    // 0x141bbc84e: shr r9, cl
    r9 = t36;

    // 0x141bbc85b: mov rbx, rax
    rbx = v12342;

    // 0x141bbc85e: xor rbx, r12
    rbx = t37;

    // 0x141bbc861: imul rbx, r12
    rbx = t38;

    // 0x141bbc865: mov rcx, rbx
    rcx = v12400;

    // 0x141bbc868: shr rcx, 0x3c
    rcx = t39;

    // 0x141bbc86c: mov r13, rbx
    r13 = v12400;

    // 0x141bbc86f: shr r13, 0x20
    r13 = t40;

    // 0x141bbc873: shr r13, cl
    r13 = t41;

    // 0x141bbc876: xor r9, r15
    r9 = t42;

    // 0x141bbc879: imul r9, r11
    r9 = t43;

    // 0x141bbc87d: xor r13, rbx
    r13 = t44;

    // 0x141bbc880: imul r13, r12
    r13 = t45;

    // 0x141bbc884: xor r13, r9
    r13 = t46;

    // 0x141bbc891: xor r11, r13
    r11 = t47;

    // 0x141bbc89e: mov r15, rax
    r15 = v12342;

    // 0x141bbc8a1: xor r15, rbx
    r15 = t48;

    // 0x141bbc8a4: imul r15, rbx
    r15 = t49;

    // 0x141bbc8a8: mov rcx, r15
    rcx = v12478;

    // 0x141bbc8ab: shr rcx, 0x3c
    rcx = t50;

    // 0x141bbc8af: mov r12, r15
    r12 = v12478;

    // 0x141bbc8b2: shr r12, 0x20
    r12 = t51;

    // 0x141bbc8b6: shr r12, cl
    r12 = t52;

    // 0x141bbc8b9: xor r12, r15
    r12 = t53;

    // 0x141bbc8bc: imul r12, rbx
    r12 = t54;

    // 0x141bbc8c0: xor r12, r9
    r12 = t55;

    // 0x141bbc8cd: xor rbx, r12
    rbx = t56;

    // 0x141bbc8d0: or rbx, r11
    rbx = t57;

    // 0x141bbc8dd: xor rax, r11
    rax = t58;

    // 0x141bbc8e0: imul rax, r11
    rax = t59;

    // 0x141bbc8e4: mov rcx, rax
    rcx = v12550;

    // 0x141bbc8e7: shr rcx, 0x3c
    rcx = t60;

    // 0x141bbc8eb: mov r15, rax
    r15 = v12550;

    // 0x141bbc8ee: shr r15, 0x20
    r15 = t61;

    // 0x141bbc8f2: shr r15, cl
    r15 = t62;

    // 0x141bbc8f5: xor r15, rax
    r15 = t63;

    // 0x141bbc8f8: imul r15, r11
    r15 = t64;

    // 0x141bbc8fc: xor r15, r9
    r15 = t65;

    // 0x141bbc909: xor rax, r15
    rax = t66;

    // 0x141bbc90c: or rax, rbx
    rax = t67;

    // 0x141bbc90f: setne cl
    rcx = t68;

    // 0x141bbc916: mov ebx, ecx
    rbx = t69;

    // 0x141bbc918: sbb bl, 0xff
    rbx = t70;

    // 0x141bbc91b: or rax, r10
    rax = v12606;

    // 0x141bbc91e: setne al
    rax = t71;

    // 0x141bbc921: mov r9d, ebx
    r9 = t72;

    // 0x141bbc924: sub r9b, al
    r9 = t73;

    // 0x141bbc929: seta al
    rax = t74;

    // 0x141bbc92c: and r9b, 7
    r9 = t75;

    // 0x141bbc933: mov ecx, eax
    rcx = t76;

    // 0x141bbc935: sbb cl, 0
    rcx = t77;

    // 0x141bbc938: lea edx, [rcx*8]
    rdx = t78;

    // 0x141bbc93f: or dl, r9b
    rdx = t79;

    // 0x141bbc944: seta bl
    rbx = t80;

    // 0x141bbc954: mov r14, rsi
    r14 = v12069;

    // 0x141bbc957: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11512;

    // 0x141bbc968: mov r15, rdi
    r15 = v11663;

    // 0x141bbc96b: xor r15, r11
    r15 = t81;

    // 0x141bbc96e: imul r15, r11
    r15 = t82;

    // 0x141bbc972: mov rcx, r15
    rcx = v12742;

    // 0x141bbc975: shr rcx, 0x3c
    rcx = t83;

    // 0x141bbc979: mov r10, r15
    r10 = v12742;

    // 0x141bbc97c: shr r10, 0x20
    r10 = t84;

    // 0x141bbc980: shr r10, cl
    r10 = t85;

    // 0x141bbc990: xor r10, r15
    r10 = t86;

    // 0x141bbc993: imul r10, r11
    r10 = t87;

    // 0x141bbc9a1: mov r11, rdi
    r11 = v11663;

    // 0x141bbc9a4: xor r11, rax
    r11 = t88;

    // 0x141bbc9a7: imul r11, rax
    r11 = t89;

    // 0x141bbc9ab: mov rcx, r11
    rcx = v12803;

    // 0x141bbc9ae: shr rcx, 0x3c
    rcx = t90;

    // 0x141bbc9b2: mov r15, r11
    r15 = v12803;

    // 0x141bbc9b5: shr r15, 0x20
    r15 = t91;

    // 0x141bbc9b9: shr r15, cl
    r15 = t92;

    // 0x141bbc9bc: xor r15, r11
    r15 = t93;

    // 0x141bbc9bf: imul r15, rax
    r15 = t94;

    // 0x141bbc9c3: xor r15, r10
    r15 = t95;

    // 0x141bbc9d0: mov r12, rdi
    r12 = v11663;

    // 0x141bbc9d3: xor r12, rax
    r12 = t96;

    // 0x141bbc9d6: imul r12, rax
    r12 = t97;

    // 0x141bbc9da: mov rcx, r12
    rcx = v12861;

    // 0x141bbc9dd: shr rcx, 0x3c
    rcx = t98;

    // 0x141bbc9e1: mov r11, r12
    r11 = v12861;

    // 0x141bbc9e4: shr r11, 0x20
    r11 = t99;

    // 0x141bbc9e8: shr r11, cl
    r11 = t100;

    // 0x141bbc9f5: xor r13, r15
    r13 = t101;

    // 0x141bbc9f8: xor r11, r12
    r11 = t102;

    // 0x141bbc9fb: imul r11, rax
    r11 = t103;

    // 0x141bbc9ff: xor r11, r10
    r11 = t104;

    // 0x141bbca0c: xor rdi, rax
    rdi = t105;

    // 0x141bbca0f: imul rdi, rax
    rdi = t106;

    // 0x141bbca13: mov rcx, rdi
    rcx = v12926;

    // 0x141bbca16: shr rcx, 0x3c
    rcx = t107;

    // 0x141bbca1a: mov r15, rdi
    r15 = v12926;

    // 0x141bbca1d: shr r15, 0x20
    r15 = t108;

    // 0x141bbca21: shr r15, cl
    r15 = t109;

    // 0x141bbca2e: xor rcx, r11
    rcx = t110;

    // 0x141bbca31: or rcx, r13
    rcx = t111;

    // 0x141bbca34: xor r15, rdi
    r15 = t112;

    // 0x141bbca37: imul r15, rax
    r15 = t113;

    // 0x141bbca3b: xor r15, r10
    r15 = t114;

    // 0x141bbca48: xor rax, r15
    rax = t115;

    // 0x141bbca4b: and dl, 0x3f
    rdx = t116;

    // 0x141bbca4e: shl bl, 6
    rbx = t117;

    // 0x141bbca51: sub dl, bl
    rdx = t118;

    // 0x141bbca59: mov r12, qword ptr [rbp - 0x20]
    r12 = v11481;

    // 0x141bbca5d: imul r9, r12
    r9 = v12773;

    // 0x141bbca61: or rax, rcx
    rax = t119;

    // 0x141bbca8e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11585;

    // 0x141bbca92: mov r10, rdx
    r10 = v13069;

    // 0x141bbca95: xor r10, r9
    r10 = t120;

    // 0x141bbca98: imul r10, r9
    r10 = t121;

    // 0x141bbca9c: mov rcx, r10
    rcx = v13080;

    // 0x141bbca9f: shr rcx, 0x3c
    rcx = t122;

    // 0x141bbcaa3: mov r8, r10
    r8 = v13080;

    // 0x141bbcaa6: shr r8, 0x20
    r8 = t123;

    // 0x141bbcaaa: shr r8, cl
    r8 = t124;

    // 0x141bbcaba: xor r8, r10
    r8 = t125;

    // 0x141bbcabd: imul r8, r9
    r8 = t126;

    // 0x141bbcacb: mov r9, rdx
    r9 = v13069;

    // 0x141bbcace: xor r9, rax
    r9 = t127;

    // 0x141bbcad1: imul r9, rax
    r9 = t128;

    // 0x141bbcad5: mov rcx, r9
    rcx = v13141;

    // 0x141bbcad8: shr rcx, 0x3c
    rcx = t129;

    // 0x141bbcadc: mov r10, r9
    r10 = v13141;

    // 0x141bbcadf: shr r10, 0x20
    r10 = t130;

    // 0x141bbcae3: shr r10, cl
    r10 = t131;

    // 0x141bbcae6: xor r10, r9
    r10 = t132;

    // 0x141bbcae9: imul r10, rax
    r10 = t133;

    // 0x141bbcaed: xor r10, r8
    r10 = t134;

    // 0x141bbcafa: mov r11, rdx
    r11 = v13069;

    // 0x141bbcafd: xor r11, rax
    r11 = t135;

    // 0x141bbcb00: imul r11, rax
    r11 = t136;

    // 0x141bbcb04: mov rcx, r11
    rcx = v13199;

    // 0x141bbcb07: shr rcx, 0x3c
    rcx = t137;

    // 0x141bbcb0b: mov r9, r11
    r9 = v13199;

    // 0x141bbcb0e: shr r9, 0x20
    r9 = t138;

    // 0x141bbcb12: shr r9, cl
    r9 = t139;

    // 0x141bbcb1f: xor rbx, r10
    rbx = t140;

    // 0x141bbcb22: xor r9, r11
    r9 = t141;

    // 0x141bbcb25: imul r9, rax
    r9 = t142;

    // 0x141bbcb29: xor r9, r8
    r9 = t143;

    // 0x141bbcb36: xor rdx, rax
    rdx = t144;

    // 0x141bbcb39: imul rdx, rax
    rdx = t145;

    // 0x141bbcb3d: mov rcx, rdx
    rcx = v13264;

    // 0x141bbcb40: shr rcx, 0x3c
    rcx = t146;

    // 0x141bbcb44: mov r10, rdx
    r10 = v13264;

    // 0x141bbcb47: shr r10, 0x20
    r10 = t147;

    // 0x141bbcb4b: shr r10, cl
    r10 = t148;

    // 0x141bbcb58: xor rcx, r9
    rcx = t149;

    // 0x141bbcb5b: or rcx, rbx
    rcx = t150;

    // 0x141bbcb5e: xor r10, rdx
    r10 = t151;

    // 0x141bbcb61: imul r10, rax
    r10 = t152;

    // 0x141bbcb65: xor r10, r8
    r10 = t153;

    // 0x141bbcb72: xor rax, r10
    rax = t154;

    // 0x141bbcb75: mov rsi, r12
    rsi = v13027;

    // 0x141bbcb78: imul rdi, r12
    rdi = v13111;

    // 0x141bbcb7c: or rax, rcx
    rax = t155;

    // 0x141bbcb8e: mov r10, r14
    r10 = v12719;

    // 0x141bbcb94: mov rax, qword ptr [rbp - 0x98]
    rax = v11624;

    // 0x141bbcbac: mov rcx, r12
    rcx = v13384;

    // 0x141bbcbaf: mov r9, qword ptr [rbp - 8]
    r9 = v11449;

    // 0x141bbcbf5: mov r11, r13
    r11 = v13040;

    // 0x141bbcbfe: sub rdi, rcx
    rdi = v13485;

    // 0x141bbcc01: add rcx, r8
    rcx = v13357;

    // 0x141bbcc04: imul rdi, rdx
    rdi = v13493;

    // 0x141bbcc2e: imul r8, rsi
    r8 = v13540;

    // 0x141bbcc6b: mov rbx, rdx
    rbx = v13578;

    // 0x141bbcc6e: xor rbx, r8
    rbx = v13607;

    // 0x141bbcc75: mov rcx, rbx
    rcx = v13618;

    // 0x141bbcc7c: mov r9, rbx
    r9 = v13618;

    // 0x141bbcc90: mov r15, rdx
    r15 = v13578;

    // 0x141bbcc93: xor r15, r14
    r15 = v13647;

    // 0x141bbcc9a: mov rcx, r15
    rcx = v13658;

    // 0x141bbcca1: mov rdi, r15
    rdi = v13658;

    // 0x141bbccd7: mov rbx, rdx
    rbx = v13578;

    // 0x141bbccda: xor rbx, r9
    rbx = v13725;

    // 0x141bbcce1: mov rcx, rbx
    rcx = v13747;

    // 0x141bbcce8: mov r14, rbx
    r14 = v13747;

    // 0x141bbccef: shr r14, cl
    r14 = v13762;

    // 0x141bbcd13: xor rdx, rbx
    rdx = v13803;

    // 0x141bbcd1a: mov rcx, rdx
    rcx = v13812;

    // 0x141bbcd21: mov r15, rdx
    r15 = v13812;

    // 0x141bbcd2b: or r9, r8
    r9 = v13718;

    // 0x141bbcd45: imul rax, rsi
    rax = v13599;

    // 0x141bbcd49: or rcx, r9
    rcx = v13841;

    // 0x141bbcd5e: mov r14, qword ptr [rbp - 0xd0]
    r14 = v11598;

    // 0x141bbcd68: mov rax, r12
    rax = v13901;

    // 0x141bbcd7b: mov r15, qword ptr [rbp - 0x90]
    r15 = v13366;

    // 0x141bbcd86: add rax, rcx
    rax = v13892;

    // 0x141bbcd8c: mov rcx, r13
    rcx = v13943;

    // 0x141bbcd95: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13462;

    // 0x141bbcd99: imul rcx, rdx
    rcx = v13961;

    // 0x141bbcdeb: imul r9, rdi
    r9 = v14051;

    // 0x141bbce1b: imul rbx, rsi
    rbx = v14098;

    // 0x141bbce55: add r12, rax
    r12 = v14159;

    // 0x141bbce5e: imul r13, rdx
    r13 = v14204;

    // 0x141bbce82: imul rcx, rdi
    rcx = v14243;

    // 0x141bbceb2: imul r8, rsi
    r8 = v14290;

    // 0x141bbceb6: mov r9, rsi
    r9 = v13336;

    // 0x141bbced0: mov r12, qword ptr [rbp - 0x30]
    r12 = v13390;

    // 0x141bbcee8: add r12, rax
    r12 = v14349;

    // 0x141bbcef1: imul r11, rdx
    r11 = v14396;

    // 0x141bbcef5: mov r13, rdx
    r13 = v13969;

    // 0x141bbcf18: imul rcx, rdi
    rcx = v14437;

    // 0x141bbcf49: imul rsi, r9
    rsi = v14484;

    // 0x141bbcf6e: mov rdx, r10
    rdx = v13355;

    // 0x141bbcf81: imul r8, rdi
    r8 = v14569;

    // 0x141bbcfb8: mov r11, rcx
    r11 = v14634;

    // 0x141bbcfbb: imul rsi, r9
    rsi = v14608;

    // 0x141bbcfc9: mov r10, qword ptr [rbp - 0x10]
    r10 = v11410;

    // 0x141bbcfcd: mov r9, r10
    r9 = v14650;

    // 0x141bbcfd0: xor r9, r8
    r9 = t156;

    // 0x141bbcfd3: imul r9, r8
    r9 = t157;

    // 0x141bbcfd7: mov rcx, r9
    rcx = v14661;

    // 0x141bbcfda: shr rcx, 0x3c
    rcx = t158;

    // 0x141bbcfde: mov rax, r9
    rax = v14661;

    // 0x141bbcfe1: shr rax, 0x20
    rax = t159;

    // 0x141bbcfe5: shr rax, cl
    rax = t160;

    // 0x141bbcff2: xor rax, r9
    rax = t161;

    // 0x141bbcff5: imul rax, r8
    rax = t162;

    // 0x141bbd003: mov r8, r10
    r8 = v14650;

    // 0x141bbd006: mov r11, r10
    r11 = v14650;

    // 0x141bbd009: xor r8, rsi
    r8 = t163;

    // 0x141bbd00c: imul r8, rsi
    r8 = t164;

    // 0x141bbd010: mov rcx, r8
    rcx = v14733;

    // 0x141bbd013: shr rcx, 0x3c
    rcx = t165;

    // 0x141bbd017: mov r9, r8
    r9 = v14733;

    // 0x141bbd01a: shr r9, 0x20
    r9 = t166;

    // 0x141bbd01e: shr r9, cl
    r9 = t167;

    // 0x141bbd021: xor r9, r8
    r9 = t168;

    // 0x141bbd024: mov rbx, r9
    rbx = v14762;

    // 0x141bbd031: xor r10, r9
    r10 = t169;

    // 0x141bbd034: imul r10, r9
    r10 = t170;

    // 0x141bbd038: mov rcx, r10
    rcx = v14780;

    // 0x141bbd03b: shr rcx, 0x3c
    rcx = t171;

    // 0x141bbd03f: mov r8, r10
    r8 = v14780;

    // 0x141bbd042: shr r8, 0x20
    r8 = t172;

    // 0x141bbd046: shr r8, cl
    r8 = t173;

    // 0x141bbd049: imul rbx, rsi
    rbx = t174;

    // 0x141bbd04d: xor r8, r10
    r8 = t175;

    // 0x141bbd050: imul r8, r9
    r8 = t176;

    // 0x141bbd054: xor r8, rax
    r8 = t177;

    // 0x141bbd061: mov r9, r11
    r9 = v14724;

    // 0x141bbd064: xor r9, rsi
    r9 = t178;

    // 0x141bbd067: imul r9, rsi
    r9 = t179;

    // 0x141bbd06b: mov rcx, r9
    rcx = v14842;

    // 0x141bbd06e: shr rcx, 0x3c
    rcx = t180;

    // 0x141bbd072: mov r10, r9
    r10 = v14842;

    // 0x141bbd075: shr r10, 0x20
    r10 = t181;

    // 0x141bbd079: shr r10, cl
    r10 = t182;

    // 0x141bbd086: xor rcx, r8
    rcx = t183;

    // 0x141bbd089: mov r14, rcx
    r14 = v14873;

    // 0x141bbd090: xor r10, r9
    r10 = t184;

    // 0x141bbd093: imul r10, rsi
    r10 = t185;

    // 0x141bbd097: xor r10, rax
    r10 = t186;

    // 0x141bbd0a4: xor rcx, r10
    rcx = t187;

    // 0x141bbd0a7: mov r10, rcx
    r10 = v14913;

    // 0x141bbd0b8: mov r8, r11
    r8 = v14724;

    // 0x141bbd0bb: xor r8, rsi
    r8 = t188;

    // 0x141bbd0be: imul r8, rsi
    r8 = t189;

    // 0x141bbd0c2: mov rcx, r8
    rcx = v14944;

    // 0x141bbd0c5: shr rcx, 0x3c
    rcx = t190;

    // 0x141bbd0c9: mov r9, r8
    r9 = v14944;

    // 0x141bbd0cc: shr r9, 0x20
    r9 = t191;

    // 0x141bbd0d0: shr r9, cl
    r9 = t192;

    // 0x141bbd0d3: xor r9, r8
    r9 = t193;

    // 0x141bbd0d6: imul r9, rsi
    r9 = t194;

    // 0x141bbd0da: xor rbx, rax
    rbx = t195;

    // 0x141bbd0e4: xor r9, rax
    r9 = t196;

    // 0x141bbd0f1: xor rax, r9
    rax = t197;

    // 0x141bbd0f4: mov r8, rax
    r8 = v15011;

    // 0x141bbd125: mov r12, r15
    r12 = v13929;

    // 0x141bbd136: add rsi, r12
    rsi = v15066;

    // 0x141bbd139: mov rax, rdx
    rax = v14557;

    // 0x141bbd146: mov r15, rdx
    r15 = v14557;

    // 0x141bbd150: imul rsi, rcx
    rsi = v15068;

    // 0x141bbd164: add rax, rbx
    rax = t198;

    // 0x141bbd167: mov rcx, r10
    rcx = v14920;

    // 0x141bbd16a: or rcx, r14
    rcx = t199;

    // 0x141bbd16f: or rcx, r8
    rcx = t200;

    // 0x141bbd172: sete dl
    rdx = t201;

    // 0x141bbd17f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v14144;

    // 0x141bbd183: mov r9, rbx
    r9 = v15170;

    // 0x141bbd186: xor r9, r8
    r9 = v15168;

    // 0x141bbd18d: mov rcx, r9
    rcx = v15181;

    // 0x141bbd194: mov r10, r9
    r10 = v15181;

    // 0x141bbd19e: and edx, r13d
    rdx = t202;

    // 0x141bbd1a1: mov r11, rdx
    r11 = v15211;

    // 0x141bbd1bc: mov r9, rbx
    r9 = v15170;

    // 0x141bbd1bf: xor r9, rdx
    r9 = v15242;

    // 0x141bbd1c6: mov rcx, r9
    rcx = v15253;

    // 0x141bbd1cd: mov r8, r9
    r8 = v15253;

    // 0x141bbd1f8: mov r10, rbx
    r10 = v15170;

    // 0x141bbd1fb: mov r14, rbx
    r14 = v15170;

    // 0x141bbd1fe: xor r10, rdx
    r10 = v15309;

    // 0x141bbd205: mov rcx, r10
    rcx = v15322;

    // 0x141bbd20c: mov rbx, r10
    rbx = v15322;

    // 0x141bbd22d: imul rax, r11
    rax = t203;

    // 0x141bbd237: sub r12, rax
    r12 = t204;

    // 0x141bbd244: add rdx, r12
    rdx = t205;

    // 0x141bbd251: imul rdx, rcx
    rdx = v15401;

    // 0x141bbd26f: mov r9, r14
    r9 = v15313;

    // 0x141bbd272: xor r9, rdi
    r9 = v15453;

    // 0x141bbd279: mov rcx, r9
    rcx = v15464;

    // 0x141bbd280: mov r10, r9
    r10 = v15464;

    // 0x141bbd2ad: mov r11, rcx
    r11 = v15538;

    // 0x141bbd2ba: mov r9, r14
    r9 = v15313;

    // 0x141bbd2bd: xor r9, rdi
    r9 = v15542;

    // 0x141bbd2c4: mov rcx, r9
    rcx = v15553;

    // 0x141bbd2cb: mov r10, r9
    r10 = v15553;

    // 0x141bbd2ec: mov rcx, r12
    rcx = v15391;

    // 0x141bbd2ef: sub rcx, rdx
    rcx = t206;

    // 0x141bbd2fc: add rdi, rcx
    rdi = t207;

    // 0x141bbd2ff: add rdi, r10
    rdi = t208;

    // 0x141bbd306: mov r10, r12
    r10 = v15391;

    // 0x141bbd309: sub r10, rdx
    r10 = t209;

    // 0x141bbd30c: sub r10, rdi
    r10 = v15654;

    // 0x141bbd32b: mov r15, r9
    r15 = v15672;

    // 0x141bbd32e: xor r15, r14
    r15 = v15676;

    // 0x141bbd335: mov rcx, r15
    rcx = v15687;

    // 0x141bbd33c: mov rbx, r15
    rbx = v15687;

    // 0x141bbd350: add r8, r10
    r8 = t210;

    // 0x141bbd364: mov r15, r9
    r15 = v15672;

    // 0x141bbd367: xor r15, r14
    r15 = v15737;

    // 0x141bbd36e: mov rcx, r15
    rcx = v15748;

    // 0x141bbd375: mov r10, r15
    r10 = v15748;

    // 0x141bbd3a0: mov r14, r9
    r14 = v15672;

    // 0x141bbd3a3: xor r14, rbx
    r14 = v15804;

    // 0x141bbd3aa: mov rcx, r14
    rcx = v15815;

    // 0x141bbd3b1: mov r13, r14
    r13 = v15815;

    // 0x141bbd3d2: mov r11, qword ptr [rbp - 0x38]
    r11 = v11551;

    // 0x141bbd3d9: mov r11, qword ptr [rbp - 0x20]
    r11 = v11481;

    // 0x141bbd3e7: imul r8, rbx
    r8 = v15718;

    // 0x141bbd3fe: mov r15, r9
    r15 = v15672;

    // 0x141bbd401: xor r15, r14
    r15 = v15917;

    // 0x141bbd408: mov rcx, r15
    rcx = v15928;

    // 0x141bbd40f: mov r13, r15
    r13 = v15928;

    // 0x141bbd44a: xor r9, rbx
    r9 = v15998;

    // 0x141bbd451: mov rcx, r9
    rcx = v16007;

    // 0x141bbd458: mov r11, r9
    r11 = v16007;

    // 0x141bbd473: add r12, r11
    r12 = t211;

    // 0x141bbd476: sub r12, rdx
    r12 = t212;

    // 0x141bbd479: sub r12, r8
    r12 = t213;

    // 0x141bbd47c: sub r12, rdi
    r12 = v16081;

    // 0x141bbd489: add r9, r12
    r9 = t214;

    // 0x141bbd48c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v15043;

    // 0x141bbd493: add rcx, qword ptr [rbp - 0xe0]
    rcx = v11397;

    // 0x141bbd49d: add rcx, rax
    rcx = t215;

    // 0x141bbd4a0: add rcx, rdx
    rcx = t216;

    // 0x141bbd4a3: add rcx, rdi
    rcx = v16133;

    // 0x141bbd4a6: add rcx, r8
    rcx = t217;

    // 0x141bbd4a9: mov rsi, rcx
    rsi = v16149;

    // 0x141bbd4b0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11551;

    // 0x141bbd4bc: mov r15, qword ptr [rbp - 0x80]
    r15 = v14144;

    // 0x141bbd4c0: mov rax, r15
    rax = v16182;

    // 0x141bbd4d0: add rsi, rcx
    rsi = t218;

    // 0x141bbd4d3: add rsi, r9
    rsi = v16195;

    // 0x141bbd4dd: mov r8, qword ptr [rbp - 0x10]
    r8 = v11410;

    // 0x141bbd4e1: sub r8, rax
    r8 = v16222;

    // 0x141bbd4e4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15095;

    // 0x141bbd4e8: or rcx, qword ptr [rbp - 0xc8]
    rcx = t219;

    // 0x141bbd4f3: mov r9, qword ptr [rbp - 0x90]
    r9 = v13366;

    // 0x141bbd4fa: or rcx, r9
    rcx = v16234;

    // 0x141bbd501: mov rsi, r8
    rsi = v16224;

    // 0x141bbd504: imul rsi, rcx
    rsi = t220;

    // 0x141bbd50a: mov rdi, rdx
    rdi = v16163;

    // 0x141bbd513: mov rdx, r15
    rdx = v16182;

    // 0x141bbd516: mov r10, r15
    r10 = v16182;

    // 0x141bbd51c: add rax, rsi
    rax = v16274;

    // 0x141bbd51f: sub rdx, rax
    rdx = t221;

    // 0x141bbd522: mov r15, qword ptr [rbp - 0xb8]
    r15 = v15409;

    // 0x141bbd529: imul rdx, r15
    rdx = v16316;

    // 0x141bbd52d: add rsi, rdx
    rsi = t222;

    // 0x141bbd538: mov rdi, r10
    rdi = v16299;

    // 0x141bbd53e: sub r8, rsi
    r8 = t223;

    // 0x141bbd54f: sub rdi, rax
    rdi = t221;

    // 0x141bbd552: sub rsi, rax
    rsi = t221;

    // 0x141bbd555: add rax, rdx
    rax = t224;

    // 0x141bbd558: sub rdi, rdx
    rdi = t225;

    // 0x141bbd55b: sub rsi, rdx
    rsi = t226;

    // 0x141bbd55e: mov rcx, r8
    rcx = v16364;

    // 0x141bbd561: mov r11, qword ptr [rbp - 0xc0]
    r11 = v15584;

    // 0x141bbd56c: add rax, rcx
    rax = v16394;

    // 0x141bbd56f: sub rdi, rcx
    rdi = v16402;

    // 0x141bbd572: sub rsi, rcx
    rsi = v16410;

    // 0x141bbd575: mov r14, qword ptr [rbp - 0x28]
    r14 = v15884;

    // 0x141bbd579: imul rdi, r14
    rdi = v16434;

    // 0x141bbd57d: add rax, rdi
    rax = t227;

    // 0x141bbd580: sub rsi, rdi
    rsi = t228;

    // 0x141bbd587: add rsi, rax
    rsi = v16456;

    // 0x141bbd591: mov r8, qword ptr [rbp - 0x68]
    r8 = v11650;

    // 0x141bbd595: mov rdi, r8
    rdi = v16495;

    // 0x141bbd598: mov r10, qword ptr [rbp - 0x70]
    r10 = v11423;

    // 0x141bbd59c: sub rdi, r10
    rdi = t229;

    // 0x141bbd59f: mov rax, qword ptr [rbp - 0xe8]
    rax = v15520;

    // 0x141bbd5d0: mov rax, qword ptr [rbp - 0x100]
    rax = v15011;

    // 0x141bbd5d7: or rax, qword ptr [rbp - 0x50]
    rax = t230;

    // 0x141bbd5db: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v13992;

    // 0x141bbd5ee: or rax, qword ptr [rbp - 0x48]
    rax = t231;

    // 0x141bbd5f2: setne cl
    rcx = t232;

    // 0x141bbd5f5: or cl, r9b
    rcx = t232;

    // 0x141bbd5fb: movzx ecx, cl
    rcx = t233;

    // 0x141bbd612: imul rax, r8
    rax = t234;

    // 0x141bbd61d: imul rdi, rdx
    rdi = v16501;

    // 0x141bbd621: sub rax, r10
    rax = t235;

    // 0x141bbd624: sub rax, rdi
    rax = t236;

    // 0x141bbd62f: add rax, rdi
    rax = v16671;

    // 0x141bbd632: add rax, r10
    rax = t237;

    // 0x141bbd639: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11436;

    // 0x141bbd63d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13578;

    // 0x141bbd641: sub rcx, rdx
    rcx = v16733;

    // 0x141bbd644: mov rax, qword ptr [rbp - 0x10]
    rax = v16254;

    // 0x141bbd648: or rax, r15
    rax = t238;

    // 0x141bbd64b: or rax, r11
    rax = v16747;

    // 0x141bbd64e: imul rax, rcx
    rax = t239;

    // 0x141bbd652: add rax, rdx
    rax = v16761;

    // 0x141bbd67a: mov rdx, qword ptr [rbp - 8]
    rdx = v11449;

    // 0x141bbd682: sub rdx, rax
    rdx = t240;

    // 0x141bbd685: add rsi, rdx
    rsi = t241;

    // 0x141bbd688: imul rsi, r14
    rsi = v16808;

    // 0x141bbd68c: sub rcx, rax
    rcx = t242;

    // 0x141bbd68f: sub rcx, rsi
    rcx = t243;

    // 0x141bbd69c: add rdx, rcx
    rdx = t244;

    // 0x141bbd69f: add rsi, rax
    rsi = t245;

    // 0x141bbd6a6: add rsi, rdx
    rsi = v16846;

    // 0x141bbd6ad: mov r13, qword ptr [rbp - 0x80]
    r13 = v14144;

    // 0x141bbd6b4: mov r12, qword ptr [rbp - 0xa0]
    r12 = v11572;

    // 0x141bbd6bb: or eax, r12d
    rax = t246;

    // 0x141bbd6be: lea edx, [r12 + r13]
    rdx = t247;

    // 0x141bbd6c5: mov edi, edx
    rdi = t247;

    // 0x141bbd6cd: mov ecx, r12d
    rcx = t248;

    // 0x141bbd6d5: and ecx, esi
    rcx = t249;

    // 0x141bbd6d7: and edx, esi
    rdx = t250;

    // 0x141bbd6df: mov rax, r12
    rax = v16881;

    // 0x141bbd6e2: shr rax, 0x1a
    rax = t251;

    // 0x141bbd6e6: mov r9d, eax
    r9 = t252;

    // 0x141bbd6e9: and r9d, esi
    r9 = t253;

    // 0x141bbd6f2: mov rsi, r13
    rsi = v16877;

    // 0x141bbd6f9: lea ebx, [rsi + rax]
    rbx = t254;

    // 0x141bbd6fc: or eax, esi
    rax = t255;

    // 0x141bbd70c: seta r10b
    r10 = t256;

    // 0x141bbd710: add ebx, edi
    rbx = t254;

    // 0x141bbd712: mov r8d, ebx
    r8 = t254;

    // 0x141bbd715: and r8d, r11d
    r8 = t257;

    // 0x141bbd71a: sub ebx, r10d
    rbx = t258;

    // 0x141bbd71d: and r11d, ebx
    r11 = t259;

    // 0x141bbd720: shl rbx, 0x1a
    rbx = t260;

    // 0x141bbd724: or r15, rbx
    r15 = v17071;

    // 0x141bbd727: mov r14, r12
    r14 = v16881;

    // 0x141bbd72a: shr r14, 0x34
    r14 = t261;

    // 0x141bbd72e: mov rdx, r13
    rdx = v16877;

    // 0x141bbd737: or ebx, r14d
    rbx = t262;

    // 0x141bbd766: mov rdi, qword ptr [rbp - 0x110]
    rdi = v14328;

    // 0x141bbd775: seta cl
    rcx = t263;

    // 0x141bbd778: add eax, r10d
    rax = t264;

    // 0x141bbd77b: neg eax
    rax = t265;

    // 0x141bbd784: sete sil
    rsi = t266;

    // 0x141bbd788: and esi, r10d
    rsi = t267;

    // 0x141bbd78b: or esi, ecx
    rsi = t268;

    // 0x141bbd78d: add esi, ebx
    rsi = t269;

    // 0x141bbd78f: add edx, r14d
    rdx = t270;

    // 0x141bbd792: add edx, r9d
    rdx = t270;

    // 0x141bbd795: sub edx, esi
    rdx = t271;

    // 0x141bbd7a1: and r15, rax
    r15 = t272;

    // 0x141bbd7a4: shl rdx, 0x34
    rdx = t273;

    // 0x141bbd7a8: or r15, rdx
    r15 = t274;

    // 0x141bbd7af: mov rax, r15
    rax = v17303;

    // 0x141bbd7b2: sub rax, r12
    rax = t275;

    // 0x141bbd7b5: imul rax, qword ptr [rbp - 0x28]
    rax = v17323;

    // 0x141bbd7c4: imul rdi, r15
    rdi = t276;

    // 0x141bbd7c8: sub rdi, r12
    rdi = t277;

    // 0x141bbd7cb: sub rdi, rax
    rdi = t278;

    // 0x141bbd7ce: add rax, r12
    rax = t279;

    // 0x141bbd7d6: add rdi, rax
    rdi = v17357;

    // 0x141bbd7d9: mov rax, r13
    rax = v16877;

    // 0x141bbd7dc: or rax, r12
    rax = v16881;

    // 0x141bbd7df: lea rcx, [r12 + r13]
    rcx = v16881;

    // 0x141bbd7e3: mov r15, r13
    r15 = v16877;

    // 0x141bbd7e6: mov rdx, rcx
    rdx = v17386;

    // 0x141bbd7f6: mov rsi, r12
    rsi = v16881;

    // 0x141bbd7f9: and rsi, rax
    rsi = t280;

    // 0x141bbd7fc: and rdx, rax
    rdx = t281;

    // 0x141bbd7ff: mov r11, r13
    r11 = v16877;

    // 0x141bbd806: mov r8, r12
    r8 = v16881;

    // 0x141bbd809: shr r8, 0x21
    r8 = t282;

    // 0x141bbd810: or ebx, r8d
    rbx = t283;

    // 0x141bbd816: adc r11d, r8d
    r11 = t284;

    // 0x141bbd81f: sbb r11d, ebx
    r11 = t285;

    // 0x141bbd822: shl r11, 0x21
    r11 = t286;

    // 0x141bbd826: or r11, rcx
    r11 = v17487;

    // 0x141bbd829: mov rax, qword ptr [rbp - 0xa8]
    rax = v11611;

    // 0x141bbd830: sub rax, r11
    rax = t287;

    // 0x141bbd83a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16254;

    // 0x141bbd83e: imul rcx, rax
    rcx = t288;

    // 0x141bbd846: add r11, rcx
    r11 = t289;

    // 0x141bbd853: mov ebx, dword ptr [rbp - 0x48]
    rbx = t247;

    // 0x141bbd856: and ebx, esi
    rbx = t290;

    // 0x141bbd858: mov r9, qword ptr [rbp - 8]
    r9 = v16903;

    // 0x141bbd85f: mov r14, r13
    r14 = v16877;

    // 0x141bbd86c: mov rcx, r12
    rcx = v16881;

    // 0x141bbd86f: shr rcx, 0x1c
    rcx = t291;

    // 0x141bbd873: lea r10d, [r14 + rcx]
    r10 = t292;

    // 0x141bbd877: or r14d, ecx
    r14 = t293;

    // 0x141bbd87e: seta dl
    rdx = t294;

    // 0x141bbd886: mov rbx, r9
    rbx = v17570;

    // 0x141bbd889: seta al
    rax = t295;

    // 0x141bbd88c: add r10d, edx
    r10 = t296;

    // 0x141bbd88f: mov r9d, r10d
    r9 = t296;

    // 0x141bbd892: and r9d, esi
    r9 = t297;

    // 0x141bbd895: sub r10d, r14d
    r10 = t298;

    // 0x141bbd898: sub r10d, eax
    r10 = t299;

    // 0x141bbd89b: and esi, r10d
    rsi = t300;

    // 0x141bbd89e: shl r10, 0x1c
    r10 = t301;

    // 0x141bbd8a2: or rbx, r10
    rbx = v17696;

    // 0x141bbd8a9: shr r12, 0x38
    r12 = t302;

    // 0x141bbd8bb: or bl, r12b
    rbx = t303;

    // 0x141bbd8c1: seta r8b
    r8 = t304;

    // 0x141bbd8cf: mov r13, qword ptr [rbp - 0x30]
    r13 = v14520;

    // 0x141bbd8d3: mov r12, qword ptr [rbp - 0x118]
    r12 = v14690;

    // 0x141bbd8de: add ecx, edx
    rcx = t305;

    // 0x141bbd8e6: sete cl
    rcx = t306;

    // 0x141bbd8e9: and dl, cl
    rdx = t307;

    // 0x141bbd8eb: or dl, r8b
    rdx = t308;

    // 0x141bbd8f1: mov r10, qword ptr [rbp - 0x130]
    r10 = v10937;

    // 0x141bbd8f8: mov r12, qword ptr [rbp - 0x88]
    r12 = v16203;

    // 0x141bbd902: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v16476;

    // 0x141bbd90d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v16714;

    // 0x141bbd915: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16858;

    // 0x141bbd921: seta cl
    rcx = t309;

    // 0x141bbd924: add r14d, eax
    r14 = t310;

    // 0x141bbd927: neg r14d
    r14 = t311;

    // 0x141bbd931: sete sil
    rsi = t312;

    // 0x141bbd935: add r15b, byte ptr [rbp - 0xa0]
    r15 = t313;

    // 0x141bbd93c: add r15b, dl
    r15 = t314;

    // 0x141bbd93f: and al, sil
    rax = t315;

    // 0x141bbd942: or al, cl
    rax = t316;

    // 0x141bbd944: add al, bl
    rax = t317;

    // 0x141bbd946: sub r15b, al
    r15 = t318;

    // 0x141bbd953: and rax, qword ptr [rbp - 8]
    rax = t319;

    // 0x141bbd957: movzx ecx, r15b
    rcx = t320;

    // 0x141bbd95b: shl rcx, 0x38
    rcx = t321;

    // 0x141bbd95f: sub rax, r11
    rax = t322;

    // 0x141bbd962: add rax, rcx
    rax = t323;

    // 0x141bbd965: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v15409;

    // 0x141bbd96c: imul rax, rsi
    rax = v17990;

    // 0x141bbd970: mov rdx, qword ptr [rbp - 0x10]
    rdx = v17524;

    // 0x141bbd974: add rdx, rax
    rdx = t324;

    // 0x141bbd977: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v17503;

    // 0x141bbd97e: sub rcx, rdx
    rcx = t325;

    // 0x141bbd981: mov r8, qword ptr [rbp - 0xc0]
    r8 = v15584;

    // 0x141bbd98c: mov rdx, rcx
    rdx = v18026;

    // 0x141bbd999: mov r13, qword ptr [rbp - 0x58]
    r13 = v17303;

    // 0x141bbd99d: imul rcx, r13
    rcx = t326;

    // 0x141bbd9a1: sub r13, r11
    r13 = t327;

    // 0x141bbd9a4: sub r13, rdx
    r13 = v18040;

    // 0x141bbd9a7: sub r13, rax
    r13 = t328;

    // 0x141bbd9aa: sub rcx, r11
    rcx = t329;

    // 0x141bbd9ad: sub rcx, rdx
    rcx = v18064;

    // 0x141bbd9b0: sub rcx, rax
    rcx = t330;

    // 0x141bbd9b3: add rax, r11
    rax = t331;

    // 0x141bbd9b6: add rax, rdx
    rax = v18088;

    // 0x141bbd9b9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v15884;

    // 0x141bbd9bd: imul r13, rbx
    r13 = v18056;

    // 0x141bbd9c1: sub rcx, r13
    rcx = t332;

    // 0x141bbd9c4: add rax, r13
    rax = t333;

    // 0x141bbd9c7: mov r14, qword ptr [rbp - 0x20]
    r14 = v15991;

    // 0x141bbd9cf: add rax, rcx
    rax = v18118;

    // 0x141bbd9e7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v11624;

    // 0x141bbd9f2: mov r11, qword ptr [rbp - 0x40]
    r11 = v16542;

    // 0x141bbd9f6: or r11, rsi
    r11 = v18161;

    // 0x141bbd9f9: mov r13, rsi
    r13 = v17998;

    // 0x141bbd9fc: mov r15, qword ptr [rbp - 0x18]
    r15 = v16234;

    // 0x141bbda00: or r11, r15
    r11 = t334;

    // 0x141bbda03: or r11, r8
    r11 = v18174;

    // 0x141bbda1c: add rax, rdx
    rax = v18157;

    // 0x141bbda27: add r11, rsi
    r11 = v18212;

    // 0x141bbda2a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v12127;

    // 0x141bbda38: movzx ecx, byte ptr [rbp - 0xac]
    rcx = t335;

    // 0x141bbda3f: or rcx, rdx
    rcx = v18234;

    // 0x141bbda4c: imul rdx, rcx
    rdx = t336;

    // 0x141bbda50: add rcx, r11
    rcx = v18236;

    // 0x141bbda53: add rdx, r11
    rdx = v18245;

    // 0x141bbda56: imul rcx, rbx
    rcx = v18249;

    // 0x141bbda5a: add rax, rcx
    rax = v18265;

    // 0x141bbda5d: sub rdx, rcx
    rdx = t337;

    // 0x141bbda64: add rdx, rax
    rdx = v18269;

    // 0x141bbda6e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v16584;

    // 0x141bbda72: or rcx, qword ptr [rbp - 0xd8]
    rcx = v13992;

    // 0x141bbda79: mov rax, qword ptr [rbp - 0x138]
    rax = v11637;

    // 0x141bbda80: sub rax, rdi
    rax = v18317;

    // 0x141bbda83: or rcx, rbx
    rcx = v18104;

    // 0x141bbda86: or rcx, r14
    rcx = v18327;

    // 0x141bbda89: or rcx, r8
    rcx = v18334;

    // 0x141bbda8c: imul rcx, rax
    rcx = v18319;

    // 0x141bbda90: add rcx, rdi
    rcx = v18348;

    // 0x141bbdaa4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v17187;

    // 0x141bbdaac: mov rdx, qword ptr [rbp - 0x140]
    rdx = v11665;

    // 0x141bbdab3: sub rcx, rdx
    rcx = t338;

    // 0x141bbdab6: imul rcx, qword ptr [rbp - 0x68]
    rcx = v18381;

    // 0x141bbdabb: sub rax, rdx
    rax = t338;

    // 0x141bbdabe: add rdx, rcx
    rdx = t339;

    // 0x141bbdac1: sub rax, rcx
    rax = t340;

    // 0x141bbdac8: add rax, rdx
    rax = v18401;

    // 0x141bbdae0: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11397;

    // 0x141bbdaf7: imul rcx, r15
    rcx = t341;

    // 0x141bbdafb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v16047;

    // 0x141bbdb02: sub rdx, rcx
    rdx = t342;

    // 0x141bbdb0f: add rax, rdx
    rax = t343;

    // 0x141bbdb12: add rcx, rsi
    rcx = t344;

    // 0x141bbdb1f: add rdx, rcx
    rdx = t345;

    // 0x141bbdb26: add rdx, rax
    rdx = v18503;

    // 0x141bbdb3a: add rax, qword ptr [rbp - 0x120]
    rax = t346;

    // 0x141bbdb41: imul rax, qword ptr [rbp - 0xc8]
    rax = t347;

    // 0x141bbdb49: mov rdx, rsi
    rdx = v18449;

    // 0x141bbdb4c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v11598;

    // 0x141bbdb63: add rcx, rax
    rcx = t348;

    // 0x141bbdb7f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v13366;

    // 0x141bbdba2: add rax, rdi
    rax = v18613;

    // 0x141bbdba5: imul rax, r15
    rax = t349;

    // 0x141bbdba9: sub rdi, rax
    rdi = t350;

    // 0x141bbdbb6: add rcx, rdi
    rcx = t351;

    // 0x141bbdbb9: imul rcx, r13
    rcx = v18637;

    // 0x141bbdbbd: sub rdi, rcx
    rdi = t352;

    // 0x141bbdbca: add rdx, rdi
    rdx = t353;

    // 0x141bbdbd1: sub rdi, rdx
    rdi = v18649;

    // 0x141bbdbde: add rsi, rdi
    rsi = t354;

    // 0x141bbdbe1: imul rsi, rbx
    rsi = v18681;

    // 0x141bbdbe5: sub rdi, rsi
    rdi = t355;

    // 0x141bbdbe8: mov r8, rdi
    r8 = v18693;

    // 0x141bbdbf5: add rdi, r8
    rdi = t356;

    // 0x141bbdbfc: add r11, r9
    r11 = v18550;

    // 0x141bbdbff: add r11, rax
    r11 = t357;

    // 0x141bbdc02: add r11, rcx
    r11 = t358;

    // 0x141bbdc05: add r11, rdx
    r11 = v18733;

    // 0x141bbdc08: add r11, rsi
    r11 = t359;

    // 0x141bbdc0b: add r11, rdi
    r11 = v18749;

    // 0x141bbdc18: add rax, r11
    rax = t360;

    // 0x141bbdc1b: add rax, r12
    rax = t361;

    // 0x141bbdc1e: mov r12, r10
    r12 = v17822;

    // 0x141bbdc28: pop rbp
    rbp = v11370;

    // 0x14038ec55: mov rsp, r12
    rsp = v18783;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17837;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v17850;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v17863;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v17369;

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
    r9 = v18132;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18289;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v18352;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v18421;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v18817;

    // 0x14014ff7b: mov rax, rcx
    rax = v18811;

    // 0x14014ff88: mov r10, rsi
    r10 = v18945;

    // 0x14014ff8b: imul r10, r8
    r10 = t362;

    // 0x14014ff8f: mov rbx, r10
    rbx = v18953;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t363;

    // 0x14014ff96: mov rcx, r10
    rcx = v18953;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t364;

    // 0x14014ff9d: shr rbx, cl
    rbx = t365;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v18867;

    // 0x14014ffa3: xor rbx, r10
    rbx = t366;

    // 0x14014ffa6: imul rbx, r8
    rbx = t367;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t368;

    // 0x14014ffad: shl rax, 0x30
    rax = t369;

    // 0x14014ffb1: or rax, r9
    rax = t370;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t371;

    // 0x14014ffc9: neg rcx
    rcx = t372;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t373;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t374;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t375;

    // 0x14014fff8: imul rdx, rbx
    rdx = t376;

    // 0x140150003: sub r9, rdx
    r9 = t377;

    // 0x140150006: mov rdx, rax
    rdx = v19009;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t378;
    *(uint8_t*)0x7fff001fee4e = t379;
    *(uint8_t*)0x7fff001fee4d = t380;
    *(uint8_t*)0x7fff001fee4c = t381;
    *(uint8_t*)0x7fff001fee4b = t382;
    *(uint8_t*)0x7fff001fee4a = t383;
    *(uint8_t*)0x7fff001fee49 = t384;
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
    *(uint8_t*)0x7fff001fee77 = t385;
    *(uint8_t*)0x7fff001fee76 = t386;
    *(uint8_t*)0x7fff001fee75 = t387;
    *(uint8_t*)0x7fff001fee74 = t388;
    *(uint8_t*)0x7fff001fee73 = t389;
    *(uint8_t*)0x7fff001fee72 = t390;
    *(uint8_t*)0x7fff001fee71 = t391;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t392;
    *(uint8_t*)0x7fff001fee96 = t393;
    *(uint8_t*)0x7fff001fee95 = t394;
    *(uint8_t*)0x7fff001fee94 = t395;
    *(uint8_t*)0x7fff001fee93 = t396;
    *(uint8_t*)0x7fff001fee92 = t397;
    *(uint8_t*)0x7fff001fee91 = t398;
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
    *(uint8_t*)0x7fff001feecf = t399;
    *(uint8_t*)0x7fff001feece = t400;
    *(uint8_t*)0x7fff001feecd = t401;
    *(uint8_t*)0x7fff001feecc = t402;
    *(uint8_t*)0x7fff001feecb = t403;
    *(uint8_t*)0x7fff001feeca = t404;
    *(uint8_t*)0x7fff001feec9 = t405;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t406;
    *(uint8_t*)0x7fff001fee26 = t407;
    *(uint8_t*)0x7fff001fee25 = t408;
    *(uint8_t*)0x7fff001fee24 = t409;
    *(uint8_t*)0x7fff001fee23 = t410;
    *(uint8_t*)0x7fff001fee22 = t411;
    *(uint8_t*)0x7fff001fee21 = t412;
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
    *(uint8_t*)0x7fff001fef2f = t413;
    *(uint8_t*)0x7fff001fef2e = t414;
    *(uint8_t*)0x7fff001fef2d = t415;
    *(uint8_t*)0x7fff001fef2c = t416;
    *(uint8_t*)0x7fff001fef2b = t417;
    *(uint8_t*)0x7fff001fef2a = t418;
    *(uint8_t*)0x7fff001fef29 = t419;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t420;
    *(uint8_t*)0x7fff001fef3e = t421;
    *(uint8_t*)0x7fff001fef3d = t422;
    *(uint8_t*)0x7fff001fef3c = t423;
    *(uint8_t*)0x7fff001fef3b = t424;
    *(uint8_t*)0x7fff001fef3a = t425;
    *(uint8_t*)0x7fff001fef39 = t426;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t427;
    *(uint8_t*)0x7fff001fef46 = t428;
    *(uint8_t*)0x7fff001fef45 = t429;
    *(uint8_t*)0x7fff001fef44 = t430;
    *(uint8_t*)0x7fff001fef43 = t431;
    *(uint8_t*)0x7fff001fef42 = t432;
    *(uint8_t*)0x7fff001fef41 = t433;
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
    *(uint8_t*)0x7fff001fef67 = t434;
    *(uint8_t*)0x7fff001fef66 = t435;
    *(uint8_t*)0x7fff001fef65 = t436;
    *(uint8_t*)0x7fff001fef64 = t437;
    *(uint8_t*)0x7fff001fef63 = t438;
    *(uint8_t*)0x7fff001fef62 = t439;
    *(uint8_t*)0x7fff001fef61 = t440;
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
    *(uint8_t*)0x7fff001fef97 = t441;
    *(uint8_t*)0x7fff001fef96 = t442;
    *(uint8_t*)0x7fff001fef95 = t443;
    *(uint8_t*)0x7fff001fef94 = t444;
    *(uint8_t*)0x7fff001fef93 = t445;
    *(uint8_t*)0x7fff001fef92 = t446;
    *(uint8_t*)0x7fff001fef91 = t447;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t448;
    *(uint8_t*)0x7fff001fef9e = t449;
    *(uint8_t*)0x7fff001fef9d = t450;
    *(uint8_t*)0x7fff001fef9c = t451;
    *(uint8_t*)0x7fff001fef9b = t452;
    *(uint8_t*)0x7fff001fef9a = t453;
    *(uint8_t*)0x7fff001fef99 = t454;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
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

    // 0x140460dcc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14277bdc3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14277bdd4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140afb9e5: push rbp
    *(uint8_t*)0x7fff001fee37 = t434;
    *(uint8_t*)0x7fff001fee36 = t435;
    *(uint8_t*)0x7fff001fee35 = t436;
    *(uint8_t*)0x7fff001fee34 = t437;
    *(uint8_t*)0x7fff001fee33 = t438;
    *(uint8_t*)0x7fff001fee32 = t439;
    *(uint8_t*)0x7fff001fee31 = t440;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140afb9f4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed83 = 0xd4;
    *(uint8_t*)0x7fff001fed82 = 0xa7;
    *(uint8_t*)0x7fff001fed81 = 0xc7;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x140afba00: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t462;
    *(uint8_t*)0x7fff001fed7e = t463;
    *(uint8_t*)0x7fff001fed7d = t464;
    *(uint8_t*)0x7fff001fed7c = t465;
    *(uint8_t*)0x7fff001fed7b = t466;
    *(uint8_t*)0x7fff001fed7a = t467;
    *(uint8_t*)0x7fff001fed79 = t468;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x140afba0c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x140afba18: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t469;
    *(uint8_t*)0x7fff001fed26 = t470;
    *(uint8_t*)0x7fff001fed25 = t471;
    *(uint8_t*)0x7fff001fed24 = t472;
    *(uint8_t*)0x7fff001fed23 = t473;
    *(uint8_t*)0x7fff001fed22 = t474;
    *(uint8_t*)0x7fff001fed21 = t475;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x140afba48: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa739828cf8a38a16;

    // 0x140afba85: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v2918;

    // 0x140afbaa1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t476;
    *(uint8_t*)0x7fff001fed4e = t477;
    *(uint8_t*)0x7fff001fed4d = t478;
    *(uint8_t*)0x7fff001fed4c = t479;
    *(uint8_t*)0x7fff001fed4b = t480;
    *(uint8_t*)0x7fff001fed4a = t481;
    *(uint8_t*)0x7fff001fed49 = t482;
    *(uint64_t*)0x7fff001fed48 = v2948;

    // 0x140afbab0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t483;
    *(uint8_t*)0x7fff001fed36 = t484;
    *(uint8_t*)0x7fff001fed35 = t485;
    *(uint8_t*)0x7fff001fed34 = t486;
    *(uint8_t*)0x7fff001fed33 = t487;
    *(uint8_t*)0x7fff001fed32 = t488;
    *(uint8_t*)0x7fff001fed31 = t489;
    *(uint64_t*)0x7fff001fed30 = v2967;

    // 0x140afbabf: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v2986;

    // 0x140afbace: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t490;
    *(uint8_t*)0x7fff001fed3e = t491;
    *(uint8_t*)0x7fff001fed3d = t492;
    *(uint8_t*)0x7fff001fed3c = t493;
    *(uint8_t*)0x7fff001fed3b = t494;
    *(uint8_t*)0x7fff001fed3a = t495;
    *(uint8_t*)0x7fff001fed39 = t496;
    *(uint64_t*)0x7fff001fed38 = v2999;

    // 0x140afbadd: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3012;

    // 0x140afbaee: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3027;

    // 0x140afbbd2: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3161;

    // 0x140afbbfc: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3297;

    // 0x140afbc13: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3328;

    // 0x140afbc31: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3358;

    // 0x140afbc42: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3277;

    // 0x140afbc60: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3326;

    // 0x140afbc67: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3440;

    // 0x140afbc75: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2846;

    // 0x140afbc99: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v3511;

    // 0x140afbcac: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3130;

    // 0x140afbcb9: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3532;

    // 0x140afbccb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3587;

    // 0x140afbcdc: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x892dc53b;

    // 0x140afbce7: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x140afbcf4: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3083;

    // 0x140afbd42: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3758;

    // 0x140afbd57: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbd62: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbd74: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3828;

    // 0x140afbd85: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3843;

    // 0x140afbd9a: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3858;

    // 0x140afbdb2: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140afbdcd: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbdd7: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3945;

    // 0x140afbdeb: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbdfe: mov qword ptr [rsi + rax], r10
    *(uint64_t*)0x7fff001fed18 = v3996;

    // 0x140afbe44: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe53: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe62: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe6f: test r13d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe90: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe96: test dword ptr [rbp - 0x78], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbeb6: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbec3: cmp word ptr [rbp - 0x48], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbeee: mov dword ptr [rbp - 0x10], r8d
    *(uint32_t*)0x7fff001fee20 = 0xfcfba16c;

    // 0x140afbf23: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4438;

    // 0x140afbf41: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4468;

    // 0x140afbf6d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4498;

    // 0x140afbfca: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbfdf: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbfed: cmp si, r10w
    *(bytes<0>*)<sym> = 0x5f5b;

    // 0x140afc00a: cmp r13w, si
    *(bytes<0>*)<sym> = 0xd560;

    // 0x140afc057: cmp word ptr [rbp - 8], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc063: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc077: cmp di, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc084: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc0a2: cmp dx, si
    *(bytes<0>*)<sym> = 0x9fa0;

    // 0x140afc0ad: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x1fa0;

    // 0x140afc0bf: cmp si, di
    *(bytes<0>*)<sym> = 0xf034;

    // 0x140afc0df: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0xc563ca0f;

    // 0x140afc110: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5206;

    // 0x140afc183: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc19e: cmp r13w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc1af: cmp r14w, r13w
    *(bytes<0>*)<sym> = 0xb37;

    // 0x140afc1c7: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc209: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc214: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc226: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc232: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc255: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc262: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc26e: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x69c5;

    // 0x140afc28a: mov dword ptr [rbp - 0xbc], ebx
    *(uint32_t*)0x7fff001fed74 = 0xf4e28b37;

    // 0x140afc2c4: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5907;

    // 0x140afc303: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5962;

    // 0x140afc363: cmp bx, ax
    *(bytes<0>*)<sym> = 0xc0af;

    // 0x140afc36b: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc386: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x763;

    // 0x140afc39f: cmp dx, r11w
    *(bytes<0>*)<sym> = 0xf17e;

    // 0x140afc3e1: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0xca03;

    // 0x140afc3ec: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x35fd;

    // 0x140afc3fd: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc409: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc41f: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x5ff0;

    // 0x140afc42d: cmp di, r11w
    *(bytes<0>*)<sym> = 0xdff0;

    // 0x140afc441: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x1a0a;

    // 0x140afc472: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x17fbb832;

    // 0x140afc4b4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x82c08d308ce58cc2;

    // 0x140afc4bb: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v6646;

    // 0x140afc4f2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x570278200a81cb8a;

    // 0x140afc4f9: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v6715;

    // 0x140afc53f: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6791;

    // 0x140afc566: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6839;

    // 0x140afc57f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6870;

    // 0x140afc5e7: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc5f1: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc618: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc62c: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc66c: cmp qword ptr [rbp - 0x20], r12
    *(bytes<0>*)<sym> = v6870;

    // 0x140afc68a: cmp rdi, r12
    *(bytes<0>*)<sym> = v6923;

    // 0x140afc6aa: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc6b8: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc6ec: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7434;

    // 0x140afc7af: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc7b6: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x8ba93;

    // 0x140afc7ef: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc7fe: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc812: cmp esi, edi
    *(bytes<0>*)<sym> = 0x39eb1f;

    // 0x140afc834: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7893;

    // 0x140afc939: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v8199;

    // 0x140afc991: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb8e3feea08cd7383;

    // 0x140afc9d1: mov dword ptr [rcx + r11], ebx
    *(uint32_t*)0x7fff001fed18 = 0x17fbb832;

    // 0x140afc9db: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v8375;

    // 0x140afca81: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v8567;

    // 0x140afcace: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcb73de9941c39c;

    // 0x140afcb03: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v8721;

    // 0x140afcb11: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v8750;

    // 0x140afcbfd: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9020;

    // 0x140afcc3f: mov qword ptr [rcx + r14], rax
    *(uint64_t*)0x7fff001fed18 = v7951;

    // 0x140afcc5a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x946b4bb59a5e27e7;

    // 0x140afcc6e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v9142;

    // 0x140afcd6d: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v9446;

    // 0x140afcdce: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x67c487de4c44aea5;

    // 0x140afce04: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v9620;

    // 0x140afce4c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9730;

    // 0x140afcea6: or qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9819;

    // 0x140afceb5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t497;
    *(uint8_t*)0x7fff001fedae = t498;
    *(uint8_t*)0x7fff001fedad = t499;
    *(uint8_t*)0x7fff001fedac = t500;
    *(uint8_t*)0x7fff001fedab = t501;
    *(uint8_t*)0x7fff001fedaa = t502;
    *(uint8_t*)0x7fff001feda9 = t503;
    *(uint64_t*)0x7fff001feda8 = v9843;

    // 0x140afcebf: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t504;
    *(uint8_t*)0x7fff001fed7e = t505;
    *(uint8_t*)0x7fff001fed7d = t506;
    *(uint8_t*)0x7fff001fed7c = t507;
    *(uint8_t*)0x7fff001fed7b = t508;
    *(uint8_t*)0x7fff001fed7a = t509;
    *(uint8_t*)0x7fff001fed79 = t510;
    *(uint64_t*)0x7fff001fed78 = v9862;

    // 0x140afcfcd: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v10317;

    // 0x140afcfe6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10341;

    // 0x140afd02a: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v10416;

    // 0x140afd077: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v10513;

    // 0x140afd0c9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10600;

    // 0x140afd0db: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v10627;

    // 0x140afd0ec: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10660;

    // 0x140afd108: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v10711;

    // 0x140afd12c: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v10754;

    // 0x140afd148: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v10781;

    // 0x140afd1c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v10939;

    // 0x140afd1c5: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v10929;

    // 0x140afd1ef: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v10993;

    // 0x140afd221: mov qword ptr [r12 + 0x48], r15
    *(uint64_t*)0x7fff001fee88 = v11039;

    // 0x140afd249: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t525;
    *(uint8_t*)0x7fff001fee96 = t526;
    *(uint8_t*)0x7fff001fee95 = t527;
    *(uint8_t*)0x7fff001fee94 = t528;
    *(uint8_t*)0x7fff001fee93 = t529;
    *(uint8_t*)0x7fff001fee92 = t530;
    *(uint8_t*)0x7fff001fee91 = t531;
    *(uint64_t*)0x7fff001fee90 = v11070;

    // 0x140afd271: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t532;
    *(uint8_t*)0x7fff001fef2e = t533;
    *(uint8_t*)0x7fff001fef2d = t534;
    *(uint8_t*)0x7fff001fef2c = t535;
    *(uint8_t*)0x7fff001fef2b = t536;
    *(uint8_t*)0x7fff001fef2a = t537;
    *(uint8_t*)0x7fff001fef29 = t538;
    *(uint64_t*)0x7fff001fef28 = v11101;

    // 0x140afd2a2: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v11156;

    // 0x140afd2b5: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v11179;

    // 0x140afd2e1: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11230;

    // 0x140afd307: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11269;

    // 0x141bbc4ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t546;
    *(uint8_t*)0x7fff001fee36 = t547;
    *(uint8_t*)0x7fff001fee35 = t548;
    *(uint8_t*)0x7fff001fee34 = t549;
    *(uint8_t*)0x7fff001fee33 = t550;
    *(uint8_t*)0x7fff001fee32 = t551;
    *(uint8_t*)0x7fff001fee31 = t552;
    *(uint64_t*)0x7fff001fee30 = v11370;

    // 0x141bbc4fb: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xf9;
    *(uint8_t*)0x7fff001fed56 = 0x6c;
    *(uint8_t*)0x7fff001fed55 = 0xb5;
    *(uint8_t*)0x7fff001fed54 = 0x14;
    *(uint8_t*)0x7fff001fed53 = 0x2a;
    *(uint8_t*)0x7fff001fed52 = 0x3f;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v11397;

    // 0x141bbc507: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t553;
    *(uint8_t*)0x7fff001fee26 = t554;
    *(uint8_t*)0x7fff001fee25 = t555;
    *(uint8_t*)0x7fff001fee24 = t556;
    *(uint8_t*)0x7fff001fee23 = t557;
    *(uint8_t*)0x7fff001fee22 = t558;
    *(uint8_t*)0x7fff001fee21 = t559;
    *(uint64_t*)0x7fff001fee20 = v11410;

    // 0x141bbc510: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t560;
    *(uint8_t*)0x7fff001fedc6 = t561;
    *(uint8_t*)0x7fff001fedc5 = t562;
    *(uint8_t*)0x7fff001fedc4 = t563;
    *(uint8_t*)0x7fff001fedc3 = t564;
    *(uint8_t*)0x7fff001fedc2 = t565;
    *(uint8_t*)0x7fff001fedc1 = t566;
    *(uint64_t*)0x7fff001fedc0 = v11423;

    // 0x141bbc519: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v11436;

    // 0x141bbc525: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v11449;

    // 0x141bbc53e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3d891ae1b0205b40;

    // 0x141bbc5b2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t567;
    *(uint8_t*)0x7fff001fed96 = t568;
    *(uint8_t*)0x7fff001fed95 = t569;
    *(uint8_t*)0x7fff001fed94 = t570;
    *(uint8_t*)0x7fff001fed93 = t571;
    *(uint8_t*)0x7fff001fed92 = t572;
    *(uint8_t*)0x7fff001fed91 = t573;
    *(uint64_t*)0x7fff001fed90 = v11572;

    // 0x141bbc5c1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t574;
    *(uint8_t*)0x7fff001fee06 = t575;
    *(uint8_t*)0x7fff001fee05 = t576;
    *(uint8_t*)0x7fff001fee04 = t577;
    *(uint8_t*)0x7fff001fee03 = t578;
    *(uint8_t*)0x7fff001fee02 = t579;
    *(uint8_t*)0x7fff001fee01 = t580;
    *(uint64_t*)0x7fff001fee00 = v11585;

    // 0x141bbc5cd: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v11598;

    // 0x141bbc5dc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t581;
    *(uint8_t*)0x7fff001fed8e = t582;
    *(uint8_t*)0x7fff001fed8d = t583;
    *(uint8_t*)0x7fff001fed8c = t584;
    *(uint8_t*)0x7fff001fed8b = t585;
    *(uint8_t*)0x7fff001fed8a = t586;
    *(uint8_t*)0x7fff001fed89 = t587;
    *(uint64_t*)0x7fff001fed88 = v11611;

    // 0x141bbc5eb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11624;

    // 0x141bbc5fa: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t588;
    *(uint8_t*)0x7fff001fecfe = t589;
    *(uint8_t*)0x7fff001fecfd = t590;
    *(uint8_t*)0x7fff001fecfc = t591;
    *(uint8_t*)0x7fff001fecfb = t592;
    *(uint8_t*)0x7fff001fecfa = t593;
    *(uint8_t*)0x7fff001fecf9 = t594;
    *(uint64_t*)0x7fff001fecf8 = v11637;

    // 0x141bbc609: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t595;
    *(uint8_t*)0x7fff001fedce = t596;
    *(uint8_t*)0x7fff001fedcd = t597;
    *(uint8_t*)0x7fff001fedcc = t598;
    *(uint8_t*)0x7fff001fedcb = t599;
    *(uint8_t*)0x7fff001fedca = t600;
    *(uint8_t*)0x7fff001fedc9 = t601;
    *(uint64_t*)0x7fff001fedc8 = v11650;

    // 0x141bbc61d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t602;
    *(uint8_t*)0x7fff001fecf6 = t603;
    *(uint8_t*)0x7fff001fecf5 = t604;
    *(uint8_t*)0x7fff001fecf4 = t605;
    *(uint8_t*)0x7fff001fecf3 = t606;
    *(uint8_t*)0x7fff001fecf2 = t607;
    *(uint8_t*)0x7fff001fecf1 = t608;
    *(uint64_t*)0x7fff001fecf0 = v11665;

    // 0x141bbc624: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x4;
    *(uint32_t*)0x7fff001ff03c = 0x4;

    // 0x141bbc631: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xd5;
    *(uint8_t*)0x7fff001fedfe = 0x59;
    *(uint8_t*)0x7fff001fedfd = 0xda;
    *(uint8_t*)0x7fff001fedfc = 0xb3;
    *(uint8_t*)0x7fff001fedfb = 0x68;
    *(uint8_t*)0x7fff001fedfa = 0x10;
    *(uint8_t*)0x7fff001fedf9 = 0x43;
    *(uint64_t*)0x7fff001fedf8 = v11551;

    // 0x141bbc65b: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v11512;

    // 0x141bbc6a3: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v10937;

    // 0x141bbc75b: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v11481;

    // 0x141bbc76c: sete byte ptr [r8 + rsi]
    *(uint8_t*)0x7fff001ff040 = 0x1;

    // 0x141bbc7a1: mov r12d, r9d
    *(bytes<0>*)<sym> = t609;

    // 0x141bbc7a4: and r12d, edx
    *(bytes<0>*)<sym> = t610;

    // 0x141bbc7aa: add eax, r9d
    *(bytes<0>*)<sym> = t609;

    // 0x141bbc7ad: and eax, edx
    *(bytes<0>*)<sym> = t611;

    // 0x141bbc7b5: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12127;

    // 0x141bbc7c7: mov r15d, r13d
    *(bytes<0>*)<sym> = t612;

    // 0x141bbc7ca: and r15d, edx
    *(bytes<0>*)<sym> = t613;

    // 0x141bbc7d0: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbc7da: add r13d, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x141bbc7f2: add r9d, r13d
    *(bytes<0>*)<sym> = t614;

    // 0x141bbc7f5: and r12d, edx
    *(bytes<0>*)<sym> = t615;

    // 0x141bbc7fb: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbc805: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbc912: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141bbc916: mov ebx, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x141bbc921: mov r9d, ebx
    *(bytes<0>*)<sym> = t617;

    // 0x141bbc927: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbc930: cmp bl, r9b
    *(bytes<0>*)<sym> = t618;

    // 0x141bbc933: mov ecx, eax
    *(bytes<0>*)<sym> = t619;

    // 0x141bbc938: lea edx, [rcx*8]
    *(bytes<0>*)<sym> = t620;

    // 0x141bbc942: cmp cl, al
    *(bytes<0>*)<sym> = t621;

    // 0x141bbca53: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = t622;
    *(uint8_t*)0x7fff001fed86 = t623;
    *(uint8_t*)0x7fff001fed85 = t624;
    *(uint8_t*)0x7fff001fed84 = t625;
    *(uint32_t*)0x7fff001fed84 = t626;

    // 0x141bbca6b: mov byte ptr [r8 + r13], dl
    *(uint8_t*)0x7fff001ff041 = t625;
    *(uint8_t*)0x7fff001ff041 = t625;

    // 0x141bbca6f: sete byte ptr [r9 + r13]
    *(uint8_t*)0x7fff001ff042 = t627;
    *(uint8_t*)0x7fff001ff042 = t627;

    // 0x141bbcb7f: sete byte ptr [rdi + r13]
    *(uint8_t*)0x7fff001ff043 = t628;
    *(uint8_t*)0x7fff001ff043 = t628;

    // 0x141bbcb9e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13366;

    // 0x141bbcbb6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13390;

    // 0x141bbcbd8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x51ab00aa5c92efbd;

    // 0x141bbcbeb: cmp r14, rax
    *(bytes<0>*)<sym> = 0x51ab00aa5c92efbe;

    // 0x141bbcbf1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v13462;

    // 0x141bbccd3: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v13578;

    // 0x141bbcd4c: sete byte ptr [rax + r13]
    *(uint8_t*)0x7fff001ff044 = 0x1;

    // 0x141bbcdaa: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x4c16893b1c851d79;

    // 0x141bbcdb1: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13992;

    // 0x141bbcdc4: cmp r10, r8
    *(bytes<0>*)<sym> = 0x4c16893b1c851d7a;

    // 0x141bbce30: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14144;

    // 0x141bbcebc: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0xd;
    *(uint8_t*)0x7fff001fed26 = 0x58;
    *(uint8_t*)0x7fff001fed25 = 0x91;
    *(uint8_t*)0x7fff001fed24 = 0xe9;
    *(uint8_t*)0x7fff001fed23 = 0x2d;
    *(uint8_t*)0x7fff001fed22 = 0xef;
    *(uint8_t*)0x7fff001fed21 = 0x96;
    *(uint64_t*)0x7fff001fed20 = v14328;

    // 0x141bbcf50: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0xc1;
    *(uint8_t*)0x7fff001fee06 = 0x8b;
    *(uint8_t*)0x7fff001fee05 = 0x35;
    *(uint8_t*)0x7fff001fee04 = 0x23;
    *(uint8_t*)0x7fff001fee03 = 0x17;
    *(uint8_t*)0x7fff001fee02 = 0x4e;
    *(uint8_t*)0x7fff001fee01 = 0xfc;
    *(uint64_t*)0x7fff001fee00 = v14520;

    // 0x141bbcfeb: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v14690;

    // 0x141bbd08c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t629;
    *(uint8_t*)0x7fff001fedee = t630;
    *(uint8_t*)0x7fff001feded = t631;
    *(uint8_t*)0x7fff001fedec = t632;
    *(uint8_t*)0x7fff001fedeb = t633;
    *(uint8_t*)0x7fff001fedea = t634;
    *(uint8_t*)0x7fff001fede9 = t635;
    *(uint64_t*)0x7fff001fede8 = v14873;

    // 0x141bbd0aa: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t636;
    *(uint8_t*)0x7fff001fede6 = t637;
    *(uint8_t*)0x7fff001fede5 = t638;
    *(uint8_t*)0x7fff001fede4 = t639;
    *(uint8_t*)0x7fff001fede3 = t640;
    *(uint8_t*)0x7fff001fede2 = t641;
    *(uint8_t*)0x7fff001fede1 = t642;
    *(uint64_t*)0x7fff001fede0 = v14913;

    // 0x141bbd0dd: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t643;
    *(uint8_t*)0x7fff001fed16 = t644;
    *(uint8_t*)0x7fff001fed15 = t645;
    *(uint8_t*)0x7fff001fed14 = t646;
    *(uint8_t*)0x7fff001fed13 = t647;
    *(uint8_t*)0x7fff001fed12 = t648;
    *(uint8_t*)0x7fff001fed11 = t649;
    *(uint64_t*)0x7fff001fed10 = v14984;

    // 0x141bbd0f7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t650;
    *(uint8_t*)0x7fff001fed36 = t651;
    *(uint8_t*)0x7fff001fed35 = t652;
    *(uint8_t*)0x7fff001fed34 = t653;
    *(uint8_t*)0x7fff001fed33 = t654;
    *(uint8_t*)0x7fff001fed32 = t655;
    *(uint8_t*)0x7fff001fed31 = t656;
    *(uint64_t*)0x7fff001fed30 = v15011;

    // 0x141bbd114: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v15043;

    // 0x141bbd14c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v15095;

    // 0x141bbd19e: and edx, r13d
    *(bytes<0>*)<sym> = t657;

    // 0x141bbd1a4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t658;
    *(uint8_t*)0x7fff001fed6e = t659;
    *(uint8_t*)0x7fff001fed6d = t660;
    *(uint8_t*)0x7fff001fed6c = t661;
    *(uint8_t*)0x7fff001fed6b = t662;
    *(uint8_t*)0x7fff001fed6a = t663;
    *(uint8_t*)0x7fff001fed69 = t664;
    *(uint64_t*)0x7fff001fed68 = v15211;

    // 0x141bbd24a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v15409;

    // 0x141bbd258: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x5f;
    *(uint8_t*)0x7fff001fed46 = 0x7e;
    *(uint8_t*)0x7fff001fed45 = 0x7e;
    *(uint8_t*)0x7fff001fed44 = 0xbb;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xf7;
    *(uint8_t*)0x7fff001fed41 = 0xe5;
    *(uint64_t*)0x7fff001fed40 = v15426;

    // 0x141bbd2a3: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x1d;
    *(uint8_t*)0x7fff001fed4e = 0x10;
    *(uint8_t*)0x7fff001fed4d = 0xc6;
    *(uint8_t*)0x7fff001fed4c = 0xde;
    *(uint8_t*)0x7fff001fed4b = 0xa9;
    *(uint8_t*)0x7fff001fed4a = 0x6a;
    *(uint8_t*)0x7fff001fed49 = 0x41;
    *(uint64_t*)0x7fff001fed48 = v15520;

    // 0x141bbd2db: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15584;

    // 0x141bbd3e3: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15884;

    // 0x141bbd42d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4cbbf11bae9f84f0;

    // 0x141bbd46c: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0x1c;
    *(uint8_t*)0x7fff001fed2d = 0xb5;
    *(uint8_t*)0x7fff001fed2c = 0xd8;
    *(uint8_t*)0x7fff001fed2b = 0x4d;
    *(uint8_t*)0x7fff001fed2a = 0x36;
    *(uint8_t*)0x7fff001fed29 = 0x45;
    *(uint64_t*)0x7fff001fed28 = v16047;

    // 0x141bbd4d6: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t665;
    *(uint8_t*)0x7fff001fedae = t666;
    *(uint8_t*)0x7fff001fedad = t667;
    *(uint8_t*)0x7fff001fedac = t668;
    *(uint8_t*)0x7fff001fedab = t669;
    *(uint8_t*)0x7fff001fedaa = t670;
    *(uint8_t*)0x7fff001feda9 = t671;
    *(uint64_t*)0x7fff001feda8 = v16203;

    // 0x141bbd4ef: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t672;
    *(uint8_t*)0x7fff001fee1e = t673;
    *(uint8_t*)0x7fff001fee1d = t674;
    *(uint8_t*)0x7fff001fee1c = t675;
    *(uint8_t*)0x7fff001fee1b = t676;
    *(uint8_t*)0x7fff001fee1a = t677;
    *(uint8_t*)0x7fff001fee19 = t678;
    *(uint64_t*)0x7fff001fee18 = v16234;

    // 0x141bbd4fd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t679;
    *(uint8_t*)0x7fff001fee26 = t680;
    *(uint8_t*)0x7fff001fee25 = t681;
    *(uint8_t*)0x7fff001fee24 = t682;
    *(uint8_t*)0x7fff001fee23 = t683;
    *(uint8_t*)0x7fff001fee22 = t684;
    *(uint8_t*)0x7fff001fee21 = t685;
    *(uint64_t*)0x7fff001fee20 = v16254;

    // 0x141bbd58a: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t686;
    *(uint8_t*)0x7fff001fed3e = t687;
    *(uint8_t*)0x7fff001fed3d = t688;
    *(uint8_t*)0x7fff001fed3c = t689;
    *(uint8_t*)0x7fff001fed3b = t690;
    *(uint8_t*)0x7fff001fed3a = t691;
    *(uint8_t*)0x7fff001fed39 = t692;
    *(uint64_t*)0x7fff001fed38 = v16476;

    // 0x141bbd5c7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16542;

    // 0x141bbd5ea: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16584;

    // 0x141bbd5fb: movzx ecx, cl
    *(bytes<0>*)<sym> = t693;
    *(bytes<0>*)<sym> = t694;

    // 0x141bbd619: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16653;

    // 0x141bbd627: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15991;

    // 0x141bbd635: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t695;
    *(uint8_t*)0x7fff001fedc6 = t696;
    *(uint8_t*)0x7fff001fedc5 = t697;
    *(uint8_t*)0x7fff001fedc4 = t698;
    *(uint8_t*)0x7fff001fedc3 = t699;
    *(uint8_t*)0x7fff001fedc2 = t700;
    *(uint8_t*)0x7fff001fedc1 = t701;
    *(uint64_t*)0x7fff001fedc0 = v16714;

    // 0x141bbd6a9: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t702;
    *(uint8_t*)0x7fff001fedd6 = t703;
    *(uint8_t*)0x7fff001fedd5 = t704;
    *(uint8_t*)0x7fff001fedd4 = t705;
    *(uint8_t*)0x7fff001fedd3 = t706;
    *(uint8_t*)0x7fff001fedd2 = t707;
    *(uint8_t*)0x7fff001fedd1 = t708;
    *(uint64_t*)0x7fff001fedd0 = v16858;

    // 0x141bbd6bb: or eax, r12d
    *(bytes<0>*)<sym> = t709;

    // 0x141bbd6be: lea edx, [r12 + r13]
    *(bytes<0>*)<sym> = t709;

    // 0x141bbd6c2: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = t710;
    *(uint8_t*)0x7fff001fedea = t711;
    *(uint8_t*)0x7fff001fede9 = t712;
    *(uint32_t*)0x7fff001fede8 = v16891;

    // 0x141bbd6c9: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v16903;

    // 0x141bbd6cd: mov ecx, r12d
    *(bytes<0>*)<sym> = t709;

    // 0x141bbd6d5: and ecx, esi
    *(bytes<0>*)<sym> = t713;

    // 0x141bbd6d7: and edx, esi
    *(bytes<0>*)<sym> = t714;

    // 0x141bbd6e6: mov r9d, eax
    *(bytes<0>*)<sym> = t715;

    // 0x141bbd6e9: and r9d, esi
    *(bytes<0>*)<sym> = t716;

    // 0x141bbd6f9: lea ebx, [rsi + rax]
    *(bytes<0>*)<sym> = t715;

    // 0x141bbd6fc: or eax, esi
    *(bytes<0>*)<sym> = t715;

    // 0x141bbd700: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbd709: cmp r15d, edx
    *(bytes<0>*)<sym> = t717;

    // 0x141bbd715: and r8d, r11d
    *(bytes<0>*)<sym> = t718;

    // 0x141bbd71a: sub ebx, r10d
    *(bytes<0>*)<sym> = t719;

    // 0x141bbd71d: and r11d, ebx
    *(bytes<0>*)<sym> = t720;

    // 0x141bbd737: or ebx, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x141bbd73c: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbd747: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbd759: cmp r11d, r8d
    *(bytes<0>*)<sym> = t722;

    // 0x141bbd771: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17187;

    // 0x141bbd778: add eax, r10d
    *(bytes<0>*)<sym> = t723;

    // 0x141bbd77b: neg eax
    *(bytes<0>*)<sym> = t724;

    // 0x141bbd77f: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t725;

    // 0x141bbd788: and esi, r10d
    *(bytes<0>*)<sym> = t726;

    // 0x141bbd78b: or esi, ecx
    *(bytes<0>*)<sym> = t727;

    // 0x141bbd78d: add esi, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x141bbd78f: add edx, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x141bbd795: sub edx, esi
    *(bytes<0>*)<sym> = t729;

    // 0x141bbd7ab: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t730;
    *(uint8_t*)0x7fff001fedde = t731;
    *(uint8_t*)0x7fff001feddd = t732;
    *(uint8_t*)0x7fff001feddc = t733;
    *(uint8_t*)0x7fff001feddb = t734;
    *(uint8_t*)0x7fff001fedda = t735;
    *(uint8_t*)0x7fff001fedd9 = t736;
    *(uint64_t*)0x7fff001fedd8 = v17303;

    // 0x141bbd810: or ebx, r8d
    *(bytes<0>*)<sym> = t737;

    // 0x141bbd813: cmp rdx, rsi
    *(bytes<0>*)<sym> = t738;

    // 0x141bbd816: adc r11d, r8d
    *(bytes<0>*)<sym> = t739;

    // 0x141bbd81c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v17411;

    // 0x141bbd81f: sbb r11d, ebx
    *(bytes<0>*)<sym> = t740;

    // 0x141bbd833: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t741;
    *(uint8_t*)0x7fff001fed8e = t742;
    *(uint8_t*)0x7fff001fed8d = t743;
    *(uint8_t*)0x7fff001fed8c = t744;
    *(uint8_t*)0x7fff001fed8b = t745;
    *(uint8_t*)0x7fff001fed8a = t746;
    *(uint8_t*)0x7fff001fed89 = t747;
    *(uint64_t*)0x7fff001fed88 = v17503;

    // 0x141bbd842: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t748;
    *(uint8_t*)0x7fff001fee26 = t749;
    *(uint8_t*)0x7fff001fee25 = t750;
    *(uint8_t*)0x7fff001fee24 = t751;
    *(uint8_t*)0x7fff001fee23 = t752;
    *(uint8_t*)0x7fff001fee22 = t753;
    *(uint8_t*)0x7fff001fee21 = t754;
    *(uint64_t*)0x7fff001fee20 = v17524;

    // 0x141bbd856: and ebx, esi
    *(bytes<0>*)<sym> = t755;

    // 0x141bbd873: lea r10d, [r14 + rcx]
    *(bytes<0>*)<sym> = t756;

    // 0x141bbd877: or r14d, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x141bbd87c: cmp eax, ebx
    *(bytes<0>*)<sym> = t757;

    // 0x141bbd883: cmp r9d, ebx
    *(bytes<0>*)<sym> = t757;

    // 0x141bbd88c: add r10d, edx
    *(bytes<0>*)<sym> = t758;

    // 0x141bbd892: and r9d, esi
    *(bytes<0>*)<sym> = t759;

    // 0x141bbd895: sub r10d, r14d
    *(bytes<0>*)<sym> = t760;

    // 0x141bbd898: sub r10d, eax
    *(bytes<0>*)<sym> = t761;

    // 0x141bbd89b: and esi, r10d
    *(bytes<0>*)<sym> = t762;

    // 0x141bbd8a5: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t763;
    *(uint8_t*)0x7fff001fee2e = t764;
    *(uint8_t*)0x7fff001fee2d = t765;
    *(uint8_t*)0x7fff001fee2c = t766;
    *(uint8_t*)0x7fff001fee2b = t767;
    *(uint8_t*)0x7fff001fee2a = t768;
    *(uint8_t*)0x7fff001fee29 = t769;
    *(uint64_t*)0x7fff001fee28 = v17703;

    // 0x141bbd8ad: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t770;
    *(uint8_t*)0x7fff001fed96 = t771;
    *(uint8_t*)0x7fff001fed95 = t772;
    *(uint8_t*)0x7fff001fed94 = t773;
    *(uint8_t*)0x7fff001fed93 = t774;
    *(uint8_t*)0x7fff001fed92 = t775;
    *(uint8_t*)0x7fff001fed91 = t776;
    *(uint64_t*)0x7fff001fed90 = v17721;

    // 0x141bbd8be: cmp r8d, r9d
    *(bytes<0>*)<sym> = t777;

    // 0x141bbd8da: mov qword ptr [r10 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v17769;

    // 0x141bbd8de: add ecx, edx
    *(bytes<0>*)<sym> = t778;

    // 0x141bbd8e0: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t779;

    // 0x141bbd8ee: cmp esi, r9d
    *(bytes<0>*)<sym> = t780;

    // 0x141bbd8ff: mov qword ptr [r10], r12
    *(uint8_t*)0x7fff001fee47 = t781;
    *(uint8_t*)0x7fff001fee46 = t782;
    *(uint8_t*)0x7fff001fee45 = t783;
    *(uint8_t*)0x7fff001fee44 = t784;
    *(uint8_t*)0x7fff001fee43 = t785;
    *(uint8_t*)0x7fff001fee42 = t786;
    *(uint8_t*)0x7fff001fee41 = t787;
    *(uint64_t*)0x7fff001fee40 = v17824;

    // 0x141bbd909: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t788;
    *(uint8_t*)0x7fff001fee4e = t789;
    *(uint8_t*)0x7fff001fee4d = t790;
    *(uint8_t*)0x7fff001fee4c = t791;
    *(uint8_t*)0x7fff001fee4b = t792;
    *(uint8_t*)0x7fff001fee4a = t793;
    *(uint8_t*)0x7fff001fee49 = t794;
    *(uint64_t*)0x7fff001fee48 = v17837;

    // 0x141bbd911: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t795;
    *(uint8_t*)0x7fff001fee76 = t796;
    *(uint8_t*)0x7fff001fee75 = t797;
    *(uint8_t*)0x7fff001fee74 = t798;
    *(uint8_t*)0x7fff001fee73 = t799;
    *(uint8_t*)0x7fff001fee72 = t800;
    *(uint8_t*)0x7fff001fee71 = t801;
    *(uint64_t*)0x7fff001fee70 = v17850;

    // 0x141bbd919: mov qword ptr [r10 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t802;
    *(uint8_t*)0x7fff001fee8e = t803;
    *(uint8_t*)0x7fff001fee8d = t804;
    *(uint8_t*)0x7fff001fee8c = t805;
    *(uint8_t*)0x7fff001fee8b = t806;
    *(uint8_t*)0x7fff001fee8a = t807;
    *(uint8_t*)0x7fff001fee89 = t808;
    *(uint64_t*)0x7fff001fee88 = v17863;

    // 0x141bbd91d: mov qword ptr [r10 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t809;
    *(uint8_t*)0x7fff001fee96 = t810;
    *(uint8_t*)0x7fff001fee95 = t811;
    *(uint8_t*)0x7fff001fee94 = t812;
    *(uint8_t*)0x7fff001fee93 = t813;
    *(uint8_t*)0x7fff001fee92 = t814;
    *(uint8_t*)0x7fff001fee91 = t815;
    *(uint64_t*)0x7fff001fee90 = v17369;

    // 0x141bbd924: add r14d, eax
    *(bytes<0>*)<sym> = t816;

    // 0x141bbd927: neg r14d
    *(bytes<0>*)<sym> = t817;

    // 0x141bbd92a: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = t818;

    // 0x141bbd957: movzx ecx, r15b
    *(bytes<0>*)<sym> = t819;
    *(bytes<0>*)<sym> = t820;

    // 0x141bbd9d2: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t821;
    *(uint8_t*)0x7fff001fef2e = t822;
    *(uint8_t*)0x7fff001fef2d = t823;
    *(uint8_t*)0x7fff001fef2c = t824;
    *(uint8_t*)0x7fff001fef2b = t825;
    *(uint8_t*)0x7fff001fef2a = t826;
    *(uint8_t*)0x7fff001fef29 = t827;
    *(uint64_t*)0x7fff001fef28 = v18132;

    // 0x141bbda38: movzx ecx, byte ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t828;

    // 0x141bbda67: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t829;
    *(uint8_t*)0x7fff001fef36 = t830;
    *(uint8_t*)0x7fff001fef35 = t831;
    *(uint8_t*)0x7fff001fef34 = t832;
    *(uint8_t*)0x7fff001fef33 = t833;
    *(uint8_t*)0x7fff001fef32 = t834;
    *(uint8_t*)0x7fff001fef31 = t835;
    *(uint64_t*)0x7fff001fef30 = v18289;

    // 0x141bbda93: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t836;
    *(uint8_t*)0x7fff001fef3e = t837;
    *(uint8_t*)0x7fff001fef3d = t838;
    *(uint8_t*)0x7fff001fef3c = t839;
    *(uint8_t*)0x7fff001fef3b = t840;
    *(uint8_t*)0x7fff001fef3a = t841;
    *(uint8_t*)0x7fff001fef39 = t842;
    *(uint64_t*)0x7fff001fef38 = v18352;

    // 0x141bbdacb: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t843;
    *(uint8_t*)0x7fff001fefb6 = t844;
    *(uint8_t*)0x7fff001fefb5 = t845;
    *(uint8_t*)0x7fff001fefb4 = t846;
    *(uint8_t*)0x7fff001fefb3 = t847;
    *(uint8_t*)0x7fff001fefb2 = t848;
    *(uint8_t*)0x7fff001fefb1 = t849;
    *(uint64_t*)0x7fff001fefb0 = v18421;

    // 0x141bbdb29: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t850;
    *(uint8_t*)0x7fff001fefde = t851;
    *(uint8_t*)0x7fff001fefdd = t852;
    *(uint8_t*)0x7fff001fefdc = t853;
    *(uint8_t*)0x7fff001fefdb = t854;
    *(uint8_t*)0x7fff001fefda = t855;
    *(uint8_t*)0x7fff001fefd9 = t856;
    *(uint64_t*)0x7fff001fefd8 = v18515;

    // 0x141bbdb66: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t857;
    *(uint8_t*)0x7fff001fefe6 = t858;
    *(uint8_t*)0x7fff001fefe5 = t859;
    *(uint8_t*)0x7fff001fefe4 = t860;
    *(uint8_t*)0x7fff001fefe3 = t861;
    *(uint8_t*)0x7fff001fefe2 = t862;
    *(uint8_t*)0x7fff001fefe1 = t863;
    *(uint64_t*)0x7fff001fefe0 = v18570;

    // 0x14038ec58: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xec;
    *(uint64_t*)0x7fff001fee38 = 0x14038ec5d;

    // 0x14038ec65: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xec;
    *(uint64_t*)0x7fff001feff8 = 0x14038ec69;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t864;
    *(uint8_t*)0x7fff001feff6 = t865;
    *(uint8_t*)0x7fff001feff5 = t866;
    *(uint8_t*)0x7fff001feff4 = t867;
    *(uint8_t*)0x7fff001feff3 = t868;
    *(uint8_t*)0x7fff001feff2 = t869;
    *(uint8_t*)0x7fff001feff1 = t870;
    *(uint64_t*)0x7fff001feff0 = v18823;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t871;
    *(uint8_t*)0x7fff001fefee = t872;
    *(uint8_t*)0x7fff001fefed = t873;
    *(uint8_t*)0x7fff001fefec = t874;
    *(uint8_t*)0x7fff001fefeb = t875;
    *(uint8_t*)0x7fff001fefea = t876;
    *(uint8_t*)0x7fff001fefe9 = t877;
    *(uint64_t*)0x7fff001fefe8 = v18831;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t878;
    *(uint8_t*)0x7fff001fefe6 = t879;
    *(uint8_t*)0x7fff001fefe5 = t880;
    *(uint8_t*)0x7fff001fefe4 = t881;
    *(uint8_t*)0x7fff001fefe3 = t882;
    *(uint8_t*)0x7fff001fefe2 = t883;
    *(uint8_t*)0x7fff001fefe1 = t884;
    *(uint64_t*)0x7fff001fefe0 = v18863;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t885;
    *(uint8_t*)0x7fff001fefde = t886;
    *(uint8_t*)0x7fff001fefdd = t887;
    *(uint8_t*)0x7fff001fefdc = t888;
    *(uint8_t*)0x7fff001fefdb = t889;
    *(uint8_t*)0x7fff001fefda = t890;
    *(uint8_t*)0x7fff001fefd9 = t891;
    *(uint64_t*)0x7fff001fefd8 = v18861;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;
```

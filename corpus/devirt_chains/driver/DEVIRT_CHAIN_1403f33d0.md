# Devirtualized pseudocode — chain driver_1403f33d0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f33d0` |
| seed | `0x58ef1b7611e7be15` |
| insns_emulated | `4000` |
| expected_insns | `4184` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cea02` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1906 |
| raw mem_writes | 5538 |
| stmts after lifting | 3732 |
| constant-only writes before fold | 2041 |
| constant-only writes after fold  | 2041 |
| byte-stores coalesced | 174 |
| stmts killed by DCE | 1433 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.69 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cea04
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2878)
    t2 = (v2880 + v2871)
    t3 = (v2896 + v2888)
    t4 = (v4742 ^ v4740)
    t5 = (v4744 * v4740)
    t6 = (v4755 >> 0x3c)
    t7 = (v4764 >> 0x3a)
    t8 = zext<?>(v4775)
    t9 = (v4768 >> (zext<64>(extract<7:0>(v4757)) & 0x3f))
   t10 = (v4778 ^ v4751)
   t11 = (v4785 * v4740)
   t12 = (v4798 ^ v4796)
   t13 = (v4800 * v4796)
   t14 = (v4811 >> 0x3c)
   t15 = (v4820 >> 0x3a)
   t16 = zext<?>(v4833)
   t17 = (v4826 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
   t18 = (v4836 ^ v4807)
   t19 = (v4843 * v4796)
   t20 = (v4850 ^ v4792)
   t21 = (v4861 ^ v4854)
   t22 = (v4872 ^ v4870)
   t23 = (v4874 * v4870)
   t24 = (v4885 >> 0x3c)
   t25 = (v4894 >> 0x3a)
   t26 = zext<?>(v4905)
   t27 = (v4898 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t28 = (v4908 ^ v4881)
   t29 = (v4915 * v4870)
   t30 = (v4922 ^ v4792)
   t31 = (v4933 ^ v4926)
   t32 = (v4935 | v4863)
   t33 = concat(0x0, ((v4958 == 1) ? 0x1 : 0x0))
   t34 = (v4975 ^ v4973)
   t35 = (v4977 * v4973)
   t36 = (v4988 >> 0x3c)
   t37 = (v4997 >> 0x3a)
   t38 = zext<?>(v5008)
   t39 = (v5001 >> (zext<64>(extract<7:0>(v4990)) & 0x3f))
   t40 = (v5011 ^ v4984)
   t41 = (v5087 * v4973)
   t42 = (v5094 ^ v4792)
   t43 = (v5105 ^ v5098)
   t44 = concat(0x0, ((v5112 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v5129)
   t46 = (v4738 ^ v5150)
   t47 = (v5152 * v5150)
   t48 = (v5163 >> 0x3c)
   t49 = (v5172 >> 0x3a)
   t50 = zext<?>(v5183)
   t51 = (v5176 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
   t52 = (v5186 ^ v5159)
   t53 = (v5193 * v5150)
   t54 = (v5200 ^ v4792)
   t55 = (v5232 + v5224)
   t56 = (v5234 * v5137)
   t57 = concat(extract<63:8>(v5184), 0x8)
   t58 = (v5338 - v5246)
   t59 = (v5352 - v5246)
   t60 = (v5354 - v5348)
   t61 = (v5370 + v5362)
   t62 = (v5384 + v5246)
   t63 = (v5405 - v5397)
   t64 = concat(extract<63:8>(v5204), 0x20)
   t65 = zext<?>(v5445)
   t66 = (v5475 - v5246)
   t67 = (v5486 - v5348)
   t68 = (v5502 - v5482)
   t69 = (v5518 + v5510)
   t70 = zext<?>(v5552)
   t71 = (v5589 - v5246)
   t72 = (v5591 - v5348)
   t73 = (v5607 - v5482)
   t74 = (v5635 + v5627)
   t75 = (v5246 + v4528)
   t76 = (v5645 + v5384)
   t77 = (v5653 + v5482)
   t78 = (v5677 + v5669)
   t79 = (v5679 + v5689)
   t80 = (v5978 | v4953)
   t81 = concat(0x0, ((v5985 == 0) ? 0x1 : 0x0))
   t82 = (v6003 - v5937)
   t83 = (v6013 + v5937)
   t84 = (v6133 | v6143)
   t85 = (v6074 * v6145)
   t86 = (v6029 + v6152)
   t87 = (v6135 - v6152)
   t88 = (v6172 + v6156)
   t89 = (v6227 * v6145)
   t90 = (v6239 + v6235)
   t91 = (v6249 - v6235)
   t92 = (v6259 - v6241)
   t93 = (v6251 - v6269)
   t94 = (v6283 + v6275)
   t95 = (v6241 + v6269)
   t96 = (v6311 - v6303)
   t97 = (v6327 - v6323)
   t98 = (v6343 + v6335)
   t99 = (v6301 + v6353)
  t100 = (v6355 + v6269)
  t101 = (v6373 + v6323)
  t102 = (v6391 + v6389)
  t103 = (v6393 + v6403)
  t104 = (v6426 + v5204)
  t105 = (v6428 * v6143)
  t106 = (v6438 + v6442)
  t107 = (v5311 - v6444)
  t108 = (v6460 + v6452)
  t109 = (v6474 - v6444)
  t110 = (v6494 + v6492)
  t111 = (v6444 + v6353)
  t112 = (v6520 + v6512)
  t113 = (v6522 + v6530)
  t114 = (v6611 * v6436)
  t115 = -(v6619)
  t116 = (v6631 + v6623)
  t117 = (v6623 - v6641)
  t118 = (v6653 + v6645)
  t119 = (v6675 + v6667)
  t120 = (v6667 - v6685)
  t121 = (v6697 + v6689)
  t122 = (v6719 + v6711)
  t123 = (v6733 + v6619)
  t124 = (v6741 + v6641)
  t125 = (v6757 + v6685)
  t126 = (v6773 + v6729)
  t127 = (v6789 + v6781)
  t128 = (v6791 + v5693)
  t129 = (v6958 - v6956)
  t130 = (v6949 + v6960)
  t131 = (v6976 + v6968)
  t132 = (v7226 + v6960)
  t133 = (v7241 + v7233)
  t134 = (v7268 + v6960)
  t135 = (v7283 + v7275)
  t136 = (v7329 + v6960)
  t137 = (v7344 + v7336)
  t138 = (v7414 + v6894)
  t139 = (v7498 + v7488)
  t140 = (v7505 - v7484)
  t141 = (v7521 + v7513)
  t142 = (v6894 + v7720)
  t143 = -(v7738)
  t144 = (v7746 + v6832)
  t145 = (v7754 + 0xfffffffffffffea8)
  t146 = (v7764 + v7756)
  t147 = (v7720 + v7488)
  t148 = (v8132 - v7693)
  t149 = (v8140 - v8031)
  t150 = (v8156 + v8148)
  t151 = (v8199 + v8209)
  t152 = (v9326 ^ v9322)
  t153 = (v9328 * v9322)
  t154 = (v9339 >> 0x3c)
  t155 = (v9348 >> 0x26)
  t156 = zext<?>(v9359)
  t157 = (v9352 >> (zext<64>(extract<7:0>(v9341)) & 0x3f))
  t158 = (v9362 ^ v9335)
  t159 = (v9369 * v9322)
  t160 = (v9382 ^ v9380)
  t161 = (v9384 * v9380)
  t162 = (v9395 >> 0x3c)
  t163 = (v9404 >> 0x26)
  t164 = zext<?>(v9415)
  t165 = (v9408 >> (zext<64>(extract<7:0>(v9397)) & 0x3f))
  t166 = (v9418 ^ v9391)
  t167 = (v9425 * v9380)
  t168 = (v9432 ^ v9376)
  t169 = (v9443 ^ v9436)
  t170 = (v9454 ^ v9452)
  t171 = (v9456 * v9452)
  t172 = (v9467 >> 0x3c)
  t173 = (v9476 >> 0x26)
  t174 = zext<?>(v9487)
  t175 = (v9480 >> (zext<64>(extract<7:0>(v9469)) & 0x3f))
  t176 = (v9490 ^ v9463)
  t177 = (v9497 * v9452)
  t178 = (v9504 ^ v9376)
  t179 = (v9515 ^ v9508)
  t180 = (v9517 | v9445)
  t181 = concat(extract<63:8>(v9445), ((v9546 == 1) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v9445), (((v9546 == 1) ? 0x1 : 0x0) & v7475))
  t183 = (v9559 ^ v9557)
  t184 = (v9561 * v9557)
  t185 = (v9572 >> 0x3c)
  t186 = (v9581 >> 0x26)
  t187 = zext<?>(v9592)
  t188 = (v9585 >> (zext<64>(extract<7:0>(v9574)) & 0x3f))
  t189 = (v9595 ^ v9568)
  t190 = (v9602 * v9557)
  t191 = (v9609 ^ v9376)
  t192 = concat(0x0, ((v9628 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v9635)
  t194 = zext<?>(v9638)
  t195 = (v9661 ^ v9659)
  t196 = (v9663 * v9659)
  t197 = (v9674 >> 0x3c)
  t198 = (v9683 >> 0x26)
  t199 = zext<?>(v9694)
  t200 = (v9687 >> (zext<64>(extract<7:0>(v9676)) & 0x3f))
  t201 = (v9697 ^ v9670)
  t202 = (v9704 * v9659)
  t203 = (v9711 ^ v9376)
  t204 = (v9741 - v9733)
  t205 = (v9751 + v9743)
  t206 = (v9753 * v9646)
  t207 = (v9778 - v9761)
  t208 = concat(extract<63:8>(v9715), 0x20)
  t209 = zext<?>(v9822)
  t210 = (v9911 - v9761)
  t211 = (v9919 - v9894)
  t212 = (v9935 + v9927)
  t213 = (v9949 ^ v9945)
  t214 = (v9951 * v9945)
  t215 = (v9962 >> 0x3c)
  t216 = zext<?>(v9973)
  t217 = zext<?>(v9976)
  t218 = (v9971 >> 0x20)
  t219 = zext<?>(v9986)
  t220 = (v9979 >> (zext<64>(extract<7:0>(v9964)) & 0x3f))
  t221 = (v9989 ^ v9958)
  t222 = (v9996 * v9945)
  t223 = (v10009 ^ v10007)
  t224 = (v10011 * v10007)
  t225 = (v10022 >> 0x3c)
  t226 = zext<?>(v10033)
  t227 = (v10031 >> 0x20)
  t228 = zext<?>(v10043)
  t229 = (v10036 >> (zext<64>(extract<7:0>(v10024)) & 0x3f))
  t230 = (v10046 ^ v10018)
  t231 = (v10053 * v10007)
  t232 = (v10003 ^ v10060)
  t233 = concat(0x0, ((v10112 == 1) ? 0x1 : 0x0))
  t234 = (v10120 ^ v10116)
  t235 = (v10122 * v10116)
  t236 = (v10133 >> 0x3c)
  t237 = (v10142 >> 0x20)
  t238 = zext<?>(v10155)
  t239 = (v10148 >> (zext<64>(extract<7:0>(v10135)) & 0x3f))
  t240 = zext<?>(v10165)
  t241 = (v10158 ^ v10129)
  t242 = (v10173 * v10116)
  t243 = (v10180 ^ v10060)
  t244 = concat(0x0, ((v10206 == 1) ? 0x1 : 0x0))
  t245 = (v10212 ^ v10210)
  t246 = (v10216 * v10210)
  t247 = (v10227 >> 0x3c)
  t248 = (v10236 >> 0x20)
  t249 = zext<?>(v10247)
  t250 = (v10240 >> (zext<64>(extract<7:0>(v10229)) & 0x3f))
  t251 = (v10250 ^ v10223)
  t252 = (v10274 * v10210)
  t253 = (v10281 ^ v10060)
  t254 = concat(0x0, ((v10307 == 1) ? 0x1 : 0x0))
  t255 = (v10214 ^ v10311)
  t256 = (v10313 * v10311)
  t257 = (v10324 >> 0x3c)
  t258 = (v10333 >> 0x20)
  t259 = zext<?>(v10344)
  t260 = (v10337 >> (zext<64>(extract<7:0>(v10326)) & 0x3f))
  t261 = zext<?>(v10354)
  t262 = zext<?>(v10362)
  t263 = (v10347 ^ v10320)
  t264 = (v10370 * v10311)
  t265 = (v10377 ^ v10060)
  t266 = (v10381 - v9733)
  t267 = (v10388 - v9761)
  t268 = (v10396 - v10404)
  t269 = (v10422 + v10414)
  t270 = (v8960 + v10436)
  t271 = (v10463 + v9761)
  t272 = (v10471 + v10404)
  t273 = (v10495 + v10487)
  t274 = (v10424 * v10363)
  t275 = (v10497 + v10518)
  t276 = (v10597 * v10551)
  t277 = (v10632 - v10623)
  t278 = (v10642 + v10634)
  t279 = (v10663 | v9639)
  t280 = (v10677 | v10570)
  t281 = (v10684 * v10644)
  t282 = (v10697 + v10691)
  t283 = (v10979 - v10986)
  t284 = (v11042 + v10988)
  t285 = (v11044 + v11133)
  t286 = (v10986 + v11148)
  t287 = concat(extract<63:8>(v11420), 0x0)
  t288 = concat(extract<63:8>(v11420), 0x1)
  t289 = (v11524 - v11528)
  t290 = (v11538 + v11530)
  t291 = -(v11560)
  t292 = (v11568 * v11576)
  t293 = (v11578 + v11552)
  t294 = (v11605 | v11612)
  t295 = (v11621 | v11628)
  t296 = (v11646 * v11630)
  t297 = (v11650 + v7397)
  t298 = (v11691 * v11693)
  t299 = (v11699 * v11693)
  t300 = (v11705 + v11701)
  t301 = (v11735 | v11717)
  t302 = (v11737 * v11707)
  t303 = (v11695 + v11744)
  t304 = (v11758 - v11744)
  t305 = (v11707 - v11744)
  t306 = (v11748 + v11782)
  t307 = (v11774 - v11782)
  t308 = (v11796 * v11628)
  t309 = (v11804 + v11788)
  t310 = (v11829 * v11630)
  t311 = (v11915 & 0xffffffffffffff00)
  t312 = (v11939 | v11917)
  t313 = (v11917 - v11913)
  t314 = (v11948 + v11958)
  t315 = (v11968 * v11941)
  t316 = (v11978 + v11974)
  t317 = (v11970 - v11980)
  t318 = -(v12010)
  t319 = (v12018 * v11576)
  t320 = (v12026 + v12002)
  t321 = (v12069 - v12067)
  t322 = (v12060 * v12071)
  t323 = (v12071 - v12079)
  t324 = (v12079 + v12067)
  t325 = (v11133 - v12091)
  t326 = (v12091 + v12107)
  t327 = (v12083 - v12107)
  t328 = (v12119 * v10570)
  t329 = (v12127 + v12111)
  t330 = (v12204 - v12184)
  t331 = (v12194 + v12206)
  t332 = (v12206 + v9852)
  t333 = (v12067 - v12184)
  t334 = (v12252 * v12268)
  t335 = (v12244 + v12270)
  t336 = (v12260 - v12270)
  t337 = (v12290 + v12282)
  t338 = (v12357 - v11880)
  t339 = (v12359 - v12353)
  t340 = (v12377 + v12375)
  t341 = (v12379 * v12268)
  t342 = (v12397 + v12405)
  t343 = (v12450 + v12202)
  t344 = (v12325 + v12202)
  t345 = (v12460 + v12462)
  t346 = (v12442 - v12466)
  t347 = (v12482 + v12474)
  t348 = (v12492 + v12325)
  t349 = (v12494 + v12462)
  t350 = (v12510 + v12502)
  t351 = (v12484 * v12268)
  t352 = (v12512 + v12520)
  t353 = (v12452 + v9715)
  t354 = (v12600 * v12268)
  t355 = (v12590 - v12608)
  t356 = (v12620 + v12612)
  t357 = (v12612 - v12630)
  t358 = (v12644 + v12642)
  t359 = (v12666 + v12658)
  t360 = (v12668 * v10363)
  t361 = (v12688 + v12608)
  t362 = (v12696 + v12630)
  t363 = (v12712 + v12676)
  t364 = (v12728 + v12720)
  t365 = (v12730 + v10522)
  t366 = (v12902 * v12900)
  t367 = (v12908 >> 0x20)
  t368 = (v12917 >> 0x3c)
  t369 = (v12910 >> (zext<64>(extract<7:0>(v12919)) & 0x3f))
  t370 = (v12926 ^ v12904)
  t371 = (v12933 * v12900)
  t372 = (v12940 ^ v12898)
  t373 = (v12951 * v12944)
  t374 = (v12957 ^ v12898)
  t375 = (v12959 ^ v12953)
  t376 = (v12973 * v12944)
  t377 = (v12979 ^ v12975)
  t378 = (v12988 * v12944)
  t379 = (v12994 - v12990)
  t380 = extract<63:56>(v2048)
  t381 = extract<55:48>(v2048)
  t382 = extract<47:40>(v2048)
  t383 = extract<39:32>(v2048)
  t384 = extract<31:24>(v2048)
  t385 = extract<23:16>(v2048)
  t386 = extract<15:8>(v2048)
  t387 = extract<63:56>(v2050)
  t388 = extract<55:48>(v2050)
  t389 = extract<47:40>(v2050)
  t390 = extract<39:32>(v2050)
  t391 = extract<31:24>(v2050)
  t392 = extract<23:16>(v2050)
  t393 = extract<15:8>(v2050)
  t394 = extract<63:56>(v2054)
  t395 = extract<55:48>(v2054)
  t396 = extract<47:40>(v2054)
  t397 = extract<39:32>(v2054)
  t398 = extract<31:24>(v2054)
  t399 = extract<23:16>(v2054)
  t400 = extract<15:8>(v2054)
  t401 = extract<63:56>(v2058)
  t402 = extract<55:48>(v2058)
  t403 = extract<47:40>(v2058)
  t404 = extract<39:32>(v2058)
  t405 = extract<31:24>(v2058)
  t406 = extract<23:16>(v2058)
  t407 = extract<15:8>(v2058)
  t408 = extract<63:56>(v2056)
  t409 = extract<55:48>(v2056)
  t410 = extract<47:40>(v2056)
  t411 = extract<39:32>(v2056)
  t412 = extract<31:24>(v2056)
  t413 = extract<23:16>(v2056)
  t414 = extract<15:8>(v2056)
  t415 = extract<63:56>(v2051)
  t416 = extract<55:48>(v2051)
  t417 = extract<47:40>(v2051)
  t418 = extract<39:32>(v2051)
  t419 = extract<31:24>(v2051)
  t420 = extract<23:16>(v2051)
  t421 = extract<15:8>(v2051)
  t422 = extract<63:56>(v2053)
  t423 = extract<55:48>(v2053)
  t424 = extract<47:40>(v2053)
  t425 = extract<39:32>(v2053)
  t426 = extract<31:24>(v2053)
  t427 = extract<23:16>(v2053)
  t428 = extract<15:8>(v2053)
  t429 = extract<63:56>(v2055)
  t430 = extract<55:48>(v2055)
  t431 = extract<47:40>(v2055)
  t432 = extract<39:32>(v2055)
  t433 = extract<31:24>(v2055)
  t434 = extract<23:16>(v2055)
  t435 = extract<15:8>(v2055)
  t436 = extract<63:56>(v2057)
  t437 = extract<55:48>(v2057)
  t438 = extract<47:40>(v2057)
  t439 = extract<39:32>(v2057)
  t440 = extract<31:24>(v2057)
  t441 = extract<23:16>(v2057)
  t442 = extract<15:8>(v2057)
  t443 = extract<63:56>(v2403)
  t444 = extract<55:48>(v2403)
  t445 = extract<47:40>(v2403)
  t446 = extract<39:32>(v2403)
  t447 = extract<31:24>(v2403)
  t448 = extract<23:16>(v2403)
  t449 = extract<15:8>(v2403)
  t450 = extract<63:56>(v2059)
  t451 = extract<55:48>(v2059)
  t452 = extract<47:40>(v2059)
  t453 = extract<39:32>(v2059)
  t454 = extract<31:24>(v2059)
  t455 = extract<23:16>(v2059)
  t456 = extract<15:8>(v2059)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v3039)
  t465 = extract<55:48>(v3039)
  t466 = extract<47:40>(v3039)
  t467 = extract<39:32>(v3039)
  t468 = extract<31:24>(v3039)
  t469 = extract<23:16>(v3039)
  t470 = extract<15:8>(v3039)
  t471 = extract<63:56>(v4498)
  t472 = extract<55:48>(v4498)
  t473 = extract<47:40>(v4498)
  t474 = extract<39:32>(v4498)
  t475 = extract<31:24>(v4498)
  t476 = extract<23:16>(v4498)
  t477 = extract<15:8>(v4498)
  t478 = extract<63:56>(v4513)
  t479 = extract<55:48>(v4513)
  t480 = extract<47:40>(v4513)
  t481 = extract<39:32>(v4513)
  t482 = extract<31:24>(v4513)
  t483 = extract<23:16>(v4513)
  t484 = extract<15:8>(v4513)
  t485 = extract<31:0>(v4757)
  t486 = extract<31:0>(v4813)
  t487 = extract<31:0>(v4887)
  t488 = extract<63:56>(v4953)
  t489 = extract<55:48>(v4953)
  t490 = extract<47:40>(v4953)
  t491 = extract<39:32>(v4953)
  t492 = extract<31:24>(v4953)
  t493 = extract<23:16>(v4953)
  t494 = extract<15:8>(v4953)
  t495 = extract<31:0>(v4990)
  t496 = extract<63:56>(v5029)
  t497 = extract<55:48>(v5029)
  t498 = extract<47:40>(v5029)
  t499 = extract<39:32>(v5029)
  t500 = extract<31:24>(v5029)
  t501 = extract<23:16>(v5029)
  t502 = extract<15:8>(v5029)
  t503 = extract<63:56>(v5107)
  t504 = extract<55:48>(v5107)
  t505 = extract<47:40>(v5107)
  t506 = extract<39:32>(v5107)
  t507 = extract<31:24>(v5107)
  t508 = extract<23:16>(v5107)
  t509 = extract<15:8>(v5107)
  t510 = (extract<31:0>(v5127) & extract<31:0>(v4971))
  t511 = extract<63:56>(v5130)
  t512 = extract<55:48>(v5130)
  t513 = extract<47:40>(v5130)
  t514 = extract<39:32>(v5130)
  t515 = extract<31:24>(v5129)
  t516 = extract<23:16>(v5129)
  t517 = extract<15:8>(v5129)
  t518 = extract<31:0>(v5165)
  t519 = extract<63:56>(v5204)
  t520 = extract<55:48>(v5204)
  t521 = extract<47:40>(v5204)
  t522 = extract<39:32>(v5204)
  t523 = extract<31:24>(v5204)
  t524 = extract<23:16>(v5204)
  t525 = extract<15:8>(v5204)
  t526 = extract<63:56>(v5384)
  t527 = extract<55:48>(v5384)
  t528 = extract<47:40>(v5384)
  t529 = extract<39:32>(v5384)
  t530 = extract<31:24>(v5384)
  t531 = extract<23:16>(v5384)
  t532 = extract<15:8>(v5384)
  t533 = extract<31:0>(v5443)
  t534 = extract<63:56>(v5693)
  t535 = extract<55:48>(v5693)
  t536 = extract<47:40>(v5693)
  t537 = extract<39:32>(v5693)
  t538 = extract<31:24>(v5693)
  t539 = extract<23:16>(v5693)
  t540 = extract<15:8>(v5693)
  t541 = extract<63:56>(v5701)
  t542 = extract<55:48>(v5701)
  t543 = extract<47:40>(v5701)
  t544 = extract<39:32>(v5701)
  t545 = extract<31:24>(v5701)
  t546 = extract<23:16>(v5701)
  t547 = extract<15:8>(v5701)
  t548 = extract<63:56>(v6017)
  t549 = extract<55:48>(v6017)
  t550 = extract<47:40>(v6017)
  t551 = extract<39:32>(v6017)
  t552 = extract<31:24>(v6017)
  t553 = extract<23:16>(v6017)
  t554 = extract<15:8>(v6017)
  t555 = extract<63:56>(v6120)
  t556 = extract<55:48>(v6120)
  t557 = extract<47:40>(v6120)
  t558 = extract<39:32>(v6120)
  t559 = extract<31:24>(v6120)
  t560 = extract<23:16>(v6120)
  t561 = extract<15:8>(v6120)
  t562 = extract<63:56>(v6176)
  t563 = extract<55:48>(v6176)
  t564 = extract<47:40>(v6176)
  t565 = extract<39:32>(v6176)
  t566 = extract<31:24>(v6176)
  t567 = extract<23:16>(v6176)
  t568 = extract<15:8>(v6176)
  t569 = extract<63:56>(v6195)
  t570 = extract<55:48>(v6195)
  t571 = extract<47:40>(v6195)
  t572 = extract<39:32>(v6195)
  t573 = extract<31:24>(v6195)
  t574 = extract<23:16>(v6195)
  t575 = extract<15:8>(v6195)
  t576 = extract<63:56>(v6407)
  t577 = extract<55:48>(v6407)
  t578 = extract<47:40>(v6407)
  t579 = extract<39:32>(v6407)
  t580 = extract<31:24>(v6407)
  t581 = extract<23:16>(v6407)
  t582 = extract<15:8>(v6407)
  t583 = extract<63:56>(v6534)
  t584 = extract<55:48>(v6534)
  t585 = extract<47:40>(v6534)
  t586 = extract<39:32>(v6534)
  t587 = extract<31:24>(v6534)
  t588 = extract<23:16>(v6534)
  t589 = extract<15:8>(v6534)
  t590 = extract<63:56>(v6815)
  t591 = extract<55:48>(v6815)
  t592 = extract<47:40>(v6815)
  t593 = extract<39:32>(v6815)
  t594 = extract<31:24>(v6815)
  t595 = extract<23:16>(v6815)
  t596 = extract<15:8>(v6815)
  t597 = extract<63:56>(v6842)
  t598 = extract<55:48>(v6842)
  t599 = extract<47:40>(v6842)
  t600 = extract<39:32>(v6842)
  t601 = extract<31:24>(v6842)
  t602 = extract<23:16>(v6842)
  t603 = extract<15:8>(v6842)
  t604 = extract<63:56>(v6855)
  t605 = extract<55:48>(v6855)
  t606 = extract<47:40>(v6855)
  t607 = extract<39:32>(v6855)
  t608 = extract<31:24>(v6855)
  t609 = extract<23:16>(v6855)
  t610 = extract<15:8>(v6855)
  t611 = extract<63:56>(v6868)
  t612 = extract<55:48>(v6868)
  t613 = extract<47:40>(v6868)
  t614 = extract<39:32>(v6868)
  t615 = extract<31:24>(v6868)
  t616 = extract<23:16>(v6868)
  t617 = extract<15:8>(v6868)
  t618 = extract<63:56>(v6881)
  t619 = extract<55:48>(v6881)
  t620 = extract<47:40>(v6881)
  t621 = extract<39:32>(v6881)
  t622 = extract<31:24>(v6881)
  t623 = extract<23:16>(v6881)
  t624 = extract<15:8>(v6881)
  t625 = extract<63:56>(v7005)
  t626 = extract<55:48>(v7005)
  t627 = extract<47:40>(v7005)
  t628 = extract<39:32>(v7005)
  t629 = extract<31:24>(v7005)
  t630 = extract<23:16>(v7005)
  t631 = extract<15:8>(v7005)
  t632 = extract<63:56>(v7018)
  t633 = extract<55:48>(v7018)
  t634 = extract<47:40>(v7018)
  t635 = extract<39:32>(v7018)
  t636 = extract<31:24>(v7018)
  t637 = extract<23:16>(v7018)
  t638 = extract<15:8>(v7018)
  t639 = extract<63:56>(v7031)
  t640 = extract<55:48>(v7031)
  t641 = extract<47:40>(v7031)
  t642 = extract<39:32>(v7031)
  t643 = extract<31:24>(v7031)
  t644 = extract<23:16>(v7031)
  t645 = extract<15:8>(v7031)
  t646 = extract<63:56>(v7044)
  t647 = extract<55:48>(v7044)
  t648 = extract<47:40>(v7044)
  t649 = extract<39:32>(v7044)
  t650 = extract<31:24>(v7044)
  t651 = extract<23:16>(v7044)
  t652 = extract<15:8>(v7044)
  t653 = extract<63:56>(v7057)
  t654 = extract<55:48>(v7057)
  t655 = extract<47:40>(v7057)
  t656 = extract<39:32>(v7057)
  t657 = extract<31:24>(v7057)
  t658 = extract<23:16>(v7057)
  t659 = extract<15:8>(v7057)
  t660 = extract<63:56>(v7070)
  t661 = extract<55:48>(v7070)
  t662 = extract<47:40>(v7070)
  t663 = extract<39:32>(v7070)
  t664 = extract<31:24>(v7070)
  t665 = extract<23:16>(v7070)
  t666 = extract<15:8>(v7070)
  t667 = extract<31:0>(v9341)
  t668 = extract<31:0>(v9397)
  t669 = extract<31:0>(v9469)
  t670 = extract<31:0>(v9574)
  t671 = (v9613 - v9620)
  t672 = (((v9546 == 1) ? 0x1 : 0x0) & v7475)
  t673 = zext<?>(v9634)
  t674 = (extract<31:0>(v9632) & v9635)
  t675 = extract<63:56>(v9639)
  t676 = extract<55:48>(v9639)
  t677 = extract<47:40>(v9639)
  t678 = extract<39:32>(v9639)
  t679 = extract<31:24>(v9638)
  t680 = extract<23:16>(v9638)
  t681 = extract<15:8>(v9638)
  t682 = extract<31:0>(v9676)
  t683 = extract<63:56>(v9715)
  t684 = extract<55:48>(v9715)
  t685 = extract<47:40>(v9715)
  t686 = extract<39:32>(v9715)
  t687 = extract<31:24>(v9715)
  t688 = extract<23:16>(v9715)
  t689 = extract<15:8>(v9715)
  t690 = extract<31:0>(v9820)
  t691 = extract<63:56>(v9894)
  t692 = extract<55:48>(v9894)
  t693 = extract<47:40>(v9894)
  t694 = extract<39:32>(v9894)
  t695 = extract<31:24>(v9894)
  t696 = extract<23:16>(v9894)
  t697 = extract<15:8>(v9894)
  t698 = extract<31:0>(v9964)
  t699 = extract<31:0>(v10024)
  t700 = (v10090 - v10097)
  t701 = extract<31:0>(v10135)
  t702 = (extract<31:0>(v10114) & 0x1)
  t703 = (v10184 - v10191)
  t704 = extract<31:0>(v10229)
  t705 = (v10285 - v10292)
  t706 = extract<31:0>(v10326)
  t707 = (extract<31:0>(v10309) & extract<31:0>(v10208))
  t708 = (v10354 & v10165)
  t709 = extract<63:56>(v10436)
  t710 = extract<55:48>(v10436)
  t711 = extract<47:40>(v10436)
  t712 = extract<39:32>(v10436)
  t713 = extract<31:24>(v10436)
  t714 = extract<23:16>(v10436)
  t715 = extract<15:8>(v10436)
  t716 = extract<63:56>(v10363)
  t717 = extract<55:48>(v10363)
  t718 = extract<47:40>(v10363)
  t719 = extract<39:32>(v10363)
  t720 = extract<31:24>(v10362)
  t721 = extract<23:16>(v10362)
  t722 = extract<15:8>(v10362)
  t723 = extract<63:56>(v10522)
  t724 = extract<55:48>(v10522)
  t725 = extract<47:40>(v10522)
  t726 = extract<39:32>(v10522)
  t727 = extract<31:24>(v10522)
  t728 = extract<23:16>(v10522)
  t729 = extract<15:8>(v10522)
  t730 = extract<63:56>(v10570)
  t731 = extract<55:48>(v10570)
  t732 = extract<47:40>(v10570)
  t733 = extract<39:32>(v10570)
  t734 = extract<63:56>(v10705)
  t735 = extract<55:48>(v10705)
  t736 = extract<47:40>(v10705)
  t737 = extract<39:32>(v10705)
  t738 = extract<31:24>(v10705)
  t739 = extract<23:16>(v10705)
  t740 = extract<15:8>(v10705)
  t741 = extract<63:56>(v10724)
  t742 = extract<55:48>(v10724)
  t743 = extract<47:40>(v10724)
  t744 = extract<39:32>(v10724)
  t745 = extract<31:24>(v10724)
  t746 = extract<23:16>(v10724)
  t747 = extract<15:8>(v10724)
  t748 = extract<63:56>(v11152)
  t749 = extract<55:48>(v11152)
  t750 = extract<47:40>(v11152)
  t751 = extract<39:32>(v11152)
  t752 = extract<31:24>(v11152)
  t753 = extract<23:16>(v11152)
  t754 = extract<15:8>(v11152)
  t755 = extract<63:56>(v11394)
  t756 = extract<55:48>(v11394)
  t757 = extract<47:40>(v11394)
  t758 = extract<39:32>(v11394)
  t759 = extract<31:24>(v11394)
  t760 = extract<23:16>(v11394)
  t761 = extract<15:8>(v11394)
  t762 = extract<63:56>(v11407)
  t763 = extract<55:48>(v11407)
  t764 = extract<47:40>(v11407)
  t765 = extract<39:32>(v11407)
  t766 = extract<31:24>(v11407)
  t767 = extract<23:16>(v11407)
  t768 = extract<15:8>(v11407)
  t769 = extract<63:56>(v11420)
  t770 = extract<55:48>(v11420)
  t771 = extract<47:40>(v11420)
  t772 = extract<39:32>(v11420)
  t773 = extract<31:24>(v11420)
  t774 = extract<23:16>(v11420)
  t775 = extract<15:8>(v11420)
  t776 = extract<63:56>(v11582)
  t777 = extract<55:48>(v11582)
  t778 = extract<47:40>(v11582)
  t779 = extract<39:32>(v11582)
  t780 = extract<31:24>(v11582)
  t781 = extract<23:16>(v11582)
  t782 = extract<15:8>(v11582)
  t783 = extract<63:56>(v11654)
  t784 = extract<55:48>(v11654)
  t785 = extract<47:40>(v11654)
  t786 = extract<39:32>(v11654)
  t787 = extract<31:24>(v11654)
  t788 = extract<23:16>(v11654)
  t789 = extract<15:8>(v11654)
  t790 = extract<63:56>(v11717)
  t791 = extract<55:48>(v11717)
  t792 = extract<47:40>(v11717)
  t793 = extract<39:32>(v11717)
  t794 = extract<63:56>(v11808)
  t795 = extract<55:48>(v11808)
  t796 = extract<47:40>(v11808)
  t797 = extract<39:32>(v11808)
  t798 = extract<31:24>(v11808)
  t799 = extract<23:16>(v11808)
  t800 = extract<15:8>(v11808)
  t801 = extract<63:56>(v11841)
  t802 = extract<55:48>(v11841)
  t803 = extract<47:40>(v11841)
  t804 = extract<39:32>(v11841)
  t805 = extract<31:24>(v11841)
  t806 = extract<23:16>(v11841)
  t807 = extract<15:8>(v11841)
  t808 = extract<63:56>(v12030)
  t809 = extract<55:48>(v12030)
  t810 = extract<47:40>(v12030)
  t811 = extract<39:32>(v12030)
  t812 = extract<31:24>(v12030)
  t813 = extract<23:16>(v12030)
  t814 = extract<15:8>(v12030)
  t815 = extract<63:56>(v12131)
  t816 = extract<55:48>(v12131)
  t817 = extract<47:40>(v12131)
  t818 = extract<39:32>(v12131)
  t819 = extract<31:24>(v12131)
  t820 = extract<23:16>(v12131)
  t821 = extract<15:8>(v12131)
  t822 = extract<63:56>(v12306)
  t823 = extract<55:48>(v12306)
  t824 = extract<47:40>(v12306)
  t825 = extract<39:32>(v12306)
  t826 = extract<31:24>(v12306)
  t827 = extract<23:16>(v12306)
  t828 = extract<15:8>(v12306)
  t829 = extract<63:56>(v12409)
  t830 = extract<55:48>(v12409)
  t831 = extract<47:40>(v12409)
  t832 = extract<39:32>(v12409)
  t833 = extract<31:24>(v12409)
  t834 = extract<23:16>(v12409)
  t835 = extract<15:8>(v12409)
  t836 = extract<63:56>(v12524)
  t837 = extract<55:48>(v12524)
  t838 = extract<47:40>(v12524)
  t839 = extract<39:32>(v12524)
  t840 = extract<31:24>(v12524)
  t841 = extract<23:16>(v12524)
  t842 = extract<15:8>(v12524)
  t843 = extract<63:56>(v12543)
  t844 = extract<55:48>(v12543)
  t845 = extract<47:40>(v12543)
  t846 = extract<39:32>(v12543)
  t847 = extract<31:24>(v12543)
  t848 = extract<23:16>(v12543)
  t849 = extract<15:8>(v12543)
  t850 = extract<63:56>(v12794)
  t851 = extract<55:48>(v12794)
  t852 = extract<47:40>(v12794)
  t853 = extract<39:32>(v12794)
  t854 = extract<31:24>(v12794)
  t855 = extract<23:16>(v12794)
  t856 = extract<15:8>(v12794)
  t857 = extract<63:56>(v12826)
  t858 = extract<55:48>(v12826)
  t859 = extract<47:40>(v12826)
  t860 = extract<39:32>(v12826)
  t861 = extract<31:24>(v12826)
  t862 = extract<23:16>(v12826)
  t863 = extract<15:8>(v12826)
  t864 = extract<63:56>(v12824)
  t865 = extract<55:48>(v12824)
  t866 = extract<47:40>(v12824)
  t867 = extract<39:32>(v12824)
  t868 = extract<31:24>(v12824)
  t869 = extract<23:16>(v12824)
  t870 = extract<15:8>(v12824)
  t871 = extract<7:0>(v12990)
  t872 = (0x2 * extract<7:0>(v12990))
  t873 = (0x3 * extract<7:0>(v12990))
  t874 = (0x4 * extract<7:0>(v12990))
  t875 = (0x5 * extract<7:0>(v12990))
  t876 = (0x6 * extract<7:0>(v12990))
  t877 = (0x7 * extract<7:0>(v12990))
  t878 = (0x8 * extract<7:0>(v12990))
  t879 = (0x9 * extract<7:0>(v12990))
  t880 = (0xa * extract<7:0>(v12990))
  t881 = (0xb * extract<7:0>(v12990))
  t882 = (0xc * extract<7:0>(v12990))
  t883 = (0xd * extract<7:0>(v12990))
  t884 = (0xe * extract<7:0>(v12990))
  t885 = (0xf * extract<7:0>(v12990))
  t886 = (0x10 * extract<7:0>(v12990))
  t887 = (0x11 * extract<7:0>(v12990))
  t888 = (0x12 * extract<7:0>(v12990))
  t889 = (0x13 * extract<7:0>(v12990))
  t890 = (0x14 * extract<7:0>(v12990))
  t891 = (0x15 * extract<7:0>(v12990))
  t892 = (0x16 * extract<7:0>(v12990))
  t893 = (0x17 * extract<7:0>(v12990))
  t894 = (0x18 * extract<7:0>(v12990))
  t895 = (0x19 * extract<7:0>(v12990))
  t896 = (0x1a * extract<7:0>(v12990))
  t897 = (0x1b * extract<7:0>(v12990))
  t898 = (0x1c * extract<7:0>(v12990))
  t899 = (0x1d * extract<7:0>(v12990))
  t900 = (0x1e * extract<7:0>(v12990))
  t901 = (0x1f * extract<7:0>(v12990))
  t902 = (0x20 * extract<7:0>(v12990))
  t903 = (0x21 * extract<7:0>(v12990))
  t904 = (0x22 * extract<7:0>(v12990))
  t905 = (0x23 * extract<7:0>(v12990))
  t906 = (0x24 * extract<7:0>(v12990))
  t907 = (0x25 * extract<7:0>(v12990))
  t908 = (0x26 * extract<7:0>(v12990))
  t909 = (0x27 * extract<7:0>(v12990))
  t910 = (0x28 * extract<7:0>(v12990))
  t911 = (0x29 * extract<7:0>(v12990))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e4b0a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14275dfa3: mov rbp, rsp
    rbp = v2809;

    // 0x14275dfad: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14275dfb5: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v2755;

    // 0x14275dfbd: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x14275dfd7: mov r13, rdx
    r13 = v2854;

    // 0x14275dff2: sub rax, rdx
    rax = t1;

    // 0x14275dff5: add rax, rcx
    rax = t2;

    // 0x14275e002: add rcx, rax
    rcx = t3;

    // 0x14275e005: mov rax, rcx
    rax = v2898;

    // 0x14275e012: mov r8, rdi
    r8 = v2833;

    // 0x14275e015: mov r9, rdi
    r9 = v2833;

    // 0x14275e023: mov rdx, r8
    rdx = v2932;

    // 0x14275e033: mov r11, r8
    r11 = v2932;

    // 0x14275e057: mov rdx, r9
    rdx = v3002;

    // 0x14275e05e: mov r10, r9
    r10 = v3002;

    // 0x14275e066: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x14275e06e: mov rdi, r12
    rdi = v2673;

    // 0x14275e076: imul rax, r13
    rax = v2906;

    // 0x14275e082: xor r10, r9
    r10 = v3002;

    // 0x14275e09c: mov r13, r14
    r13 = v2835;

    // 0x14275e0c9: mov r10, r15
    r10 = v3026;

    // 0x14275e0cc: mov r9, r15
    r9 = v3026;

    // 0x14275e0cf: xor r9, r8
    r9 = v3149;

    // 0x14275e0d6: mov rsi, r9
    rsi = v3162;

    // 0x14275e0e8: mov rax, r9
    rax = v3162;

    // 0x14275e100: xor r15, r14
    r15 = v3212;

    // 0x14275e107: mov rsi, r15
    rsi = v3221;

    // 0x14275e10e: mov rbx, r15
    rbx = v3221;

    // 0x14275e137: mov r9, r10
    r9 = v3151;

    // 0x14275e13a: xor r9, r8
    r9 = v3283;

    // 0x14275e141: mov rsi, r9
    rsi = v3294;

    // 0x14275e148: mov r14, r9
    r14 = v3294;

    // 0x14275e195: mov r9, r10
    r9 = v3151;

    // 0x14275e198: xor r9, r8
    r9 = v3387;

    // 0x14275e19f: mov rsi, r9
    rsi = v3398;

    // 0x14275e1a6: mov r14, r9
    r14 = v3398;

    // 0x14275e1d3: mov r14, rsi
    r14 = v3473;

    // 0x14275e1da: mov r12, rdi
    r12 = v3028;

    // 0x14275e1e7: mov r9, rax
    r9 = v3477;

    // 0x14275e1ea: mov r15, rax
    r15 = v3477;

    // 0x14275e1f4: mov rsi, r9
    rsi = v3494;

    // 0x14275e206: mov rdx, r9
    rdx = v3494;

    // 0x14275e22e: mov r9, r15
    r9 = v3485;

    // 0x14275e238: mov rsi, r9
    rsi = v3597;

    // 0x14275e23f: mov rbx, r9
    rbx = v3597;

    // 0x14275e26d: mov rbx, r15
    rbx = v3485;

    // 0x14275e27e: mov rsi, rbx
    rsi = v3679;

    // 0x14275e285: mov r14, rbx
    r14 = v3679;

    // 0x14275e2b3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2854;

    // 0x14275e2ca: mov r14, r15
    r14 = v3485;

    // 0x14275e2d4: mov rsi, r14
    rsi = v3781;

    // 0x14275e2db: mov r15, r14
    r15 = v3781;

    // 0x14275e310: mov r13, rsi
    r13 = v3855;

    // 0x14275e321: mov r8, r10
    r8 = v3151;

    // 0x14275e324: xor r8, r14
    r8 = v3875;

    // 0x14275e32b: mov rsi, r8
    rsi = v3886;

    // 0x14275e332: mov rbx, r8
    rbx = v3886;

    // 0x14275e34c: mov r8, r12
    r8 = v3479;

    // 0x14275e34f: mov rdx, r10
    rdx = v3151;

    // 0x14275e352: mov r12, r10
    r12 = v3151;

    // 0x14275e355: xor r12, r15
    r12 = v3926;

    // 0x14275e35c: mov rsi, r12
    rsi = v3941;

    // 0x14275e363: mov r10, r12
    r10 = v3941;

    // 0x14275e38a: mov r15, rdx
    r15 = v3930;

    // 0x14275e391: xor r15, r14
    r15 = v3998;

    // 0x14275e398: mov rsi, r15
    rsi = v4020;

    // 0x14275e39f: mov r12, r15
    r12 = v4020;

    // 0x14275e3c3: mov rax, r10
    rax = v3987;

    // 0x14275e3dd: or rsi, rcx
    rsi = v4059;

    // 0x14275e3f0: mov r14, rdx
    r14 = v3930;

    // 0x14275e3f3: xor r14, r10
    r14 = v4122;

    // 0x14275e3fa: mov rsi, r14
    rsi = v4133;

    // 0x14275e401: mov r15, r14
    r15 = v4133;

    // 0x14275e432: mov rax, rdx
    rax = v4200;

    // 0x14275e439: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3096;

    // 0x14275e445: or rcx, qword ptr [rbp - 0x28]
    rcx = v3106;

    // 0x14275e451: or r13, rdx
    r13 = v4240;

    // 0x14275e45b: or rcx, qword ptr [rbp - 0x48]
    rcx = v3557;

    // 0x14275e45f: or rcx, r13
    rcx = v4253;

    // 0x14275e46f: imul rdx, rcx
    rdx = v4292;

    // 0x14275e480: mov rbx, rax
    rbx = v4300;

    // 0x14275e48d: imul rdx, rcx
    rdx = v4310;

    // 0x14275e4a8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2833;

    // 0x14275e4ac: mov r9, rdi
    r9 = v4328;

    // 0x14275e4b6: mov rsi, r9
    rsi = v4339;

    // 0x14275e4bd: mov r10, r9
    r10 = v4339;

    // 0x14275e4cc: shr r10, cl
    r10 = v4358;

    // 0x14275e4e6: mov r14, rcx
    r14 = v4394;

    // 0x14275e4fa: mov r9, rdi
    r9 = v4328;

    // 0x14275e504: mov rsi, r9
    rsi = v4425;

    // 0x14275e50b: mov r10, r9
    r10 = v4425;

    // 0x14275e519: xor r10, r9
    r10 = v4425;

    // 0x14275e530: mov rsi, rcx
    rsi = v4478;

    // 0x14275e53a: imul rbx, qword ptr [r8 + 0x88]
    rbx = v2058;

    // 0x14275e549: imul rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x14275e558: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x14275e569: mov rax, rcx
    rax = v4541;

    // 0x14275e56c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3069;

    // 0x14275e57a: mov rdx, qword ptr [r8 + 0xa8]
    rdx = v2315;

    // 0x14275e59a: mov rcx, rsi
    rcx = v4485;

    // 0x14275e5ad: mov rax, rdi
    rax = v4328;

    // 0x14275e5b7: mov rsi, rax
    rsi = v4643;

    // 0x14275e5be: mov r14, rax
    r14 = v4643;

    // 0x14275e5cc: xor r14, rax
    r14 = v4643;

    // 0x14275e5f4: mov r10, rax
    r10 = v4718;

    // 0x14275e5fb: mov r11, qword ptr [r8 + 0x50]
    r11 = v2054;

    // 0x14275e609: mov rdi, r11
    rdi = v4738;

    // 0x14275e60c: xor rdi, rdx
    rdi = t4;

    // 0x14275e60f: imul rdi, rdx
    rdi = t5;

    // 0x14275e613: mov rsi, rdi
    rsi = v4751;

    // 0x14275e616: shr rsi, 0x3c
    rsi = t6;

    // 0x14275e61a: mov r12, rdi
    r12 = v4751;

    // 0x14275e620: shr r12, cl
    r12 = t7;

    // 0x14275e623: mov ecx, esi
    rcx = t8;

    // 0x14275e625: shr r12, cl
    r12 = t9;

    // 0x14275e628: xor r12, rdi
    r12 = t10;

    // 0x14275e62b: imul r12, rdx
    r12 = t11;

    // 0x14275e639: mov rdi, r11
    rdi = v4738;

    // 0x14275e63c: xor rdi, rdx
    rdi = t12;

    // 0x14275e63f: imul rdi, rdx
    rdi = t13;

    // 0x14275e643: mov rsi, rdi
    rsi = v4807;

    // 0x14275e646: shr rsi, 0x3c
    rsi = t14;

    // 0x14275e64a: mov rbx, rdi
    rbx = v4807;

    // 0x14275e653: shr rbx, cl
    rbx = t15;

    // 0x14275e656: mov ecx, esi
    rcx = t16;

    // 0x14275e658: shr rbx, cl
    rbx = t17;

    // 0x14275e65b: xor rbx, rdi
    rbx = t18;

    // 0x14275e65e: imul rbx, rdx
    rbx = t19;

    // 0x14275e662: xor rbx, r12
    rbx = t20;

    // 0x14275e66f: xor rdi, rbx
    rdi = t21;

    // 0x14275e67c: mov rbx, r11
    rbx = v4738;

    // 0x14275e67f: xor rbx, rdx
    rbx = t22;

    // 0x14275e682: imul rbx, rdx
    rbx = t23;

    // 0x14275e686: mov rsi, rbx
    rsi = v4881;

    // 0x14275e689: shr rsi, 0x3c
    rsi = t24;

    // 0x14275e68d: mov r14, rbx
    r14 = v4881;

    // 0x14275e693: shr r14, cl
    r14 = t25;

    // 0x14275e696: mov ecx, esi
    rcx = t26;

    // 0x14275e698: shr r14, cl
    r14 = t27;

    // 0x14275e69b: xor r14, rbx
    r14 = t28;

    // 0x14275e69e: imul r14, rdx
    r14 = t29;

    // 0x14275e6a2: xor r14, r12
    r14 = t30;

    // 0x14275e6af: xor rcx, r14
    rcx = t31;

    // 0x14275e6b8: or rcx, rdi
    rcx = t32;

    // 0x14275e6c2: sete dl
    rdx = t33;

    // 0x14275e6cf: mov rbx, r11
    rbx = v4738;

    // 0x14275e6d2: xor rbx, rdi
    rbx = t34;

    // 0x14275e6d5: imul rbx, rdi
    rbx = t35;

    // 0x14275e6d9: mov rsi, rbx
    rsi = v4984;

    // 0x14275e6dc: shr rsi, 0x3c
    rsi = t36;

    // 0x14275e6e0: mov r14, rbx
    r14 = v4984;

    // 0x14275e6e6: shr r14, cl
    r14 = t37;

    // 0x14275e6e9: mov ecx, esi
    rcx = t38;

    // 0x14275e6eb: shr r14, cl
    r14 = t39;

    // 0x14275e6f5: mov rcx, qword ptr [r8 + 8]
    rcx = v2048;

    // 0x14275e6fd: mov rcx, qword ptr [r8 + 0xc0]
    rcx = v2390;

    // 0x14275e70b: mov r15, qword ptr [r8 + 0x198]
    r15 = v2729;

    // 0x14275e712: mov rcx, qword ptr [r8 + 0x1a0]
    rcx = v2742;

    // 0x14275e727: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3039;

    // 0x14275e72b: mov r8, qword ptr [rbp - 0x50]
    r8 = v3930;

    // 0x14275e733: xor r14, rbx
    r14 = t40;

    // 0x14275e736: imul r14, rdi
    r14 = t41;

    // 0x14275e73a: xor r14, r12
    r14 = t42;

    // 0x14275e747: xor rcx, r14
    rcx = t43;

    // 0x14275e753: sete cl
    rcx = t44;

    // 0x14275e756: and ecx, edx
    rcx = t45;

    // 0x14275e758: mov r10, rcx
    r10 = v5130;

    // 0x14275e769: xor r11, rdi
    r11 = t46;

    // 0x14275e76c: imul r11, rdi
    r11 = t47;

    // 0x14275e770: mov rsi, r11
    rsi = v5159;

    // 0x14275e773: shr rsi, 0x3c
    rsi = t48;

    // 0x14275e777: mov rdx, r11
    rdx = v5159;

    // 0x14275e77c: shr rdx, cl
    rdx = t49;

    // 0x14275e77f: mov ecx, esi
    rcx = t50;

    // 0x14275e781: shr rdx, cl
    rdx = t51;

    // 0x14275e784: xor rdx, r11
    rdx = t52;

    // 0x14275e787: imul rdx, rdi
    rdx = t53;

    // 0x14275e78b: xor rdx, r12
    rdx = t54;

    // 0x14275e792: mov rax, rdx
    rax = v5204;

    // 0x14275e795: sub rax, r9
    rax = v5222;

    // 0x14275e7a2: add r11, rax
    r11 = t55;

    // 0x14275e7a5: imul r11, r10
    r11 = t56;

    // 0x14275e7a9: add r11, r9
    r11 = v5242;

    // 0x14275e7b6: mov r9, r8
    r9 = v5074;

    // 0x14275e7b9: mov r10, r8
    r10 = v5074;

    // 0x14275e7bc: xor r9, rdi
    r9 = v5254;

    // 0x14275e7c3: mov rax, r9
    rax = v5267;

    // 0x14275e7ca: mov rsi, r9
    rsi = v5267;

    // 0x14275e7cd: mov cl, byte ptr [rbp - 0x10]
    rcx = t57;

    // 0x14275e7e6: mov rax, qword ptr [rbp - 0x38]
    rax = v3136;

    // 0x14275e7fb: sub rdi, r11
    rdi = t58;

    // 0x14275e7fe: imul rdi, rax
    rdi = v5340;

    // 0x14275e802: mov rax, rsi
    rax = v5311;

    // 0x14275e805: sub rax, r11
    rax = t59;

    // 0x14275e808: sub rax, rdi
    rax = t60;

    // 0x14275e815: add r14, rax
    r14 = t61;

    // 0x14275e81d: lea rax, [rdi + r14]
    rax = v5348;

    // 0x14275e825: add rax, r11
    rax = t62;

    // 0x14275e832: sub rbx, rax
    rbx = t63;

    // 0x14275e83f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3485;

    // 0x14275e84d: mov rax, rcx
    rax = v5426;

    // 0x14275e854: mov r12, rcx
    r12 = v5426;

    // 0x14275e857: mov r8, rcx
    r8 = v5426;

    // 0x14275e85a: mov dl, byte ptr [rbp - 1]
    rdx = t64;

    // 0x14275e85d: mov ecx, edx
    rcx = t65;

    // 0x14275e875: imul rbx, qword ptr [rbp - 0x18]
    rbx = v5407;

    // 0x14275e87a: sub r12, r11
    r12 = t66;

    // 0x14275e87d: sub r12, rdi
    r12 = t67;

    // 0x14275e880: sub r12, r14
    r12 = v5494;

    // 0x14275e883: sub r12, rbx
    r12 = t68;

    // 0x14275e890: add r13, r12
    r13 = t69;

    // 0x14275e89d: xor r10, r12
    r10 = v5528;

    // 0x14275e8a4: mov r8, r10
    r8 = v5537;

    // 0x14275e8ab: mov r9, r10
    r9 = v5537;

    // 0x14275e8ae: mov ecx, edx
    rcx = t70;

    // 0x14275e8c7: mov rax, r9
    rax = v5582;

    // 0x14275e8ca: sub rax, r11
    rax = t71;

    // 0x14275e8cd: sub rax, rdi
    rax = t72;

    // 0x14275e8d0: sub rax, r14
    rax = v5599;

    // 0x14275e8d8: sub rax, rbx
    rax = t73;

    // 0x14275e8db: sub rax, r13
    rax = v5619;

    // 0x14275e8e8: add rcx, rax
    rcx = t74;

    // 0x14275e8eb: add r11, qword ptr [rbp - 0x28]
    r11 = t75;

    // 0x14275e8ef: add r11, qword ptr [rbp - 0x10]
    r11 = t76;

    // 0x14275e8f3: add r11, rbx
    r11 = t77;

    // 0x14275e8f6: add r11, r13
    r11 = v5661;

    // 0x14275e903: add rax, r11
    rax = t78;

    // 0x14275e906: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4200;

    // 0x14275e90a: imul rcx, rdx
    rcx = v5637;

    // 0x14275e90e: add rax, rcx
    rax = t79;

    // 0x14275e911: mov r13, rax
    r13 = v5693;

    // 0x14275e959: mov r10, r8
    r10 = v5818;

    // 0x14275e960: or rcx, r10
    rcx = v5775;

    // 0x14275e9a3: or r8, rcx
    r8 = v5913;

    // 0x14275e9a6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5320;

    // 0x14275e9aa: mov rdi, rbx
    rdi = v5944;

    // 0x14275e9ad: mov r14, qword ptr [rbp - 0x48]
    r14 = v3557;

    // 0x14275e9b1: or rdi, r14
    rdi = v5946;

    // 0x14275e9c0: mov rax, qword ptr [rbp - 0x70]
    rax = v5107;

    // 0x14275e9c4: or rax, qword ptr [rbp - 0x90]
    rax = t80;

    // 0x14275e9cb: setne cl
    rcx = t81;

    // 0x14275e9d1: or rcx, rdi
    rcx = v5964;

    // 0x14275e9d4: mov rax, qword ptr [rbp - 0x80]
    rax = v5029;

    // 0x14275e9d8: sub rax, r8
    rax = t82;

    // 0x14275e9db: imul rax, rcx
    rax = v6005;

    // 0x14275e9df: add rax, r8
    rax = t83;

    // 0x14275e9ec: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5057;

    // 0x14275ea05: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4696;

    // 0x14275ea13: mov r10, qword ptr [rbp - 0x40]
    r10 = v3096;

    // 0x14275ea2f: mov r12, qword ptr [rbp - 0x98]
    r12 = v3928;

    // 0x14275ea3f: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4498;

    // 0x14275ea51: add r11, qword ptr [rbp - 0x50]
    r11 = v6035;

    // 0x14275ea55: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5130;

    // 0x14275ea59: or rcx, rdx
    rcx = t84;

    // 0x14275ea5c: imul r15, rcx
    r15 = t85;

    // 0x14275ea60: add r8, r15
    r8 = t86;

    // 0x14275ea63: sub r11, r15
    r11 = t87;

    // 0x14275ea66: imul r11, rdi
    r11 = v6164;

    // 0x14275ea6a: add r11, r8
    r11 = t88;

    // 0x14275ea75: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4513;

    // 0x14275eaa5: imul r8, rcx
    r8 = t89;

    // 0x14275eaa9: mov r10, qword ptr [rbp - 0x60]
    r10 = v3069;

    // 0x14275eaad: add r10, r8
    r10 = t90;

    // 0x14275eab0: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4564;

    // 0x14275eab7: sub r13, r8
    r13 = t91;

    // 0x14275eac4: sub rcx, r10
    rcx = t92;

    // 0x14275eac7: imul rcx, rbx
    rcx = v6261;

    // 0x14275eacb: mov rax, rbx
    rax = v5944;

    // 0x14275eace: sub r13, rcx
    r13 = t93;

    // 0x14275eadb: add rdi, r13
    rdi = t94;

    // 0x14275eade: mov r11, r14
    r11 = v5948;

    // 0x14275eae5: lea r8, [r10 + rcx]
    r8 = t95;

    // 0x14275eae9: mov rbx, r10
    rbx = v6241;

    // 0x14275eaec: add r8, rdi
    r8 = v6299;

    // 0x14275eaf9: sub r10, r8
    r10 = t96;

    // 0x14275eafc: mov r15, qword ptr [rbp - 0x18]
    r15 = v4240;

    // 0x14275eb00: imul r10, r15
    r10 = v6313;

    // 0x14275eb04: sub r13, rdi
    r13 = v6275;

    // 0x14275eb07: sub r13, r10
    r13 = t97;

    // 0x14275eb14: add r8, r13
    r8 = t98;

    // 0x14275eb17: mov r13, qword ptr [rbp - 0x28]
    r13 = v4528;

    // 0x14275eb1b: add rbx, r13
    rbx = t99;

    // 0x14275eb1e: add rbx, rcx
    rbx = t100;

    // 0x14275eb21: mov rcx, rbx
    rcx = v6363;

    // 0x14275eb24: add rcx, rdi
    rcx = v6371;

    // 0x14275eb27: add rcx, r10
    rcx = t101;

    // 0x14275eb2a: mov rdi, rcx
    rdi = v6381;

    // 0x14275eb37: add rcx, rdi
    rcx = t102;

    // 0x14275eb3a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4200;

    // 0x14275eb3e: imul r8, rbx
    r8 = v6345;

    // 0x14275eb42: add rcx, r8
    rcx = t103;

    // 0x14275eb57: add rcx, qword ptr [rbp - 0x30]
    rcx = t104;

    // 0x14275eb5b: mov r8, rdx
    r8 = v6143;

    // 0x14275eb5e: imul rcx, rdx
    rcx = t105;

    // 0x14275eb62: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5042;

    // 0x14275eb69: add rcx, r14
    rcx = t106;

    // 0x14275eb6c: sub rsi, rcx
    rsi = t107;

    // 0x14275eb79: add rdx, rsi
    rdx = t108;

    // 0x14275eb80: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4541;

    // 0x14275eb87: sub rsi, rcx
    rsi = t109;

    // 0x14275eb8a: sub rsi, rdx
    rsi = v6476;

    // 0x14275eb8d: mov rdi, rsi
    rdi = v6484;

    // 0x14275eb9a: add rsi, rdi
    rsi = t110;

    // 0x14275eb9d: add rcx, r13
    rcx = t111;

    // 0x14275eba0: add rcx, rdx
    rcx = v6504;

    // 0x14275ebad: add rdx, rcx
    rdx = t112;

    // 0x14275ebb0: imul rsi, rbx
    rsi = v6496;

    // 0x14275ebb4: add rdx, rsi
    rdx = t113;

    // 0x14275ebf3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4718;

    // 0x14275ec13: add rdx, rsi
    rdx = v6609;

    // 0x14275ec16: imul rdx, r8
    rdx = t114;

    // 0x14275ec1a: sub rsi, rdx
    rsi = t115;

    // 0x14275ec27: add rdi, rsi
    rdi = t116;

    // 0x14275ec2a: imul rdi, rax
    rdi = v6633;

    // 0x14275ec2e: sub rsi, rdi
    rsi = t117;

    // 0x14275ec3b: add r8, rsi
    r8 = t118;

    // 0x14275ec42: sub rsi, r8
    rsi = v6645;

    // 0x14275ec4f: add r9, rsi
    r9 = t119;

    // 0x14275ec52: imul r9, r15
    r9 = v6677;

    // 0x14275ec56: sub rsi, r9
    rsi = t120;

    // 0x14275ec63: add r10, rsi
    r10 = t121;

    // 0x14275ec6b: sub rsi, r10
    rsi = v6689;

    // 0x14275ec78: add r11, rsi
    r11 = t122;

    // 0x14275ec7b: imul r11, rbx
    r11 = v6721;

    // 0x14275ec7f: add rcx, r14
    rcx = v6442;

    // 0x14275ec82: add rcx, rdx
    rcx = t123;

    // 0x14275ec85: add rcx, rdi
    rcx = t124;

    // 0x14275ec88: add rcx, r8
    rcx = v6749;

    // 0x14275ec8b: add rcx, r9
    rcx = t125;

    // 0x14275ec8e: add rcx, r10
    rcx = v6765;

    // 0x14275ec91: add rcx, r11
    rcx = t126;

    // 0x14275ec9e: add rdx, rcx
    rdx = t127;

    // 0x14275eca1: add rdx, qword ptr [rbp - 0x10]
    rdx = t128;

    // 0x14275ecac: pop rbp
    rbp = v2057;

    // 0x141a5498c: mov rbp, rsp
    rbp = v6820;

    // 0x141a54996: mov rax, qword ptr [r12]
    rax = v5701;

    // 0x141a549a1: mov rax, qword ptr [r12 + 8]
    rax = v6017;

    // 0x141a549aa: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141a549b3: mov rax, qword ptr [r12 + 0x88]
    rax = v6120;

    // 0x141a549c2: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141a549ca: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v6576;

    // 0x141a54a14: mov rsi, rax
    rsi = v6894;

    // 0x141a54a17: sub rsi, r8
    rsi = t129;

    // 0x141a54a1a: add rcx, rsi
    rcx = t130;

    // 0x141a54a27: add rdx, rcx
    rdx = t131;

    // 0x141a54a2a: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141a54a32: imul rdx, r15
    rdx = v6978;

    // 0x141a54a36: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141a54a45: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6176;

    // 0x141a54a54: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141a54a63: mov rcx, qword ptr [r12 + 0x150]
    rcx = v6195;

    // 0x141a54a72: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141a54a81: mov rcx, qword ptr [r12 + 0x198]
    rcx = v6407;

    // 0x141a54a90: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v6534;

    // 0x141a54a9f: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v6553;

    // 0x141a54abc: mov r9, rdx
    r9 = v7096;

    // 0x141a54ace: mov r10, r9
    r10 = v7135;

    // 0x141a54ad5: or rdi, r10
    rdi = v7102;

    // 0x141a54b04: add rdi, r9
    rdi = v7208;

    // 0x141a54b14: add r9, rsi
    r9 = t132;

    // 0x141a54b21: add r10, r9
    r10 = t133;

    // 0x141a54b24: imul rdi, r15
    rdi = v7216;

    // 0x141a54b2d: imul r10, r15
    r10 = v7243;

    // 0x141a54b43: add rdi, rsi
    rdi = t134;

    // 0x141a54b50: add r9, rdi
    r9 = t135;

    // 0x141a54b6d: imul r9, r15
    r9 = v7285;

    // 0x141a54b82: add rdi, rsi
    rdi = t136;

    // 0x141a54b8f: add rsi, rdi
    rsi = t137;

    // 0x141a54b92: imul rsi, r15
    rsi = v7346;

    // 0x141a54b96: mov r13, r15
    r13 = v6945;

    // 0x141a54ba8: mov r9, r8
    r9 = v6956;

    // 0x141a54c0b: mov r15, r9
    r15 = v7377;

    // 0x141a54c0e: mov rdi, r8
    rdi = v7465;

    // 0x141a54c11: imul rdi, r10
    rdi = v7478;

    // 0x141a54c15: add r11, rax
    r11 = t138;

    // 0x141a54c25: add r9, r11
    r9 = t139;

    // 0x141a54c28: sub r9, rdi
    r9 = t140;

    // 0x141a54c35: add rbx, r9
    rbx = t141;

    // 0x141a54c3b: imul rbx, r13
    rbx = v7523;

    // 0x141a54c4d: mov rdi, r8
    rdi = v7554;

    // 0x141a54c65: mov r9, rdi
    r9 = v7602;

    // 0x141a54c6c: or rbx, r9
    rbx = v7558;

    // 0x141a54c6f: mov r9, r8
    r9 = v7554;

    // 0x141a54c93: add rbx, rcx
    rbx = v7675;

    // 0x141a54cc4: add rax, r10
    rax = t142;

    // 0x141a54cc7: neg rax
    rax = t143;

    // 0x141a54cca: lea rcx, [rax + rbp]
    rcx = t144;

    // 0x141a54cce: add rcx, -0x158
    rcx = t145;

    // 0x141a54cdf: add r8, rcx
    r8 = t146;

    // 0x141a54ce2: imul rbx, r13
    rbx = v7683;

    // 0x141a54cf5: mov r15, rax
    r15 = v7778;

    // 0x141a54cf8: xor r15, rbx
    r15 = v7780;

    // 0x141a54cff: mov rdx, r15
    rdx = v7791;

    // 0x141a54d11: mov r14, r15
    r14 = v7791;

    // 0x141a54d36: mov r12, rax
    r12 = v7778;

    // 0x141a54d39: xor r12, r15
    r12 = v7852;

    // 0x141a54d40: mov rdx, r12
    rdx = v7874;

    // 0x141a54d47: mov rbx, r12
    rbx = v7874;

    // 0x141a54d51: shr rbx, cl
    rbx = v7891;

    // 0x141a54d75: mov r12, rax
    r12 = v7778;

    // 0x141a54d7f: xor r12, r14
    r12 = v7934;

    // 0x141a54d86: mov rdx, r12
    rdx = v7956;

    // 0x141a54d8d: mov r13, r12
    r13 = v7956;

    // 0x141a54db9: imul r9, qword ptr [rbp - 0x10]
    r9 = v7710;

    // 0x141a54dd2: xor rax, r15
    rax = v8051;

    // 0x141a54dd9: mov rdx, rax
    rdx = v8060;

    // 0x141a54de0: mov r13, rax
    r13 = v8060;

    // 0x141a54e0f: add r10, r11
    r10 = t147;

    // 0x141a54e12: sub r10, rdi
    r10 = t148;

    // 0x141a54e15: sub r10, r9
    r10 = t149;

    // 0x141a54e22: add rcx, r10
    rcx = t150;

    // 0x141a54e29: mov r10, rax
    r10 = v8125;

    // 0x141a54e30: add rcx, r8
    rcx = v8158;

    // 0x141a54e3d: mov r11, qword ptr [rbp - 0x18]
    r11 = v7358;

    // 0x141a54e41: imul rcx, r11
    rcx = v8183;

    // 0x141a54e45: add rdi, rcx
    rdi = t151;

    // 0x141a54e60: mov r8, qword ptr [rbp - 0x48]
    r8 = v6896;

    // 0x141a54e67: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6986;

    // 0x141a54e89: mov rcx, rsi
    rcx = v8236;

    // 0x141a54eaa: add rax, rdx
    rax = v8296;

    // 0x141a54ead: mov r12, rax
    r12 = v8308;

    // 0x141a54ec7: mov r10, r14
    r10 = v8223;

    // 0x141a54eca: xor r10, rdi
    r10 = v8327;

    // 0x141a54ed1: mov rsi, r10
    rsi = v8338;

    // 0x141a54edb: mov rbx, r8
    rbx = v8227;

    // 0x141a54ee4: mov r9, r10
    r9 = v8338;

    // 0x141a54f1a: mov r10, r14
    r10 = v8223;

    // 0x141a54f1d: xor r10, rax
    r10 = v8430;

    // 0x141a54f24: mov rsi, r10
    rsi = v8441;

    // 0x141a54f2b: mov rdi, r10
    rdi = v8441;

    // 0x141a54f59: mov r10, r14
    r10 = v8223;

    // 0x141a54f5c: mov r8, r14
    r8 = v8223;

    // 0x141a54f5f: xor r10, r9
    r10 = v8502;

    // 0x141a54f66: mov rsi, r10
    rsi = v8515;

    // 0x141a54f6d: mov r14, r10
    r14 = v8515;

    // 0x141a54f9b: mov r14, r8
    r14 = v8506;

    // 0x141a54fa5: xor r14, r9
    r14 = v8575;

    // 0x141a54fac: mov rsi, r14
    rsi = v8597;

    // 0x141a54fb3: mov r15, r14
    r15 = v8597;

    // 0x141a54fd7: imul r12, r11
    r12 = v8316;

    // 0x141a54ff3: mov r14, r8
    r14 = v8506;

    // 0x141a54ff6: xor r14, r10
    r14 = v8688;

    // 0x141a54ffd: mov rsi, r14
    rsi = v8699;

    // 0x141a55004: mov r15, r14
    r15 = v8699;

    // 0x141a55039: mov r15, qword ptr [rbp - 0xc0]
    r15 = v7083;

    // 0x141a55040: mov r14, r15
    r14 = v8771;

    // 0x141a5504a: mov rsi, r14
    rsi = v8782;

    // 0x141a55059: mov rdi, r14
    rdi = v8782;

    // 0x141a55063: shr rdi, cl
    rdi = v8816;

    // 0x141a5507e: mov r10, r15
    r10 = v8771;

    // 0x141a55088: mov rsi, r10
    rsi = v8865;

    // 0x141a5508f: mov rax, r10
    rax = v8865;

    // 0x141a550a5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7465;

    // 0x141a550bc: sub r14, r8
    r14 = v8931;

    // 0x141a550cd: imul r14, rcx
    r14 = v8952;

    // 0x141a550f7: mov r10, r15
    r10 = v8771;

    // 0x141a550fa: mov r11, r15
    r11 = v8771;

    // 0x141a55104: mov rsi, r10
    rsi = v9013;

    // 0x141a5510b: mov r15, r10
    r15 = v9013;

    // 0x141a5514d: mov r10, r11
    r10 = v9004;

    // 0x141a55157: mov rsi, r10
    rsi = v9113;

    // 0x141a5515e: mov r15, r10
    r15 = v9113;

    // 0x141a551ae: mov r9, r11
    r9 = v9004;

    // 0x141a551b8: mov rsi, r9
    rsi = v9236;

    // 0x141a551bf: mov r10, r9
    r10 = v9236;

    // 0x141a551dd: lea r13, [r8 + r14]
    r13 = v8960;

    // 0x141a551e1: mov rax, r10
    rax = v9280;

    // 0x141a551f4: mov rdi, rcx
    rdi = v9312;

    // 0x141a55201: mov r8, qword ptr [rbp - 0x40]
    r8 = v6868;

    // 0x141a55205: mov r10, r8
    r10 = v9324;

    // 0x141a55208: xor r10, r9
    r10 = t152;

    // 0x141a5520b: imul r10, r9
    r10 = t153;

    // 0x141a5520f: mov rsi, r10
    rsi = v9335;

    // 0x141a55212: shr rsi, 0x3c
    rsi = t154;

    // 0x141a55216: mov rax, r10
    rax = v9335;

    // 0x141a5521b: shr rax, cl
    rax = t155;

    // 0x141a5521e: mov ecx, esi
    rcx = t156;

    // 0x141a55220: shr rax, cl
    rax = t157;

    // 0x141a55223: xor rax, r10
    rax = t158;

    // 0x141a55226: imul rax, r9
    rax = t159;

    // 0x141a55234: mov r10, r8
    r10 = v9324;

    // 0x141a55237: xor r10, r9
    r10 = t160;

    // 0x141a5523a: imul r10, r9
    r10 = t161;

    // 0x141a5523e: mov rsi, r10
    rsi = v9391;

    // 0x141a55241: shr rsi, 0x3c
    rsi = t162;

    // 0x141a55245: mov r15, r10
    r15 = v9391;

    // 0x141a5524a: shr r15, cl
    r15 = t163;

    // 0x141a5524d: mov ecx, esi
    rcx = t164;

    // 0x141a5524f: shr r15, cl
    r15 = t165;

    // 0x141a55252: xor r15, r10
    r15 = t166;

    // 0x141a55255: imul r15, r9
    r15 = t167;

    // 0x141a55259: xor r15, rax
    r15 = t168;

    // 0x141a55266: xor r9, r15
    r9 = t169;

    // 0x141a55273: mov r15, r8
    r15 = v9324;

    // 0x141a55276: xor r15, r10
    r15 = t170;

    // 0x141a55279: imul r15, r10
    r15 = t171;

    // 0x141a5527d: mov rsi, r15
    rsi = v9463;

    // 0x141a55280: shr rsi, 0x3c
    rsi = t172;

    // 0x141a55284: mov r12, r15
    r12 = v9463;

    // 0x141a55289: shr r12, cl
    r12 = t173;

    // 0x141a5528c: mov ecx, esi
    rcx = t174;

    // 0x141a5528e: shr r12, cl
    r12 = t175;

    // 0x141a55291: xor r12, r15
    r12 = t176;

    // 0x141a55294: imul r12, r10
    r12 = t177;

    // 0x141a55298: xor r12, rax
    r12 = t178;

    // 0x141a552a5: xor rcx, r12
    rcx = t179;

    // 0x141a552a8: mov r12, rdi
    r12 = v9320;

    // 0x141a552b3: or rcx, r9
    rcx = t180;

    // 0x141a552b6: sete r9b
    r9 = t181;

    // 0x141a552ba: and r9b, byte ptr [rbp - 0x10]
    r9 = t182;

    // 0x141a552c8: mov r11, r8
    r11 = v9324;

    // 0x141a552cb: xor r11, r10
    r11 = t183;

    // 0x141a552ce: imul r11, r10
    r11 = t184;

    // 0x141a552d2: mov rsi, r11
    rsi = v9568;

    // 0x141a552d5: shr rsi, 0x3c
    rsi = t185;

    // 0x141a552d9: mov r15, r11
    r15 = v9568;

    // 0x141a552de: shr r15, cl
    r15 = t186;

    // 0x141a552e1: mov ecx, esi
    rcx = t187;

    // 0x141a552e3: shr r15, cl
    r15 = t188;

    // 0x141a552e6: xor r15, r11
    r15 = t189;

    // 0x141a552e9: imul r15, r10
    r15 = t190;

    // 0x141a552ed: xor r15, rax
    r15 = t191;

    // 0x141a55302: sete sil
    rsi = t192;

    // 0x141a55306: movzx ecx, r9b
    rcx = t193;

    // 0x141a5530a: and esi, ecx
    rsi = t194;

    // 0x141a5530c: mov rdi, rsi
    rdi = v9639;

    // 0x141a5531d: mov r10, r8
    r10 = v9324;

    // 0x141a55320: xor r10, r9
    r10 = t195;

    // 0x141a55323: imul r10, r9
    r10 = t196;

    // 0x141a55327: mov rsi, r10
    rsi = v9670;

    // 0x141a5532a: shr rsi, 0x3c
    rsi = t197;

    // 0x141a5532e: mov r8, r10
    r8 = v9670;

    // 0x141a55333: shr r8, cl
    r8 = t198;

    // 0x141a55336: mov ecx, esi
    rcx = t199;

    // 0x141a55338: shr r8, cl
    r8 = t200;

    // 0x141a5533b: xor r8, r10
    r8 = t201;

    // 0x141a5533e: imul r8, r9
    r8 = t202;

    // 0x141a55342: xor r8, rax
    r8 = t203;

    // 0x141a5534c: add r13, r12
    r13 = v9298;

    // 0x141a5534f: mov rax, r8
    rax = v9715;

    // 0x141a55352: sub rax, r13
    rax = t204;

    // 0x141a5535f: add r11, rax
    r11 = t205;

    // 0x141a55362: imul r11, rdi
    r11 = t206;

    // 0x141a55377: sub r9, r11
    r9 = t207;

    // 0x141a55384: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7778;

    // 0x141a5538b: xor rsi, rax
    rsi = v9794;

    // 0x141a55392: mov rdx, rsi
    rdx = v9805;

    // 0x141a55399: mov rdi, rsi
    rdi = v9805;

    // 0x141a5539c: mov r8b, byte ptr [rbp - 1]
    r8 = t208;

    // 0x141a553a0: mov ecx, r8d
    rcx = t209;

    // 0x141a553bd: mov r10, qword ptr [rbp - 0x18]
    r10 = v7358;

    // 0x141a553ce: imul r9, rax
    r9 = v9786;

    // 0x141a553d6: mov rcx, rdi
    rcx = v9852;

    // 0x141a553dc: sub rcx, r11
    rcx = t210;

    // 0x141a553df: sub rcx, r9
    rcx = t211;

    // 0x141a553ec: add r13, rcx
    r13 = t212;

    // 0x141a553f9: mov r12, qword ptr [rbp - 0xb0]
    r12 = v7005;

    // 0x141a55400: mov rbx, r12
    rbx = v9947;

    // 0x141a55403: xor rbx, rsi
    rbx = t213;

    // 0x141a55406: imul rbx, rsi
    rbx = t214;

    // 0x141a5540a: mov rdx, rbx
    rdx = v9958;

    // 0x141a5540d: shr rdx, 0x3c
    rdx = t215;

    // 0x141a55411: mov r9, rbx
    r9 = v9958;

    // 0x141a55414: mov ecx, r8d
    rcx = t216;

    // 0x141a55417: mov edi, r8d
    rdi = t217;

    // 0x141a5541a: shr r9, cl
    r9 = t218;

    // 0x141a5541d: mov ecx, edx
    rcx = t219;

    // 0x141a5541f: shr r9, cl
    r9 = t220;

    // 0x141a55422: xor r9, rbx
    r9 = t221;

    // 0x141a55425: imul r9, rsi
    r9 = t222;

    // 0x141a55433: mov r15, r12
    r15 = v9947;

    // 0x141a55436: xor r15, rbx
    r15 = t223;

    // 0x141a55439: imul r15, rbx
    r15 = t224;

    // 0x141a5543d: mov rdx, r15
    rdx = v10018;

    // 0x141a55440: shr rdx, 0x3c
    rdx = t225;

    // 0x141a55444: mov rsi, r15
    rsi = v10018;

    // 0x141a55447: mov ecx, r8d
    rcx = t226;

    // 0x141a5544a: shr rsi, cl
    rsi = t227;

    // 0x141a5544d: mov ecx, edx
    rcx = t228;

    // 0x141a5544f: shr rsi, cl
    rsi = t229;

    // 0x141a55452: xor rsi, r15
    rsi = t230;

    // 0x141a55455: imul rsi, rbx
    rsi = t231;

    // 0x141a55459: mov rax, qword ptr [rbp - 0x28]
    rax = v8125;

    // 0x141a5545d: mov r8, r10
    r8 = v9870;

    // 0x141a5546b: xor r9, rsi
    r9 = t232;

    // 0x141a5547d: sete bl
    rbx = t233;

    // 0x141a5548a: mov rax, r12
    rax = v9947;

    // 0x141a5548d: mov r15, r12
    r15 = v9947;

    // 0x141a55490: xor r15, r9
    r15 = t234;

    // 0x141a55493: imul r15, r9
    r15 = t235;

    // 0x141a55497: mov rdx, r15
    rdx = v10129;

    // 0x141a5549a: shr rdx, 0x3c
    rdx = t236;

    // 0x141a5549e: mov r12, r15
    r12 = v10129;

    // 0x141a554a1: mov ecx, edi
    rcx = t217;

    // 0x141a554a3: mov r10d, edi
    r10 = t217;

    // 0x141a554a6: shr r12, cl
    r12 = t237;

    // 0x141a554a9: mov ecx, edx
    rcx = t238;

    // 0x141a554ab: shr r12, cl
    r12 = t239;

    // 0x141a554ae: and ebx, r8d
    rbx = t240;

    // 0x141a554b1: xor r12, r15
    r12 = t241;

    // 0x141a554b4: imul r12, r9
    r12 = t242;

    // 0x141a554b8: xor r12, rsi
    r12 = t243;

    // 0x141a554cb: sete r8b
    r8 = t244;

    // 0x141a554d9: mov r15, rax
    r15 = v10118;

    // 0x141a554dc: mov rdi, rax
    rdi = v10118;

    // 0x141a554df: xor r15, r9
    r15 = t245;

    // 0x141a554e2: imul r15, r9
    r15 = t246;

    // 0x141a554e6: mov rdx, r15
    rdx = v10223;

    // 0x141a554e9: shr rdx, 0x3c
    rdx = t247;

    // 0x141a554ed: mov r12, r15
    r12 = v10223;

    // 0x141a554f0: mov ecx, r10d
    rcx = t217;

    // 0x141a554f3: shr r12, cl
    r12 = t248;

    // 0x141a554f6: mov ecx, edx
    rcx = t249;

    // 0x141a554f8: shr r12, cl
    r12 = t250;

    // 0x141a55502: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8400;

    // 0x141a55506: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8657;

    // 0x141a5550e: xor r12, r15
    r12 = t251;

    // 0x141a55511: imul r12, r9
    r12 = t252;

    // 0x141a55515: xor r12, rsi
    r12 = t253;

    // 0x141a55527: sete al
    rax = t254;

    // 0x141a55534: xor rdi, r9
    rdi = t255;

    // 0x141a55537: imul rdi, r9
    rdi = t256;

    // 0x141a5553b: mov rdx, rdi
    rdx = v10320;

    // 0x141a5553e: shr rdx, 0x3c
    rdx = t257;

    // 0x141a55542: mov r12, rdi
    r12 = v10320;

    // 0x141a55545: mov ecx, r10d
    rcx = t217;

    // 0x141a55548: shr r12, cl
    r12 = t258;

    // 0x141a5554b: mov ecx, edx
    rcx = t259;

    // 0x141a5554d: shr r12, cl
    r12 = t260;

    // 0x141a55550: and eax, r8d
    rax = t261;

    // 0x141a55553: and eax, ebx
    rax = t262;

    // 0x141a55555: xor r12, rdi
    r12 = t263;

    // 0x141a55558: imul r12, r9
    r12 = t264;

    // 0x141a5555c: xor r12, rsi
    r12 = t265;

    // 0x141a5555f: sub r12, qword ptr [rbp - 0x60]
    r12 = t266;

    // 0x141a55563: sub r12, r11
    r12 = t267;

    // 0x141a55566: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9894;

    // 0x141a5556a: sub r12, rdi
    r12 = t268;

    // 0x141a5556d: sub r12, r13
    r12 = v10406;

    // 0x141a5557a: add rcx, r12
    rcx = t269;

    // 0x141a5557d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6842;

    // 0x141a55584: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8839;

    // 0x141a5558b: add rdx, rsi
    rdx = v10432;

    // 0x141a55592: add r14, rdx
    r14 = t270;

    // 0x141a55595: add r14, qword ptr [rbp - 0x68]
    r14 = v10455;

    // 0x141a55599: add r14, r11
    r14 = t271;

    // 0x141a5559c: add r14, rdi
    r14 = t272;

    // 0x141a5559f: add r14, r13
    r14 = v10479;

    // 0x141a555ac: add rdx, r14
    rdx = t273;

    // 0x141a555af: mov rdi, rax
    rdi = v10363;

    // 0x141a555b6: imul rcx, rax
    rcx = t274;

    // 0x141a555ba: add rdx, rcx
    rdx = t275;

    // 0x141a555c1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6896;

    // 0x141a555c9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8506;

    // 0x141a555d0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6855;

    // 0x141a555d4: sub rdx, rsi
    rdx = v10549;

    // 0x141a555df: mov r8, qword ptr [rbp - 0x28]
    r8 = v10068;

    // 0x141a555e3: or r8, rdi
    r8 = v10505;

    // 0x141a555e6: mov rax, qword ptr [rbp - 0x88]
    rax = v6915;

    // 0x141a555ed: or rax, r9
    rax = v10561;

    // 0x141a555f4: or rax, r8
    rax = v10570;

    // 0x141a555fb: imul rax, rdx
    rax = t276;

    // 0x141a555ff: mov rdi, rax
    rdi = v10615;

    // 0x141a5560f: mov rbx, rcx
    rbx = v10541;

    // 0x141a55612: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6868;

    // 0x141a55616: sub rdx, rax
    rdx = t277;

    // 0x141a55623: add rcx, rdx
    rcx = t278;

    // 0x141a55626: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7435;

    // 0x141a5562a: or rdx, r9
    rdx = v10561;

    // 0x141a5562d: mov r12, qword ptr [rbp - 0x20]
    r12 = v9881;

    // 0x141a55631: or rdx, r12
    rdx = v10661;

    // 0x141a55634: or rdx, qword ptr [rbp - 0x10]
    rdx = t279;

    // 0x141a55638: or rdx, qword ptr [rbp - 0x78]
    rdx = v10670;

    // 0x141a5563c: or rdx, r8
    rdx = t280;

    // 0x141a5563f: imul rdx, rcx
    rdx = t281;

    // 0x141a55650: add rcx, rdx
    rcx = t282;

    // 0x141a55657: add rdi, rsi
    rdi = v10619;

    // 0x141a55661: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7778;

    // 0x141a55708: mov r14, qword ptr [rbp - 0x90]
    r14 = v6881;

    // 0x141a5570f: sub rax, r14
    rax = t283;

    // 0x141a5571c: mov rbx, r11
    rbx = v10743;

    // 0x141a5571f: xor rbx, rdi
    rbx = v10996;

    // 0x141a55726: mov rdx, rbx
    rdx = v11007;

    // 0x141a5572d: mov r15, rbx
    r15 = v11007;

    // 0x141a55748: add r9, rax
    r9 = t284;

    // 0x141a55752: mov rdi, r15
    rdi = v11059;

    // 0x141a55763: mov rbx, r11
    rbx = v10743;

    // 0x141a55766: xor rbx, rax
    rbx = v11076;

    // 0x141a5576d: mov rdx, rbx
    rdx = v11087;

    // 0x141a55774: mov r15, rbx
    r15 = v11087;

    // 0x141a55790: add r9, r13
    r9 = t285;

    // 0x141a55793: imul r9, r12
    r9 = v11140;

    // 0x141a55797: add r14, r9
    r14 = t286;

    // 0x141a557a1: mov r14, rdi
    r14 = v11063;

    // 0x141a55825: mov r11, qword ptr [rbp - 0x128]
    r11 = v6096;

    // 0x141a5582c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10522;

    // 0x141a55833: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10724;

    // 0x141a5583e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10705;

    // 0x141a5584d: sete sil
    rsi = t287;

    // 0x141a55851: and sil, dl
    rsi = t287;

    // 0x141a55854: or sil, bl
    rsi = t287;

    // 0x141a55857: xor sil, cl
    rsi = t288;

    // 0x141a55893: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11152;

    // 0x141a5589a: sub rcx, rdx
    rcx = t289;

    // 0x141a558a7: add rax, rcx
    rax = t290;

    // 0x141a558af: add rdx, rax
    rdx = v11528;

    // 0x141a558b2: add rax, r9
    rax = v11148;

    // 0x141a558b5: neg rax
    rax = t291;

    // 0x141a558b8: mov r12, qword ptr [rbp - 0x38]
    r12 = v10363;

    // 0x141a558bc: imul rax, r12
    rax = t292;

    // 0x141a558c0: add rax, rdx
    rax = t293;

    // 0x141a558ca: mov r9, qword ptr [rbp - 0x20]
    r9 = v9881;

    // 0x141a558ce: mov rax, r9
    rax = v11601;

    // 0x141a558d8: mov r8, qword ptr [rbp - 0x10]
    r8 = v9639;

    // 0x141a558dc: or rax, r8
    rax = t294;

    // 0x141a558df: or rax, qword ptr [rbp - 0x78]
    rax = v11614;

    // 0x141a558e3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10570;

    // 0x141a558e7: or rax, rdi
    rax = t295;

    // 0x141a558fc: imul rcx, rax
    rcx = t296;

    // 0x141a55900: add rcx, qword ptr [rbp - 0xd0]
    rcx = t297;

    // 0x141a5590e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9188;

    // 0x141a5591c: mov rbx, qword ptr [rbp - 0x108]
    rbx = v9080;

    // 0x141a55930: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7070;

    // 0x141a55937: imul rcx, rsi
    rcx = t298;

    // 0x141a55945: imul rdx, rsi
    rdx = t299;

    // 0x141a55949: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7005;

    // 0x141a55950: add rsi, rdx
    rsi = t300;

    // 0x141a55953: mov r14, qword ptr [rbp - 0x50]
    r14 = v7435;

    // 0x141a55957: or r14, r8
    r14 = v11612;

    // 0x141a5595e: mov r10, rbx
    r10 = v11684;

    // 0x141a55961: or r10, r14
    r10 = t301;

    // 0x141a55964: imul r10, rsi
    r10 = t302;

    // 0x141a55968: add rcx, r10
    rcx = t303;

    // 0x141a5596b: mov r8, qword ptr [rbp - 0x130]
    r8 = v7554;

    // 0x141a55972: add rdx, r8
    rdx = v11701;

    // 0x141a55975: sub rdx, r10
    rdx = t304;

    // 0x141a55978: sub rsi, r10
    rsi = t305;

    // 0x141a5597b: imul rdx, r9
    rdx = v11766;

    // 0x141a5597f: mov r14, r9
    r14 = v11601;

    // 0x141a55982: add rcx, rdx
    rcx = t306;

    // 0x141a55985: sub rsi, rdx
    rsi = t307;

    // 0x141a55988: imul rsi, rdi
    rsi = t308;

    // 0x141a5598c: add rsi, rcx
    rsi = t309;

    // 0x141a55996: mov rcx, qword ptr [rbp - 0x138]
    rcx = v7018;

    // 0x141a5599d: sub rcx, r8
    rcx = v11827;

    // 0x141a559a0: imul rcx, rax
    rcx = t310;

    // 0x141a559a4: add rcx, r8
    rcx = v11837;

    // 0x141a559bc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6896;

    // 0x141a559e5: mov r8, qword ptr [rbp - 0x140]
    r8 = v7031;

    // 0x141a559ec: mov rsi, r8
    rsi = v11913;

    // 0x141a559ef: and rsi, 0xffffffffffffff00
    rsi = t311;

    // 0x141a55a02: or rdi, rsi
    rdi = t312;

    // 0x141a55a05: sub rsi, r8
    rsi = t313;

    // 0x141a55a08: mov r9, r8
    r9 = v11913;

    // 0x141a55a0f: add rsi, r8
    rsi = t314;

    // 0x141a55a1c: imul r8, rdi
    r8 = t315;

    // 0x141a55a20: imul rsi, r14
    rsi = v11960;

    // 0x141a55a24: mov rdi, r9
    rdi = v11956;

    // 0x141a55a27: add rdi, rsi
    rdi = t316;

    // 0x141a55a2a: sub r8, rdi
    r8 = t317;

    // 0x141a55a2d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10068;

    // 0x141a55a35: add rdi, r8
    rdi = v11980;

    // 0x141a55a38: add r8, rsi
    r8 = v11974;

    // 0x141a55a3b: neg r8
    r8 = t318;

    // 0x141a55a3e: imul r8, r12
    r8 = t319;

    // 0x141a55a42: add r8, rdi
    r8 = t320;

    // 0x141a55a4c: mov r12, qword ptr [rbp - 0x78]
    r12 = v9207;

    // 0x141a55a50: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10561;

    // 0x141a55a54: or rsi, r12
    rsi = v12049;

    // 0x141a55a57: or rsi, qword ptr [rbp - 0x50]
    rsi = v11717;

    // 0x141a55a5b: mov r9, qword ptr [rbp - 0x148]
    r9 = v7057;

    // 0x141a55a62: mov rdi, qword ptr [rbp - 0x150]
    rdi = v7044;

    // 0x141a55a69: sub rdi, r9
    rdi = t321;

    // 0x141a55a6c: imul rsi, rdi
    rsi = t322;

    // 0x141a55a70: sub rdi, rsi
    rdi = t323;

    // 0x141a55a73: add rsi, r9
    rsi = t324;

    // 0x141a55a76: sub r13, rsi
    r13 = t325;

    // 0x141a55a79: imul r13, r14
    r13 = v12099;

    // 0x141a55a7d: add rsi, r13
    rsi = t326;

    // 0x141a55a80: sub rdi, r13
    rdi = t327;

    // 0x141a55a83: imul rdi, qword ptr [rbp - 0x30]
    rdi = t328;

    // 0x141a55a88: add rdi, rsi
    rdi = t329;

    // 0x141a55a96: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8506;

    // 0x141a55a9d: sub rax, rdi
    rax = v12150;

    // 0x141a55aad: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8913;

    // 0x141a55ab4: imul rsi, rbx
    rsi = v12170;

    // 0x141a55ab8: add rsi, rdi
    rsi = v12180;

    // 0x141a55acc: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6842;

    // 0x141a55ad3: mov rdi, r8
    rdi = v12202;

    // 0x141a55ad6: sub rdi, rsi
    rdi = t330;

    // 0x141a55ad9: add rax, rdi
    rax = t331;

    // 0x141a55adc: add rdi, qword ptr [rbp - 0x100]
    rdi = t332;

    // 0x141a55ae7: mov r14, r12
    r14 = v12049;

    // 0x141a55aea: sub r9, rsi
    r9 = t333;

    // 0x141a55aed: add rsi, rax
    rsi = v12184;

    // 0x141a55af0: sub r9, rax
    r9 = v12236;

    // 0x141a55af3: sub rdi, rax
    rdi = v12222;

    // 0x141a55af6: mov r15, qword ptr [rbp - 0x10]
    r15 = v9639;

    // 0x141a55afa: imul r9, r15
    r9 = t334;

    // 0x141a55afe: add rsi, r9
    rsi = t335;

    // 0x141a55b01: sub rdi, r9
    rdi = t336;

    // 0x141a55b0e: add rax, rdi
    rax = t337;

    // 0x141a55b15: mov r12, rcx
    r12 = v11996;

    // 0x141a55b18: add rax, rsi
    rax = v12274;

    // 0x141a55b22: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6992;

    // 0x141a55b3c: imul rax, rbx
    rax = v12345;

    // 0x141a55b40: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7070;

    // 0x141a55b47: sub rdx, r10
    rdx = t338;

    // 0x141a55b4a: sub rdx, rax
    rdx = t339;

    // 0x141a55b4d: mov rdi, rdx
    rdi = v12367;

    // 0x141a55b5a: add rdx, rdi
    rdx = t340;

    // 0x141a55b6d: imul rdx, r15
    rdx = t341;

    // 0x141a55b71: add rcx, rdx
    rcx = t342;

    // 0x141a55b80: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8839;

    // 0x141a55b87: sub rax, rcx
    rax = v12428;

    // 0x141a55b8a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v7083;

    // 0x141a55b91: sub rdi, rcx
    rdi = v12440;

    // 0x141a55b9e: add rcx, r8
    rcx = t343;

    // 0x141a55ba1: lea rdx, [r9 + r8]
    rdx = t344;

    // 0x141a55ba5: imul rax, rbx
    rax = v12432;

    // 0x141a55ba9: add rdx, rax
    rdx = t345;

    // 0x141a55bac: sub rdi, rdx
    rdi = t346;

    // 0x141a55bb9: add rdx, rdi
    rdx = t347;

    // 0x141a55bbc: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10436;

    // 0x141a55bc0: add rdi, r9
    rdi = t348;

    // 0x141a55bc3: add rdi, rax
    rdi = t349;

    // 0x141a55bd0: add rax, rdi
    rax = t350;

    // 0x141a55bd3: imul rdx, r15
    rdx = t351;

    // 0x141a55bd7: add rax, rdx
    rax = t352;

    // 0x141a55be1: add rcx, qword ptr [rbp - 0x118]
    rcx = t353;

    // 0x141a55bf9: mov rdi, rbx
    rdi = v12178;

    // 0x141a55bfc: imul rax, rbx
    rax = v12562;

    // 0x141a55c0a: imul rdi, rcx
    rdi = v12570;

    // 0x141a55c1f: sub rdi, rcx
    rdi = v12572;

    // 0x141a55c2f: imul rdx, r15
    rdx = t354;

    // 0x141a55c33: sub rdi, rdx
    rdi = t355;

    // 0x141a55c40: add rsi, rdi
    rsi = t356;

    // 0x141a55c43: imul rsi, qword ptr [rbp - 0x20]
    rsi = v12622;

    // 0x141a55c48: sub rdi, rsi
    rdi = t357;

    // 0x141a55c4b: mov r10, rdi
    r10 = v12634;

    // 0x141a55c58: add rdi, r10
    rdi = t358;

    // 0x141a55c5f: sub r10, rdi
    r10 = v12642;

    // 0x141a55c6c: add r8, r10
    r8 = t359;

    // 0x141a55c6f: imul r8, qword ptr [rbp - 0x38]
    r8 = t360;

    // 0x141a55c77: add rax, rcx
    rax = v12680;

    // 0x141a55c7a: add rax, rdx
    rax = t361;

    // 0x141a55c7d: add rax, rsi
    rax = t362;

    // 0x141a55c80: add rax, rdi
    rax = v12704;

    // 0x141a55c83: add rax, r8
    rax = t363;

    // 0x141a55c90: add rcx, rax
    rcx = t364;

    // 0x141a55c93: add rcx, qword ptr [rbp - 0x18]
    rcx = t365;

    // 0x141a55c97: mov r12, r11
    r12 = v11392;

    // 0x141a55ca1: pop rbp
    rbp = v6815;

    // 0x14042a09c: mov rsp, r12
    rsp = v12746;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11407;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11420;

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
    rsi = v11582;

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
    rax = v11808;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11841;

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
    rbx = v12030;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12131;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v12830;

    // 0x1401b0888: mov rdi, rcx
    rdi = v12774;

    // 0x1401b0895: mov rdx, rcx
    rdx = v12774;

    // 0x1401b0898: imul rdx, rax
    rdx = t366;

    // 0x1401b089c: mov rbx, rdx
    rbx = v12904;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t367;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v12904;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t368;

    // 0x1401b08aa: shr rbx, cl
    rbx = t369;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t370;

    // 0x1401b08b0: imul rbx, rax
    rbx = t371;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t372;

    // 0x1401b08c1: imul rax, rbx
    rax = t373;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t374;

    // 0x1401b08d2: xor rcx, rax
    rcx = t375;

    // 0x1401b08df: imul rax, rbx
    rax = t376;

    // 0x1401b08ed: xor r8, rax
    r8 = t377;

    // 0x1401b08fa: imul rax, rbx
    rax = t378;

    // 0x1401b0905: sub r9, rax
    r9 = t379;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t380;
    *(uint8_t*)0x7fff001fee4e = t381;
    *(uint8_t*)0x7fff001fee4d = t382;
    *(uint8_t*)0x7fff001fee4c = t383;
    *(uint8_t*)0x7fff001fee4b = t384;
    *(uint8_t*)0x7fff001fee4a = t385;
    *(uint8_t*)0x7fff001fee49 = t386;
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
    *(uint8_t*)0x7fff001fee77 = t387;
    *(uint8_t*)0x7fff001fee76 = t388;
    *(uint8_t*)0x7fff001fee75 = t389;
    *(uint8_t*)0x7fff001fee74 = t390;
    *(uint8_t*)0x7fff001fee73 = t391;
    *(uint8_t*)0x7fff001fee72 = t392;
    *(uint8_t*)0x7fff001fee71 = t393;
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
    *(uint8_t*)0x7fff001fee97 = t394;
    *(uint8_t*)0x7fff001fee96 = t395;
    *(uint8_t*)0x7fff001fee95 = t396;
    *(uint8_t*)0x7fff001fee94 = t397;
    *(uint8_t*)0x7fff001fee93 = t398;
    *(uint8_t*)0x7fff001fee92 = t399;
    *(uint8_t*)0x7fff001fee91 = t400;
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
    *(uint8_t*)0x7fff001feecf = t401;
    *(uint8_t*)0x7fff001feece = t402;
    *(uint8_t*)0x7fff001feecd = t403;
    *(uint8_t*)0x7fff001feecc = t404;
    *(uint8_t*)0x7fff001feecb = t405;
    *(uint8_t*)0x7fff001feeca = t406;
    *(uint8_t*)0x7fff001feec9 = t407;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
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
    *(uint8_t*)0x7fff001fef2f = t415;
    *(uint8_t*)0x7fff001fef2e = t416;
    *(uint8_t*)0x7fff001fef2d = t417;
    *(uint8_t*)0x7fff001fef2c = t418;
    *(uint8_t*)0x7fff001fef2b = t419;
    *(uint8_t*)0x7fff001fef2a = t420;
    *(uint8_t*)0x7fff001fef29 = t421;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t422;
    *(uint8_t*)0x7fff001fef3e = t423;
    *(uint8_t*)0x7fff001fef3d = t424;
    *(uint8_t*)0x7fff001fef3c = t425;
    *(uint8_t*)0x7fff001fef3b = t426;
    *(uint8_t*)0x7fff001fef3a = t427;
    *(uint8_t*)0x7fff001fef39 = t428;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t429;
    *(uint8_t*)0x7fff001fef46 = t430;
    *(uint8_t*)0x7fff001fef45 = t431;
    *(uint8_t*)0x7fff001fef44 = t432;
    *(uint8_t*)0x7fff001fef43 = t433;
    *(uint8_t*)0x7fff001fef42 = t434;
    *(uint8_t*)0x7fff001fef41 = t435;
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
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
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
    *(uint8_t*)0x7fff001fef97 = t443;
    *(uint8_t*)0x7fff001fef96 = t444;
    *(uint8_t*)0x7fff001fef95 = t445;
    *(uint8_t*)0x7fff001fef94 = t446;
    *(uint8_t*)0x7fff001fef93 = t447;
    *(uint8_t*)0x7fff001fef92 = t448;
    *(uint8_t*)0x7fff001fef91 = t449;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t450;
    *(uint8_t*)0x7fff001fef9e = t451;
    *(uint8_t*)0x7fff001fef9d = t452;
    *(uint8_t*)0x7fff001fef9c = t453;
    *(uint8_t*)0x7fff001fef9b = t454;
    *(uint8_t*)0x7fff001fef9a = t455;
    *(uint8_t*)0x7fff001fef99 = t456;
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
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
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

    // 0x1403f33e7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e4b0b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e4b0c6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141e4b0d8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141e4b0ea: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141e4b0ff: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14275dfa2: push rbp
    *(uint8_t*)0x7fff001fee37 = t436;
    *(uint8_t*)0x7fff001fee36 = t437;
    *(uint8_t*)0x7fff001fee35 = t438;
    *(uint8_t*)0x7fff001fee34 = t439;
    *(uint8_t*)0x7fff001fee33 = t440;
    *(uint8_t*)0x7fff001fee32 = t441;
    *(uint8_t*)0x7fff001fee31 = t442;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14275dfd1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x10d14bac7f3cd914;

    // 0x14275dfda: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x14275e018: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x14275e07a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t464;
    *(uint8_t*)0x7fff001fee06 = t465;
    *(uint8_t*)0x7fff001fee05 = t466;
    *(uint8_t*)0x7fff001fee04 = t467;
    *(uint8_t*)0x7fff001fee03 = t468;
    *(uint8_t*)0x7fff001fee02 = t469;
    *(uint8_t*)0x7fff001fee01 = t470;
    *(uint64_t*)0x7fff001fee00 = v3039;

    // 0x14275e08c: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3069;

    // 0x14275e09f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8853d49c61bc2383;

    // 0x14275e0a5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3106;

    // 0x14275e0b5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8853d49c61bc2384;

    // 0x14275e0bb: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3136;

    // 0x14275e171: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3261;

    // 0x14275e1cc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8a5b1b7e38cc4e5f;

    // 0x14275e1fb: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3096;

    // 0x14275e219: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3557;

    // 0x14275e270: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v3485;

    // 0x14275e299: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3582;

    // 0x14275e2ff: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x20a4be8e79dec026;

    // 0x14275e313: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3855;

    // 0x14275e38d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3930;

    // 0x14275e3c6: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3987;

    // 0x14275e422: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14275e435: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4200;

    // 0x14275e44d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4240;

    // 0x14275e454: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v4253;

    // 0x14275e4e9: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4394;

    // 0x14275e533: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4478;

    // 0x14275e542: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t471;
    *(uint8_t*)0x7fff001fed6e = t472;
    *(uint8_t*)0x7fff001fed6d = t473;
    *(uint8_t*)0x7fff001fed6c = t474;
    *(uint8_t*)0x7fff001fed6b = t475;
    *(uint8_t*)0x7fff001fed6a = t476;
    *(uint8_t*)0x7fff001fed69 = t477;
    *(uint64_t*)0x7fff001fed68 = v4498;

    // 0x14275e551: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t478;
    *(uint8_t*)0x7fff001fed66 = t479;
    *(uint8_t*)0x7fff001fed65 = t480;
    *(uint8_t*)0x7fff001fed64 = t481;
    *(uint8_t*)0x7fff001fed63 = t482;
    *(uint8_t*)0x7fff001fed62 = t483;
    *(uint8_t*)0x7fff001fed61 = t484;
    *(uint64_t*)0x7fff001fed60 = v4513;

    // 0x14275e55b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4528;

    // 0x14275e562: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4541;

    // 0x14275e573: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4564;

    // 0x14275e584: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4585;

    // 0x14275e5e3: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4696;

    // 0x14275e5f7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4718;

    // 0x14275e623: mov ecx, esi
    *(bytes<0>*)<sym> = t485;

    // 0x14275e656: mov ecx, esi
    *(bytes<0>*)<sym> = t486;

    // 0x14275e696: mov ecx, esi
    *(bytes<0>*)<sym> = t487;

    // 0x14275e6bb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t488;
    *(uint8_t*)0x7fff001feda6 = t489;
    *(uint8_t*)0x7fff001feda5 = t490;
    *(uint8_t*)0x7fff001feda4 = t491;
    *(uint8_t*)0x7fff001feda3 = t492;
    *(uint8_t*)0x7fff001feda2 = t493;
    *(uint8_t*)0x7fff001feda1 = t494;
    *(uint64_t*)0x7fff001feda0 = v4953;

    // 0x14275e6e9: mov ecx, esi
    *(bytes<0>*)<sym> = t495;

    // 0x14275e6ee: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v3928;

    // 0x14275e6f9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t496;
    *(uint8_t*)0x7fff001fedb6 = t497;
    *(uint8_t*)0x7fff001fedb5 = t498;
    *(uint8_t*)0x7fff001fedb4 = t499;
    *(uint8_t*)0x7fff001fedb3 = t500;
    *(uint8_t*)0x7fff001fedb2 = t501;
    *(uint8_t*)0x7fff001fedb1 = t502;
    *(uint64_t*)0x7fff001fedb0 = v5029;

    // 0x14275e704: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5042;

    // 0x14275e719: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5057;

    // 0x14275e72f: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x53f = 0x0;
    *(uint8_t*)0x53e = 0x0;
    *(uint8_t*)0x53d = 0x0;
    *(uint8_t*)0x53c = 0x0;
    *(uint8_t*)0x53b = 0x0;
    *(uint8_t*)0x53a = 0x0;
    *(uint8_t*)0x539 = 0x0;
    *(uint64_t*)0x538 = v5074;

    // 0x14275e74a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t503;
    *(uint8_t*)0x7fff001fedc6 = t504;
    *(uint8_t*)0x7fff001fedc5 = t505;
    *(uint8_t*)0x7fff001fedc4 = t506;
    *(uint8_t*)0x7fff001fedc3 = t507;
    *(uint8_t*)0x7fff001fedc2 = t508;
    *(uint8_t*)0x7fff001fedc1 = t509;
    *(uint64_t*)0x7fff001fedc0 = v5107;

    // 0x14275e756: and ecx, edx
    *(bytes<0>*)<sym> = t510;

    // 0x14275e75b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t511;
    *(uint8_t*)0x7fff001fedbe = t512;
    *(uint8_t*)0x7fff001fedbd = t513;
    *(uint8_t*)0x7fff001fedbc = t514;
    *(uint8_t*)0x7fff001fedbb = t515;
    *(uint8_t*)0x7fff001fedba = t516;
    *(uint8_t*)0x7fff001fedb9 = t517;
    *(uint64_t*)0x7fff001fedb8 = v5130;

    // 0x14275e77f: mov ecx, esi
    *(bytes<0>*)<sym> = t518;

    // 0x14275e78e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t519;
    *(uint8_t*)0x7fff001fee06 = t520;
    *(uint8_t*)0x7fff001fee05 = t521;
    *(uint8_t*)0x7fff001fee04 = t522;
    *(uint8_t*)0x7fff001fee03 = t523;
    *(uint8_t*)0x7fff001fee02 = t524;
    *(uint8_t*)0x7fff001fee01 = t525;
    *(uint64_t*)0x7fff001fee00 = v5204;

    // 0x14275e7ed: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5320;

    // 0x14275e821: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
    *(uint64_t*)0x7fff001fee20 = v5384;

    // 0x14275e85d: mov ecx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x14275e8ae: mov ecx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x14275e914: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t534;
    *(uint8_t*)0x7fff001fee26 = t535;
    *(uint8_t*)0x7fff001fee25 = t536;
    *(uint8_t*)0x7fff001fee24 = t537;
    *(uint8_t*)0x7fff001fee23 = t538;
    *(uint8_t*)0x7fff001fee22 = t539;
    *(uint8_t*)0x7fff001fee21 = t540;
    *(uint64_t*)0x7fff001fee20 = v5693;

    // 0x14275e944: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x14275e94c: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0xc6d17001;

    // 0x14275e96d: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x14275e984: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14275ea36: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t541;
    *(uint8_t*)0x7fff001fee46 = t542;
    *(uint8_t*)0x7fff001fee45 = t543;
    *(uint8_t*)0x7fff001fee44 = t544;
    *(uint8_t*)0x7fff001fee43 = t545;
    *(uint8_t*)0x7fff001fee42 = t546;
    *(uint8_t*)0x7fff001fee41 = t547;
    *(uint64_t*)0x7fff001fee40 = v5701;

    // 0x14275ea3a: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t548;
    *(uint8_t*)0x7fff001fee4e = t549;
    *(uint8_t*)0x7fff001fee4d = t550;
    *(uint8_t*)0x7fff001fee4c = t551;
    *(uint8_t*)0x7fff001fee4b = t552;
    *(uint8_t*)0x7fff001fee4a = t553;
    *(uint8_t*)0x7fff001fee49 = t554;
    *(uint64_t*)0x7fff001fee48 = v6017;

    // 0x14275ea46: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t555;
    *(uint8_t*)0x7fff001feece = t556;
    *(uint8_t*)0x7fff001feecd = t557;
    *(uint8_t*)0x7fff001feecc = t558;
    *(uint8_t*)0x7fff001feecb = t559;
    *(uint8_t*)0x7fff001feeca = t560;
    *(uint8_t*)0x7fff001feec9 = t561;
    *(uint64_t*)0x7fff001feec8 = v6120;

    // 0x14275ea6d: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t562;
    *(uint8_t*)0x7fff001fef36 = t563;
    *(uint8_t*)0x7fff001fef35 = t564;
    *(uint8_t*)0x7fff001fef34 = t565;
    *(uint8_t*)0x7fff001fef33 = t566;
    *(uint8_t*)0x7fff001fef32 = t567;
    *(uint8_t*)0x7fff001fef31 = t568;
    *(uint64_t*)0x7fff001fef30 = v6176;

    // 0x14275ea7c: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t569;
    *(uint8_t*)0x7fff001fef96 = t570;
    *(uint8_t*)0x7fff001fef95 = t571;
    *(uint8_t*)0x7fff001fef94 = t572;
    *(uint8_t*)0x7fff001fef93 = t573;
    *(uint8_t*)0x7fff001fef92 = t574;
    *(uint8_t*)0x7fff001fef91 = t575;
    *(uint64_t*)0x7fff001fef90 = v6195;

    // 0x14275eb45: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t576;
    *(uint8_t*)0x7fff001fefde = t577;
    *(uint8_t*)0x7fff001fefdd = t578;
    *(uint8_t*)0x7fff001fefdc = t579;
    *(uint8_t*)0x7fff001fefdb = t580;
    *(uint8_t*)0x7fff001fefda = t581;
    *(uint8_t*)0x7fff001fefd9 = t582;
    *(uint64_t*)0x7fff001fefd8 = v6407;

    // 0x14275ebb7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t583;
    *(uint8_t*)0x7fff001fefe6 = t584;
    *(uint8_t*)0x7fff001fefe5 = t585;
    *(uint8_t*)0x7fff001fefe4 = t586;
    *(uint8_t*)0x7fff001fefe3 = t587;
    *(uint8_t*)0x7fff001fefe2 = t588;
    *(uint8_t*)0x7fff001fefe1 = t589;
    *(uint64_t*)0x7fff001fefe0 = v6534;

    // 0x14275ebc9: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6553;

    // 0x14275ebe1: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v6576;

    // 0x141a5498b: push rbp
    *(uint8_t*)0x7fff001fee37 = t590;
    *(uint8_t*)0x7fff001fee36 = t591;
    *(uint8_t*)0x7fff001fee35 = t592;
    *(uint8_t*)0x7fff001fee34 = t593;
    *(uint8_t*)0x7fff001fee33 = t594;
    *(uint8_t*)0x7fff001fee32 = t595;
    *(uint8_t*)0x7fff001fee31 = t596;
    *(uint64_t*)0x7fff001fee30 = v6815;

    // 0x141a5499a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t597;
    *(uint8_t*)0x7fff001fed4e = t598;
    *(uint8_t*)0x7fff001fed4d = t599;
    *(uint8_t*)0x7fff001fed4c = t600;
    *(uint8_t*)0x7fff001fed4b = t601;
    *(uint8_t*)0x7fff001fed4a = t602;
    *(uint8_t*)0x7fff001fed49 = t603;
    *(uint64_t*)0x7fff001fed48 = v6842;

    // 0x141a549a6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t604;
    *(uint8_t*)0x7fff001fee06 = t605;
    *(uint8_t*)0x7fff001fee05 = t606;
    *(uint8_t*)0x7fff001fee04 = t607;
    *(uint8_t*)0x7fff001fee03 = t608;
    *(uint8_t*)0x7fff001fee02 = t609;
    *(uint8_t*)0x7fff001fee01 = t610;
    *(uint64_t*)0x7fff001fee00 = v6855;

    // 0x141a549af: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t611;
    *(uint8_t*)0x7fff001fedf6 = t612;
    *(uint8_t*)0x7fff001fedf5 = t613;
    *(uint8_t*)0x7fff001fedf4 = t614;
    *(uint8_t*)0x7fff001fedf3 = t615;
    *(uint8_t*)0x7fff001fedf2 = t616;
    *(uint8_t*)0x7fff001fedf1 = t617;
    *(uint64_t*)0x7fff001fedf0 = v6868;

    // 0x141a549bb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t618;
    *(uint8_t*)0x7fff001feda6 = t619;
    *(uint8_t*)0x7fff001feda5 = t620;
    *(uint8_t*)0x7fff001feda4 = t621;
    *(uint8_t*)0x7fff001feda3 = t622;
    *(uint8_t*)0x7fff001feda2 = t623;
    *(uint8_t*)0x7fff001feda1 = t624;
    *(uint64_t*)0x7fff001feda0 = v6881;

    // 0x141a549de: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2218ab257d4c2eb7;

    // 0x141a549e5: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v6915;

    // 0x141a549f9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2218ab257d4c2eb8;

    // 0x141a54a3e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v6992;

    // 0x141a54a4d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t625;
    *(uint8_t*)0x7fff001fed86 = t626;
    *(uint8_t*)0x7fff001fed85 = t627;
    *(uint8_t*)0x7fff001fed84 = t628;
    *(uint8_t*)0x7fff001fed83 = t629;
    *(uint8_t*)0x7fff001fed82 = t630;
    *(uint8_t*)0x7fff001fed81 = t631;
    *(uint64_t*)0x7fff001fed80 = v7005;

    // 0x141a54a5c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t632;
    *(uint8_t*)0x7fff001fecfe = t633;
    *(uint8_t*)0x7fff001fecfd = t634;
    *(uint8_t*)0x7fff001fecfc = t635;
    *(uint8_t*)0x7fff001fecfb = t636;
    *(uint8_t*)0x7fff001fecfa = t637;
    *(uint8_t*)0x7fff001fecf9 = t638;
    *(uint64_t*)0x7fff001fecf8 = v7018;

    // 0x141a54a6b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t639;
    *(uint8_t*)0x7fff001fecf6 = t640;
    *(uint8_t*)0x7fff001fecf5 = t641;
    *(uint8_t*)0x7fff001fecf4 = t642;
    *(uint8_t*)0x7fff001fecf3 = t643;
    *(uint8_t*)0x7fff001fecf2 = t644;
    *(uint8_t*)0x7fff001fecf1 = t645;
    *(uint64_t*)0x7fff001fecf0 = v7031;

    // 0x141a54a7a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t646;
    *(uint8_t*)0x7fff001fece6 = t647;
    *(uint8_t*)0x7fff001fece5 = t648;
    *(uint8_t*)0x7fff001fece4 = t649;
    *(uint8_t*)0x7fff001fece3 = t650;
    *(uint8_t*)0x7fff001fece2 = t651;
    *(uint8_t*)0x7fff001fece1 = t652;
    *(uint64_t*)0x7fff001fece0 = v7044;

    // 0x141a54a89: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t653;
    *(uint8_t*)0x7fff001fecee = t654;
    *(uint8_t*)0x7fff001feced = t655;
    *(uint8_t*)0x7fff001fecec = t656;
    *(uint8_t*)0x7fff001feceb = t657;
    *(uint8_t*)0x7fff001fecea = t658;
    *(uint8_t*)0x7fff001fece9 = t659;
    *(uint64_t*)0x7fff001fece8 = v7057;

    // 0x141a54a98: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t660;
    *(uint8_t*)0x7fff001fed5e = t661;
    *(uint8_t*)0x7fff001fed5d = t662;
    *(uint8_t*)0x7fff001fed5c = t663;
    *(uint8_t*)0x7fff001fed5b = t664;
    *(uint8_t*)0x7fff001fed5a = t665;
    *(uint8_t*)0x7fff001fed59 = t666;
    *(uint64_t*)0x7fff001fed58 = v7070;

    // 0x141a54aa7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xda;
    *(uint8_t*)0x7fff001fed76 = 0x72;
    *(uint8_t*)0x7fff001fed75 = 0x1d;
    *(uint8_t*)0x7fff001fed74 = 0x42;
    *(uint8_t*)0x7fff001fed73 = 0x39;
    *(uint8_t*)0x7fff001fed72 = 0x1a;
    *(uint8_t*)0x7fff001fed71 = 0x41;
    *(uint64_t*)0x7fff001fed70 = v7083;

    // 0x141a54ac5: cmp edi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54adc: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54b31: mov word ptr [r10 + r8], di
    *(uint8_t*)0x3d1 = 0x0;
    *(uint8_t*)0x3d0 = 0x0;
    *(uint16_t*)0x3d0 = 0x0;

    // 0x141a54b71: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x257 = 0x0;
    *(uint8_t*)0x256 = 0x5c;
    *(uint8_t*)0x255 = 0x0;
    *(uint8_t*)0x254 = 0x3f;
    *(uint8_t*)0x253 = 0x0;
    *(uint8_t*)0x252 = 0x3f;
    *(uint8_t*)0x251 = 0x0;
    *(uint64_t*)0x250 = v7304;

    // 0x141a54bab: mov word ptr [rsi + r8], di
    *(uint8_t*)0x259 = 0x0;
    *(uint8_t*)0x258 = 0x0;
    *(uint16_t*)0x258 = 0x0;

    // 0x141a54bba: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v6986;

    // 0x141a54bc2: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x49;
    *(uint8_t*)0x7fff001fed66 = 0xee;
    *(uint8_t*)0x7fff001fed65 = 0x9c;
    *(uint8_t*)0x7fff001fed64 = 0xa7;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0x56;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v7397;

    // 0x141a54be4: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4d77a026a1e60819;

    // 0x141a54beb: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v7435;

    // 0x141a54bfc: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4d77a026a1e6081a;

    // 0x141a54c03: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7465;

    // 0x141a54c3f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v7358;

    // 0x141a54c50: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7554;

    // 0x141a54c5d: cmp ebx, 0x1a
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54c76: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54cc0: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xc3;
    *(uint8_t*)0x7fff001fedee = 0x15;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x36;
    *(uint8_t*)0x7fff001fedeb = 0x5b;
    *(uint8_t*)0x7fff001fedea = 0x78;
    *(uint8_t*)0x7fff001fede9 = 0x38;
    *(uint64_t*)0x7fff001fede8 = v6896;

    // 0x141a54d2f: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v6096;

    // 0x141a54d78: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7778;

    // 0x141a54d92: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x141a54da8: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7914;

    // 0x141a54e01: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4f415bca0193e8f4;

    // 0x141a54e2c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8125;

    // 0x141a54f05: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8400;

    // 0x141a54f9e: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8506;

    // 0x141a54fdb: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v8657;

    // 0x141a55028: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcd84037ad8d6fd06;

    // 0x141a550ab: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8913;

    // 0x141a550bf: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8839;

    // 0x141a550e6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8987;

    // 0x141a55135: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9080;

    // 0x141a55184: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4ad405c23b34aab8;

    // 0x141a5518b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9188;

    // 0x141a551a0: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9207;

    // 0x141a551d6: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xae;
    *(uint8_t*)0x7fff001fed16 = 0x98;
    *(uint8_t*)0x7fff001fed15 = 0x8c;
    *(uint8_t*)0x7fff001fed14 = 0xe8;
    *(uint8_t*)0x7fff001fed13 = 0x91;
    *(uint8_t*)0x7fff001fed12 = 0xa1;
    *(uint8_t*)0x7fff001fed11 = 0x13;
    *(uint64_t*)0x7fff001fed10 = v9280;

    // 0x141a5521e: mov ecx, esi
    *(bytes<0>*)<sym> = t667;

    // 0x141a5524d: mov ecx, esi
    *(bytes<0>*)<sym> = t668;

    // 0x141a5528c: mov ecx, esi
    *(bytes<0>*)<sym> = t669;

    // 0x141a552af: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v9526;

    // 0x141a552e1: mov ecx, esi
    *(bytes<0>*)<sym> = t670;

    // 0x141a552fa: cmp r15, rcx
    *(bytes<0>*)<sym> = t671;

    // 0x141a55306: movzx ecx, r9b
    *(bytes<0>*)<sym> = t672;
    *(bytes<0>*)<sym> = t673;

    // 0x141a5530a: and esi, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x141a5530f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t675;
    *(uint8_t*)0x7fff001fee26 = t676;
    *(uint8_t*)0x7fff001fee25 = t677;
    *(uint8_t*)0x7fff001fee24 = t678;
    *(uint8_t*)0x7fff001fee23 = t679;
    *(uint8_t*)0x7fff001fee22 = t680;
    *(uint8_t*)0x7fff001fee21 = t681;
    *(uint64_t*)0x7fff001fee20 = v9639;

    // 0x141a55336: mov ecx, esi
    *(bytes<0>*)<sym> = t682;

    // 0x141a55345: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t683;
    *(uint8_t*)0x7fff001fed1e = t684;
    *(uint8_t*)0x7fff001fed1d = t685;
    *(uint8_t*)0x7fff001fed1c = t686;
    *(uint8_t*)0x7fff001fed1b = t687;
    *(uint8_t*)0x7fff001fed1a = t688;
    *(uint8_t*)0x7fff001fed19 = t689;
    *(uint64_t*)0x7fff001fed18 = v9715;

    // 0x141a55366: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v9733;

    // 0x141a553a0: mov ecx, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x141a553b6: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xcf;
    *(uint8_t*)0x7fff001fed36 = 0x45;
    *(uint8_t*)0x7fff001fed35 = 0xae;
    *(uint8_t*)0x7fff001fed34 = 0xde;
    *(uint8_t*)0x7fff001fed33 = 0x96;
    *(uint8_t*)0x7fff001fed32 = 0x9b;
    *(uint8_t*)0x7fff001fed31 = 0xa0;
    *(uint64_t*)0x7fff001fed30 = v9852;

    // 0x141a553ca: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9881;

    // 0x141a553d2: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t691;
    *(uint8_t*)0x7fff001fedde = t692;
    *(uint8_t*)0x7fff001feddd = t693;
    *(uint8_t*)0x7fff001feddc = t694;
    *(uint8_t*)0x7fff001feddb = t695;
    *(uint8_t*)0x7fff001fedda = t696;
    *(uint8_t*)0x7fff001fedd9 = t697;
    *(uint64_t*)0x7fff001fedd8 = v9894;

    // 0x141a55414: mov ecx, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x141a55417: mov edi, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x141a5541d: mov ecx, edx
    *(bytes<0>*)<sym> = t698;

    // 0x141a55447: mov ecx, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x141a5544d: mov ecx, edx
    *(bytes<0>*)<sym> = t699;

    // 0x141a55463: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10068;

    // 0x141a5547a: cmp r9, rcx
    *(bytes<0>*)<sym> = t700;

    // 0x141a554a9: mov ecx, edx
    *(bytes<0>*)<sym> = t701;

    // 0x141a554ae: and ebx, r8d
    *(bytes<0>*)<sym> = t702;

    // 0x141a554c8: cmp r12, rcx
    *(bytes<0>*)<sym> = t703;

    // 0x141a554f6: mov ecx, edx
    *(bytes<0>*)<sym> = t704;

    // 0x141a5550a: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v10259;

    // 0x141a55524: cmp r12, rcx
    *(bytes<0>*)<sym> = t705;

    // 0x141a5554b: mov ecx, edx
    *(bytes<0>*)<sym> = t706;

    // 0x141a55550: and eax, r8d
    *(bytes<0>*)<sym> = t707;

    // 0x141a55553: and eax, ebx
    *(bytes<0>*)<sym> = t708;

    // 0x141a5558e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t709;
    *(uint8_t*)0x7fff001fedc6 = t710;
    *(uint8_t*)0x7fff001fedc5 = t711;
    *(uint8_t*)0x7fff001fedc4 = t712;
    *(uint8_t*)0x7fff001fedc3 = t713;
    *(uint8_t*)0x7fff001fedc2 = t714;
    *(uint8_t*)0x7fff001fedc1 = t715;
    *(uint64_t*)0x7fff001fedc0 = v10436;

    // 0x141a555b2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t716;
    *(uint8_t*)0x7fff001fedfe = t717;
    *(uint8_t*)0x7fff001fedfd = t718;
    *(uint8_t*)0x7fff001fedfc = t719;
    *(uint8_t*)0x7fff001fedfb = t720;
    *(uint8_t*)0x7fff001fedfa = t721;
    *(uint8_t*)0x7fff001fedf9 = t722;
    *(uint64_t*)0x7fff001fedf8 = v10363;

    // 0x141a555bd: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t723;
    *(uint8_t*)0x7fff001fee1e = t724;
    *(uint8_t*)0x7fff001fee1d = t725;
    *(uint8_t*)0x7fff001fee1c = t726;
    *(uint8_t*)0x7fff001fee1b = t727;
    *(uint8_t*)0x7fff001fee1a = t728;
    *(uint8_t*)0x7fff001fee19 = t729;
    *(uint64_t*)0x7fff001fee18 = v10522;

    // 0x141a555f0: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10561;

    // 0x141a555f7: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t730;
    *(uint8_t*)0x7fff001fee06 = t731;
    *(uint8_t*)0x7fff001fee05 = t732;
    *(uint8_t*)0x7fff001fee04 = t733;
    *(uint8_t*)0x7fff001fee03 = t720;
    *(uint8_t*)0x7fff001fee02 = t721;
    *(uint8_t*)0x7fff001fee01 = t722;
    *(uint64_t*)0x7fff001fee00 = v10570;

    // 0x141a55653: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t734;
    *(uint8_t*)0x7fff001fedd6 = t735;
    *(uint8_t*)0x7fff001fedd5 = t736;
    *(uint8_t*)0x7fff001fedd4 = t737;
    *(uint8_t*)0x7fff001fedd3 = t738;
    *(uint8_t*)0x7fff001fedd2 = t739;
    *(uint8_t*)0x7fff001fedd1 = t740;
    *(uint64_t*)0x7fff001fedd0 = v10705;

    // 0x141a5565a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t741;
    *(uint8_t*)0x7fff001fedae = t742;
    *(uint8_t*)0x7fff001fedad = t743;
    *(uint8_t*)0x7fff001fedac = t744;
    *(uint8_t*)0x7fff001fedab = t745;
    *(uint8_t*)0x7fff001fedaa = t746;
    *(uint8_t*)0x7fff001feda9 = t747;
    *(uint64_t*)0x7fff001feda8 = v10724;

    // 0x141a5566d: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141a55687: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141a5568a: cmp al, 0xa
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a556b2: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a556d6: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x141a556dc: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a55755: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x6d;
    *(uint8_t*)0x7fff001fedf6 = 0x4a;
    *(uint8_t*)0x7fff001fedf5 = 0x2d;
    *(uint8_t*)0x7fff001fedf4 = 0xe5;
    *(uint8_t*)0x7fff001fedf3 = 0x6a;
    *(uint8_t*)0x7fff001fedf2 = 0x2c;
    *(uint8_t*)0x7fff001fedf1 = 0xec;
    *(uint64_t*)0x7fff001fedf0 = v11059;

    // 0x141a5579a: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t748;
    *(uint8_t*)0x7fff001feda6 = t749;
    *(uint8_t*)0x7fff001feda5 = t750;
    *(uint8_t*)0x7fff001feda4 = t751;
    *(uint8_t*)0x7fff001feda3 = t752;
    *(uint8_t*)0x7fff001feda2 = t753;
    *(uint8_t*)0x7fff001feda1 = t754;
    *(uint64_t*)0x7fff001feda0 = v11152;

    // 0x141a557c7: cmp byte ptr [rbp - 2], bl
    *(bytes<0>*)<sym> = 0xec;

    // 0x141a557eb: cmp byte ptr [rbp - 3], r8b
    *(bytes<0>*)<sym> = 0xf5;

    // 0x141a557f3: test dl, 0x1f
    *(bytes<0>*)<sym> = 0xb;

    // 0x141a55821: cmp byte ptr [rbp - 0x58], r10b
    *(bytes<0>*)<sym> = 0xe9;

    // 0x141a55830: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t755;
    *(uint8_t*)0x7fff001fee46 = t756;
    *(uint8_t*)0x7fff001fee45 = t757;
    *(uint8_t*)0x7fff001fee44 = t758;
    *(uint8_t*)0x7fff001fee43 = t759;
    *(uint8_t*)0x7fff001fee42 = t760;
    *(uint8_t*)0x7fff001fee41 = t761;
    *(uint64_t*)0x7fff001fee40 = v11394;

    // 0x141a5583a: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t762;
    *(uint8_t*)0x7fff001fee4e = t763;
    *(uint8_t*)0x7fff001fee4d = t764;
    *(uint8_t*)0x7fff001fee4c = t765;
    *(uint8_t*)0x7fff001fee4b = t766;
    *(uint8_t*)0x7fff001fee4a = t767;
    *(uint8_t*)0x7fff001fee49 = t768;
    *(uint64_t*)0x7fff001fee48 = v11407;

    // 0x141a55842: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t769;
    *(uint8_t*)0x7fff001fee76 = t770;
    *(uint8_t*)0x7fff001fee75 = t771;
    *(uint8_t*)0x7fff001fee74 = t772;
    *(uint8_t*)0x7fff001fee73 = t773;
    *(uint8_t*)0x7fff001fee72 = t774;
    *(uint8_t*)0x7fff001fee71 = t775;
    *(uint64_t*)0x7fff001fee70 = v11420;

    // 0x141a55849: test r12b, 0x1f
    *(bytes<0>*)<sym> = 0x17;

    // 0x141a558c3: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t776;
    *(uint8_t*)0x7fff001feece = t777;
    *(uint8_t*)0x7fff001feecd = t778;
    *(uint8_t*)0x7fff001feecc = t779;
    *(uint8_t*)0x7fff001feecb = t780;
    *(uint8_t*)0x7fff001feeca = t781;
    *(uint8_t*)0x7fff001feec9 = t782;
    *(uint64_t*)0x7fff001feec8 = v11582;

    // 0x141a55907: mov qword ptr [r11 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t783;
    *(uint8_t*)0x7fff001feeee = t784;
    *(uint8_t*)0x7fff001feeed = t785;
    *(uint8_t*)0x7fff001feeec = t786;
    *(uint8_t*)0x7fff001feeeb = t787;
    *(uint8_t*)0x7fff001feeea = t788;
    *(uint8_t*)0x7fff001feee9 = t789;
    *(uint64_t*)0x7fff001feee8 = v11654;

    // 0x141a5595a: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t790;
    *(uint8_t*)0x7fff001fede6 = t791;
    *(uint8_t*)0x7fff001fede5 = t792;
    *(uint8_t*)0x7fff001fede4 = t793;
    *(uint8_t*)0x7fff001fede3 = t679;
    *(uint8_t*)0x7fff001fede2 = t680;
    *(uint8_t*)0x7fff001fede1 = t681;
    *(uint64_t*)0x7fff001fede0 = v11717;

    // 0x141a5598f: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t794;
    *(uint8_t*)0x7fff001fef36 = t795;
    *(uint8_t*)0x7fff001fef35 = t796;
    *(uint8_t*)0x7fff001fef34 = t797;
    *(uint8_t*)0x7fff001fef33 = t798;
    *(uint8_t*)0x7fff001fef32 = t799;
    *(uint8_t*)0x7fff001fef31 = t800;
    *(uint64_t*)0x7fff001fef30 = v11808;

    // 0x141a559a7: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t801;
    *(uint8_t*)0x7fff001fef46 = t802;
    *(uint8_t*)0x7fff001fef45 = t803;
    *(uint8_t*)0x7fff001fef44 = t804;
    *(uint8_t*)0x7fff001fef43 = t805;
    *(uint8_t*)0x7fff001fef42 = t806;
    *(uint8_t*)0x7fff001fef41 = t807;
    *(uint64_t*)0x7fff001fef40 = v11841;

    // 0x141a55a45: mov qword ptr [r11 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t808;
    *(uint8_t*)0x7fff001fef96 = t809;
    *(uint8_t*)0x7fff001fef95 = t810;
    *(uint8_t*)0x7fff001fef94 = t811;
    *(uint8_t*)0x7fff001fef93 = t812;
    *(uint8_t*)0x7fff001fef92 = t813;
    *(uint8_t*)0x7fff001fef91 = t814;
    *(uint64_t*)0x7fff001fef90 = v12030;

    // 0x141a55a8b: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t815;
    *(uint8_t*)0x7fff001fefb6 = t816;
    *(uint8_t*)0x7fff001fefb5 = t817;
    *(uint8_t*)0x7fff001fefb4 = t818;
    *(uint8_t*)0x7fff001fefb3 = t819;
    *(uint8_t*)0x7fff001fefb2 = t820;
    *(uint8_t*)0x7fff001fefb1 = t821;
    *(uint64_t*)0x7fff001fefb0 = v12131;

    // 0x141a55b1b: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t822;
    *(uint8_t*)0x7fff001fefde = t823;
    *(uint8_t*)0x7fff001fefdd = t824;
    *(uint8_t*)0x7fff001fefdc = t825;
    *(uint8_t*)0x7fff001fefdb = t826;
    *(uint8_t*)0x7fff001fefda = t827;
    *(uint8_t*)0x7fff001fefd9 = t828;
    *(uint64_t*)0x7fff001fefd8 = v12306;

    // 0x141a55b74: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t829;
    *(uint8_t*)0x7fff001fefe6 = t830;
    *(uint8_t*)0x7fff001fefe5 = t831;
    *(uint8_t*)0x7fff001fefe4 = t832;
    *(uint8_t*)0x7fff001fefe3 = t833;
    *(uint8_t*)0x7fff001fefe2 = t834;
    *(uint8_t*)0x7fff001fefe1 = t835;
    *(uint64_t*)0x7fff001fefe0 = v12409;

    // 0x141a55bda: mov qword ptr [r11 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t836;
    *(uint8_t*)0x7fff001fefee = t837;
    *(uint8_t*)0x7fff001fefed = t838;
    *(uint8_t*)0x7fff001fefec = t839;
    *(uint8_t*)0x7fff001fefeb = t840;
    *(uint8_t*)0x7fff001fefea = t841;
    *(uint8_t*)0x7fff001fefe9 = t842;
    *(uint64_t*)0x7fff001fefe8 = v12524;

    // 0x141a55be8: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t843;
    *(uint8_t*)0x7fff001feff6 = t844;
    *(uint8_t*)0x7fff001feff5 = t845;
    *(uint8_t*)0x7fff001feff4 = t846;
    *(uint8_t*)0x7fff001feff3 = t847;
    *(uint8_t*)0x7fff001feff2 = t848;
    *(uint8_t*)0x7fff001feff1 = t849;
    *(uint64_t*)0x7fff001feff0 = v12543;

    // 0x14042a09f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x14042a0a4;

    // 0x14042a0ac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x14042a0b0;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t850;
    *(uint8_t*)0x7fff001feff6 = t851;
    *(uint8_t*)0x7fff001feff5 = t852;
    *(uint8_t*)0x7fff001feff4 = t853;
    *(uint8_t*)0x7fff001feff3 = t854;
    *(uint8_t*)0x7fff001feff2 = t855;
    *(uint8_t*)0x7fff001feff1 = t856;
    *(uint64_t*)0x7fff001feff0 = v12794;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t857;
    *(uint8_t*)0x7fff001fefee = t858;
    *(uint8_t*)0x7fff001fefed = t859;
    *(uint8_t*)0x7fff001fefec = t860;
    *(uint8_t*)0x7fff001fefeb = t861;
    *(uint8_t*)0x7fff001fefea = t862;
    *(uint8_t*)0x7fff001fefe9 = t863;
    *(uint64_t*)0x7fff001fefe8 = v12826;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t864;
    *(uint8_t*)0x7fff001fefe6 = t865;
    *(uint8_t*)0x7fff001fefe5 = t866;
    *(uint8_t*)0x7fff001fefe4 = t867;
    *(uint8_t*)0x7fff001fefe3 = t868;
    *(uint8_t*)0x7fff001fefe2 = t869;
    *(uint8_t*)0x7fff001fefe1 = t870;
    *(uint64_t*)0x7fff001fefe0 = v12824;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;
```

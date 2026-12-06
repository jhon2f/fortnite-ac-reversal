# Devirtualized pseudocode — chain bdll_1803b348e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b348e` |
| seed | `0x73f974b079f44cbd` |
| insns_emulated | `10000` |
| expected_insns | `4687` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181445543` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 9147 |
| raw mem_writes | 4730 |
| stmts after lifting | 13877 |
| constant-only writes before fold | 10519 |
| constant-only writes after fold  | 10519 |
| byte-stores coalesced | 600 |
| stmts killed by DCE | 8997 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.31 |

## Final register state (meta.final_regs)

```
   rax = 0xff7ffefffffdbff9
   rcx = 0xfb7bfeffffd59f00
   rdx = 0xfddc777f16339eb4
   r12 = 0x0
   r13 = 0x8e6c9cb134a5ad8f
   rsp = 0x7fff001fea30
   rip = 0x181445546
```

## CSE common sub-expressions

```
    t1 = -(v11309)
    t2 = (v13192 ^ v13188)
    t3 = (v13194 * v13188)
    t4 = (v13205 >> 0x3e)
    t5 = (v13238 >> 0x20)
    t6 = zext<?>(v13247)
    t7 = (v13240 >> (zext<64>(extract<7:0>(v13211)) & 0x3f))
    t8 = (v13271 ^ v13269)
    t9 = (v13273 * v13269)
   t10 = (v13284 >> 0x3e)
   t11 = (v13250 ^ v13201)
   t12 = (v13312 >> 0x20)
   t13 = zext<?>(v13321)
   t14 = (v13314 >> (zext<64>(extract<7:0>(v13288)) & 0x3f))
   t15 = (v13305 * v13188)
   t16 = (v13324 ^ v13280)
   t17 = (v13335 * v13269)
   t18 = (v13342 ^ v13331)
   t19 = concat(0x0, ((v13449 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v13453)
   t21 = (v13465 ^ v13463)
   t22 = (v13467 * v13463)
   t23 = (v13478 >> 0x3e)
   t24 = (v13489 >> 0x20)
   t25 = zext<?>(v13498)
   t26 = (v13491 >> (zext<64>(extract<7:0>(v13482)) & 0x3f))
   t27 = (v13501 ^ v13474)
   t28 = (v13508 * v13463)
   t29 = (v13515 ^ v13331)
   t30 = concat(0x0, ((v13550 == 1) ? 0x1 : 0x0))
   t31 = (v13563 ^ v13561)
   t32 = (v13565 * v13561)
   t33 = (v13576 >> 0x3e)
   t34 = (v13587 >> 0x20)
   t35 = zext<?>(v13596)
   t36 = (v13589 >> (zext<64>(extract<7:0>(v13580)) & 0x3f))
   t37 = (v13599 ^ v13572)
   t38 = (v13606 * v13561)
   t39 = (v13613 ^ v13331)
   t40 = concat(0x0, ((v13639 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v13643)
   t42 = (v13190 ^ v13653)
   t43 = (v13655 * v13653)
   t44 = (v13666 >> 0x3e)
   t45 = (v13677 >> 0x20)
   t46 = zext<?>(v13688)
   t47 = (v13681 >> (zext<64>(extract<7:0>(v13670)) & 0x3f))
   t48 = zext<?>(v13698)
   t49 = zext<?>(v13701)
   t50 = (v13691 ^ v13679)
   t51 = (v13729 * v13736)
   t52 = (v13738 ^ v13331)
   t53 = (v13760 + v13742)
   t54 = (v13798 + v13796)
   t55 = concat(extract<63:8>(v13644), 0xfe)
   t56 = zext<?>(v13967)
   t57 = zext<?>(v14019)
   t58 = zext<?>(v14097)
   t59 = zext<?>(v14169)
   t60 = zext<?>(v14268)
   t61 = zext<?>(v14315)
   t62 = zext<?>(v14380)
   t63 = zext<?>(v14452)
   t64 = zext<?>(v14590)
   t65 = zext<?>(v14659)
   t66 = zext<?>(v14726)
   t67 = zext<?>(v14805)
   t68 = zext<?>(v14919)
   t69 = zext<?>(v14973)
   t70 = zext<?>(v15051)
   t71 = zext<?>(v15125)
   t72 = zext<?>(v15700)
   t73 = concat(extract<63:8>(v15701), 0x0)
   t74 = zext<?>(v15710)
   t75 = concat(extract<63:8>(v15711), 0x0)
   t76 = -(v15820)
   t77 = (v16368 * v15820)
   t78 = (v16374 * v15820)
   t79 = (v16471 - v16473)
   t80 = -(v16473)
   t81 = (v16507 - v16503)
   t82 = (v16475 - v16503)
   t83 = (v16503 + v16473)
   t84 = -(v16603)
   t85 = (v16761 + v16631)
   t86 = (v16631 + v16725)
   t87 = (v16989 * v3466)
   t88 = -(v17014)
   t89 = (v17093 * v17087)
   t90 = (v25630 + v25628)
   t91 = (v26583 ^ v26581)
   t92 = (v26587 * v26581)
   t93 = (v26628 >> 0x2)
   t94 = (v26639 >> 0x20)
   t95 = zext<?>(v26648)
   t96 = (v26641 >> (zext<64>(extract<7:0>(v26632)) & 0x3f))
   t97 = (v26660 ^ v26658)
   t98 = (v26662 * v26658)
   t99 = (v26673 >> 0x2)
  t100 = (v26651 ^ v26594)
  t101 = (v26684 * v26581)
  t102 = (v26695 >> 0x20)
  t103 = zext<?>(v26704)
  t104 = (v26697 >> (zext<64>(extract<7:0>(v26677)) & 0x3f))
  t105 = (v26707 ^ v26669)
  t106 = (v26714 * v26658)
  t107 = (v26721 ^ v26691)
  t108 = (v26732 ^ v26725)
  t109 = concat(0x0, ((v26746 == 0) ? 0x1 : 0x0))
  t110 = (v26763 ^ v26761)
  t111 = (v26776 * v26761)
  t112 = (v26787 >> 0x2)
  t113 = (v26802 >> 0x20)
  t114 = zext<?>(v26811)
  t115 = (v26804 >> (zext<64>(extract<7:0>(v26795)) & 0x3f))
  t116 = (v26814 ^ v26783)
  t117 = (v26821 * v26761)
  t118 = (v26828 ^ v26691)
  t119 = (v26852 ^ v26832)
  t120 = concat(0x0, ((v26866 == 0) ? 0x1 : 0x0))
  t121 = (v26883 ^ v26881)
  t122 = (v26885 * v26881)
  t123 = (v26896 >> 0x2)
  t124 = (v26907 >> 0x20)
  t125 = zext<?>(v26916)
  t126 = (v26909 >> (zext<64>(extract<7:0>(v26900)) & 0x3f))
  t127 = (v26919 ^ v26892)
  t128 = (v26926 * v26881)
  t129 = (v26933 ^ v26839)
  t130 = concat(0x0, ((v26966 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, ((v26966 == 0) ? 0x1 : 0x0))
  t132 = (v26987 ^ v26985)
  t133 = (v26989 * v26985)
  t134 = (v27017 >> 0x3c)
  t135 = (v27028 >> 0x20)
  t136 = zext<?>(v27037)
  t137 = (v27030 >> (zext<64>(extract<7:0>(v27021)) & 0x3f))
  t138 = (v27049 ^ v27047)
  t139 = (v27051 * v27047)
  t140 = (v27062 >> 0x3c)
  t141 = (v27073 >> 0x20)
  t142 = zext<?>(v27082)
  t143 = (v27075 >> (zext<64>(extract<7:0>(v27066)) & 0x3f))
  t144 = (v27040 ^ v26996)
  t145 = (v27092 * v26985)
  t146 = (v27085 ^ v27058)
  t147 = (v27123 ^ v27110)
  t148 = (v27125 * v27110)
  t149 = (v27136 >> 0x3c)
  t150 = (v27103 * v27047)
  t151 = (v27153 ^ v27099)
  t152 = (v27164 >> 0x20)
  t153 = zext<?>(v27173)
  t154 = (v27166 >> (zext<64>(extract<7:0>(v27146)) & 0x3f))
  t155 = (v27183 ^ v27157)
  t156 = (v27176 ^ v27132)
  t157 = (v27192 * v27110)
  t158 = (v27199 ^ v27099)
  t159 = (v27221 ^ v27203)
  t160 = (v27223 | v27185)
  t161 = concat(0x648e5948c66a5c, ((v27248 == 1) ? 0x1 : 0x0))
  t162 = (v26983 ^ v27252)
  t163 = (v27254 * v27252)
  t164 = (v27265 >> 0x3c)
  t165 = (v27276 >> 0x20)
  t166 = zext<?>(v27285)
  t167 = (v27278 >> (zext<64>(extract<7:0>(v27269)) & 0x3f))
  t168 = (v27288 ^ v27261)
  t169 = (v27295 * v27252)
  t170 = concat(0x648e5948c66a5c, (((v27248 == 1) ? 0x1 : 0x0) & 0x1))
  t171 = (v27302 ^ v27099)
  t172 = concat(0x0, ((v27328 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v27335)
  t174 = zext<?>(v27338)
  t175 = (v26981 | v27357)
  t176 = (v26879 | v27364)
  t177 = (v27339 | v27378)
  t178 = (v27371 | v27391)
  t179 = (v27416 * v27409)
  t180 = (v27422 + v27418)
  t181 = (v27432 * v27409)
  t182 = (v27438 + v27434)
  t183 = (v28197 + v27602)
  t184 = (v28258 - v28266)
  t185 = (v28282 + v28274)
  t186 = (v28292 + v28311)
  t187 = (v43969 ^ v43965)
  t188 = (v43971 * v43965)
  t189 = (v43993 >> 0xc)
  t190 = (v43978 >> 0x20)
  t191 = zext<?>(v44013)
  t192 = (v44006 >> (zext<64>(extract<7:0>(v43999)) & 0x3f))
  t193 = (v44025 ^ v44023)
  t194 = (v44029 * v44023)
  t195 = (v44051 >> 0xc)
  t196 = (v44036 >> 0x20)
  t197 = zext<?>(v44071)
  t198 = (v44064 >> (zext<64>(extract<7:0>(v44057)) & 0x3f))
  t199 = (v44083 ^ v44081)
  t200 = (v44085 * v44081)
  t201 = (v44096 >> 0xc)
  t202 = (v44107 >> 0x20)
  t203 = zext<?>(v44116)
  t204 = (v44109 >> (zext<64>(extract<7:0>(v44100)) & 0x3f))
  t205 = (v44027 ^ v44126)
  t206 = (v44128 * v44126)
  t207 = (v44139 >> 0xc)
  t208 = (v44150 >> 0x20)
  t209 = zext<?>(v44159)
  t210 = (v44152 >> (zext<64>(extract<7:0>(v44143)) & 0x3f))
  t211 = (v44016 ^ v43978)
  t212 = (v44507 * v44514)
  t213 = (v44074 ^ v44036)
  t214 = (v44520 * v44527)
  t215 = (v44516 ^ v44529)
  t216 = (v44540 ^ v44533)
  t217 = (v44119 ^ v44092)
  t218 = (v44562 * v44569)
  t219 = (v44571 ^ v44529)
  t220 = (v44582 ^ v44575)
  t221 = (v44162 ^ v44135)
  t222 = (v44602 * v44609)
  t223 = (v44611 ^ v44529)
  t224 = (v44622 ^ v44615)
  t225 = (v44700 | v44549)
  t226 = (v44702 | v44631)
  t227 = concat(0x0, ((v44721 == 1) ? 0x1 : 0x0))
  t228 = concat(extract<63:8>(v44584), 0xcc)
  t229 = zext<?>(v44791)
  t230 = zext<?>(v44799)
  t231 = (v44854 * v44800)
  t232 = (v44862 + v44836)
  t233 = (v44874 - v44866)
  t234 = (v44888 | v26741)
  t235 = concat(0x5962d954b5dba8, ((v44895 == 1) ? 0x1 : 0x0))
  t236 = (v44899 ^ v44897)
  t237 = (v44903 * v44897)
  t238 = (v44914 >> 0x2)
  t239 = (v44925 >> 0x20)
  t240 = zext<?>(v44934)
  t241 = (v44927 >> (zext<64>(extract<7:0>(v44918)) & 0x3f))
  t242 = (v44957 ^ v44955)
  t243 = (v44959 * v44955)
  t244 = concat(extract<63:8>(v44935), 0x3c)
  t245 = (v44981 >> 0x3c)
  t246 = (v44966 >> 0x20)
  t247 = zext<?>(v44999)
  t248 = (v44992 >> (zext<64>(extract<7:0>(v44985)) & 0x3f))
  t249 = (v45056 + v45093)
  t250 = (v45112 - v45097)
  t251 = concat(0x5962d954b5dba8, (((v44895 == 1) ? 0x1 : 0x0) & v28241))
  t252 = zext<?>(v45299)
  t253 = zext<?>(v45310)
  t254 = (v45318 ^ v44910)
  t255 = (v45320 * v45327)
  t256 = (v45329 ^ v26691)
  t257 = (v45333 - v44866)
  t258 = (v45351 - v44884)
  t259 = (v45367 + v45359)
  t260 = (v45377 ^ v44966)
  t261 = (v45379 * v45386)
  t262 = (v45388 ^ v27099)
  t263 = (v45369 * v45311)
  t264 = (v44884 + v45410)
  t265 = (v45414 + v44866)
  t266 = (v45392 - v44866)
  t267 = (v45424 - v44884)
  t268 = (v45432 - v45410)
  t269 = (v45448 - v45416)
  t270 = (v45440 - v45460)
  t271 = (v45472 + v45464)
  t272 = (v45416 + v27509)
  t273 = (v45482 + v45460)
  t274 = (v45474 * v45498)
  t275 = (v45490 + v45504)
  t276 = (v45506 + v45500)
  t277 = (v45533 * v27522)
  t278 = (v45139 * v45562)
  t279 = (v45095 - v45568)
  t280 = (v45570 - v45564)
  t281 = (v45535 + v45114)
  t282 = (v45586 - v45564)
  t283 = (v45602 * v45604)
  t284 = (v45606 + v45114)
  t285 = (v45114 + v45604)
  t286 = (v45618 - v45564)
  t287 = (v45610 - v45564)
  t288 = (v45568 + v45549)
  t289 = (v45642 + v45564)
  t290 = (v45594 - v45660)
  t291 = (v45626 - v45660)
  t292 = (v45634 - v45660)
  t293 = (v45650 + v45660)
  t294 = (v45664 * v45311)
  t295 = (v45672 - v45696)
  t296 = (v45680 - v45696)
  t297 = (v45688 + v45696)
  t298 = (v45708 - v45726)
  t299 = (v45716 + v45726)
  t300 = (v45730 * v45498)
  t301 = (v45738 + v45746)
  t302 = -(v45798)
  t303 = (v45802 * v45562)
  t304 = (v45798 + v45810)
  t305 = (v45810 + v45794)
  t306 = (v45782 - v45822)
  t307 = (v45840 | v45658)
  t308 = (v45830 * v45842)
  t309 = (v45849 + v45814)
  t310 = (v45865 - v45853)
  t311 = (v45880 + v45872)
  t312 = (v45853 + v45890)
  t313 = -(v45853)
  t314 = (v45896 - v45890)
  t315 = (v45912 + v45904)
  t316 = (v45914 * v45498)
  t317 = (v45922 + v45894)
  t318 = (v45954 * v45956)
  t319 = (v45956 - v45947)
  t320 = (v45962 + v45970)
  t321 = (v45978 * v45980)
  t322 = (v45980 - v45604)
  t323 = (v45604 + v45994)
  t324 = (v45982 - v45998)
  t325 = (v46006 * v45562)
  t326 = (v45994 + v46014)
  t327 = (v45986 - v46018)
  t328 = (v46026 * v45842)
  t329 = -(v45998)
  t330 = (v45998 + v46014)
  t331 = (v46042 - v46014)
  t332 = (v46056 - v46014)
  t333 = (v46064 + v46034)
  t334 = (v46066 - v46034)
  t335 = (v46074 - v46034)
  t336 = (v46082 + v46106)
  t337 = (v46098 - v46106)
  t338 = (v46118 * v45498)
  t339 = (v46126 + v46110)
  t340 = (v46149 | v45838)
  t341 = (v46184 | v46162)
  t342 = (v46200 + v46198)
  t343 = (v46191 * v46202)
  t344 = (v46208 * v46198)
  t345 = (v46200 + v46210)
  t346 = (v46214 - v46204)
  t347 = (v46204 + v45541)
  t348 = (v46222 * v46238)
  t349 = (v46230 + v46240)
  t350 = (v45970 - v45974)
  t351 = (v46263 + v45962)
  t352 = (v46271 - v45947)
  t353 = (v45958 + v46281)
  t354 = (v46281 + v46210)
  t355 = (v46291 * v46315)
  t356 = (v46273 - v46317)
  t357 = (v46299 - v46317)
  t358 = (v46333 - v46329)
  t359 = (v46341 * v45838)
  t360 = (v46307 - v46317)
  t361 = (v46353 - v46329)
  t362 = (v46361 - v46349)
  t363 = (v46369 * v46238)
  t364 = (v45974 + v45947)
  t365 = (v46381 + v46317)
  t366 = (v46389 + v46329)
  t367 = (v46397 + v46349)
  t368 = (v46413 + v46405)
  t369 = (v46415 + v46377)
  t370 = (v46442 | v46162)
  t371 = (v46481 | v46449)
  t372 = (v46488 * v46471)
  t373 = (v46815 | v46449)
  t374 = (v46839 + v46843)
  t375 = (v46845 * v46829)
  t376 = (v46851 * v46843)
  t377 = (v46853 + v46839)
  t378 = (v46833 + v46847)
  t379 = (v46857 - v46847)
  t380 = (v46873 * v46479)
  t381 = (v46881 + v46865)
  t382 = (v46995 * v46315)
  t383 = (v46954 + v47003)
  t384 = (v46936 - v47007)
  t385 = (v47009 + v46928)
  t386 = (v47049 - v47003)
  t387 = (v47057 - v47003)
  t388 = (v47081 + v47007)
  t389 = (v47065 - v47099)
  t390 = (v47017 - v47099)
  t391 = (v47073 - v47099)
  t392 = (v47089 + v47099)
  t393 = (v47103 * v45838)
  t394 = (v47111 - v47135)
  t395 = (v47119 - v47135)
  t396 = (v47127 + v47135)
  t397 = (v47147 - v47163)
  t398 = (v47155 + v47163)
  t399 = (v47167 * v46479)
  t400 = (v47175 + v47183)
  t401 = concat(extract<63:8>(v46315), 0xcc)
  t402 = zext<?>(v47544)
  t403 = zext<?>(v47589)
  t404 = zext<?>(v47634)
  t405 = zext<?>(v47677)
  t406 = extract<63:56>(v2059)
  t407 = extract<55:48>(v2059)
  t408 = extract<47:40>(v2059)
  t409 = extract<39:32>(v2059)
  t410 = extract<31:24>(v2059)
  t411 = extract<23:16>(v2059)
  t412 = extract<15:8>(v2059)
  t413 = extract<63:56>(v2050)
  t414 = extract<55:48>(v2050)
  t415 = extract<47:40>(v2050)
  t416 = extract<39:32>(v2050)
  t417 = extract<31:24>(v2050)
  t418 = extract<23:16>(v2050)
  t419 = extract<15:8>(v2050)
  t420 = extract<63:56>(v2056)
  t421 = extract<55:48>(v2056)
  t422 = extract<47:40>(v2056)
  t423 = extract<39:32>(v2056)
  t424 = extract<31:24>(v2056)
  t425 = extract<23:16>(v2056)
  t426 = extract<15:8>(v2056)
  t427 = extract<63:56>(v2048)
  t428 = extract<55:48>(v2048)
  t429 = extract<47:40>(v2048)
  t430 = extract<39:32>(v2048)
  t431 = extract<31:24>(v2048)
  t432 = extract<23:16>(v2048)
  t433 = extract<15:8>(v2048)
  t434 = extract<63:56>(v2049)
  t435 = extract<55:48>(v2049)
  t436 = extract<47:40>(v2049)
  t437 = extract<39:32>(v2049)
  t438 = extract<31:24>(v2049)
  t439 = extract<23:16>(v2049)
  t440 = extract<15:8>(v2049)
  t441 = extract<63:56>(v2055)
  t442 = extract<55:48>(v2055)
  t443 = extract<47:40>(v2055)
  t444 = extract<39:32>(v2055)
  t445 = extract<31:24>(v2055)
  t446 = extract<23:16>(v2055)
  t447 = extract<15:8>(v2055)
  t448 = extract<63:56>(v2054)
  t449 = extract<55:48>(v2054)
  t450 = extract<47:40>(v2054)
  t451 = extract<39:32>(v2054)
  t452 = extract<31:24>(v2054)
  t453 = extract<23:16>(v2054)
  t454 = extract<15:8>(v2054)
  t455 = extract<63:56>(v2051)
  t456 = extract<55:48>(v2051)
  t457 = extract<47:40>(v2051)
  t458 = extract<39:32>(v2051)
  t459 = extract<31:24>(v2051)
  t460 = extract<23:16>(v2051)
  t461 = extract<15:8>(v2051)
  t462 = extract<63:56>(v2247)
  t463 = extract<55:48>(v2247)
  t464 = extract<47:40>(v2247)
  t465 = extract<39:32>(v2247)
  t466 = extract<31:24>(v2247)
  t467 = extract<23:16>(v2247)
  t468 = extract<15:8>(v2247)
  t469 = extract<63:56>(v2058)
  t470 = extract<55:48>(v2058)
  t471 = extract<47:40>(v2058)
  t472 = extract<39:32>(v2058)
  t473 = extract<31:24>(v2058)
  t474 = extract<23:16>(v2058)
  t475 = extract<15:8>(v2058)
  t476 = extract<63:56>(v2053)
  t477 = extract<55:48>(v2053)
  t478 = extract<47:40>(v2053)
  t479 = extract<39:32>(v2053)
  t480 = extract<31:24>(v2053)
  t481 = extract<23:16>(v2053)
  t482 = extract<15:8>(v2053)
  t483 = extract<63:56>(v2057)
  t484 = extract<55:48>(v2057)
  t485 = extract<47:40>(v2057)
  t486 = extract<39:32>(v2057)
  t487 = extract<31:24>(v2057)
  t488 = extract<23:16>(v2057)
  t489 = extract<15:8>(v2057)
  t490 = extract<63:56>(v3388)
  t491 = extract<55:48>(v3388)
  t492 = extract<47:40>(v3388)
  t493 = extract<39:32>(v3388)
  t494 = extract<31:24>(v3388)
  t495 = extract<23:16>(v3388)
  t496 = extract<15:8>(v3388)
  t497 = extract<63:56>(v3427)
  t498 = extract<55:48>(v3427)
  t499 = extract<47:40>(v3427)
  t500 = extract<39:32>(v3427)
  t501 = extract<31:24>(v3427)
  t502 = extract<23:16>(v3427)
  t503 = extract<15:8>(v3427)
  t504 = extract<63:56>(v3440)
  t505 = extract<55:48>(v3440)
  t506 = extract<47:40>(v3440)
  t507 = extract<39:32>(v3440)
  t508 = extract<31:24>(v3440)
  t509 = extract<23:16>(v3440)
  t510 = extract<15:8>(v3440)
  t511 = extract<63:56>(v3453)
  t512 = extract<55:48>(v3453)
  t513 = extract<47:40>(v3453)
  t514 = extract<39:32>(v3453)
  t515 = extract<31:24>(v3453)
  t516 = extract<23:16>(v3453)
  t517 = extract<15:8>(v3453)
  t518 = extract<63:56>(v3466)
  t519 = extract<55:48>(v3466)
  t520 = extract<47:40>(v3466)
  t521 = extract<39:32>(v3466)
  t522 = extract<31:24>(v3466)
  t523 = extract<23:16>(v3466)
  t524 = extract<15:8>(v3466)
  t525 = extract<63:56>(v3479)
  t526 = extract<55:48>(v3479)
  t527 = extract<47:40>(v3479)
  t528 = extract<39:32>(v3479)
  t529 = extract<31:24>(v3479)
  t530 = extract<23:16>(v3479)
  t531 = extract<15:8>(v3479)
  t532 = extract<63:56>(v3492)
  t533 = extract<55:48>(v3492)
  t534 = extract<47:40>(v3492)
  t535 = extract<39:32>(v3492)
  t536 = extract<31:24>(v3492)
  t537 = extract<23:16>(v3492)
  t538 = extract<15:8>(v3492)
  t539 = extract<63:56>(v11355)
  t540 = extract<55:48>(v11355)
  t541 = extract<47:40>(v11355)
  t542 = extract<39:32>(v11355)
  t543 = extract<31:24>(v11355)
  t544 = extract<23:16>(v11355)
  t545 = extract<15:8>(v11355)
  t546 = extract<31:0>(v13211)
  t547 = extract<31:0>(v13288)
  t548 = (v13427 - v13434)
  t549 = extract<31:0>(v13451)
  t550 = extract<31:0>(v13482)
  t551 = (v13528 - v13535)
  t552 = ((v13550 == 1) ? 0x1 : 0x0)
  t553 = extract<31:0>(v13552)
  t554 = extract<31:0>(v13580)
  t555 = (v13617 - v13624)
  t556 = extract<31:0>(v13641)
  t557 = extract<31:0>(v13670)
  t558 = (v13698 & v13643)
  t559 = extract<63:56>(v13742)
  t560 = extract<55:48>(v13742)
  t561 = extract<47:40>(v13742)
  t562 = extract<39:32>(v13742)
  t563 = extract<31:24>(v13742)
  t564 = extract<23:16>(v13742)
  t565 = extract<15:8>(v13742)
  t566 = extract<31:0>(v13965)
  t567 = extract<63:56>(v16452)
  t568 = extract<55:48>(v16452)
  t569 = extract<47:40>(v16452)
  t570 = extract<39:32>(v16452)
  t571 = extract<31:24>(v16452)
  t572 = extract<23:16>(v16452)
  t573 = extract<15:8>(v16452)
  t574 = extract<63:56>(v16580)
  t575 = extract<55:48>(v16580)
  t576 = extract<47:40>(v16580)
  t577 = extract<39:32>(v16580)
  t578 = extract<31:24>(v16580)
  t579 = extract<23:16>(v16580)
  t580 = extract<15:8>(v16580)
  t581 = extract<63:56>(v16872)
  t582 = extract<55:48>(v16872)
  t583 = extract<47:40>(v16872)
  t584 = extract<39:32>(v16872)
  t585 = extract<31:24>(v16872)
  t586 = extract<23:16>(v16872)
  t587 = extract<15:8>(v16872)
  t588 = extract<63:56>(v16997)
  t589 = extract<55:48>(v16997)
  t590 = extract<47:40>(v16997)
  t591 = extract<39:32>(v16997)
  t592 = extract<31:24>(v16997)
  t593 = extract<23:16>(v16997)
  t594 = extract<15:8>(v16997)
  t595 = extract<63:56>(v17167)
  t596 = extract<55:48>(v17167)
  t597 = extract<47:40>(v17167)
  t598 = extract<39:32>(v17167)
  t599 = extract<31:24>(v17167)
  t600 = extract<23:16>(v17167)
  t601 = extract<15:8>(v17167)
  t602 = extract<63:56>(v17235)
  t603 = extract<55:48>(v17235)
  t604 = extract<47:40>(v17235)
  t605 = extract<39:32>(v17235)
  t606 = extract<31:24>(v17235)
  t607 = extract<23:16>(v17235)
  t608 = extract<15:8>(v17235)
  t609 = extract<63:56>(v24995)
  t610 = extract<55:48>(v24995)
  t611 = extract<47:40>(v24995)
  t612 = extract<39:32>(v24995)
  t613 = extract<31:24>(v24995)
  t614 = extract<23:16>(v24995)
  t615 = extract<15:8>(v24995)
  t616 = extract<63:56>(v25008)
  t617 = extract<55:48>(v25008)
  t618 = extract<47:40>(v25008)
  t619 = extract<39:32>(v25008)
  t620 = extract<31:24>(v25008)
  t621 = extract<23:16>(v25008)
  t622 = extract<15:8>(v25008)
  t623 = extract<63:56>(v25021)
  t624 = extract<55:48>(v25021)
  t625 = extract<47:40>(v25021)
  t626 = extract<39:32>(v25021)
  t627 = extract<31:24>(v25021)
  t628 = extract<23:16>(v25021)
  t629 = extract<15:8>(v25021)
  t630 = extract<63:56>(v25034)
  t631 = extract<55:48>(v25034)
  t632 = extract<47:40>(v25034)
  t633 = extract<39:32>(v25034)
  t634 = extract<31:24>(v25034)
  t635 = extract<23:16>(v25034)
  t636 = extract<15:8>(v25034)
  t637 = extract<63:56>(v25047)
  t638 = extract<55:48>(v25047)
  t639 = extract<47:40>(v25047)
  t640 = extract<39:32>(v25047)
  t641 = extract<31:24>(v25047)
  t642 = extract<23:16>(v25047)
  t643 = extract<15:8>(v25047)
  t644 = extract<63:56>(v25060)
  t645 = extract<55:48>(v25060)
  t646 = extract<47:40>(v25060)
  t647 = extract<39:32>(v25060)
  t648 = extract<31:24>(v25060)
  t649 = extract<23:16>(v25060)
  t650 = extract<15:8>(v25060)
  t651 = extract<63:56>(v25869)
  t652 = extract<55:48>(v25869)
  t653 = extract<47:40>(v25869)
  t654 = extract<39:32>(v25869)
  t655 = extract<31:24>(v25869)
  t656 = extract<23:16>(v25869)
  t657 = extract<15:8>(v25869)
  t658 = extract<31:0>(v26632)
  t659 = extract<31:0>(v26677)
  t660 = extract<63:56>(v26741)
  t661 = extract<55:48>(v26741)
  t662 = extract<47:40>(v26741)
  t663 = extract<39:32>(v26741)
  t664 = extract<31:24>(v26741)
  t665 = extract<23:16>(v26741)
  t666 = extract<15:8>(v26741)
  t667 = extract<63:56>(v26585)
  t668 = extract<55:48>(v26585)
  t669 = extract<47:40>(v26585)
  t670 = extract<39:32>(v26585)
  t671 = extract<31:24>(v26585)
  t672 = extract<23:16>(v26585)
  t673 = extract<15:8>(v26585)
  t674 = extract<31:0>(v26795)
  t675 = extract<63:56>(v26691)
  t676 = extract<55:48>(v26691)
  t677 = extract<47:40>(v26691)
  t678 = extract<39:32>(v26691)
  t679 = extract<31:24>(v26691)
  t680 = extract<23:16>(v26691)
  t681 = extract<15:8>(v26691)
  t682 = extract<63:56>(v26861)
  t683 = extract<55:48>(v26861)
  t684 = extract<47:40>(v26861)
  t685 = extract<39:32>(v26861)
  t686 = extract<31:24>(v26861)
  t687 = extract<23:16>(v26861)
  t688 = extract<15:8>(v26861)
  t689 = extract<31:0>(v26900)
  t690 = (v26937 - v26944)
  t691 = extract<31:0>(v27021)
  t692 = extract<31:0>(v27066)
  t693 = extract<63:56>(v26983)
  t694 = extract<55:48>(v26983)
  t695 = extract<47:40>(v26983)
  t696 = extract<39:32>(v26983)
  t697 = extract<31:24>(v26983)
  t698 = extract<23:16>(v26983)
  t699 = extract<15:8>(v26983)
  t700 = extract<31:0>(v27146)
  t701 = extract<63:56>(v27099)
  t702 = extract<55:48>(v27099)
  t703 = extract<47:40>(v27099)
  t704 = extract<39:32>(v27099)
  t705 = extract<31:24>(v27099)
  t706 = extract<23:16>(v27099)
  t707 = extract<15:8>(v27099)
  t708 = extract<31:0>(v27269)
  t709 = (v27313 - v27320)
  t710 = (((v27248 == 1) ? 0x1 : 0x0) & 0x1)
  t711 = zext<?>(v27334)
  t712 = (extract<31:0>(v27332) & v27335)
  t713 = extract<63:56>(v27339)
  t714 = extract<55:48>(v27339)
  t715 = extract<47:40>(v27339)
  t716 = extract<39:32>(v27339)
  t717 = extract<31:24>(v27338)
  t718 = extract<23:16>(v27338)
  t719 = extract<15:8>(v27338)
  t720 = extract<63:56>(v27391)
  t721 = extract<55:48>(v27391)
  t722 = extract<47:40>(v27391)
  t723 = extract<39:32>(v27391)
  t724 = extract<31:24>(v27391)
  t725 = extract<23:16>(v27391)
  t726 = extract<15:8>(v27391)
  t727 = extract<63:56>(v27522)
  t728 = extract<55:48>(v27522)
  t729 = extract<47:40>(v27522)
  t730 = extract<39:32>(v27522)
  t731 = extract<31:24>(v27522)
  t732 = extract<23:16>(v27522)
  t733 = extract<15:8>(v27522)
  t734 = extract<63:56>(v27576)
  t735 = extract<55:48>(v27576)
  t736 = extract<47:40>(v27576)
  t737 = extract<39:32>(v27576)
  t738 = extract<31:24>(v27576)
  t739 = extract<23:16>(v27576)
  t740 = extract<15:8>(v27576)
  t741 = extract<63:56>(v27589)
  t742 = extract<55:48>(v27589)
  t743 = extract<47:40>(v27589)
  t744 = extract<39:32>(v27589)
  t745 = extract<31:24>(v27589)
  t746 = extract<23:16>(v27589)
  t747 = extract<15:8>(v27589)
  t748 = extract<63:56>(v27602)
  t749 = extract<55:48>(v27602)
  t750 = extract<47:40>(v27602)
  t751 = extract<39:32>(v27602)
  t752 = extract<31:24>(v27602)
  t753 = extract<23:16>(v27602)
  t754 = extract<15:8>(v27602)
  t755 = extract<63:56>(v27615)
  t756 = extract<55:48>(v27615)
  t757 = extract<47:40>(v27615)
  t758 = extract<39:32>(v27615)
  t759 = extract<31:24>(v27615)
  t760 = extract<23:16>(v27615)
  t761 = extract<15:8>(v27615)
  t762 = extract<63:56>(v27628)
  t763 = extract<55:48>(v27628)
  t764 = extract<47:40>(v27628)
  t765 = extract<39:32>(v27628)
  t766 = extract<31:24>(v27628)
  t767 = extract<23:16>(v27628)
  t768 = extract<15:8>(v27628)
  t769 = extract<63:56>(v27641)
  t770 = extract<55:48>(v27641)
  t771 = extract<47:40>(v27641)
  t772 = extract<39:32>(v27641)
  t773 = extract<31:24>(v27641)
  t774 = extract<23:16>(v27641)
  t775 = extract<15:8>(v27641)
  t776 = extract<63:56>(v43978)
  t777 = extract<55:48>(v43978)
  t778 = extract<47:40>(v43978)
  t779 = extract<39:32>(v43978)
  t780 = extract<31:24>(v43978)
  t781 = extract<23:16>(v43978)
  t782 = extract<15:8>(v43978)
  t783 = extract<31:0>(v43999)
  t784 = extract<63:56>(v44036)
  t785 = extract<55:48>(v44036)
  t786 = extract<47:40>(v44036)
  t787 = extract<39:32>(v44036)
  t788 = extract<31:24>(v44036)
  t789 = extract<23:16>(v44036)
  t790 = extract<15:8>(v44036)
  t791 = extract<31:0>(v44057)
  t792 = extract<31:0>(v44100)
  t793 = extract<31:0>(v44143)
  t794 = extract<63:56>(v44542)
  t795 = extract<55:48>(v44542)
  t796 = extract<47:40>(v44542)
  t797 = extract<39:32>(v44542)
  t798 = extract<31:24>(v44542)
  t799 = extract<23:16>(v44542)
  t800 = extract<15:8>(v44542)
  t801 = extract<63:56>(v44584)
  t802 = extract<55:48>(v44584)
  t803 = extract<47:40>(v44584)
  t804 = extract<39:32>(v44584)
  t805 = extract<31:24>(v44584)
  t806 = extract<23:16>(v44584)
  t807 = extract<15:8>(v44584)
  t808 = extract<63:56>(v44624)
  t809 = extract<55:48>(v44624)
  t810 = extract<47:40>(v44624)
  t811 = extract<39:32>(v44624)
  t812 = extract<31:24>(v44624)
  t813 = extract<23:16>(v44624)
  t814 = extract<15:8>(v44624)
  t815 = extract<31:0>(v44723)
  t816 = (v44791 & 0x1)
  t817 = extract<63:56>(v44800)
  t818 = extract<55:48>(v44800)
  t819 = extract<47:40>(v44800)
  t820 = extract<39:32>(v44800)
  t821 = extract<31:24>(v44799)
  t822 = extract<23:16>(v44799)
  t823 = extract<15:8>(v44799)
  t824 = extract<31:0>(v44918)
  t825 = extract<63:56>(v44937)
  t826 = extract<55:48>(v44937)
  t827 = extract<47:40>(v44937)
  t828 = extract<39:32>(v44937)
  t829 = extract<31:24>(v44937)
  t830 = extract<23:16>(v44937)
  t831 = extract<15:8>(v44937)
  t832 = extract<63:56>(v44966)
  t833 = extract<55:48>(v44966)
  t834 = extract<47:40>(v44966)
  t835 = extract<39:32>(v44966)
  t836 = extract<31:24>(v44966)
  t837 = extract<23:16>(v44966)
  t838 = extract<15:8>(v44966)
  t839 = extract<31:0>(v44985)
  t840 = extract<63:56>(v45002)
  t841 = extract<55:48>(v45002)
  t842 = extract<47:40>(v45002)
  t843 = extract<39:32>(v45002)
  t844 = extract<31:24>(v45002)
  t845 = extract<23:16>(v45002)
  t846 = extract<15:8>(v45002)
  t847 = extract<63:56>(v45097)
  t848 = extract<55:48>(v45097)
  t849 = extract<47:40>(v45097)
  t850 = extract<39:32>(v45097)
  t851 = extract<31:24>(v45097)
  t852 = extract<23:16>(v45097)
  t853 = extract<15:8>(v45097)
  t854 = (((v44895 == 1) ? 0x1 : 0x0) & v28241)
  t855 = zext<?>(v45298)
  t856 = (extract<31:0>(v45308) & v45299)
  t857 = extract<63:56>(v45333)
  t858 = extract<55:48>(v45333)
  t859 = extract<47:40>(v45333)
  t860 = extract<39:32>(v45333)
  t861 = extract<31:24>(v45333)
  t862 = extract<23:16>(v45333)
  t863 = extract<15:8>(v45333)
  t864 = extract<63:56>(v45392)
  t865 = extract<55:48>(v45392)
  t866 = extract<47:40>(v45392)
  t867 = extract<39:32>(v45392)
  t868 = extract<31:24>(v45392)
  t869 = extract<23:16>(v45392)
  t870 = extract<15:8>(v45392)
  t871 = extract<63:56>(v45514)
  t872 = extract<55:48>(v45514)
  t873 = extract<47:40>(v45514)
  t874 = extract<39:32>(v45514)
  t875 = extract<31:24>(v45514)
  t876 = extract<23:16>(v45514)
  t877 = extract<15:8>(v45514)
  t878 = extract<63:56>(v45750)
  t879 = extract<55:48>(v45750)
  t880 = extract<47:40>(v45750)
  t881 = extract<39:32>(v45750)
  t882 = extract<31:24>(v45750)
  t883 = extract<23:16>(v45750)
  t884 = extract<15:8>(v45750)
  t885 = extract<63:56>(v45926)
  t886 = extract<55:48>(v45926)
  t887 = extract<47:40>(v45926)
  t888 = extract<39:32>(v45926)
  t889 = extract<31:24>(v45926)
  t890 = extract<23:16>(v45926)
  t891 = extract<15:8>(v45926)
  t892 = extract<63:56>(v46130)
  t893 = extract<55:48>(v46130)
  t894 = extract<47:40>(v46130)
  t895 = extract<39:32>(v46130)
  t896 = extract<31:24>(v46130)
  t897 = extract<23:16>(v46130)
  t898 = extract<15:8>(v46130)
  t899 = extract<63:56>(v45838)
  t900 = extract<55:48>(v45838)
  t901 = extract<47:40>(v45838)
  t902 = extract<39:32>(v45838)
  t903 = extract<31:24>(v45310)
  t904 = extract<23:16>(v45310)
  t905 = extract<15:8>(v45310)
  t906 = extract<63:56>(v46244)
  t907 = extract<55:48>(v46244)
  t908 = extract<47:40>(v46244)
  t909 = extract<39:32>(v46244)
  t910 = extract<31:24>(v46244)
  t911 = extract<23:16>(v46244)
  t912 = extract<15:8>(v46244)
  t913 = extract<63:56>(v46423)
  t914 = extract<55:48>(v46423)
  t915 = extract<47:40>(v46423)
  t916 = extract<39:32>(v46423)
  t917 = extract<31:24>(v46423)
  t918 = extract<23:16>(v46423)
  t919 = extract<15:8>(v46423)
  t920 = extract<63:56>(v46449)
  t921 = extract<55:48>(v46449)
  t922 = extract<47:40>(v46449)
  t923 = extract<39:32>(v46449)
  t924 = extract<31:24>(v46449)
  t925 = extract<23:16>(v46449)
  t926 = extract<15:8>(v46449)
  t927 = extract<63:56>(v46577)
  t928 = extract<55:48>(v46577)
  t929 = extract<47:40>(v46577)
  t930 = extract<39:32>(v46577)
  t931 = extract<31:24>(v46577)
  t932 = extract<23:16>(v46577)
  t933 = extract<15:8>(v46577)
  t934 = extract<63:56>(v46885)
  t935 = extract<55:48>(v46885)
  t936 = extract<47:40>(v46885)
  t937 = extract<39:32>(v46885)
  t938 = extract<31:24>(v46885)
  t939 = extract<23:16>(v46885)
  t940 = extract<15:8>(v46885)
  t941 = extract<63:56>(v47187)
  t942 = extract<55:48>(v47187)
  t943 = extract<47:40>(v47187)
  t944 = extract<39:32>(v47187)
  t945 = extract<31:24>(v47187)
  t946 = extract<23:16>(v47187)
  t947 = extract<15:8>(v47187)
  t948 = extract<31:0>(v47542)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ce92fa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ca73c5: mov rbp, rsp
    rbp = v2770;

    // 0x180ca73cf: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180ca73db: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180ca73e3: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180ca73ed: mov rbx, rax
    rbx = v2805;

    // 0x180ca7401: mov rdi, rsi
    rdi = v2809;

    // 0x180ca7404: xor rdi, r9
    rdi = v2824;

    // 0x180ca740e: mov r15, rdx
    r15 = v2807;

    // 0x180ca741d: mov rdx, rdi
    rdx = v2835;

    // 0x180ca7430: mov r8, rdi
    r8 = v2835;

    // 0x180ca7446: mov r11, rsi
    r11 = v2809;

    // 0x180ca7449: xor r11, r10
    r11 = v2900;

    // 0x180ca7450: mov rdx, r11
    rdx = v2911;

    // 0x180ca745f: mov rdi, r11
    rdi = v2911;

    // 0x180ca7480: mov r10, rsi
    r10 = v2809;

    // 0x180ca7483: xor r10, r9
    r10 = v2973;

    // 0x180ca748a: mov rdx, r10
    rdx = v2984;

    // 0x180ca749d: mov r11, r10
    r11 = v2984;

    // 0x180ca74f5: or rcx, r14
    rcx = v3030;

    // 0x180ca750c: xor rsi, r9
    rsi = v3129;

    // 0x180ca7513: mov rdx, rsi
    rdx = v3138;

    // 0x180ca751c: mov r10, rsi
    r10 = v3138;

    // 0x180ca7525: shr r10, cl
    r10 = v3155;

    // 0x180ca755e: imul rdx, rcx
    rdx = v3238;

    // 0x180ca7562: mov rsi, rcx
    rsi = v3220;

    // 0x180ca7572: mov r11, qword ptr [rbp - 0x38]
    r11 = v2807;

    // 0x180ca7584: mov rcx, r9
    rcx = v3267;

    // 0x180ca7587: mov r14, qword ptr [rbp - 0x20]
    r14 = v2792;

    // 0x180ca759e: add rax, r8
    rax = v3305;

    // 0x180ca75b3: mov rdi, rsi
    rdi = v3244;

    // 0x180ca75bd: imul rdx, rsi
    rdx = v3329;

    // 0x180ca75d6: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x180ca75e1: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180ca7605: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180ca7611: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180ca761d: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180ca762c: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180ca763b: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180ca764a: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180ca76d3: imul rsi, rdi
    rsi = v3610;

    // 0x180ca76e4: add rax, rdx
    rax = v3640;

    // 0x180ca76ff: mov r15, r11
    r15 = v3255;

    // 0x180ca7705: mov rcx, r14
    rcx = v3271;

    // 0x180ca770e: mov rdx, rcx
    rdx = v3694;

    // 0x180ca7735: mov rsi, rdx
    rsi = v3710;

    // 0x180ca779e: movdqu xmm1, xmmword ptr [rsi + r9]
    zmm1 = 0x0;

    // 0x180ca77ae: mov rdi, r15
    rdi = v3683;

    // 0x180ca77bb: mov rdx, r14
    rdx = v3271;

    // 0x180ca77d9: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x180ca77de: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x180ca7806: mov r9, rcx
    r9 = v3941;

    // 0x180ca7810: mov r10, r8
    r10 = v3937;

    // 0x180ca7841: mov r13, r9
    r13 = v3959;

    // 0x180ca7844: mov r14, r9
    r14 = v3959;

    // 0x180ca7854: mov rdx, rax
    rdx = v4100;

    // 0x180ca7857: mov r8, rax
    r8 = v4100;

    // 0x180ca7865: mov r12, r10
    r12 = v3978;

    // 0x180ca7868: mov rax, r10
    rax = v3978;

    // 0x180ca787b: mov rax, rsi
    rax = v4146;

    // 0x180ca787e: mov r10, rsi
    r10 = v4146;

    // 0x180ca78aa: mov rcx, r14
    rcx = v4080;

    // 0x180ca78b5: mov rcx, r8
    rcx = v4104;

    // 0x180ca78bc: mov rdx, r12
    rdx = v4124;

    // 0x180ca78c7: mov rdx, r10
    rdx = v4150;

    // 0x180ca78fb: mov rdx, r8
    rdx = v4104;

    // 0x180ca7905: mov r8, rcx
    r8 = v4380;

    // 0x180ca7976: mov r8, rdx
    r8 = v4583;

    // 0x180ca79d2: mov r8, r9
    r8 = v4728;

    // 0x180ca79d5: xor r8, r14
    r8 = v4735;

    // 0x180ca79e4: mov rdx, r8
    rdx = v4746;

    // 0x180ca79ec: mov rsi, r8
    rsi = v4746;

    // 0x180ca79f5: shr rsi, cl
    rsi = v4780;

    // 0x180ca7a02: mov r11, r9
    r11 = v4728;

    // 0x180ca7a05: xor r11, r10
    r11 = v4796;

    // 0x180ca7a0c: mov rdx, r11
    rdx = v4807;

    // 0x180ca7a1b: mov rax, r11
    rax = v4807;

    // 0x180ca7a31: mov rdi, rsi
    rdi = v4829;

    // 0x180ca7a57: mov r8, r9
    r8 = v4728;

    // 0x180ca7a5a: mov r11, r9
    r11 = v4728;

    // 0x180ca7a64: xor r8, rax
    r8 = v4897;

    // 0x180ca7a6b: mov rdx, r8
    rdx = v4921;

    // 0x180ca7a76: mov r9, r8
    r9 = v4921;

    // 0x180ca7a8c: mov r10, rdi
    r10 = v4869;

    // 0x180ca7ab7: mov r8, r11
    r8 = v4901;

    // 0x180ca7aba: xor r8, rax
    r8 = v5017;

    // 0x180ca7ac1: mov rdx, r8
    rdx = v5028;

    // 0x180ca7ac9: mov r9, r8
    r9 = v5028;

    // 0x180ca7b04: mov r14, qword ptr [rbp - 0x30]
    r14 = v3959;

    // 0x180ca7b27: mov rsi, r14
    rsi = v5121;

    // 0x180ca7b2a: mov rbx, r14
    rbx = v5121;

    // 0x180ca7b31: mov rdx, r12
    rdx = v4124;

    // 0x180ca7b57: mov rcx, r14
    rcx = v5121;

    // 0x180ca7b62: mov r8, r12
    r8 = v4124;

    // 0x180ca7b8a: mov rcx, r14
    rcx = v5121;

    // 0x180ca7b91: mov rdx, r12
    rdx = v4124;

    // 0x180ca7bc4: mov rax, r12
    rax = v4124;

    // 0x180ca7bcb: mov rcx, r14
    rcx = v5121;

    // 0x180ca7bf4: mov rax, r12
    rax = v4124;

    // 0x180ca7bfb: mov rdx, r14
    rdx = v5121;

    // 0x180ca7c39: mov r14, qword ptr [rbp - 0x128]
    r14 = v3837;

    // 0x180ca7c48: mov rsi, rcx
    rsi = v5639;

    // 0x180ca7c72: mov rdi, r14
    rdi = v5629;

    // 0x180ca7cbf: mov rcx, r8
    rcx = v5829;

    // 0x180ca7cc2: mov r9, r8
    r9 = v5829;

    // 0x180ca7cd0: or r11, rcx
    r11 = v5846;

    // 0x180ca7d15: or r11, rax
    r11 = v5956;

    // 0x180ca7d18: mov rax, qword ptr [rbp - 0xd8]
    rax = v4128;

    // 0x180ca7d25: mov rax, rcx
    rax = v5989;

    // 0x180ca7d28: mov rdx, rcx
    rdx = v5989;

    // 0x180ca7d43: or r11, rax
    r11 = v6006;

    // 0x180ca7d57: mov rax, qword ptr [rbp - 0x28]
    rax = v4253;

    // 0x180ca7d7e: or r11, rax
    r11 = v6104;

    // 0x180ca7d81: mov r8, qword ptr [rbp - 0x60]
    r8 = v4370;

    // 0x180ca7d8b: mov r14, qword ptr [rbp - 0x68]
    r14 = v4150;

    // 0x180ca7d9a: mov rax, rdx
    rax = v6157;

    // 0x180ca7d9d: mov r9, rdx
    r9 = v6157;

    // 0x180ca7db8: or r11, rax
    r11 = v6174;

    // 0x180ca7dc2: mov rax, r12
    rax = v4124;

    // 0x180ca7ddc: mov r13, rax
    r13 = v6206;

    // 0x180ca7e1c: or r11, rcx
    r11 = v6333;

    // 0x180ca7e1f: mov r9, rbx
    r9 = v5184;

    // 0x180ca7e3b: mov rdx, rbx
    rdx = v6397;

    // 0x180ca7e4f: or r11, rdx
    r11 = v6401;

    // 0x180ca7e96: mov rax, r11
    rax = v6417;

    // 0x180ca7e9c: or rax, rcx
    rax = v6527;

    // 0x180ca7ea9: mov r11, rax
    r11 = v6545;

    // 0x180ca7eac: mov r13, rax
    r13 = v6545;

    // 0x180ca7eaf: xor r11, r8
    r11 = v6552;

    // 0x180ca7eb6: mov rdx, r11
    rdx = v6565;

    // 0x180ca7ec1: mov r9, r11
    r9 = v6565;

    // 0x180ca7ed7: mov r14, r13
    r14 = v6556;

    // 0x180ca7ee1: xor r14, rax
    r14 = v6600;

    // 0x180ca7ee8: mov rdx, r14
    rdx = v6622;

    // 0x180ca7ef7: mov r8, r14
    r8 = v6622;

    // 0x180ca7f0d: mov r11, r8
    r11 = v6673;

    // 0x180ca7f36: mov r8, r13
    r8 = v6556;

    // 0x180ca7f39: xor r8, rax
    r8 = v6723;

    // 0x180ca7f40: mov rdx, r8
    rdx = v6734;

    // 0x180ca7f48: mov r9, r8
    r9 = v6734;

    // 0x180ca7f7e: mov r13, rdi
    r13 = v5709;

    // 0x180ca8014: mov r8, qword ptr [rbp - 0x60]
    r8 = v4370;

    // 0x180ca801e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4150;

    // 0x180ca8030: mov r9, rdi
    r9 = v7122;

    // 0x180ca804d: mov rcx, r8
    rcx = v7090;

    // 0x180ca8050: mov rdi, r8
    rdi = v7090;

    // 0x180ca8057: mov r8, rbx
    r8 = v7101;

    // 0x180ca8088: mov rax, rbx
    rax = v7101;

    // 0x180ca808f: mov r12, rdi
    r12 = v7186;

    // 0x180ca80a1: mov rdx, rcx
    rdx = v7313;

    // 0x180ca80b7: mov rax, qword ptr [rbp - 0x58]
    rax = v6250;

    // 0x180ca80bb: mov r8, rax
    r8 = v7353;

    // 0x180ca80c6: mov r13, qword ptr [rbp - 0x30]
    r13 = v3959;

    // 0x180ca80ca: mov r11, r13
    r11 = v7371;

    // 0x180ca80d8: mov r14, rax
    r14 = v7353;

    // 0x180ca80e3: mov rax, rbx
    rax = v7101;

    // 0x180ca80ee: mov r14, rdi
    r14 = v7186;

    // 0x180ca811e: mov r9, rdi
    r9 = v7186;

    // 0x180ca8125: mov r14, rbx
    r14 = v7101;

    // 0x180ca8136: mov r9, r12
    r9 = v7551;

    // 0x180ca813d: or rsi, r9
    rsi = v7555;

    // 0x180ca814a: mov r9, rdi
    r9 = v7186;

    // 0x180ca8151: mov rax, rbx
    rax = v7101;

    // 0x180ca8188: or rsi, rax
    rsi = v7667;

    // 0x180ca818b: mov rcx, rbx
    rcx = v7101;

    // 0x180ca8192: mov r14, rdi
    r14 = v7186;

    // 0x180ca8195: mov r9, rdi
    r9 = v7186;

    // 0x180ca81a4: mov rcx, rdx
    rcx = v7720;

    // 0x180ca81b8: or rsi, rcx
    rsi = v7724;

    // 0x180ca81bb: mov rcx, r14
    rcx = v7699;

    // 0x180ca81c2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3959;

    // 0x180ca81d2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6250;

    // 0x180ca820d: or rsi, rax
    rsi = v7854;

    // 0x180ca821e: mov rdx, rax
    rdx = v7900;

    // 0x180ca8239: or rsi, rdx
    rsi = v7904;

    // 0x180ca825e: mov rcx, rax
    rcx = v7988;

    // 0x180ca8279: or rsi, rcx
    rsi = v8003;

    // 0x180ca828c: mov rcx, rdx
    rcx = v8063;

    // 0x180ca828f: mov rdi, rdx
    rdi = v8063;

    // 0x180ca82aa: or rsi, rcx
    rsi = v8080;

    // 0x180ca82b1: mov rdx, r14
    rdx = v7699;

    // 0x180ca82e4: mov rdx, rsi
    rdx = v8096;

    // 0x180ca82ea: or rdx, rax
    rdx = v8192;

    // 0x180ca82f7: mov rdi, rdx
    rdi = v8210;

    // 0x180ca82fa: mov rsi, rdx
    rsi = v8210;

    // 0x180ca82fd: xor rdi, rax
    rdi = v8217;

    // 0x180ca8304: mov rdx, rdi
    rdx = v8230;

    // 0x180ca830f: mov r11, rdi
    r11 = v8230;

    // 0x180ca8325: mov r9, rsi
    r9 = v8221;

    // 0x180ca8328: xor r9, r8
    r9 = v8265;

    // 0x180ca832f: mov rdx, r9
    rdx = v8276;

    // 0x180ca8341: mov rax, r9
    rax = v8276;

    // 0x180ca834a: shr rax, cl
    rax = v8306;

    // 0x180ca8357: mov r14, r11
    r14 = v8300;

    // 0x180ca8382: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6556;

    // 0x180ca8389: xor rdi, rax
    rdi = v8381;

    // 0x180ca8390: mov rdx, rdi
    rdx = v8392;

    // 0x180ca8399: mov r8, rdi
    r8 = v8392;

    // 0x180ca83a2: shr r8, cl
    r8 = v8409;

    // 0x180ca83df: mov rdi, rsi
    rdi = v8221;

    // 0x180ca83e2: xor rdi, rax
    rdi = v8471;

    // 0x180ca83e9: mov rdx, rdi
    rdx = v8493;

    // 0x180ca83f2: mov r8, rdi
    r8 = v8493;

    // 0x180ca842a: mov rdi, rsi
    rdi = v8221;

    // 0x180ca842d: xor rdi, rax
    rdi = v8572;

    // 0x180ca8434: mov rdx, rdi
    rdx = v8583;

    // 0x180ca8440: mov r8, rdi
    r8 = v8583;

    // 0x180ca8449: shr r8, cl
    r8 = v8602;

    // 0x180ca8484: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2807;

    // 0x180ca84b4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3895;

    // 0x180ca84bc: mov rax, qword ptr [rbp - 0xf8]
    rax = v3918;

    // 0x180ca84c3: add rdi, rax
    rdi = v8763;

    // 0x180ca84ca: add r8, rax
    r8 = v8763;

    // 0x180ca84cd: mov r13, r8
    r13 = v8777;

    // 0x180ca84d0: mov r15, qword ptr [rbp - 0x78]
    r15 = v3265;

    // 0x180ca84fe: mov r8, r14
    r8 = v8795;

    // 0x180ca8501: xor r8, rdi
    r8 = v8817;

    // 0x180ca8508: mov rdx, r8
    rdx = v8828;

    // 0x180ca8510: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3046;

    // 0x180ca851a: mov rax, r8
    rax = v8828;

    // 0x180ca8530: mov rbx, r14
    rbx = v8795;

    // 0x180ca8533: xor rbx, r9
    rbx = v8871;

    // 0x180ca853a: mov rdx, rbx
    rdx = v8882;

    // 0x180ca8556: mov r11, rbx
    r11 = v8882;

    // 0x180ca8576: mov r8, r14
    r8 = v8795;

    // 0x180ca8579: xor r8, rdi
    r8 = v8954;

    // 0x180ca8580: mov rdx, r8
    rdx = v8965;

    // 0x180ca858f: mov r9, r8
    r9 = v8965;

    // 0x180ca85c9: mov r9, r14
    r9 = v8795;

    // 0x180ca85cc: xor r9, r8
    r9 = v9045;

    // 0x180ca85d3: mov rdx, r9
    rdx = v9056;

    // 0x180ca85de: mov r11, r9
    r11 = v9056;

    // 0x180ca85e7: shr r11, cl
    r11 = v9080;

    // 0x180ca8613: mov rax, r14
    rax = v8795;

    // 0x180ca861a: mov rdi, rax
    rdi = v9151;

    // 0x180ca8624: mov rdx, r14
    rdx = v8795;

    // 0x180ca86b9: mov rax, qword ptr [rbp - 0x190]
    rax = v6514;

    // 0x180ca86c9: mov rcx, rax
    rcx = v9418;

    // 0x180ca870f: mov rax, qword ptr [rbp - 0x170]
    rax = v4380;

    // 0x180ca8741: mov rax, rdi
    rax = v9559;

    // 0x180ca8744: xor rax, r8
    rax = v9574;

    // 0x180ca874b: mov rdx, rax
    rdx = v9585;

    // 0x180ca8757: mov r11, rax
    r11 = v9585;

    // 0x180ca876d: mov rdx, rdi
    rdx = v9559;

    // 0x180ca8770: xor rdx, rbx
    rdx = v9625;

    // 0x180ca8777: mov r13, rdx
    r13 = v9636;

    // 0x180ca8783: mov r9, rdx
    r9 = v9636;

    // 0x180ca8790: mov rcx, r14
    rcx = v8795;

    // 0x180ca87a8: mov r15, qword ptr [rbp - 0x38]
    r15 = v2807;

    // 0x180ca87e9: mov r8, rdi
    r8 = v9559;

    // 0x180ca87ec: xor r8, rax
    r8 = v9790;

    // 0x180ca87f3: mov rdx, r8
    rdx = v9801;

    // 0x180ca87fb: mov rbx, r8
    rbx = v9801;

    // 0x180ca8804: shr rbx, cl
    rbx = v9818;

    // 0x180ca882b: xor rdi, r8
    rdi = v9862;

    // 0x180ca8832: mov rdx, rdi
    rdx = v9873;

    // 0x180ca8840: mov r11, rdi
    r11 = v9873;

    // 0x180ca88b7: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6157;

    // 0x180ca88cc: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6320;

    // 0x180ca88e1: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v8063;

    // 0x180ca88ec: or r10, rcx
    r10 = v10101;

    // 0x180ca88ef: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8179;

    // 0x180ca8907: or r10, rcx
    r10 = v10117;

    // 0x180ca890a: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v7313;

    // 0x180ca8922: or r10, rdx
    r10 = v10142;

    // 0x180ca8925: mov rcx, qword ptr [rbp - 0x150]
    rcx = v7487;

    // 0x180ca893d: or r10, rcx
    r10 = v10167;

    // 0x180ca8940: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v5989;

    // 0x180ca8958: or r10, rcx
    r10 = v10192;

    // 0x180ca895b: mov rcx, qword ptr [rbp - 0x180]
    rcx = v6091;

    // 0x180ca8973: or r10, rcx
    r10 = v10217;

    // 0x180ca8976: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4583;

    // 0x180ca898e: or r10, rcx
    r10 = v10242;

    // 0x180ca8991: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4699;

    // 0x180ca89a9: or r10, rcx
    r10 = v10267;

    // 0x180ca89b6: mov r13, r10
    r13 = v10283;

    // 0x180ca89b9: xor r13, rdi
    r13 = v10290;

    // 0x180ca89c0: mov rdx, r13
    rdx = v10301;

    // 0x180ca89c9: mov r9, r13
    r9 = v10301;

    // 0x180ca89df: mov rbx, r10
    rbx = v10283;

    // 0x180ca89e2: xor rbx, r8
    rbx = v10334;

    // 0x180ca89e9: mov rdx, rbx
    rdx = v10345;

    // 0x180ca89f2: mov r11, rbx
    r11 = v10345;

    // 0x180ca8a2a: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v7841;

    // 0x180ca8a4b: mov rcx, qword ptr [rbp - 0x168]
    rcx = v7654;

    // 0x180ca8a60: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5829;

    // 0x180ca8a7d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5943;

    // 0x180ca8ab1: mov rcx, qword ptr [rbp - 0x210]
    rcx = v5639;

    // 0x180ca8abc: or r12, rcx
    r12 = v10599;

    // 0x180ca8acc: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5763;

    // 0x180ca8ad7: or r12, rcx
    r12 = v10624;

    // 0x180ca8ada: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v7122;

    // 0x180ca8af2: or r12, rcx
    r12 = v10640;

    // 0x180ca8af5: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7249;

    // 0x180ca8b03: or r12, rcx
    r12 = v10665;

    // 0x180ca8b13: add r12, qword ptr [rbp - 0x1c8]
    r12 = v7904;

    // 0x180ca8b27: add r12, qword ptr [rbp - 0x1a8]
    r12 = v8003;

    // 0x180ca8b3f: or r12, rax
    r12 = v10729;

    // 0x180ca8b5a: or r12, rax
    r12 = v10754;

    // 0x180ca8b67: mov r9, r12
    r9 = v10761;

    // 0x180ca8b6a: xor r9, rax
    r9 = v10768;

    // 0x180ca8b71: mov rdx, r9
    rdx = v10779;

    // 0x180ca8b7a: mov r13, r9
    r13 = v10779;

    // 0x180ca8b90: mov rbx, r12
    rbx = v10761;

    // 0x180ca8b93: xor rbx, r8
    rbx = v10812;

    // 0x180ca8b9a: mov rdx, rbx
    rdx = v10823;

    // 0x180ca8ba3: mov r14, rbx
    r14 = v10823;

    // 0x180ca8bac: shr r14, cl
    r14 = v10840;

    // 0x180ca8bde: mov r8, r12
    r8 = v10761;

    // 0x180ca8be1: xor r8, rax
    r8 = v10904;

    // 0x180ca8be8: mov rdx, r8
    rdx = v10915;

    // 0x180ca8bf1: mov r9, r8
    r9 = v10915;

    // 0x180ca8c1e: mov r8, r10
    r8 = v10283;

    // 0x180ca8c25: xor r8, rax
    r8 = v10976;

    // 0x180ca8c2c: mov rdx, r8
    rdx = v10989;

    // 0x180ca8c35: mov rbx, r8
    rbx = v10989;

    // 0x180ca8c65: xor r12, r8
    r12 = v11050;

    // 0x180ca8c6c: mov rdx, r12
    rdx = v11061;

    // 0x180ca8c75: mov rbx, r12
    rbx = v11061;

    // 0x180ca8c7e: shr rbx, cl
    rbx = v11078;

    // 0x180ca8ca6: xor r10, r8
    r10 = v11122;

    // 0x180ca8cad: mov rdx, r10
    rdx = v11133;

    // 0x180ca8cb6: mov rbx, r10
    rbx = v11133;

    // 0x180ca8cbf: shr rbx, cl
    rbx = v11150;

    // 0x180ca8ce7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8799;

    // 0x180ca8d0c: mov rdx, qword ptr [rbp - 0x2c8]
    rdx = v8899;

    // 0x180ca8d13: imul rdx, r10
    rdx = v11269;

    // 0x180ca8d1a: mov r8, qword ptr [rbp - 0x78]
    r8 = v3265;

    // 0x180ca8d2b: mov rdi, rdx
    rdi = v11294;

    // 0x180ca8d2e: mov rdx, qword ptr [rbp - 0x278]
    rdx = v3492;

    // 0x180ca8d52: sub rsi, rdx
    rsi = t1;

    // 0x180ca8d5c: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v9123;

    // 0x180ca8d63: add rsi, qword ptr [rdi + rdx]
    rsi = v11343;

    // 0x180ca8d95: mov r8, rsi
    r8 = v11378;

    // 0x180ca8d98: mov r9, rsi
    r9 = v11378;

    // 0x180ca8dbc: mov r8, rsi
    r8 = v11463;

    // 0x180ca8dc6: mov r8, r9
    r8 = v11413;

    // 0x180ca8e0a: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8795;

    // 0x180ca8e0e: mov r8, rbx
    r8 = v11565;

    // 0x180ca8e11: xor r8, r9
    r8 = v11563;

    // 0x180ca8e18: mov rdx, r8
    rdx = v11576;

    // 0x180ca8e24: mov rsi, r8
    rsi = v11576;

    // 0x180ca8e3a: mov r11, rbx
    r11 = v11565;

    // 0x180ca8e3d: mov r12, rbx
    r12 = v11565;

    // 0x180ca8e40: xor r11, rcx
    r11 = v11616;

    // 0x180ca8e47: mov rbx, rcx
    rbx = v11616;

    // 0x180ca8e4a: mov rdx, r11
    rdx = v11629;

    // 0x180ca8e5a: mov r8, r11
    r8 = v11629;

    // 0x180ca8e7a: mov rbx, r12
    rbx = v11620;

    // 0x180ca8e7d: xor rbx, r11
    rbx = v11693;

    // 0x180ca8e84: mov rdx, rbx
    rdx = v11704;

    // 0x180ca8e9a: mov r8, rbx
    r8 = v11704;

    // 0x180ca8eba: mov rbx, r12
    rbx = v11620;

    // 0x180ca8ebd: xor rbx, r11
    rbx = v11764;

    // 0x180ca8ec4: mov rdx, rbx
    rdx = v11775;

    // 0x180ca8eda: mov r8, rbx
    r8 = v11775;

    // 0x180ca8f67: mov r8, qword ptr [rbp - 0xf8]
    r8 = v9173;

    // 0x180ca8fac: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2807;

    // 0x180ca8fd5: imul rax, r9
    rax = v11853;

    // 0x180ca8fdc: mov r13, rax
    r13 = v12168;

    // 0x180ca8fec: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3046;

    // 0x180ca9000: mov r14, qword ptr [rbp - 0x288]
    r14 = v2805;

    // 0x180ca9007: mov r8, r14
    r8 = v12199;

    // 0x180ca900a: xor r8, rsi
    r8 = v12197;

    // 0x180ca9011: mov rdx, r8
    rdx = v12210;

    // 0x180ca902e: mov rdi, r8
    rdi = v12210;

    // 0x180ca903a: imul r11, r10
    r11 = v12229;

    // 0x180ca904c: mov rbx, r14
    rbx = v12199;

    // 0x180ca904f: xor rbx, r9
    rbx = v12267;

    // 0x180ca9056: mov rdx, rbx
    rdx = v12278;

    // 0x180ca906f: mov r12, rcx
    r12 = v12303;

    // 0x180ca9072: mov rax, rbx
    rax = v12278;

    // 0x180ca9092: mov r8, r14
    r8 = v12199;

    // 0x180ca9095: xor r8, rsi
    r8 = v12349;

    // 0x180ca909c: mov rdx, r8
    rdx = v12360;

    // 0x180ca90ac: mov r9, r8
    r9 = v12360;

    // 0x180ca90b5: shr r9, cl
    r9 = v12388;

    // 0x180ca90dc: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3265;

    // 0x180ca9108: imul rsi, qword ptr [rbp - 0x188]
    rsi = v12476;

    // 0x180ca9127: mov r8, r14
    r8 = v12199;

    // 0x180ca912a: xor r8, rax
    r8 = v12515;

    // 0x180ca9131: mov rdx, r8
    rdx = v12526;

    // 0x180ca913a: mov r9, r8
    r9 = v12526;

    // 0x180ca9162: mov r11, rcx
    r11 = v12594;

    // 0x180ca916f: mov r9, r14
    r9 = v12199;

    // 0x180ca9172: xor r9, r8
    r9 = v12598;

    // 0x180ca9179: mov rdx, r9
    rdx = v12609;

    // 0x180ca9182: mov r14, r9
    r14 = v12609;

    // 0x180ca9198: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v8221;

    // 0x180ca919f: xor rdx, r15
    rdx = v12642;

    // 0x180ca91a6: mov rax, rdx
    rax = v12653;

    // 0x180ca91b1: mov r13, rdx
    r13 = v12653;

    // 0x180ca91b4: mov r10, rdx
    r10 = v12653;

    // 0x180ca91ca: mov rdx, qword ptr [rbp - 0x228]
    rdx = v4728;

    // 0x180ca91d1: xor rdx, r12
    rdx = v12690;

    // 0x180ca91d8: mov rax, rdx
    rax = v12701;

    // 0x180ca91ea: mov rsi, rdx
    rsi = v12701;

    // 0x180ca920b: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x180ca9228: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6556;

    // 0x180ca922f: xor r9, r8
    r9 = v12804;

    // 0x180ca9236: mov rdx, r9
    rdx = v12815;

    // 0x180ca924b: mov rdi, r9
    rdi = v12815;

    // 0x180ca9280: mov r10, qword ptr [rbp - 0x78]
    r10 = v3265;

    // 0x180ca92e5: imul rdx, qword ptr [rbp - 0x188]
    rdx = v13049;

    // 0x180ca9301: sub rdx, r9
    rdx = v13051;

    // 0x180ca9337: sub r14, rsi
    r14 = v13140;

    // 0x180ca9347: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8739;

    // 0x180ca934e: mov r8, r10
    r8 = v12923;

    // 0x180ca935f: mov r11, qword ptr [rbp - 0x108]
    r11 = v3388;

    // 0x180ca9366: mov r10, r11
    r10 = v13190;

    // 0x180ca9369: xor r10, r15
    r10 = t2;

    // 0x180ca936c: imul r10, r15
    r10 = t3;

    // 0x180ca9370: mov rax, r10
    rax = v13201;

    // 0x180ca9378: shr rax, cl
    rax = t4;

    // 0x180ca937b: mov rdi, rsi
    rdi = v13168;

    // 0x180ca937e: or rdi, rbx
    rdi = v13008;

    // 0x180ca9388: mov rsi, r10
    rsi = v13201;

    // 0x180ca938b: shr rsi, 0x20
    rsi = t5;

    // 0x180ca938f: mov ecx, eax
    rcx = t6;

    // 0x180ca9391: shr rsi, cl
    rsi = t7;

    // 0x180ca9398: sub r14, r12
    r14 = v13148;

    // 0x180ca93a5: mov r13, r11
    r13 = v13190;

    // 0x180ca93a8: xor r13, rbx
    r13 = t8;

    // 0x180ca93ab: imul r13, rbx
    r13 = t9;

    // 0x180ca93af: mov rax, r13
    rax = v13280;

    // 0x180ca93b4: shr rax, cl
    rax = t10;

    // 0x180ca93c4: xor rsi, r10
    rsi = t11;

    // 0x180ca93c7: mov r10, r13
    r10 = v13280;

    // 0x180ca93ca: shr r10, 0x20
    r10 = t12;

    // 0x180ca93ce: mov ecx, eax
    rcx = t13;

    // 0x180ca93d0: shr r10, cl
    r10 = t14;

    // 0x180ca93d3: imul rsi, r15
    rsi = t15;

    // 0x180ca93d7: xor r10, r13
    r10 = t16;

    // 0x180ca93da: imul r10, rbx
    r10 = t17;

    // 0x180ca9415: xor r10, rsi
    r10 = t18;

    // 0x180ca9427: sete cl
    rcx = t19;

    // 0x180ca942a: mov r14d, ecx
    r14 = t20;

    // 0x180ca943d: mov rbx, r11
    rbx = v13190;

    // 0x180ca9440: xor rbx, r10
    rbx = t21;

    // 0x180ca9443: imul rbx, r10
    rbx = t22;

    // 0x180ca9447: mov rax, rbx
    rax = v13474;

    // 0x180ca944c: shr rax, cl
    rax = t23;

    // 0x180ca944f: mov r15, rbx
    r15 = v13474;

    // 0x180ca9452: shr r15, 0x20
    r15 = t24;

    // 0x180ca9456: mov ecx, eax
    rcx = t25;

    // 0x180ca9458: shr r15, cl
    r15 = t26;

    // 0x180ca945b: xor r15, rbx
    r15 = t27;

    // 0x180ca945e: imul r15, r10
    r15 = t28;

    // 0x180ca9462: mov r13, r8
    r13 = v13175;

    // 0x180ca9468: xor r15, rsi
    r15 = t29;

    // 0x180ca947b: sete r8b
    r8 = t30;

    // 0x180ca9490: mov rbx, r11
    rbx = v13190;

    // 0x180ca9493: xor rbx, r10
    rbx = t31;

    // 0x180ca9496: imul rbx, r10
    rbx = t32;

    // 0x180ca949a: mov rax, rbx
    rax = v13572;

    // 0x180ca949f: shr rax, cl
    rax = t33;

    // 0x180ca94a2: mov r15, rbx
    r15 = v13572;

    // 0x180ca94a5: shr r15, 0x20
    r15 = t34;

    // 0x180ca94a9: mov ecx, eax
    rcx = t35;

    // 0x180ca94ab: shr r15, cl
    r15 = t36;

    // 0x180ca94ae: xor r15, rbx
    r15 = t37;

    // 0x180ca94b1: imul r15, r10
    r15 = t38;

    // 0x180ca94b5: xor r15, rsi
    r15 = t39;

    // 0x180ca94c7: sete cl
    rcx = t40;

    // 0x180ca94ca: mov r15d, ecx
    r15 = t41;

    // 0x180ca94dd: xor r11, rax
    r11 = t42;

    // 0x180ca94e0: imul r11, rax
    r11 = t43;

    // 0x180ca94e4: mov rax, r11
    rax = v13662;

    // 0x180ca94e9: shr rax, cl
    rax = t44;

    // 0x180ca94ec: mov r10, r11
    r10 = v13662;

    // 0x180ca94ef: mov rbx, r11
    rbx = v13662;

    // 0x180ca94f2: shr r10, 0x20
    r10 = t45;

    // 0x180ca94f6: mov ecx, eax
    rcx = t46;

    // 0x180ca94f8: shr r10, cl
    r10 = t47;

    // 0x180ca94fb: mov eax, r8d
    rax = t48;

    // 0x180ca94fe: and eax, r15d
    rax = t49;

    // 0x180ca9504: mov r11, rax
    r11 = v13709;

    // 0x180ca950e: xor r10, rbx
    r10 = t50;

    // 0x180ca951b: imul r10, rax
    r10 = t51;

    // 0x180ca951f: xor r10, rsi
    r10 = t52;

    // 0x180ca9529: mov rax, qword ptr [rbp - 0x198]
    rax = v13077;

    // 0x180ca9530: add rax, r10
    rax = t53;

    // 0x180ca9533: mov rdx, qword ptr [rbp - 0x190]
    rdx = v13123;

    // 0x180ca953a: sub rax, rdx
    rax = v13762;

    // 0x180ca953d: sub rax, r12
    rax = v13772;

    // 0x180ca9540: sub rax, rdi
    rax = v13780;

    // 0x180ca9543: mov rcx, rax
    rcx = v13788;

    // 0x180ca9550: add rax, rcx
    rax = t54;

    // 0x180ca9553: mov rcx, qword ptr [rbp - 0x80]
    rcx = v12484;

    // 0x180ca955e: add rcx, r9
    rcx = v13810;

    // 0x180ca9561: add rcx, rdx
    rcx = v13818;

    // 0x180ca9564: add rcx, r12
    rcx = v13826;

    // 0x180ca9567: add rcx, rdi
    rcx = v13834;

    // 0x180ca956a: mov rdx, rcx
    rdx = v13842;

    // 0x180ca957e: add rcx, rax
    rcx = v13854;

    // 0x180ca9588: mov r14, qword ptr [rbp - 0x38]
    r14 = v2807;

    // 0x180ca958f: mov rax, qword ptr [rbp - 0x130]
    rax = v3414;

    // 0x180ca95a3: sbb r13, qword ptr [rbp - 0x138]
    r13 = v13917;

    // 0x180ca95aa: mov rax, qword ptr [rbp - 0x100]
    rax = v5763;

    // 0x180ca95c7: mov rdi, rax
    rdi = v13944;

    // 0x180ca95ca: mov r10, rax
    r10 = v13944;

    // 0x180ca95cd: xor rdi, rsi
    rdi = v13946;

    // 0x180ca95d4: mov rax, rdi
    rax = v13959;

    // 0x180ca95d7: mov r15b, byte ptr [rbp - 1]
    r15 = t55;

    // 0x180ca95db: mov ecx, r15d
    rcx = t56;

    // 0x180ca95e1: mov rdx, rdi
    rdx = v13959;

    // 0x180ca95ea: shr rdx, cl
    rdx = v13979;

    // 0x180ca95fa: mov r8, r10
    r8 = v13950;

    // 0x180ca95fd: xor r8, rdi
    r8 = v14002;

    // 0x180ca9604: mov rax, r8
    rax = v14013;

    // 0x180ca9607: mov ecx, r15d
    rcx = t57;

    // 0x180ca9611: mov r9, r8
    r9 = v14013;

    // 0x180ca9638: mov r8, r10
    r8 = v13950;

    // 0x180ca963b: xor r8, rdi
    r8 = v14069;

    // 0x180ca9642: mov rax, r8
    rax = v14091;

    // 0x180ca9645: mov ecx, r15d
    rcx = t58;

    // 0x180ca9658: mov r9, r8
    r9 = v14091;

    // 0x180ca9678: mov r8, r10
    r8 = v13950;

    // 0x180ca967b: xor r8, rdi
    r8 = v14152;

    // 0x180ca9682: mov rax, r8
    rax = v14163;

    // 0x180ca9685: mov ecx, r15d
    rcx = t59;

    // 0x180ca969b: mov rsi, r8
    rsi = v14163;

    // 0x180ca96ce: mov rbx, qword ptr [rbp - 0x280]
    rbx = v7059;

    // 0x180ca96d5: mov rsi, rbx
    rsi = v14251;

    // 0x180ca96d8: xor rsi, rdi
    rsi = v14249;

    // 0x180ca96df: mov rax, rsi
    rax = v14262;

    // 0x180ca96e2: mov ecx, r15d
    rcx = t60;

    // 0x180ca96e8: mov r8, rsi
    r8 = v14262;

    // 0x180ca96f1: shr r8, cl
    r8 = v14280;

    // 0x180ca96fe: mov r10, rbx
    r10 = v14251;

    // 0x180ca9701: mov r11, rbx
    r11 = v14251;

    // 0x180ca9704: xor r10, r9
    r10 = v14296;

    // 0x180ca970b: mov rax, r10
    rax = v14309;

    // 0x180ca970e: mov ecx, r15d
    rcx = t61;

    // 0x180ca9717: mov rsi, r10
    rsi = v14309;

    // 0x180ca9738: xor rbx, r10
    rbx = v14365;

    // 0x180ca973f: mov rax, rbx
    rax = v14374;

    // 0x180ca9742: mov ecx, r15d
    rcx = t62;

    // 0x180ca974b: mov rdi, rbx
    rdi = v14374;

    // 0x180ca9775: mov r10, r11
    r10 = v14300;

    // 0x180ca9778: xor r10, r8
    r10 = v14435;

    // 0x180ca977f: mov rax, r10
    rax = v14446;

    // 0x180ca9782: mov ecx, r15d
    rcx = t63;

    // 0x180ca978b: mov rbx, r10
    rbx = v14446;

    // 0x180ca97c9: mov rax, qword ptr [rbp - 0xc8]
    rax = v5943;

    // 0x180ca97e3: mov r10, rsi
    r10 = v14571;

    // 0x180ca97e6: xor r10, r8
    r10 = v14573;

    // 0x180ca97ed: mov rax, r10
    rax = v14584;

    // 0x180ca97f0: mov ecx, r15d
    rcx = t64;

    // 0x180ca97f9: mov r9, r10
    r9 = v14584;

    // 0x180ca9802: shr r9, cl
    r9 = v14609;

    // 0x180ca9819: mov rdi, rsi
    rdi = v14571;

    // 0x180ca981c: xor rdi, rdx
    rdi = v14642;

    // 0x180ca9823: mov rax, rdi
    rax = v14653;

    // 0x180ca9826: mov ecx, r15d
    rcx = t65;

    // 0x180ca9830: mov r8, rdi
    r8 = v14653;

    // 0x180ca9839: shr r8, cl
    r8 = v14675;

    // 0x180ca9850: mov rdi, rsi
    rdi = v14571;

    // 0x180ca9853: xor rdi, rdx
    rdi = v14709;

    // 0x180ca985a: mov rax, rdi
    rax = v14720;

    // 0x180ca985d: mov ecx, r15d
    rcx = t66;

    // 0x180ca9870: mov r8, rdi
    r8 = v14720;

    // 0x180ca9879: shr r8, cl
    r8 = v14747;

    // 0x180ca989d: xor rsi, rdi
    rsi = v14790;

    // 0x180ca98a4: mov rax, rsi
    rax = v14799;

    // 0x180ca98a7: mov ecx, r15d
    rcx = t67;

    // 0x180ca98b0: mov r8, rsi
    r8 = v14799;

    // 0x180ca98dd: mov rax, qword ptr [rbp - 0xd0]
    rax = v4699;

    // 0x180ca98f7: mov rax, rdx
    rax = v14900;

    // 0x180ca98fa: xor rax, r10
    rax = v14902;

    // 0x180ca9901: mov rdi, rax
    rdi = v14913;

    // 0x180ca9904: mov ecx, r15d
    rcx = t68;

    // 0x180ca9912: mov rsi, rax
    rsi = v14913;

    // 0x180ca991b: shr rsi, cl
    rsi = v14940;

    // 0x180ca9928: mov rbx, rdx
    rbx = v14900;

    // 0x180ca992b: xor rbx, rdi
    rbx = v14956;

    // 0x180ca9932: mov r9, rbx
    r9 = v14967;

    // 0x180ca9935: mov ecx, r15d
    rcx = t69;

    // 0x180ca9942: mov r8, rbx
    r8 = v14967;

    // 0x180ca9963: mov rbx, rdx
    rbx = v14900;

    // 0x180ca9966: xor rbx, r10
    rbx = v15034;

    // 0x180ca996d: mov rax, rbx
    rax = v15045;

    // 0x180ca9970: mov ecx, r15d
    rcx = t70;

    // 0x180ca997d: mov rdi, rbx
    rdi = v15045;

    // 0x180ca99a7: xor rdx, r8
    rdx = v15110;

    // 0x180ca99ae: mov rax, rdx
    rax = v15119;

    // 0x180ca99b1: mov ecx, r15d
    rcx = t71;

    // 0x180ca99ba: mov r10, rdx
    r10 = v15119;

    // 0x180ca9a36: or rcx, r11
    rcx = v15290;

    // 0x180ca9a43: mov rax, rcx
    rax = v15297;

    // 0x180ca9a61: mov r10, qword ptr [rbp - 0x130]
    r10 = v3414;

    // 0x180ca9a68: sub rax, r10
    rax = v15308;

    // 0x180ca9a6b: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3401;

    // 0x180ca9a72: sbb rdi, rbx
    rdi = v15331;

    // 0x180ca9a84: add r10, rax
    r10 = v15374;

    // 0x180ca9a87: mov r12, r10
    r12 = v15378;

    // 0x180ca9a8d: mov r14, rax
    r14 = v15374;

    // 0x180ca9a99: sbb r15, rdi
    r15 = v15406;

    // 0x180ca9a9c: mov r8, qword ptr [rbp - 0x18]
    r8 = v13898;

    // 0x180ca9aa0: sub r8, rax
    r8 = v15416;

    // 0x180ca9aa7: sbb r13, rdi
    r13 = v13919;

    // 0x180ca9aaa: add r8, rcx
    r8 = v15297;

    // 0x180ca9aad: mov r9, r13
    r9 = v15437;

    // 0x180ca9ab0: adc r9, rsi
    r9 = v15283;

    // 0x180ca9afd: add r12, r8
    r12 = v15546;

    // 0x180ca9b30: mov rax, rcx
    rax = v15297;

    // 0x180ca9b40: add rax, qword ptr [rbp - 0x18]
    rax = v15608;

    // 0x180ca9b44: adc rsi, r13
    rsi = v15625;

    // 0x180ca9b47: sub rax, r8
    rax = v15633;

    // 0x180ca9b4a: sbb rsi, r9
    rsi = v15641;

    // 0x180ca9b59: add r12, rax
    r12 = v15680;

    // 0x180ca9b5f: mov ecx, dword ptr [rbp - 0x90]
    rcx = t72;

    // 0x180ca9b65: and cl, byte ptr [rbp - 0x78]
    rcx = t73;

    // 0x180ca9b68: mov edx, dword ptr [rbp - 0x8c]
    rdx = t74;

    // 0x180ca9b6e: and dl, cl
    rdx = t75;

    // 0x180ca9b79: sub r14, r8
    r14 = v15398;

    // 0x180ca9b7c: sbb r15, r9
    r15 = v15408;

    // 0x180ca9b7f: sub r14, rax
    r14 = v15729;

    // 0x180ca9b82: sbb r15, rsi
    r15 = v15737;

    // 0x180ca9b91: add r14, r12
    r14 = v15684;

    // 0x180ca9b9f: mov rax, qword ptr [rbp - 0x20]
    rax = v11294;

    // 0x180ca9ba3: mov r12, qword ptr [rbp - 0x2d8]
    r12 = v3427;

    // 0x180ca9bd1: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v12442;

    // 0x180ca9bdc: add rcx, r12
    rcx = v15820;

    // 0x180ca9bdf: mov rsi, rdx
    rsi = v15834;

    // 0x180ca9be2: sub rsi, r12
    rsi = t76;

    // 0x180ca9c27: mov r10, rbx
    r10 = v15953;

    // 0x180ca9c2e: or rdi, r10
    rdi = v15963;

    // 0x180ca9c74: add rdi, rsi
    rdi = v15854;

    // 0x180ca9c77: add rdi, r10
    rdi = v16084;

    // 0x180ca9c7f: add rcx, rdi
    rcx = v15844;

    // 0x180ca9c82: mov r10, qword ptr [rbp - 0xe8]
    r10 = v11378;

    // 0x180ca9cc2: mov r14, r11
    r14 = v16199;

    // 0x180ca9cc9: or r9, r14
    r9 = v16209;

    // 0x180ca9ccc: mov rax, qword ptr [rbp - 0x1e0]
    rax = v11426;

    // 0x180ca9d00: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v12457;

    // 0x180ca9d12: mov rax, r15
    rax = v16075;

    // 0x180ca9d15: add r9, rsi
    r9 = v15854;

    // 0x180ca9d1f: add r9, r11
    r9 = v16321;

    // 0x180ca9d22: sub r9, rdi
    r9 = v16344;

    // 0x180ca9d25: sub rdx, rdi
    rdx = v15834;

    // 0x180ca9d32: imul rsi, r12
    rsi = t77;

    // 0x180ca9d40: imul rdi, r12
    rdi = t78;

    // 0x180ca9d44: add rsi, rdx
    rsi = v16370;

    // 0x180ca9d47: add rdi, rdx
    rdi = v16376;

    // 0x180ca9d52: add rcx, r9
    rcx = v16104;

    // 0x180ca9d55: sub rsi, r9
    rsi = v16380;

    // 0x180ca9d58: sub rdi, r9
    rdi = v16388;

    // 0x180ca9d5b: mov r9, qword ptr [rbp - 0x110]
    r9 = v13405;

    // 0x180ca9d66: add rcx, rsi
    rcx = v16400;

    // 0x180ca9d69: sub rdi, rsi
    rdi = v16416;

    // 0x180ca9d6c: mov r10, qword ptr [rbp - 0xb0]
    r10 = v13709;

    // 0x180ca9d77: add rdi, rcx
    rdi = v16430;

    // 0x180ca9d7e: mov rdx, qword ptr [rbp - 0x238]
    rdx = v3440;

    // 0x180ca9d85: mov r11, qword ptr [rbp - 0x160]
    r11 = v3466;

    // 0x180ca9d8c: sub rdx, r11
    rdx = t79;

    // 0x180ca9d8f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11294;

    // 0x180ca9d93: mov rcx, rsi
    rcx = v16483;

    // 0x180ca9d96: mov rdi, qword ptr [rbp - 0x118]
    rdi = v12716;

    // 0x180ca9d9d: or rcx, rdi
    rcx = v16487;

    // 0x180ca9da0: or rcx, qword ptr [rbp - 0x188]
    rcx = v3244;

    // 0x180ca9da7: imul rcx, rdx
    rcx = v16475;

    // 0x180ca9dab: sub r8, r11
    r8 = t80;

    // 0x180ca9dae: sub r8, rcx
    r8 = t81;

    // 0x180ca9db1: sub rdx, rcx
    rdx = t82;

    // 0x180ca9db4: add rcx, r11
    rcx = t83;

    // 0x180ca9db7: mov r11, qword ptr [rbp - 0xb8]
    r11 = v13220;

    // 0x180ca9dc2: add rcx, r8
    rcx = v16531;

    // 0x180ca9dc5: sub rdx, r8
    rdx = v16523;

    // 0x180ca9dc8: mov r8, r9
    r8 = v16424;

    // 0x180ca9dcb: mov r14, r9
    r14 = v16424;

    // 0x180ca9dce: or r8, r10
    r8 = v16446;

    // 0x180ca9dd1: mov r9, r10
    r9 = v16446;

    // 0x180ca9dd8: mov r15, r8
    r15 = v16565;

    // 0x180ca9ddb: add rdx, rcx
    rdx = v16545;

    // 0x180ca9de5: mov rdx, rsi
    rdx = v16483;

    // 0x180ca9de8: mov r8, rsi
    r8 = v16483;

    // 0x180ca9deb: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v3453;

    // 0x180ca9e12: add rcx, rsi
    rcx = v16603;

    // 0x180ca9e15: mov rdx, r10
    rdx = v16617;

    // 0x180ca9e18: sub rdx, rsi
    rdx = t84;

    // 0x180ca9e1b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8795;

    // 0x180ca9e32: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v9173;

    // 0x180ca9e42: or r12, rsi
    r12 = v16645;

    // 0x180ca9e4b: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v9151;

    // 0x180ca9e59: mov rbx, rax
    rbx = v16319;

    // 0x180ca9e5f: or r12, rsi
    r12 = v16718;

    // 0x180ca9e66: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v12002;

    // 0x180ca9e71: mov rax, qword ptr [rbp - 0x1d8]
    rax = v11980;

    // 0x180ca9e78: or rax, rsi
    rax = v16752;

    // 0x180ca9e7e: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v12038;

    // 0x180ca9e89: add rax, rdx
    rax = t85;

    // 0x180ca9e8c: add rax, rsi
    rax = v16777;

    // 0x180ca9e8f: add rdx, r12
    rdx = t86;

    // 0x180ca9e92: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13168;

    // 0x180ca9e9a: add rcx, rdx
    rcx = v16621;

    // 0x180ca9e9d: sub rax, rdx
    rax = v16785;

    // 0x180ca9ea0: mov rsi, r10
    rsi = v16617;

    // 0x180ca9ea3: sub rsi, rdx
    rsi = v16823;

    // 0x180ca9ea6: mov r10, qword ptr [rbp - 0xa0]
    r10 = v13008;

    // 0x180ca9eb1: add rcx, rax
    rcx = v16807;

    // 0x180ca9eb4: sub rsi, rax
    rsi = v16825;

    // 0x180ca9ebb: mov r12, r15
    r12 = v16578;

    // 0x180ca9ec5: add rsi, rcx
    rsi = v16839;

    // 0x180ca9ed7: mov rsi, qword ptr [rbp - 0x2f0]
    rsi = v3191;

    // 0x180ca9ede: or rsi, qword ptr [rbp - 0x2f8]
    rsi = v3109;

    // 0x180ca9eed: mov rsi, r8
    rsi = v16601;

    // 0x180ca9ef0: mov rcx, r8
    rcx = v16601;

    // 0x180ca9ef3: or rcx, r9
    rcx = v16572;

    // 0x180ca9ef6: mov r15, r9
    r15 = v16572;

    // 0x180ca9ef9: mov r8, r11
    r8 = v16539;

    // 0x180ca9efc: or rcx, r11
    rcx = v16539;

    // 0x180ca9f06: or rdx, rdi
    rdx = v16487;

    // 0x180ca9f09: or rdx, r14
    rdx = v16563;

    // 0x180ca9f0c: or rdx, rcx
    rdx = v16942;

    // 0x180ca9f27: add rdx, rcx
    rdx = v16987;

    // 0x180ca9f2a: imul rdx, qword ptr [rbp - 0x160]
    rdx = t87;

    // 0x180ca9f39: mov rdx, rsi
    rdx = v16927;

    // 0x180ca9f3c: mov r9, qword ptr [rbp - 0x2e8]
    r9 = v3479;

    // 0x180ca9f47: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2807;

    // 0x180ca9f66: mov rsi, r11
    rsi = v17048;

    // 0x180ca9f69: sub rsi, r9
    rsi = t88;

    // 0x180ca9f6c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v11378;

    // 0x180ca9f76: add r13, rsi
    r13 = v17054;

    // 0x180ca9f79: add rdi, rsi
    rdi = v17054;

    // 0x180ca9f8a: mov rsi, r9
    rsi = v17014;

    // 0x180ca9f8d: add rdx, r9
    rdx = v17014;

    // 0x180ca9f90: imul rsi, rcx
    rsi = t89;

    // 0x180ca9f98: add rdx, r13
    rdx = v17095;

    // 0x180ca9f9b: sub rdi, r13
    rdi = v17079;

    // 0x180ca9f9e: sub r11, r13
    r11 = v17048;

    // 0x180ca9fa1: add r11, rsi
    r11 = v17103;

    // 0x180ca9fa8: add rdx, rdi
    rdx = v17111;

    // 0x180ca9fab: sub r11, rdi
    r11 = v17135;

    // 0x180ca9fb2: add r11, rdx
    r11 = v17147;

    // 0x180ca9fcb: add rax, qword ptr [rbp - 0x278]
    rax = v3492;

    // 0x180ca9fd2: mov rcx, r8
    rcx = v16940;

    // 0x180ca9fd5: or rcx, r14
    rcx = v16563;

    // 0x180ca9fe0: add rax, rcx
    rax = v17192;

    // 0x180ca9fe3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11328;

    // 0x180ca9fe7: sub rdx, rcx
    rdx = v17221;

    // 0x180ca9fee: add rdx, rax
    rdx = v17213;

    // 0x180ca9ff5: mov r11, qword ptr [rbp - 0x300]
    r11 = v3518;

    // 0x180ca9ffc: mov rcx, r11
    rcx = v17254;

    // 0x180caa007: mov r10, qword ptr [rbp - 0x308]
    r10 = v3505;

    // 0x180caa00e: sbb rsi, r10
    rsi = v17266;

    // 0x180caa01b: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3837;

    // 0x180caa030: mov rax, rbx
    rax = v17280;

    // 0x180caa036: add rdx, rdi
    rdx = v17282;

    // 0x180caa039: sub rax, r11
    rax = v17290;

    // 0x180caa03c: sbb rdx, r10
    rdx = v17295;

    // 0x180caa03f: mov rdi, qword ptr [rbp - 0x108]
    rdi = v13889;

    // 0x180caa04e: add r11, rax
    r11 = v17325;

    // 0x180caa054: mov r14, rax
    r14 = v17325;

    // 0x180caa060: sbb r15, rdx
    r15 = v17355;

    // 0x180caa063: sub rcx, rax
    rcx = v17258;

    // 0x180caa066: sbb rsi, rdx
    rsi = v17270;

    // 0x180caa069: mov r8, rcx
    r8 = v17365;

    // 0x180caa06c: add r8, rbx
    r8 = v17280;

    // 0x180caa06f: mov rdi, rsi
    rdi = v17373;

    // 0x180caa07a: mov rax, qword ptr [rbp - 0xa8]
    rax = v15524;

    // 0x180caa089: add r11, r8
    r11 = v17409;

    // 0x180caa0a7: mov rax, rbx
    rax = v17280;

    // 0x180caa0ad: add rdx, r9
    rdx = v17431;

    // 0x180caa0b0: add rax, rcx
    rax = v17365;

    // 0x180caa0b6: sub rax, r8
    rax = v17452;

    // 0x180caa0b9: sbb rdx, rdi
    rdx = v17460;

    // 0x180caa0bc: mov r13, qword ptr [rbp - 0x40]
    r13 = v15591;

    // 0x180caa0c8: add r11, rax
    r11 = v17490;

    // 0x180caa0ce: sub r14, r8
    r14 = v17347;

    // 0x180caa0d1: sbb r15, rdi
    r15 = v17357;

    // 0x180caa0d4: sub r14, rax
    r14 = v17510;

    // 0x180caa0d7: sbb r15, rdx
    r15 = v17518;

    // 0x180caa0da: mov rax, qword ptr [rbp - 0x78]
    rax = v15722;

    // 0x180caa0e6: add r14, r11
    r14 = v17494;

    // 0x180caa0fa: mov r14, qword ptr [rbp - 0x170]
    r14 = v4380;

    // 0x180caa133: mov rdi, r14
    rdi = v17634;

    // 0x180caa136: xor rdi, rsi
    rdi = v17641;

    // 0x180caa13d: mov rax, rdi
    rax = v17652;

    // 0x180caa14a: mov rdx, rdi
    rdx = v17652;

    // 0x180caa160: mov r9, r14
    r9 = v17634;

    // 0x180caa163: xor r9, r8
    r9 = v17687;

    // 0x180caa16a: mov rax, r9
    rax = v17698;

    // 0x180caa176: mov rdi, r9
    rdi = v17698;

    // 0x180caa197: mov r10, r14
    r10 = v17634;

    // 0x180caa19a: xor r10, r9
    r10 = v17753;

    // 0x180caa1a1: mov rax, r10
    rax = v17764;

    // 0x180caa1ad: mov r8, r10
    r8 = v17764;

    // 0x180caa1da: xor r14, rdi
    r14 = v17831;

    // 0x180caa1e1: mov rax, r14
    rax = v17840;

    // 0x180caa1f7: mov r8, r14
    r8 = v17840;

    // 0x180caa224: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6157;

    // 0x180caa234: mov rax, qword ptr [rbp - 0xd8]
    rax = v6320;

    // 0x180caa25b: mov r8, rcx
    r8 = v17967;

    // 0x180caa25e: mov rbx, rcx
    rbx = v17967;

    // 0x180caa261: xor r8, rdi
    r8 = v17976;

    // 0x180caa268: mov rax, r8
    rax = v17989;

    // 0x180caa271: mov rdx, r8
    rdx = v17989;

    // 0x180caa28a: mov r9, rbx
    r9 = v17980;

    // 0x180caa28d: xor r9, r8
    r9 = v18029;

    // 0x180caa294: mov rax, r9
    rax = v18040;

    // 0x180caa2a1: mov rdi, r9
    rdi = v18040;

    // 0x180caa2aa: shr rdi, cl
    rdi = v18061;

    // 0x180caa2c1: mov r9, rbx
    r9 = v17980;

    // 0x180caa2c4: xor r9, r8
    r9 = v18095;

    // 0x180caa2cb: mov rax, r9
    rax = v18106;

    // 0x180caa2e1: mov r11, r9
    r11 = v18106;

    // 0x180caa30e: xor rbx, r8
    rbx = v18175;

    // 0x180caa315: mov rax, rbx
    rax = v18184;

    // 0x180caa321: mov r9, rbx
    r9 = v18184;

    // 0x180caa34a: mov rax, qword ptr [rbp - 0x120]
    rax = v8179;

    // 0x180caa357: mov r14, qword ptr [rbp - 0x158]
    r14 = v5829;

    // 0x180caa36f: mov rax, qword ptr [rbp - 0xc8]
    rax = v5943;

    // 0x180caa38c: mov r11, r14
    r11 = v18329;

    // 0x180caa38f: xor r11, r8
    r11 = v18336;

    // 0x180caa396: mov rax, r11
    rax = v18347;

    // 0x180caa39f: mov rdi, r11
    rdi = v18347;

    // 0x180caa3b5: mov rbx, r14
    rbx = v18329;

    // 0x180caa3b8: xor rbx, r9
    rbx = v18380;

    // 0x180caa3bf: mov rax, rbx
    rax = v18391;

    // 0x180caa3c8: mov r10, rbx
    r10 = v18391;

    // 0x180caa3e8: mov rbx, r14
    rbx = v18329;

    // 0x180caa3eb: xor rbx, r11
    rbx = v18442;

    // 0x180caa3f2: mov rax, rbx
    rax = v18453;

    // 0x180caa402: mov r9, rbx
    r9 = v18453;

    // 0x180caa40b: shr r9, cl
    r9 = v18481;

    // 0x180caa42f: xor r14, r11
    r14 = v18524;

    // 0x180caa436: mov rax, r14
    rax = v18533;

    // 0x180caa44c: mov r9, r14
    r9 = v18533;

    // 0x180caa47e: mov rax, qword ptr [rbp - 0x148]
    rax = v7249;

    // 0x180caa48b: mov r14, qword ptr [rbp - 0x178]
    r14 = v4583;

    // 0x180caa4a6: mov rax, qword ptr [rbp - 0xd0]
    rax = v4699;

    // 0x180caa4c6: mov r9, r14
    r9 = v18702;

    // 0x180caa4c9: xor r9, rdi
    r9 = v18711;

    // 0x180caa4d0: mov rax, r9
    rax = v18722;

    // 0x180caa4d9: mov r8, r9
    r8 = v18722;

    // 0x180caa4f2: mov r10, r14
    r10 = v18702;

    // 0x180caa4f5: xor r10, r9
    r10 = v18762;

    // 0x180caa4fc: mov rax, r10
    rax = v18773;

    // 0x180caa509: mov rdi, r10
    rdi = v18773;

    // 0x180caa529: mov r10, r14
    r10 = v18702;

    // 0x180caa52c: xor r10, r9
    r10 = v18828;

    // 0x180caa533: mov rax, r10
    rax = v18839;

    // 0x180caa549: mov rbx, r10
    rbx = v18839;

    // 0x180caa576: xor r14, r9
    r14 = v18908;

    // 0x180caa57d: mov rax, r14
    rax = v18917;

    // 0x180caa589: mov r10, r14
    r10 = v18917;

    // 0x180caa592: shr r10, cl
    r10 = v18941;

    // 0x180caa5cf: mov r11, rdi
    r11 = v19024;

    // 0x180caa5d2: xor r11, r10
    r11 = v19026;

    // 0x180caa5d9: mov rax, r11
    rax = v19037;

    // 0x180caa5e2: mov r8, r11
    r8 = v19037;

    // 0x180caa5f8: mov rbx, rdi
    rbx = v19024;

    // 0x180caa5fb: xor rbx, r14
    rbx = v19070;

    // 0x180caa602: mov rax, rbx
    rax = v19081;

    // 0x180caa60b: mov r9, rbx
    r9 = v19081;

    // 0x180caa62b: mov r11, rdi
    r11 = v19024;

    // 0x180caa62e: xor r11, r10
    r11 = v19132;

    // 0x180caa635: mov rax, r11
    rax = v19143;

    // 0x180caa645: mov r14, r11
    r14 = v19143;

    // 0x180caa65b: xor rdi, rbx
    rdi = v19187;

    // 0x180caa662: mov rax, rdi
    rax = v19196;

    // 0x180caa678: mov r9, rdi
    r9 = v19196;

    // 0x180caa6c4: mov r14, rsi
    r14 = v19327;

    // 0x180caa6ce: mov rax, qword ptr [rbp - 0x150]
    rax = v7487;

    // 0x180caa6e8: mov r9, rsi
    r9 = v19359;

    // 0x180caa6eb: xor r9, r8
    r9 = v19361;

    // 0x180caa6f2: mov rax, r9
    rax = v19372;

    // 0x180caa6fb: mov rdi, r9
    rdi = v19372;

    // 0x180caa711: mov r11, rsi
    r11 = v19359;

    // 0x180caa714: xor r11, r10
    r11 = v19405;

    // 0x180caa71b: mov rax, r11
    rax = v19416;

    // 0x180caa72a: mov r9, r11
    r9 = v19416;

    // 0x180caa733: shr r9, cl
    r9 = v19442;

    // 0x180caa74b: mov rbx, rsi
    rbx = v19359;

    // 0x180caa74e: xor rbx, r11
    rbx = v19473;

    // 0x180caa755: mov rax, rbx
    rax = v19484;

    // 0x180caa761: mov r10, rbx
    r10 = v19484;

    // 0x180caa78e: xor rsi, r9
    rsi = v19551;

    // 0x180caa795: mov rax, rsi
    rax = v19560;

    // 0x180caa7ab: mov r10, rsi
    r10 = v19560;

    // 0x180caa7e8: mov rax, qword ptr [rbp - 0x168]
    rax = v7654;

    // 0x180caa802: mov r9, rdx
    r9 = v19694;

    // 0x180caa805: xor r9, rdi
    r9 = v19696;

    // 0x180caa80c: mov rax, r9
    rax = v19707;

    // 0x180caa815: mov r8, r9
    r8 = v19707;

    // 0x180caa82b: mov r11, rdx
    r11 = v19694;

    // 0x180caa82e: xor r11, r10
    r11 = v19740;

    // 0x180caa835: mov rax, r11
    rax = v19751;

    // 0x180caa845: mov rdi, r11
    rdi = v19751;

    // 0x180caa84e: shr rdi, cl
    rdi = v19779;

    // 0x180caa865: mov r11, rdx
    r11 = v19694;

    // 0x180caa868: xor r11, r10
    r11 = v19813;

    // 0x180caa86f: mov rax, r11
    rax = v19824;

    // 0x180caa885: mov r8, r11
    r8 = v19824;

    // 0x180caa8a5: xor rdx, r10
    rdx = v19884;

    // 0x180caa8ac: mov rax, rdx
    rax = v19893;

    // 0x180caa8c5: mov r8, rdx
    r8 = v19893;

    // 0x180caa90b: mov rbx, qword ptr [rbp - 0x200]
    rbx = v10452;

    // 0x180caa912: mov r8, rbx
    r8 = v20012;

    // 0x180caa915: xor r8, rdi
    r8 = v20010;

    // 0x180caa91c: mov rax, r8
    rax = v20023;

    // 0x180caa925: mov rsi, r8
    rsi = v20023;

    // 0x180caa93b: mov r10, rbx
    r10 = v20012;

    // 0x180caa93e: xor r10, r9
    r10 = v20056;

    // 0x180caa945: mov rax, r10
    rax = v20067;

    // 0x180caa951: mov r8, r10
    r8 = v20067;

    // 0x180caa972: mov r11, rbx
    r11 = v20012;

    // 0x180caa975: xor r11, r10
    r11 = v20122;

    // 0x180caa97c: mov rax, r11
    rax = v20133;

    // 0x180caa988: mov r9, r11
    r9 = v20133;

    // 0x180caa9b5: mov r11, rbx
    r11 = v20012;

    // 0x180caa9b8: xor r11, r8
    r11 = v20200;

    // 0x180caa9bf: mov rax, r11
    rax = v20211;

    // 0x180caa9d5: mov r9, r11
    r9 = v20211;

    // 0x180caaa1d: mov rbx, qword ptr [rbp - 0x320]
    rbx = v4202;

    // 0x180caaa24: mov r9, rbx
    r9 = v20323;

    // 0x180caaa27: xor r9, r8
    r9 = v20321;

    // 0x180caaa2e: mov rax, r9
    rax = v20334;

    // 0x180caaa37: mov rdi, r9
    rdi = v20334;

    // 0x180caaa4d: mov r11, rbx
    r11 = v20323;

    // 0x180caaa50: xor r11, r10
    r11 = v20367;

    // 0x180caaa57: mov rax, r11
    rax = v20378;

    // 0x180caaa67: mov r9, r11
    r9 = v20378;

    // 0x180caaa87: mov r11, rbx
    r11 = v20323;

    // 0x180caaa8a: xor r11, r10
    r11 = v20440;

    // 0x180caaa91: mov rax, r11
    rax = v20451;

    // 0x180caaaa7: mov r9, r11
    r9 = v20451;

    // 0x180caaab0: shr r9, cl
    r9 = v20477;

    // 0x180caaac7: mov rcx, rbx
    rcx = v20323;

    // 0x180caaaca: xor rcx, r10
    rcx = v20511;

    // 0x180caaad1: mov rax, rcx
    rax = v20522;

    // 0x180caaad4: mov rbx, rcx
    rbx = v20522;

    // 0x180caaaed: mov r8, rbx
    r8 = v20528;

    // 0x180caab49: mov r9, rdx
    r9 = v20665;

    // 0x180caab4c: xor r9, rsi
    r9 = v20667;

    // 0x180caab53: mov rax, r9
    rax = v20678;

    // 0x180caab5c: mov rdi, r9
    rdi = v20678;

    // 0x180caab81: mov r9, rdx
    r9 = v20665;

    // 0x180caab84: xor r9, r8
    r9 = v20736;

    // 0x180caab8b: mov rax, r9
    rax = v20747;

    // 0x180caab98: mov rsi, r9
    rsi = v20747;

    // 0x180caabb8: mov r9, rdx
    r9 = v20665;

    // 0x180caabbb: xor r9, r8
    r9 = v20802;

    // 0x180caabc2: mov rax, r9
    rax = v20813;

    // 0x180caabd8: mov r11, r9
    r11 = v20813;

    // 0x180caac05: xor rdx, r8
    rdx = v20882;

    // 0x180caac0c: mov rax, rdx
    rax = v20891;

    // 0x180caac18: mov r9, rdx
    r9 = v20891;

    // 0x180caac43: mov rbx, rcx
    rbx = v20972;

    // 0x180caac57: mov r11, qword ptr [rbp - 0x208]
    r11 = v9439;

    // 0x180caac5e: mov rdx, r11
    rdx = v20989;

    // 0x180caac61: xor rdx, rdi
    rdx = v20987;

    // 0x180caac68: mov rax, rdx
    rax = v21000;

    // 0x180caac71: mov rsi, rdx
    rsi = v21000;

    // 0x180caac87: mov r9, r11
    r9 = v20989;

    // 0x180caac8a: xor r9, r8
    r9 = v21033;

    // 0x180caac91: mov rax, r9
    rax = v21044;

    // 0x180caac9d: mov rdx, r9
    rdx = v21044;

    // 0x180caacbe: mov r10, r11
    r10 = v20989;

    // 0x180caacc1: xor r10, r9
    r10 = v21099;

    // 0x180caacc8: mov rax, r10
    rax = v21110;

    // 0x180caacd4: mov r8, r10
    r8 = v21110;

    // 0x180caad01: mov r10, r11
    r10 = v20989;

    // 0x180caad04: xor r10, rsi
    r10 = v21177;

    // 0x180caad0b: mov rax, r10
    rax = v21188;

    // 0x180caad21: mov r8, r10
    r8 = v21188;

    // 0x180caad54: mov rsi, rcx
    rsi = v21287;

    // 0x180caad68: mov rbx, qword ptr [rbp - 0x328]
    rbx = v5331;

    // 0x180caad6f: mov r9, rbx
    r9 = v21304;

    // 0x180caad72: xor r9, r8
    r9 = v21302;

    // 0x180caad79: mov rax, r9
    rax = v21315;

    // 0x180caad82: mov rdx, r9
    rdx = v21315;

    // 0x180caad98: mov r11, rbx
    r11 = v21304;

    // 0x180caad9b: xor r11, r10
    r11 = v21348;

    // 0x180caada2: mov rax, r11
    rax = v21359;

    // 0x180caadb0: mov rdi, r11
    rdi = v21359;

    // 0x180caadd0: mov r9, rbx
    r9 = v21304;

    // 0x180caadd3: xor r9, r8
    r9 = v21424;

    // 0x180caadda: mov rax, r9
    rax = v21435;

    // 0x180caadea: mov r10, r9
    r10 = v21435;

    // 0x180caae00: mov rcx, rbx
    rcx = v21304;

    // 0x180caae03: xor rcx, r11
    rcx = v21479;

    // 0x180caae0a: mov rax, rcx
    rax = v21490;

    // 0x180caae0d: mov r14, rcx
    r14 = v21490;

    // 0x180caae23: mov rdx, r14
    rdx = v21496;

    // 0x180caae6e: mov rax, qword ptr [rbp - 0x180]
    rax = v6091;

    // 0x180caae8b: mov r9, rdi
    r9 = v21642;

    // 0x180caae8e: xor r9, r8
    r9 = v21644;

    // 0x180caae95: mov rax, r9
    rax = v21655;

    // 0x180caaea0: mov rsi, r9
    rsi = v21655;

    // 0x180caaeb6: mov r11, rdi
    r11 = v21642;

    // 0x180caaeb9: xor r11, r10
    r11 = v21695;

    // 0x180caaec0: mov rax, r11
    rax = v21706;

    // 0x180caaed0: mov r9, r11
    r9 = v21706;

    // 0x180caaed9: shr r9, cl
    r9 = v21734;

    // 0x180caaef0: mov r11, rdi
    r11 = v21642;

    // 0x180caaef3: xor r11, r10
    r11 = v21768;

    // 0x180caaefa: mov rax, r11
    rax = v21779;

    // 0x180caaf10: mov r9, r11
    r9 = v21779;

    // 0x180caaf30: xor rdi, r10
    rdi = v21839;

    // 0x180caaf37: mov rax, rdi
    rax = v21848;

    // 0x180caaf50: mov r8, rdi
    r8 = v21848;

    // 0x180caaf83: mov rax, qword ptr [rbp - 0x310]
    rax = v7988;

    // 0x180caafa0: mov r10, rdi
    r10 = v21966;

    // 0x180caafa3: xor r10, r9
    r10 = v21968;

    // 0x180caafaa: mov rax, r10
    rax = v21979;

    // 0x180caafb3: mov r8, r10
    r8 = v21979;

    // 0x180caafbc: shr r8, cl
    r8 = v21996;

    // 0x180caafd1: mov r11, rdi
    r11 = v21966;

    // 0x180caafd4: xor r11, r10
    r11 = v22033;

    // 0x180caafdb: mov rax, r11
    rax = v22044;

    // 0x180caafe8: mov rdx, r11
    rdx = v22044;

    // 0x180caaff1: shr rdx, cl
    rdx = v22065;

    // 0x180cab008: mov r10, rdi
    r10 = v21966;

    // 0x180cab00b: xor r10, r9
    r10 = v22099;

    // 0x180cab012: mov rax, r10
    rax = v22110;

    // 0x180cab028: mov rbx, r10
    rbx = v22110;

    // 0x180cab055: xor rdi, r9
    rdi = v22179;

    // 0x180cab05c: mov rax, rdi
    rax = v22188;

    // 0x180cab068: mov r10, rdi
    r10 = v22188;

    // 0x180cab0a5: mov r11, qword ptr [rbp - 0x218]
    r11 = v9962;

    // 0x180cab0ac: mov r9, r11
    r9 = v22282;

    // 0x180cab0af: xor r9, r8
    r9 = v22280;

    // 0x180cab0b6: mov rax, r9
    rax = v22293;

    // 0x180cab0bf: mov rdi, r9
    rdi = v22293;

    // 0x180cab0dd: mov r9, r11
    r9 = v22282;

    // 0x180cab0e0: xor r9, rsi
    r9 = v22347;

    // 0x180cab0e7: mov rax, r9
    rax = v22358;

    // 0x180cab0f4: mov r8, r9
    r8 = v22358;

    // 0x180cab114: mov r9, r11
    r9 = v22282;

    // 0x180cab117: xor r9, rsi
    r9 = v22413;

    // 0x180cab11e: mov rax, r9
    rax = v22424;

    // 0x180cab134: mov r8, r9
    r8 = v22424;

    // 0x180cab161: mov rcx, r11
    rcx = v22282;

    // 0x180cab164: xor rcx, r8
    rcx = v22493;

    // 0x180cab16b: mov rax, rcx
    rax = v22504;

    // 0x180cab16e: mov r11, rcx
    r11 = v22504;

    // 0x180cab17a: mov r9, r11
    r9 = v22510;

    // 0x180cab1c9: mov r8, rdi
    r8 = v22615;

    // 0x180cab1cc: xor r8, r10
    r8 = v22617;

    // 0x180cab1d3: mov rax, r8
    rax = v22628;

    // 0x180cab1df: mov r9, r8
    r9 = v22628;

    // 0x180cab1f5: mov rbx, rdi
    rbx = v22615;

    // 0x180cab1f8: xor rbx, r11
    rbx = v22668;

    // 0x180cab1ff: mov rax, rbx
    rax = v22679;

    // 0x180cab20d: mov rdx, rbx
    rdx = v22679;

    // 0x180cab22e: mov rbx, rdi
    rbx = v22615;

    // 0x180cab231: xor rbx, r11
    rbx = v22741;

    // 0x180cab238: mov rax, rbx
    rax = v22752;

    // 0x180cab244: mov r10, rbx
    r10 = v22752;

    // 0x180cab271: xor rdi, r9
    rdi = v22819;

    // 0x180cab278: mov rax, rdi
    rax = v22828;

    // 0x180cab28e: mov r10, rdi
    r10 = v22828;

    // 0x180cab2da: mov rcx, qword ptr [rbp - 0x288]
    rcx = v2805;

    // 0x180cab2e1: sub rax, rcx
    rax = v22952;

    // 0x180cab2e9: add rcx, rax
    rcx = v22966;

    // 0x180cab2ec: mov rsi, qword ptr [rbp - 0x48]
    rsi = v16725;

    // 0x180cab2f0: sub rsi, rcx
    rsi = v22978;

    // 0x180cab2f8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8795;

    // 0x180cab2fc: sub rdx, rcx
    rdx = v22992;

    // 0x180cab2ff: sub rdx, rsi
    rdx = v22994;

    // 0x180cab30a: add rax, rsi
    rax = v22988;

    // 0x180cab30d: add rax, rdx
    rax = v23010;

    // 0x180cab31b: add rsi, rcx
    rsi = v22970;

    // 0x180cab31e: add rsi, rdx
    rsi = v23010;

    // 0x180cab321: add rsi, rax
    rsi = v23038;

    // 0x180cab328: mov rax, qword ptr [rbp - 0x298]
    rax = v3544;

    // 0x180cab33b: sbb rax, qword ptr [rbp - 0x2a0]
    rax = v23098;

    // 0x180cab360: mov rsi, r9
    rsi = v23136;

    // 0x180cab363: xor rsi, rdx
    rsi = v23138;

    // 0x180cab36a: mov rax, rsi
    rax = v23149;

    // 0x180cab373: mov r11, rsi
    r11 = v23149;

    // 0x180cab389: or r13, qword ptr [rbp - 0x100]
    r13 = v23182;

    // 0x180cab39d: mov rdi, r9
    rdi = v23136;

    // 0x180cab3a0: xor rdi, rsi
    rdi = v23198;

    // 0x180cab3a7: mov rax, rdi
    rax = v23209;

    // 0x180cab3b4: mov rdx, rdi
    rdx = v23209;

    // 0x180cab3d4: mov rdi, r9
    rdi = v23136;

    // 0x180cab3d7: xor rdi, rsi
    rdi = v23264;

    // 0x180cab3de: mov rax, rdi
    rax = v23275;

    // 0x180cab3f4: mov rbx, rdi
    rbx = v23275;

    // 0x180cab421: xor r9, rsi
    r9 = v23344;

    // 0x180cab428: mov rax, r9
    rax = v23353;

    // 0x180cab434: mov rdi, r9
    rdi = v23353;

    // 0x180cab457: mov r11, r13
    r11 = v23184;

    // 0x180cab46e: mov rax, qword ptr [rbp - 0xd8]
    rax = v6320;

    // 0x180cab489: mov rax, r9
    rax = v23457;

    // 0x180cab48c: xor rax, rdi
    rax = v23459;

    // 0x180cab493: mov rdx, rax
    rdx = v23470;

    // 0x180cab49c: mov rsi, rax
    rsi = v23470;

    // 0x180cab4b2: mov rbx, r9
    rbx = v23457;

    // 0x180cab4b5: xor rbx, r8
    rbx = v23503;

    // 0x180cab4bc: mov r14, rbx
    r14 = v23514;

    // 0x180cab4c5: mov rdx, rbx
    rdx = v23514;

    // 0x180cab4e6: mov r14, r9
    r14 = v23457;

    // 0x180cab4e9: xor r14, rbx
    r14 = v23565;

    // 0x180cab4f0: mov rax, r14
    rax = v23576;

    // 0x180cab500: mov rdi, r14
    rdi = v23576;

    // 0x180cab52a: xor r9, rsi
    r9 = v23640;

    // 0x180cab531: mov rax, r9
    rax = v23649;

    // 0x180cab53d: mov rbx, r9
    rbx = v23649;

    // 0x180cab546: shr rbx, cl
    rbx = v23673;

    // 0x180cab585: mov r14, qword ptr [rbp - 0x170]
    r14 = v18286;

    // 0x180cab58c: mov rdi, r14
    rdi = v23758;

    // 0x180cab58f: xor rdi, rsi
    rdi = v23756;

    // 0x180cab596: mov rax, rdi
    rax = v23769;

    // 0x180cab59f: mov r9, rdi
    r9 = v23769;

    // 0x180cab5b8: mov rbx, r14
    rbx = v23758;

    // 0x180cab5bb: xor rbx, r8
    rbx = v23809;

    // 0x180cab5c2: mov rax, rbx
    rax = v23820;

    // 0x180cab5d5: mov rdx, rbx
    rdx = v23820;

    // 0x180cab5f6: mov rbx, r14
    rbx = v23758;

    // 0x180cab5f9: xor rbx, r8
    rbx = v23885;

    // 0x180cab600: mov rax, rbx
    rax = v23896;

    // 0x180cab60c: mov rdi, rbx
    rdi = v23896;

    // 0x180cab615: shr rdi, cl
    rdi = v23920;

    // 0x180cab639: mov rbx, r14
    rbx = v23758;

    // 0x180cab63c: xor rbx, r8
    rbx = v23963;

    // 0x180cab643: mov rax, rbx
    rax = v23974;

    // 0x180cab659: mov rdi, rbx
    rdi = v23974;

    // 0x180cab662: shr rdi, cl
    rdi = v24000;

    // 0x180cab69d: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v18659;

    // 0x180cab6a4: mov rdi, rbx
    rdi = v24084;

    // 0x180cab6a7: xor rdi, rdx
    rdi = v24082;

    // 0x180cab6ae: mov rax, rdi
    rax = v24095;

    // 0x180cab6ba: mov rsi, rdi
    rsi = v24095;

    // 0x180cab6d0: mov r9, rbx
    r9 = v24084;

    // 0x180cab6d3: xor r9, r8
    r9 = v24136;

    // 0x180cab6da: mov rax, r9
    rax = v24147;

    // 0x180cab6ea: mov rdx, r9
    rdx = v24147;

    // 0x180cab70a: mov r9, rbx
    r9 = v24084;

    // 0x180cab70d: xor r9, r8
    r9 = v24209;

    // 0x180cab714: mov rax, r9
    rax = v24220;

    // 0x180cab72a: mov rsi, r9
    rsi = v24220;

    // 0x180cab74a: mov rcx, rbx
    rcx = v24084;

    // 0x180cab74d: xor rcx, r8
    rcx = v24280;

    // 0x180cab754: mov rax, rcx
    rax = v24291;

    // 0x180cab757: mov rbx, rcx
    rbx = v24291;

    // 0x180cab770: mov rsi, rbx
    rsi = v24297;

    // 0x180cab7a9: mov rax, qword ptr [rbp - 0xd0]
    rax = v19327;

    // 0x180cab7b6: or r12, rax
    r12 = v24419;

    // 0x180cab7d1: or r12, rax
    r12 = v24454;

    // 0x180cab7d4: lea rax, [r12 + r13]
    rax = v23184;

    // 0x180cab7d8: or r12, r13
    r12 = v23184;

    // 0x180cab7db: mov rcx, rax
    rcx = v24468;

    // 0x180cab816: mov rsi, qword ptr [rbp - 0x150]
    rsi = v20972;

    // 0x180cab829: or rdx, rsi
    rdx = v24579;

    // 0x180cab839: mov rdx, qword ptr [rbp - 0x148]
    rdx = v21287;

    // 0x180cab846: or rdi, rdx
    rdi = v24619;

    // 0x180cab864: or rsi, rdx
    rsi = v24654;

    // 0x180cab88b: mov rcx, r12
    rcx = v24718;

    // 0x180cab88e: sub rcx, rdx
    rcx = v24720;

    // 0x180cab891: mov r11, rcx
    r11 = v24722;

    // 0x180cab894: mov r9, rcx
    r9 = v24722;

    // 0x180cab89b: or rcx, rax
    rcx = v24694;

    // 0x180cab8df: or rax, r10
    rax = v24840;

    // 0x180cab8f0: and rdi, r14
    rdi = v24668;

    // 0x180cab908: or rsi, r8
    rsi = v24906;

    // 0x180cab90b: add rsi, rax
    rsi = v24854;

    // 0x180cab911: mov r10, qword ptr [rbp - 0x290]
    r10 = v2673;

    // 0x180cab918: mov rax, qword ptr [rbp - 0x80]
    rax = v13866;

    // 0x180cab91f: mov rax, qword ptr [rbp - 0x58]
    rax = v15799;

    // 0x180cab927: mov rax, qword ptr [rbp - 0x60]
    rax = v15780;

    // 0x180cab92f: mov rax, qword ptr [rbp - 0x28]
    rax = v16452;

    // 0x180cab937: mov rax, qword ptr [rbp - 0x238]
    rax = v16580;

    // 0x180cab942: mov rax, qword ptr [rbp - 0x18]
    rax = v16872;

    // 0x180cab94d: mov rax, qword ptr [rbp - 0x88]
    rax = v16997;

    // 0x180cab95b: mov rax, qword ptr [rbp - 0x38]
    rax = v17167;

    // 0x180cab966: mov rax, qword ptr [rbp - 0x70]
    rax = v17235;

    // 0x180cab971: mov rax, qword ptr [rbp - 0x138]
    rax = v17571;

    // 0x180cab987: sub rsi, rax
    rsi = v24938;

    // 0x180cab995: or r9, rsi
    r9 = v25105;

    // 0x180cab9b0: mov rax, rcx
    rax = v24741;

    // 0x180cab9b6: add rdx, rdi
    rdx = v25128;

    // 0x180cab9bd: add rsi, rdx
    rsi = v25141;

    // 0x180cab9c0: mov r14, qword ptr [rbp - 0x298]
    r14 = v3544;

    // 0x180cab9c7: sub rax, r14
    rax = v25136;

    // 0x180cab9ca: mov rbx, qword ptr [rbp - 0x2a0]
    rbx = v3531;

    // 0x180cab9d1: sbb rsi, rbx
    rsi = v25153;

    // 0x180cab9d4: mov rdx, qword ptr [rbp - 0x108]
    rdx = v13889;

    // 0x180cab9e3: add r14, rax
    r14 = v25187;

    // 0x180cab9e9: mov r8, rax
    r8 = v25187;

    // 0x180cab9f5: sbb r13, rsi
    r13 = v25217;

    // 0x180cab9f8: mov r15, qword ptr [rbp - 0x30]
    r15 = v23079;

    // 0x180cab9fc: sub r15, rax
    r15 = v25227;

    // 0x180cab9ff: mov r12, qword ptr [rbp - 0x68]
    r12 = v23100;

    // 0x180caba03: sbb r12, rsi
    r12 = v25237;

    // 0x180caba06: mov rdi, r15
    rdi = v25229;

    // 0x180caba09: add rdi, rcx
    rdi = v24741;

    // 0x180caba0c: mov rsi, r12
    rsi = v25239;

    // 0x180caba12: mov rax, qword ptr [rbp - 0x160]
    rax = v17552;

    // 0x180caba20: mov rax, qword ptr [rbp - 0xa8]
    rax = v15524;

    // 0x180caba2f: add r14, rdi
    r14 = v25286;

    // 0x180caba4d: mov rax, rcx
    rax = v24741;

    // 0x180caba53: add rdx, r10
    rdx = v25308;

    // 0x180caba5a: add r9, rdx
    r9 = v25321;

    // 0x180caba5d: add rax, r15
    rax = v25229;

    // 0x180caba63: sub rax, rdi
    rax = v25341;

    // 0x180caba66: sbb r9, rsi
    r9 = v25349;

    // 0x180caba69: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15591;

    // 0x180caba75: add r14, rax
    r14 = v25379;

    // 0x180caba7b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v23058;

    // 0x180caba7f: mov r12, qword ptr [rbp - 0x290]
    r12 = v2673;

    // 0x180caba8e: sub r8, rdi
    r8 = v25209;

    // 0x180caba91: mov rcx, r13
    rcx = v25219;

    // 0x180caba94: sbb rcx, rsi
    rcx = v25422;

    // 0x180caba97: sub r8, rax
    r8 = v25414;

    // 0x180caba9a: sbb rcx, r9
    rcx = v25424;

    // 0x180caba9d: mov rax, qword ptr [rbp - 0x78]
    rax = v15722;

    // 0x180cabaa9: add r8, r14
    r8 = v25383;

    // 0x180cababf: mov r8, qword ptr [rbp - 0x110]
    r8 = v13405;

    // 0x180cabac6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v16942;

    // 0x180cabacd: or rdx, r8
    rdx = v25496;

    // 0x180cabada: mov rcx, qword ptr [rbp - 0x330]
    rcx = v3557;

    // 0x180cabae9: add rax, rcx
    rax = v25509;

    // 0x180cabb05: mov rsi, qword ptr [rbp - 0x118]
    rsi = v12716;

    // 0x180cabb1a: sub rax, rcx
    rax = v25554;

    // 0x180cabb1d: mov r10, qword ptr [rbp - 0x20]
    r10 = v11294;

    // 0x180cabb25: add rax, rcx
    rax = v25550;

    // 0x180cabb28: mov rdx, qword ptr [rbp - 0x228]
    rdx = v12877;

    // 0x180cabb2f: sub rdx, rax
    rdx = v25578;

    // 0x180cabb4a: mov rdx, qword ptr [rbp - 0x210]
    rdx = v13742;

    // 0x180cabb51: sub rdx, rax
    rdx = v25610;

    // 0x180cabb54: sub rdx, rcx
    rdx = v25612;

    // 0x180cabb57: mov rdi, rdx
    rdi = v25620;

    // 0x180cabb64: add rdx, rdi
    rdx = t90;

    // 0x180cabb67: add rax, qword ptr [rbp - 0x2a8]
    rax = v3375;

    // 0x180cabb6e: add rax, rcx
    rax = v25640;

    // 0x180cabb7e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v13709;

    // 0x180cabb89: add rcx, rdx
    rcx = v25658;

    // 0x180cabb94: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3244;

    // 0x180cabba5: imul rdi, rax
    rdi = v25693;

    // 0x180cabbba: sub rdi, rax
    rdi = v25695;

    // 0x180cabbce: sub rdi, rcx
    rdi = v25713;

    // 0x180cabbe6: sub rdi, rdx
    rdi = v25735;

    // 0x180cabbfa: sub rdi, rsi
    rdi = v25757;

    // 0x180cabbfd: mov r8, rdi
    r8 = v25779;

    // 0x180cabc11: add rax, qword ptr [rbp - 0x338]
    rax = v3354;

    // 0x180cabc18: add rax, rcx
    rax = v25803;

    // 0x180cabc1b: add rax, rdx
    rax = v25811;

    // 0x180cabc1e: add rax, rsi
    rax = v25819;

    // 0x180cabc21: add rax, rdi
    rax = v25827;

    // 0x180cabc3c: pop rbp
    rbp = v2057;

    // 0x18144053d: mov rbp, rsp
    rbp = v25874;

    // 0x181440540: sub rsp, 0x400
    rsp = 0x7fff001fea30;

    // 0x18144054e: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x181440556: mov rax, qword ptr [r12 + 0x170]
    rax = v25399;

    // 0x18144055e: mov r11, qword ptr [r12 + 0x198]
    r11 = v25672;

    // 0x18144057d: mov r8, rax
    r8 = v25909;

    // 0x181440580: mov r14, rax
    r14 = v25909;

    // 0x181440583: xor r8, rsi
    r8 = v25922;

    // 0x181440594: mov rax, r8
    rax = v25935;

    // 0x1814405a4: mov rdi, r8
    rdi = v25935;

    // 0x1814405ba: xor rdi, r8
    rdi = v25935;

    // 0x1814405cb: mov r9, r14
    r9 = v25926;

    // 0x1814405ce: xor r9, r8
    r9 = v26012;

    // 0x1814405d5: mov rax, r9
    rax = v26023;

    // 0x1814405eb: mov rdx, r9
    rdx = v26023;

    // 0x181440624: mov r9, r14
    r9 = v25926;

    // 0x181440627: mov r15, r14
    r15 = v25926;

    // 0x18144062e: xor r9, rdi
    r9 = v26113;

    // 0x181440635: mov rax, r9
    rax = v26137;

    // 0x181440648: mov r10, r9
    r10 = v26137;

    // 0x181440654: xor r10, r9
    r10 = v26137;

    // 0x181440691: mov r9, r15
    r9 = v26117;

    // 0x181440694: xor r9, r8
    r9 = v26250;

    // 0x18144069b: mov rax, r9
    rax = v26261;

    // 0x1814406a4: mov r10, r9
    r10 = v26261;

    // 0x1814406b0: xor r10, r9
    r10 = v26261;

    // 0x181440737: sub rsi, rax
    rsi = v26462;

    // 0x18144073d: add r12, rax
    r12 = v26478;

    // 0x181440740: imul rsi, rdx
    rsi = v26470;

    // 0x18144077a: mov r15, qword ptr [rbp - 0x320]
    r15 = v25401;

    // 0x181440781: mov rax, qword ptr [r15 + 8]
    rax = v2059;

    // 0x18144078f: mov r8, rax
    r8 = v26579;

    // 0x181440792: mov rsi, rax
    rsi = v26579;

    // 0x181440795: xor r8, rdi
    r8 = t91;

    // 0x181440798: imul r8, rdi
    r8 = t92;

    // 0x18144079f: mov r14, r11
    r14 = v25911;

    // 0x1814407af: mov rax, r8
    rax = v26594;

    // 0x1814407b4: shr rax, cl
    rax = t93;

    // 0x1814407b7: mov r11, r8
    r11 = v26594;

    // 0x1814407ba: shr r11, 0x20
    r11 = t94;

    // 0x1814407be: mov ecx, eax
    rcx = t95;

    // 0x1814407c0: shr r11, cl
    r11 = t96;

    // 0x1814407cd: mov r10, rsi
    r10 = v26585;

    // 0x1814407d0: xor r10, r9
    r10 = t97;

    // 0x1814407d3: imul r10, r9
    r10 = t98;

    // 0x1814407d7: mov rax, r10
    rax = v26669;

    // 0x1814407dc: shr rax, cl
    rax = t99;

    // 0x1814407df: xor r11, r8
    r11 = t100;

    // 0x1814407e2: imul r11, rdi
    r11 = t101;

    // 0x1814407e6: mov r8, r10
    r8 = v26669;

    // 0x1814407e9: shr r8, 0x20
    r8 = t102;

    // 0x1814407ed: mov ecx, eax
    rcx = t103;

    // 0x1814407ef: shr r8, cl
    r8 = t104;

    // 0x1814407f2: xor r8, r10
    r8 = t105;

    // 0x1814407f5: imul r8, r9
    r8 = t106;

    // 0x1814407f9: xor r8, r11
    r8 = t107;

    // 0x181440809: xor rax, r8
    rax = t108;

    // 0x181440813: setne r12b
    r12 = t109;

    // 0x181440821: mov r9, rsi
    r9 = v26585;

    // 0x18144082b: xor r9, r8
    r9 = t110;

    // 0x18144082e: imul r9, r8
    r9 = t111;

    // 0x181440832: mov rax, r9
    rax = v26783;

    // 0x18144083d: shr rax, cl
    rax = t112;

    // 0x181440840: mov r10, r9
    r10 = v26783;

    // 0x181440843: shr r10, 0x20
    r10 = t113;

    // 0x181440847: mov ecx, eax
    rcx = t114;

    // 0x181440849: shr r10, cl
    r10 = t115;

    // 0x18144084c: xor r10, r9
    r10 = t116;

    // 0x18144084f: imul r10, r8
    r10 = t117;

    // 0x181440853: xor r10, r11
    r10 = t118;

    // 0x181440856: mov rbx, r11
    rbx = v26691;

    // 0x18144086d: xor rax, r10
    rax = t119;

    // 0x181440877: setne r8b
    r8 = t120;

    // 0x181440885: mov r10, rsi
    r10 = v26585;

    // 0x181440888: xor r10, r9
    r10 = t121;

    // 0x18144088b: imul r10, r9
    r10 = t122;

    // 0x18144088f: mov rax, r10
    rax = v26892;

    // 0x181440894: shr rax, cl
    rax = t123;

    // 0x181440897: mov r11, r10
    r11 = v26892;

    // 0x18144089a: shr r11, 0x20
    r11 = t124;

    // 0x18144089e: mov ecx, eax
    rcx = t125;

    // 0x1814408a0: shr r11, cl
    r11 = t126;

    // 0x1814408a3: xor r11, r10
    r11 = t127;

    // 0x1814408a6: imul r11, r9
    r11 = t128;

    // 0x1814408aa: xor r11, rbx
    r11 = t129;

    // 0x1814408bf: sete cl
    rcx = t130;

    // 0x1814408c9: setne r9b
    r9 = t131;

    // 0x1814408cd: mov rsi, qword ptr [r15 + 0xb8]
    rsi = v2054;

    // 0x1814408de: mov r11, rsi
    r11 = v26983;

    // 0x1814408e1: xor r11, r10
    r11 = t132;

    // 0x1814408e4: imul r11, r10
    r11 = t133;

    // 0x1814408f1: mov rax, r11
    rax = v26996;

    // 0x1814408f6: shr rax, cl
    rax = t134;

    // 0x1814408f9: mov rdx, r11
    rdx = v26996;

    // 0x1814408fc: shr rdx, 0x20
    rdx = t135;

    // 0x181440900: mov ecx, eax
    rcx = t136;

    // 0x181440902: shr rdx, cl
    rdx = t137;

    // 0x18144090f: mov r15, rsi
    r15 = v26983;

    // 0x181440912: xor r15, rdi
    r15 = t138;

    // 0x181440915: imul r15, rdi
    r15 = t139;

    // 0x181440919: mov rax, r15
    rax = v27058;

    // 0x18144091e: shr rax, cl
    rax = t140;

    // 0x181440921: mov r14, r15
    r14 = v27058;

    // 0x181440924: shr r14, 0x20
    r14 = t141;

    // 0x181440928: mov ecx, eax
    rcx = t142;

    // 0x18144092a: shr r14, cl
    r14 = t143;

    // 0x18144092d: xor rdx, r11
    rdx = t144;

    // 0x181440930: imul rdx, r10
    rdx = t145;

    // 0x181440934: xor r14, r15
    r14 = t146;

    // 0x181440948: mov r11, rsi
    r11 = v26983;

    // 0x18144094b: xor r11, r10
    r11 = t147;

    // 0x18144094e: imul r11, r10
    r11 = t148;

    // 0x181440952: mov rax, r11
    rax = v27132;

    // 0x181440960: shr rax, cl
    rax = t149;

    // 0x181440963: imul r14, rdi
    r14 = t150;

    // 0x181440967: xor r14, rdx
    r14 = t151;

    // 0x18144096a: mov rbx, r11
    rbx = v27132;

    // 0x18144096d: shr rbx, 0x20
    rbx = t152;

    // 0x181440971: mov ecx, eax
    rcx = t153;

    // 0x181440973: shr rbx, cl
    rbx = t154;

    // 0x181440980: xor rax, r14
    rax = t155;

    // 0x181440983: xor rbx, r11
    rbx = t156;

    // 0x181440986: imul rbx, r10
    rbx = t157;

    // 0x18144098a: xor rbx, rdx
    rbx = t158;

    // 0x18144099e: xor rcx, rbx
    rcx = t159;

    // 0x1814409a1: mov r13, qword ptr [rbp - 0x328]
    r13 = v26564;

    // 0x1814409ab: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v25911;

    // 0x1814409b5: or rcx, rax
    rcx = t160;

    // 0x1814409b8: sete r10b
    r10 = t161;

    // 0x1814409c6: xor rsi, r11
    rsi = t162;

    // 0x1814409c9: imul rsi, r11
    rsi = t163;

    // 0x1814409cd: mov rax, rsi
    rax = v27261;

    // 0x1814409d3: shr rax, cl
    rax = t164;

    // 0x1814409d6: mov r15, rsi
    r15 = v27261;

    // 0x1814409d9: shr r15, 0x20
    r15 = t165;

    // 0x1814409dd: mov ecx, eax
    rcx = t166;

    // 0x1814409df: shr r15, cl
    r15 = t167;

    // 0x1814409e2: xor r15, rsi
    r15 = t168;

    // 0x1814409e5: imul r15, r11
    r15 = t169;

    // 0x1814409e9: and r10b, r13b
    r10 = t170;

    // 0x1814409ec: xor r15, rdx
    r15 = t171;

    // 0x181440a01: sete cl
    rcx = t172;

    // 0x181440a04: movzx eax, r10b
    rax = t173;

    // 0x181440a08: and ecx, eax
    rcx = t174;

    // 0x181440a11: or r12, qword ptr [rbp - 0x38]
    r12 = v26759;

    // 0x181440a15: or r9, r12
    r9 = t175;

    // 0x181440a18: or r8, r9
    r8 = t176;

    // 0x181440a25: or rcx, rax
    rcx = t177;

    // 0x181440a2f: or r8, rcx
    r8 = t178;

    // 0x181440a3c: imul rax, r8
    rax = t179;

    // 0x181440a4a: add rsi, rax
    rsi = t180;

    // 0x181440a57: imul rax, r8
    rax = t181;

    // 0x181440a65: add rcx, rax
    rcx = t182;

    // 0x181440a68: mov rdx, qword ptr [rbp - 0x320]
    rdx = v25401;

    // 0x181440a97: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v26346;

    // 0x181440aa2: add rax, qword ptr [rdx + 0x50]
    rax = v2234;

    // 0x181440ab4: mov rax, qword ptr [rdx]
    rax = v24956;

    // 0x181440abe: mov rax, qword ptr [rdx + 0x38]
    rax = v24995;

    // 0x181440aee: mov rax, qword ptr [rdx + 0x78]
    rax = v25008;

    // 0x181440af9: mov rax, qword ptr [rdx + 0x80]
    rax = v25021;

    // 0x181440b07: mov r9, qword ptr [rdx + 0xa0]
    r9 = v25034;

    // 0x181440b15: mov rax, qword ptr [rdx + 0xc8]
    rax = v25047;

    // 0x181440b23: mov rax, qword ptr [rdx + 0xf0]
    rax = v2247;

    // 0x181440b31: mov rax, qword ptr [rdx + 0x120]
    rax = v25060;

    // 0x181440b3f: mov rax, qword ptr [rdx + 0x188]
    rax = v25466;

    // 0x181440b4d: mov rax, qword ptr [rdx + 0x180]
    rax = v25458;

    // 0x181440b65: mov rcx, qword ptr [rbp - 0x18]
    rcx = v26498;

    // 0x181440b77: mov r15, rdi
    r15 = v27234;

    // 0x181440b8a: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v25982;

    // 0x181440b99: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v26443;

    // 0x181440ba3: sub rcx, rdx
    rcx = v27734;

    // 0x181440ba6: mov r8, qword ptr [rbp - 0x58]
    r8 = v25907;

    // 0x181440bad: add rax, rdx
    rax = v27752;

    // 0x181440bb0: mov r11, qword ptr [rbp - 0xc8]
    r11 = v26417;

    // 0x181440bb7: imul rcx, r11
    rcx = v27742;

    // 0x181440bed: mov rdi, rdx
    rdi = v27804;

    // 0x181440c1c: sub rax, rdx
    rax = v27863;

    // 0x181440c22: add rcx, rdx
    rcx = v27879;

    // 0x181440c25: imul rax, r11
    rax = v27871;

    // 0x181440c79: sub rdx, rsi
    rdx = v27964;

    // 0x181440c7f: add rcx, rsi
    rcx = v27980;

    // 0x181440c82: imul rdx, r11
    rdx = v27972;

    // 0x181440cbc: sub rdx, rsi
    rdx = v28046;

    // 0x181440cc2: add rcx, rsi
    rcx = v28062;

    // 0x181440cc5: imul rdx, r11
    rdx = v28054;

    // 0x181440cff: sub rdx, rsi
    rdx = v28136;

    // 0x181440d05: mov rbx, r8
    rbx = v27750;

    // 0x181440d08: add rcx, rsi
    rcx = v28152;

    // 0x181440d0b: imul rdx, r11
    rdx = v28144;

    // 0x181440d37: mov r8, qword ptr [rbp - 0x48]
    r8 = v25926;

    // 0x181440d52: mov rdi, rsi
    rdi = v28229;

    // 0x181440d6a: add rdx, rbp
    rdx = v25886;

    // 0x181440d74: add rax, r9
    rax = t183;

    // 0x181440d77: sub rdx, rax
    rdx = t184;

    // 0x181440d84: add rsi, rdx
    rsi = t185;

    // 0x181440d87: add rax, rcx
    rax = v28266;

    // 0x181440d8a: mov rcx, qword ptr [rbp - 0x398]
    rcx = v26387;

    // 0x181440d97: imul rsi, rcx
    rsi = v28284;

    // 0x181440d9b: mov rdi, rcx
    rdi = v28309;

    // 0x181440da5: add rax, rsi
    rax = t186;

    // 0x181440dd2: add rax, r12
    rax = v27732;

    // 0x181440dd8: mov r9, rcx
    r9 = v28342;

    // 0x181440def: mov rsi, rcx
    rsi = v28386;

    // 0x181440e06: mov rcx, rax
    rcx = v28411;

    // 0x181440e0d: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x181440e27: imul rsi, rdi
    rsi = v28394;

    // 0x181440e49: add rsi, rdx
    rsi = v28487;

    // 0x181440e81: mov r8, r14
    r8 = v27574;

    // 0x181440eca: mov rcx, r8
    rcx = v28583;

    // 0x181440f5d: mov r9, qword ptr [rbp - 0xf8]
    r9 = v28667;

    // 0x181440f74: mov r15, qword ptr [rbp - 0xd8]
    r15 = v25911;

    // 0x181440f91: mov rdi, qword ptr [rbp - 0x38]
    rdi = v28532;

    // 0x181440fd6: mov rax, qword ptr [rbp - 0x18]
    rax = v28411;

    // 0x181441079: mov r9, rsi
    r9 = v29361;

    // 0x18144107c: xor r9, r8
    r9 = v29368;

    // 0x18144108e: mov rax, r9
    rax = v29379;

    // 0x181441097: mov rdi, r9
    rdi = v29379;

    // 0x1814410ad: mov r11, rsi
    r11 = v29361;

    // 0x1814410b0: xor r11, r10
    r11 = v29429;

    // 0x1814410b7: mov rax, r11
    rax = v29440;

    // 0x1814410c3: mov r9, r11
    r9 = v29440;

    // 0x1814410e4: mov r11, rsi
    r11 = v29361;

    // 0x1814410e7: xor r11, r10
    r11 = v29495;

    // 0x1814410ee: mov rax, r11
    rax = v29506;

    // 0x1814410fe: mov rbx, r11
    rbx = v29506;

    // 0x18144112b: xor rsi, r10
    rsi = v29577;

    // 0x181441132: mov rax, rsi
    rax = v29586;

    // 0x181441148: mov r11, rsi
    r11 = v29586;

    // 0x181441174: mov r8, qword ptr [rbp - 0x40]
    r8 = v28583;

    // 0x18144117b: mov rdi, r13
    rdi = v28396;

    // 0x1814411cb: mov r14, qword ptr [rbp - 0x98]
    r14 = v28949;

    // 0x181441200: mov rdx, qword ptr [rbp - 0x38]
    rdx = v28532;

    // 0x181441210: mov rsi, r13
    rsi = v28396;

    // 0x1814412a3: mov rax, qword ptr [rbp - 0x38]
    rax = v28532;

    // 0x1814412b1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v28396;

    // 0x181441311: mov rsi, rax
    rsi = v30344;

    // 0x18144131b: mov rax, rcx
    rax = v30195;

    // 0x181441322: mov r10, qword ptr [rbp - 0x40]
    r10 = v28583;

    // 0x181441326: mov rcx, r10
    rcx = v30373;

    // 0x18144133d: mov rax, qword ptr [rbp - 0x38]
    rax = v28532;

    // 0x18144138c: mov rbx, qword ptr [rbp - 0x108]
    rbx = v30064;

    // 0x181441428: mov rdi, rdx
    rdi = v30773;

    // 0x18144142b: xor rdi, rax
    rdi = v30780;

    // 0x181441432: mov rax, rdi
    rax = v30791;

    // 0x18144143e: mov r14, rdi
    r14 = v30791;

    // 0x181441454: mov r9, rdx
    r9 = v30773;

    // 0x181441457: xor r9, rax
    r9 = v30826;

    // 0x18144145e: mov rax, r9
    rax = v30837;

    // 0x181441466: mov r15, r9
    r15 = v30837;

    // 0x18144147c: mov r13, rdx
    r13 = v30773;

    // 0x18144147f: xor r13, rax
    r13 = v30870;

    // 0x181441486: mov rax, r13
    rax = v30881;

    // 0x18144148e: mov r12, r13
    r12 = v30881;

    // 0x1814414a4: xor rdx, rbx
    rdx = v30914;

    // 0x1814414ab: mov rax, rdx
    rax = v30923;

    // 0x1814414bb: mov r8, r10
    r8 = v30373;

    // 0x1814414d9: mov r10, rdx
    r10 = v30923;

    // 0x1814414f6: xor r15, r9
    r15 = v30837;

    // 0x18144153b: xor r10, rdx
    r10 = v30923;

    // 0x18144157e: mov rdi, qword ptr [rbp - 0x158]
    rdi = v28884;

    // 0x1814415d2: mov rax, qword ptr [rbp - 0x218]
    rax = v30129;

    // 0x1814415e4: mov r15, rax
    r15 = v31305;

    // 0x181441617: mov r9, qword ptr [rbp - 0xf8]
    r9 = v28667;

    // 0x18144165a: mov rax, qword ptr [rbp - 0x160]
    rax = v30323;

    // 0x181441675: mov rcx, qword ptr [rbp - 0x30]
    rcx = v29810;

    // 0x1814416b9: mov r13, r14
    r13 = v31643;

    // 0x1814416bc: xor r13, rax
    r13 = v31650;

    // 0x1814416c3: mov rax, r13
    rax = v31661;

    // 0x1814416ce: mov r10, r13
    r10 = v31661;

    // 0x1814416e4: mov r15, r14
    r15 = v31643;

    // 0x1814416e7: xor r15, rax
    r15 = v31696;

    // 0x1814416ee: mov rax, r15
    rax = v31707;

    // 0x1814416f6: mov r12, r15
    r12 = v31707;

    // 0x18144170c: mov r9, r14
    r9 = v31643;

    // 0x18144170f: xor r9, rax
    r9 = v31740;

    // 0x181441716: mov rax, r9
    rax = v31751;

    // 0x18144171e: mov rbx, r9
    rbx = v31751;

    // 0x181441734: xor r14, rdi
    r14 = v31784;

    // 0x18144173b: mov rax, r14
    rax = v31793;

    // 0x181441743: mov r8, r14
    r8 = v31793;

    // 0x18144175e: mov rax, qword ptr [rbp - 0xd8]
    rax = v25911;

    // 0x18144179f: xor r10, r13
    r10 = v31661;

    // 0x1814417b0: xor r12, r15
    r12 = v31707;

    // 0x1814417f5: xor r8, r14
    r8 = v31793;

    // 0x181441842: mov r8, qword ptr [rbp - 0x10]
    r8 = v28396;

    // 0x181441846: mov r9, r8
    r9 = v32161;

    // 0x18144184d: mov r14, qword ptr [rbp - 0x40]
    r14 = v28583;

    // 0x181441851: mov rcx, r14
    rcx = v32172;

    // 0x18144186c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v28532;

    // 0x181441870: mov rcx, rdi
    rcx = v32213;

    // 0x18144188f: mov rdx, rdi
    rdx = v32213;

    // 0x18144189d: mov rdx, r8
    rdx = v32161;

    // 0x1814418ab: mov r8, r14
    r8 = v32172;

    // 0x1814418ae: mov rax, r14
    rax = v32172;

    // 0x1814418f4: mov r13, rcx
    r13 = v32399;

    // 0x1814418fe: mov rsi, rax
    rsi = v32302;

    // 0x181441905: mov rcx, rdi
    rcx = v32213;

    // 0x181441913: mov rax, qword ptr [rbp - 0x10]
    rax = v28396;

    // 0x181441917: mov r10, rax
    r10 = v32448;

    // 0x181441957: mov rbx, rdx
    rbx = v32560;

    // 0x181441980: mov r14, r11
    r14 = v32625;

    // 0x18144198a: mov rdx, rax
    rdx = v32448;

    // 0x181441991: mov rbx, qword ptr [rbp - 0x40]
    rbx = v28583;

    // 0x181441a9c: mov r9, rdx
    r9 = v33059;

    // 0x181441a9f: xor r9, rax
    r9 = v33066;

    // 0x181441aa6: mov rax, r9
    rax = v33077;

    // 0x181441ab3: mov rdi, r9
    rdi = v33077;

    // 0x181441ac9: mov r11, rdx
    r11 = v33059;

    // 0x181441acc: xor r11, rax
    r11 = v33112;

    // 0x181441ad3: mov rax, r11
    rax = v33123;

    // 0x181441adc: mov r14, r11
    r14 = v33123;

    // 0x181441af2: mov r12, rdx
    r12 = v33059;

    // 0x181441af5: xor r12, r15
    r12 = v33156;

    // 0x181441afc: mov rax, r12
    rax = v33167;

    // 0x181441b05: mov r13, r12
    r13 = v33167;

    // 0x181441b1b: xor rdx, r10
    rdx = v33200;

    // 0x181441b22: mov rax, rdx
    rax = v33209;

    // 0x181441b39: mov r8, qword ptr [rbp - 0x100]
    r8 = v30954;

    // 0x181441b50: mov rsi, rdx
    rsi = v33209;

    // 0x181441b5c: xor rdi, r9
    rdi = v33077;

    // 0x181441b6d: xor r14, r11
    r14 = v33123;

    // 0x181441b8e: xor r13, r12
    r13 = v33167;

    // 0x181441bf4: mov rax, qword ptr [rbp - 0x30]
    rax = v29810;

    // 0x181441bf8: mov rdi, qword ptr [rbp - 0x210]
    rdi = v32625;

    // 0x181441c0e: mov r10, qword ptr [rbp - 0x10]
    r10 = v28396;

    // 0x181441c12: mov r11, r10
    r11 = v33526;

    // 0x181441c19: mov r9, qword ptr [rbp - 0x40]
    r9 = v28583;

    // 0x181441c1d: mov r8, r9
    r8 = v33537;

    // 0x181441c5b: mov r12, qword ptr [rbp - 0x38]
    r12 = v28532;

    // 0x181441c5f: mov rax, r12
    rax = v33629;

    // 0x181441c76: mov rdi, r9
    rdi = v33537;

    // 0x181441c7d: mov rax, r12
    rax = v33629;

    // 0x181441c8b: mov rax, r10
    rax = v33526;

    // 0x181441c8e: mov rsi, r10
    rsi = v33526;

    // 0x181441cb6: mov rcx, r14
    rcx = v33716;

    // 0x181441ccb: mov r13, rcx
    r13 = v33791;

    // 0x181441cdf: mov rcx, r12
    rcx = v33629;

    // 0x181441ced: mov r11, rsi
    r11 = v33698;

    // 0x181441cf0: mov r12, rsi
    r12 = v33698;

    // 0x181441cf7: mov rsi, qword ptr [rbp - 0x40]
    rsi = v28583;

    // 0x181441cfb: mov r15, rsi
    r15 = v33860;

    // 0x181441d20: mov r10, rdi
    r10 = v33914;

    // 0x181441d6b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v28532;

    // 0x181441d6f: mov r13, rdi
    r13 = v34057;

    // 0x181441d82: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v27561;

    // 0x181441e7d: mov r9, r12
    r9 = v34445;

    // 0x181441e80: xor r9, rax
    r9 = v34452;

    // 0x181441e87: mov rax, r9
    rax = v34463;

    // 0x181441e92: mov r8, r9
    r8 = v34463;

    // 0x181441ea8: mov rdi, r12
    rdi = v34445;

    // 0x181441eab: xor rdi, rax
    rdi = v34498;

    // 0x181441eb2: mov rax, rdi
    rax = v34509;

    // 0x181441eba: mov r11, rdi
    r11 = v34509;

    // 0x181441ed0: mov r14, r12
    r14 = v34445;

    // 0x181441ed3: xor r14, rax
    r14 = v34542;

    // 0x181441eda: mov rax, r14
    rax = v34553;

    // 0x181441ee2: mov r15, r14
    r15 = v34553;

    // 0x181441ef8: xor r12, r10
    r12 = v34586;

    // 0x181441eff: mov rax, r12
    rax = v34595;

    // 0x181441f10: mov rsi, r12
    rsi = v34595;

    // 0x181441f1c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v28396;

    // 0x181441f20: mov rax, qword ptr [rbp - 0x38]
    rax = v28532;

    // 0x181441f29: mov rcx, qword ptr [rbp - 0x40]
    rcx = v28583;

    // 0x181441f2d: mov rax, qword ptr [rbp - 0xb0]
    rax = v27561;

    // 0x181441f4c: mov r13, rcx
    r13 = v34672;

    // 0x181441f83: xor r15, r14
    r15 = v34553;

    // 0x181441fc8: mov rax, r13
    rax = v34716;

    // 0x181441fd1: mov rdx, rax
    rdx = v34848;

    // 0x181441ff6: mov rsi, qword ptr [rbp - 0x240]
    rsi = v34025;

    // 0x18144202f: mov r9, r8
    r9 = v34979;

    // 0x181442032: xor r9, rax
    r9 = v34986;

    // 0x181442039: mov rax, r9
    rax = v34997;

    // 0x181442044: mov rsi, r9
    rsi = v34997;

    // 0x18144205a: mov r11, r8
    r11 = v34979;

    // 0x18144205d: xor r11, rax
    r11 = v35032;

    // 0x181442064: mov rax, r11
    rax = v35043;

    // 0x18144206c: mov r10, r11
    r10 = v35043;

    // 0x181442082: mov rdi, r8
    rdi = v34979;

    // 0x181442085: xor rdi, r14
    rdi = v35076;

    // 0x18144208c: mov rax, rdi
    rax = v35087;

    // 0x181442094: mov r12, rdi
    r12 = v35087;

    // 0x18144209d: shr r12, cl
    r12 = v35104;

    // 0x1814420aa: xor r8, rbx
    r8 = v35120;

    // 0x1814420b1: mov rax, r8
    rax = v35129;

    // 0x1814420b9: mov rdx, r8
    rdx = v35129;

    // 0x1814420d6: xor r10, r11
    r10 = v35043;

    // 0x181442133: mov rax, qword ptr [rbp - 0xc0]
    rax = v33990;

    // 0x181442141: mov rsi, rax
    rsi = v35292;

    // 0x181442165: mov rsi, qword ptr [rbp - 0x250]
    rsi = v32399;

    // 0x181442193: mov r8, qword ptr [rbp - 0x208]
    r8 = v32560;

    // 0x1814421c4: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v33791;

    // 0x18144221c: mov rax, qword ptr [rbp - 0x100]
    rax = v30954;

    // 0x18144222e: mov r8, qword ptr [rbp - 0xd8]
    r8 = v25911;

    // 0x18144229d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v28532;

    // 0x1814422a3: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v27561;

    // 0x1814422c2: mov rax, rsi
    rax = v35839;

    // 0x181442311: mov r15, qword ptr [rbp - 0xd0]
    r15 = v28723;

    // 0x1814423f8: mov r15, rsi
    r15 = v36333;

    // 0x1814423fb: xor r15, rax
    r15 = v36340;

    // 0x181442402: mov rax, r15
    rax = v36351;

    // 0x18144240f: mov rdi, r15
    rdi = v36351;

    // 0x181442425: mov r11, rsi
    r11 = v36333;

    // 0x181442428: xor r11, rax
    r11 = v36386;

    // 0x18144242f: mov rax, r11
    rax = v36397;

    // 0x181442438: mov r12, r11
    r12 = v36397;

    // 0x181442441: shr r12, cl
    r12 = v36414;

    // 0x18144244e: mov r14, rsi
    r14 = v36333;

    // 0x181442451: xor r14, rax
    r14 = v36430;

    // 0x181442458: mov rax, r14
    rax = v36441;

    // 0x181442461: mov rdx, r14
    rdx = v36441;

    // 0x181442477: xor rsi, r9
    rsi = v36474;

    // 0x18144247e: mov rax, rsi
    rax = v36483;

    // 0x181442498: mov r13, qword ptr [rbp - 0xb0]
    r13 = v27561;

    // 0x1814424ba: mov rbx, rsi
    rbx = v36483;

    // 0x1814424f8: xor rdx, r14
    rdx = v36441;

    // 0x181442568: mov rdi, r13
    rdi = v36541;

    // 0x181442570: mov rcx, qword ptr [rbp - 0x120]
    rcx = v29982;

    // 0x1814425be: mov r14, r13
    r14 = v36541;

    // 0x1814425ca: mov r15, qword ptr [rbp - 0x130]
    r15 = v29922;

    // 0x1814425ec: mov r8, r11
    r8 = v36919;

    // 0x181442605: mov r12, r8
    r12 = v36994;

    // 0x181442621: mov rax, r14
    rax = v36899;

    // 0x181442628: mov r14, qword ptr [rbp - 0x220]
    r14 = v30177;

    // 0x18144268f: mov r11, qword ptr [rbp - 0x188]
    r11 = v30416;

    // 0x1814426ce: mov rsi, r14
    rsi = v37043;

    // 0x18144278f: mov r8, r9
    r8 = v37594;

    // 0x181442792: xor r8, rax
    r8 = v37601;

    // 0x181442799: mov rax, r8
    rax = v37612;

    // 0x1814427a5: mov r10, r8
    r10 = v37612;

    // 0x1814427bb: mov rbx, r9
    rbx = v37594;

    // 0x1814427be: xor rbx, rax
    rbx = v37647;

    // 0x1814427c5: mov rax, rbx
    rax = v37658;

    // 0x1814427cd: mov r11, rbx
    r11 = v37658;

    // 0x1814427e3: mov r15, r9
    r15 = v37594;

    // 0x1814427e6: xor r15, rax
    r15 = v37691;

    // 0x1814427ed: mov rax, r15
    rax = v37702;

    // 0x1814427f5: mov r13, r15
    r13 = v37702;

    // 0x18144280b: xor r9, r14
    r9 = v37735;

    // 0x181442812: mov rax, r9
    rax = v37744;

    // 0x18144281d: mov rsi, r9
    rsi = v37744;

    // 0x181442831: mov rdi, qword ptr [rbp - 0x38]
    rdi = v28532;

    // 0x181442835: mov r12, qword ptr [rbp - 0xb0]
    r12 = v27561;

    // 0x181442861: xor r11, rbx
    r11 = v37658;

    // 0x181442882: xor r13, r15
    r13 = v37702;

    // 0x1814428fe: mov rsi, qword ptr [rbp - 0x168]
    rsi = v37197;

    // 0x181442910: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v28547;

    // 0x18144299c: mov r8, r14
    r8 = v38111;

    // 0x1814429df: mov r8, rdi
    r8 = v38379;

    // 0x181442a1c: mov rax, qword ptr [rbp - 0x30]
    rax = v29810;

    // 0x181442a61: mov r12, r8
    r12 = v38535;

    // 0x181442a64: xor r12, rsi
    r12 = v38542;

    // 0x181442a6b: mov rax, r12
    rax = v38553;

    // 0x181442a77: mov r11, r12
    r11 = v38553;

    // 0x181442a8d: mov r14, r8
    r14 = v38535;

    // 0x181442a90: xor r14, rax
    r14 = v38588;

    // 0x181442a97: mov rax, r14
    rax = v38599;

    // 0x181442a9f: mov r15, r14
    r15 = v38599;

    // 0x181442ab5: mov r9, r8
    r9 = v38535;

    // 0x181442ab8: xor r9, rax
    r9 = v38632;

    // 0x181442abf: mov rax, r9
    rax = v38643;

    // 0x181442ac7: mov r13, r9
    r13 = v38643;

    // 0x181442add: xor r8, r10
    r8 = v38676;

    // 0x181442ae4: mov rax, r8
    rax = v38685;

    // 0x181442aec: mov rdi, r8
    rdi = v38685;

    // 0x181442b20: xor r13, r9
    r13 = v38643;

    // 0x181442b6d: mov rax, qword ptr [rbp - 0x130]
    rax = v37162;

    // 0x181442b7b: mov r8, rax
    r8 = v38850;

    // 0x181442ba8: mov r9, qword ptr [rbp - 0x188]
    r9 = v38205;

    // 0x181442bdb: mov r8, qword ptr [rbp - 0x118]
    r8 = v38315;

    // 0x181442c04: mov r10, qword ptr [rbp - 0x220]
    r10 = v38344;

    // 0x181442c11: mov r14, qword ptr [rbp - 0x248]
    r14 = v36994;

    // 0x181442c74: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v25911;

    // 0x181442d5a: mov rax, qword ptr [rbp - 0x178]
    rax = v35871;

    // 0x181442d6c: mov rcx, qword ptr [rbp - 0x260]
    rcx = v27548;

    // 0x181442d75: mov rsi, rax
    rsi = v39607;

    // 0x181442d85: mov rsi, rcx
    rsi = v39605;

    // 0x181442d93: mov r15, qword ptr [rbp - 0xb0]
    r15 = v27561;

    // 0x181442d9a: mov rdx, r15
    rdx = v39656;

    // 0x181442da1: mov r9, qword ptr [rbp - 0xb8]
    r9 = v32217;

    // 0x181442db4: mov rcx, rax
    rcx = v39680;

    // 0x181442ded: mov rdx, r15
    rdx = v39656;

    // 0x181442df4: mov r12, qword ptr [rbp - 0x160]
    r12 = v32264;

    // 0x181442e3e: mov rdi, r15
    rdi = v39656;

    // 0x181442e45: mov r13, qword ptr [rbp - 0x200]
    r13 = v32430;

    // 0x181442e90: mov r11, r13
    r11 = v39899;

    // 0x181442eab: mov rcx, r8
    rcx = v40063;

    // 0x181442eb9: mov r10, qword ptr [rbp - 0x180]
    r10 = v32694;

    // 0x181442ed6: mov rax, qword ptr [rbp - 0xb8]
    rax = v32217;

    // 0x181442f0e: mov rax, qword ptr [rbp - 0x168]
    rax = v39680;

    // 0x181442fb3: mov rdi, r8
    rdi = v40458;

    // 0x181442fb6: xor rdi, rax
    rdi = v40465;

    // 0x181442fbd: mov rax, rdi
    rax = v40476;

    // 0x181442fc9: mov rdx, rdi
    rdx = v40476;

    // 0x181442fdf: mov r10, r8
    r10 = v40458;

    // 0x181442fe2: xor r10, rax
    r10 = v40511;

    // 0x181442fe9: mov rax, r10
    rax = v40522;

    // 0x181442ff1: mov r11, r10
    r11 = v40522;

    // 0x181443007: mov r15, r8
    r15 = v40458;

    // 0x18144300a: xor r15, r14
    r15 = v40555;

    // 0x181443011: mov rax, r15
    rax = v40566;

    // 0x181443019: mov r12, r15
    r12 = v40566;

    // 0x18144302f: xor r8, r13
    r8 = v40599;

    // 0x181443036: mov rax, r8
    rax = v40608;

    // 0x18144303e: mov rsi, r8
    rsi = v40608;

    // 0x181443050: mov r9, qword ptr [rbp - 0x38]
    r9 = v37810;

    // 0x181443094: xor r12, r15
    r12 = v40566;

    // 0x1814430ae: xor rsi, r8
    rsi = v40608;

    // 0x1814430f8: mov rax, qword ptr [rbp - 0x30]
    rax = v29810;

    // 0x1814430fc: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v40063;

    // 0x181443110: mov r15, qword ptr [rbp - 0xb0]
    r15 = v27561;

    // 0x181443117: mov rdx, r15
    rdx = v40917;

    // 0x18144311e: mov r9, qword ptr [rbp - 0x150]
    r9 = v33633;

    // 0x18144315e: mov rsi, r15
    rsi = v40917;

    // 0x181443165: mov r14, qword ptr [rbp - 0x238]
    r14 = v33678;

    // 0x1814431ba: mov rdx, r15
    rdx = v40917;

    // 0x1814431c1: mov r11, qword ptr [rbp - 0x170]
    r11 = v33831;

    // 0x181443206: mov r8, r11
    r8 = v41162;

    // 0x181443229: mov r9, qword ptr [rbp - 0x288]
    r9 = v34068;

    // 0x181443242: mov rax, qword ptr [rbp - 0x150]
    rax = v33633;

    // 0x18144331e: mov rbx, r8
    rbx = v41703;

    // 0x181443321: xor rbx, rax
    rbx = v41710;

    // 0x181443328: mov rax, rbx
    rax = v41721;

    // 0x181443335: mov rdi, rbx
    rdi = v41721;

    // 0x18144334b: mov r15, r8
    r15 = v41703;

    // 0x18144334e: xor r15, rax
    r15 = v41756;

    // 0x181443355: mov rax, r15
    rax = v41767;

    // 0x18144335e: mov r9, r15
    r9 = v41767;

    // 0x181443374: mov r10, r8
    r10 = v41703;

    // 0x181443377: xor r10, rax
    r10 = v41800;

    // 0x18144337e: mov rax, r10
    rax = v41811;

    // 0x181443387: mov rsi, r10
    rsi = v41811;

    // 0x18144339d: xor r8, rdx
    r8 = v41844;

    // 0x1814433a4: mov rax, r8
    rax = v41853;

    // 0x1814433ad: mov r12, r8
    r12 = v41853;

    // 0x1814433d5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v37810;

    // 0x1814433e4: mov r14, rcx
    r14 = v41931;

    // 0x1814433fb: xor r9, r15
    r9 = v41767;

    // 0x1814434b3: mov rbx, r8
    rbx = v42193;

    // 0x1814434b6: xor rbx, rax
    rbx = v42200;

    // 0x1814434bd: mov rax, rbx
    rax = v42211;

    // 0x1814434c8: mov r9, rbx
    r9 = v42211;

    // 0x1814434de: mov r14, r8
    r14 = v42193;

    // 0x1814434e1: xor r14, r11
    r14 = v42246;

    // 0x1814434e8: mov rax, r14
    rax = v42257;

    // 0x1814434f0: mov r10, r14
    r10 = v42257;

    // 0x181443506: mov r15, r8
    r15 = v42193;

    // 0x181443509: xor r15, rsi
    r15 = v42290;

    // 0x181443510: mov rax, r15
    rax = v42301;

    // 0x181443518: mov r13, r15
    r13 = v42301;

    // 0x18144352e: xor r8, rdi
    r8 = v42334;

    // 0x181443535: mov rax, r8
    rax = v42343;

    // 0x18144353d: mov rdx, r8
    rdx = v42343;

    // 0x181443549: xor r9, rbx
    r9 = v42211;

    // 0x18144355a: xor r10, r14
    r10 = v42257;

    // 0x18144358b: xor rdx, r8
    rdx = v42343;

    // 0x1814435b1: mov rax, qword ptr [rbp - 0xb8]
    rax = v41283;

    // 0x1814435bf: mov rdx, rax
    rdx = v42504;

    // 0x1814435d4: mov rsi, qword ptr [rbp - 0x178]
    rsi = v40000;

    // 0x1814435ee: mov r8, qword ptr [rbp - 0x38]
    r8 = v41954;

    // 0x18144361b: mov rsi, qword ptr [rbp - 0x238]
    rsi = v41115;

    // 0x18144368b: mov rax, qword ptr [rbp - 0xb0]
    rax = v27561;

    // 0x1814436a3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v25911;

    // 0x1814436b8: mov rax, qword ptr [rbp - 0x148]
    rax = v39398;

    // 0x1814436f4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v40894;

    // 0x181443703: mov rax, rdx
    rax = v43032;

    // 0x18144374b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v40063;

    // 0x181443798: mov rax, qword ptr [rbp - 0x260]
    rax = v27548;

    // 0x1814437e1: mov r9, qword ptr [rbp - 0x138]
    r9 = v28436;

    // 0x1814437e8: mov rsi, r9
    rsi = v43337;

    // 0x1814437eb: xor rsi, rax
    rsi = v43335;

    // 0x1814437f2: mov rax, rsi
    rax = v43348;

    // 0x1814437ff: mov r8, rsi
    r8 = v43348;

    // 0x181443815: mov r10, r9
    r10 = v43337;

    // 0x181443818: xor r10, rdx
    r10 = v43383;

    // 0x18144381f: mov rax, r10
    rax = v43394;

    // 0x181443828: mov r13, r10
    r13 = v43394;

    // 0x181443834: mov r11, r9
    r11 = v43337;

    // 0x181443841: xor r11, rax
    r11 = v43429;

    // 0x181443848: mov rax, r11
    rax = v43438;

    // 0x181443851: mov r14, r11
    r14 = v43438;

    // 0x18144386c: mov r12, qword ptr [rbp - 0x298]
    r12 = v28468;

    // 0x18144388e: xor r13, r10
    r13 = v43394;

    // 0x1814438a5: mov rcx, rax
    rcx = v43546;

    // 0x1814438f0: mov rdi, r9
    rdi = v43337;

    // 0x1814438f3: xor rdi, rsi
    rdi = v43633;

    // 0x1814438fa: mov rax, rdi
    rax = v43644;

    // 0x181443907: mov r8, rdi
    r8 = v43644;

    // 0x181443913: mov rax, qword ptr [rbp - 0x290]
    rax = v28451;

    // 0x18144391a: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v28495;

    // 0x181443924: xor r8, rdi
    r8 = v43644;

    // 0x181443950: mov rsi, r12
    rsi = v43505;

    // 0x181443965: sub rax, rsi
    rax = v43758;

    // 0x181443968: add rsi, r15
    rsi = v43493;

    // 0x18144396b: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v28309;

    // 0x181443972: imul rax, r10
    rax = v43777;

    // 0x181443988: mov r8, rdx
    r8 = v43799;

    // 0x1814439b9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v25926;

    // 0x1814439bd: xor rsi, rax
    rsi = v43901;

    // 0x1814439cb: mov rax, rsi
    rax = v43912;

    // 0x1814439f1: mov rsi, qword ptr [rbp - 0x90]
    rsi = v26585;

    // 0x1814439f8: mov r15, rsi
    r15 = v43967;

    // 0x1814439fb: xor r15, rax
    r15 = t187;

    // 0x1814439fe: imul r15, rax
    r15 = t188;

    // 0x181443a09: mov rax, r15
    rax = v43978;

    // 0x181443a12: shr rax, cl
    rax = t189;

    // 0x181443a15: shr r15, 0x20
    r15 = t190;

    // 0x181443a19: mov ecx, eax
    rcx = t191;

    // 0x181443a1b: shr r15, cl
    r15 = t192;

    // 0x181443a28: mov r12, rsi
    r12 = v43967;

    // 0x181443a2b: mov r9, rsi
    r9 = v43967;

    // 0x181443a2e: xor r12, rax
    r12 = t193;

    // 0x181443a31: imul r12, rax
    r12 = t194;

    // 0x181443a3c: mov rax, r12
    rax = v44036;

    // 0x181443a43: shr rax, cl
    rax = t195;

    // 0x181443a46: shr r12, 0x20
    r12 = t196;

    // 0x181443a4a: mov ecx, eax
    rcx = t197;

    // 0x181443a4c: shr r12, cl
    r12 = t198;

    // 0x181443a59: mov rbx, r9
    rbx = v44027;

    // 0x181443a5c: xor rbx, rax
    rbx = t199;

    // 0x181443a5f: imul rbx, rax
    rbx = t200;

    // 0x181443a63: mov rax, rbx
    rax = v44092;

    // 0x181443a68: shr rax, cl
    rax = t201;

    // 0x181443a6b: mov r13, rbx
    r13 = v44092;

    // 0x181443a6e: shr r13, 0x20
    r13 = t202;

    // 0x181443a72: mov ecx, eax
    rcx = t203;

    // 0x181443a74: shr r13, cl
    r13 = t204;

    // 0x181443a81: xor r9, rax
    r9 = t205;

    // 0x181443a84: imul r9, rax
    r9 = t206;

    // 0x181443a88: mov rax, r9
    rax = v44135;

    // 0x181443a8d: shr rax, cl
    rax = t207;

    // 0x181443a90: mov rdi, r9
    rdi = v44135;

    // 0x181443a93: shr rdi, 0x20
    rdi = t208;

    // 0x181443a97: mov ecx, eax
    rcx = t209;

    // 0x181443a99: shr rdi, cl
    rdi = t210;

    // 0x181443aba: mov r8, qword ptr [rbp - 0x30]
    r8 = v43732;

    // 0x181443ac2: mov rax, qword ptr [rbp - 0x20]
    rax = v43758;

    // 0x181443ac6: sub rax, r14
    rax = v44209;

    // 0x181443ac9: imul rax, r10
    rax = v44211;

    // 0x181443ad1: add r14, rcx
    r14 = v44185;

    // 0x181443ad4: mov r11, qword ptr [rbp - 0x58]
    r11 = v25907;

    // 0x181443ad8: mov rax, r11
    rax = v44242;

    // 0x181443ae8: mov r10, qword ptr [rbp - 0xd8]
    r10 = v25911;

    // 0x181443b0f: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v25982;

    // 0x181443b26: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v26346;

    // 0x181443b35: add rcx, rdx
    rcx = v44304;

    // 0x181443b38: sub rcx, rsi
    rcx = v44322;

    // 0x181443b3b: add rsi, rax
    rsi = v44285;

    // 0x181443b3e: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v44330;

    // 0x181443b46: mov rax, qword ptr [rbp - 0x1b0]
    rax = v26443;

    // 0x181443b60: imul rax, qword ptr [rbp - 0x258]
    rax = v44370;

    // 0x181443b68: mov rdx, rax
    rdx = v44378;

    // 0x181443b97: imul r8, qword ptr [rbp - 0x328]
    r8 = v44419;

    // 0x181443ba6: mov rax, qword ptr [rbp - 0x150]
    rax = v43947;

    // 0x181443bd0: xor r15, qword ptr [rbp - 0x1d8]
    r15 = t211;

    // 0x181443be1: imul r15, rcx
    r15 = t212;

    // 0x181443be5: xor r12, qword ptr [rbp - 0x170]
    r12 = t213;

    // 0x181443bf6: imul r12, rcx
    r12 = t214;

    // 0x181443bfa: xor r15, r12
    r15 = t215;

    // 0x181443c07: xor rcx, r15
    rcx = t216;

    // 0x181443c0a: mov r8, rcx
    r8 = v44542;

    // 0x181443c14: xor r13, rbx
    r13 = t217;

    // 0x181443c21: imul r13, rcx
    r13 = t218;

    // 0x181443c25: xor r13, r12
    r13 = t219;

    // 0x181443c32: xor rcx, r13
    rcx = t220;

    // 0x181443c3c: xor rdi, r9
    rdi = t221;

    // 0x181443c49: imul rdi, rdx
    rdi = t222;

    // 0x181443c4d: xor rdi, r12
    rdi = t223;

    // 0x181443c5a: xor rdx, rdi
    rdx = t224;

    // 0x181443c5d: mov r10, rdx
    r10 = v44624;

    // 0x181443c74: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v26346;

    // 0x181443c7f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v25911;

    // 0x181443c89: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v26417;

    // 0x181443c9c: sub rsi, rdi
    rsi = v44673;

    // 0x181443c9f: imul rsi, rax
    rsi = v44675;

    // 0x181443ca3: mov r15, rax
    r15 = v44666;

    // 0x181443cad: mov rax, rcx
    rax = v44584;

    // 0x181443cb0: or rax, r8
    rax = t225;

    // 0x181443cb5: or rax, r10
    rax = t226;

    // 0x181443cb8: sete bl
    rbx = t227;

    // 0x181443cc5: mov r10, qword ptr [rbp - 0x138]
    r10 = v28436;

    // 0x181443ccc: xor r10, r8
    r10 = v44725;

    // 0x181443cd3: mov rax, r10
    rax = v44736;

    // 0x181443cd6: mov cl, byte ptr [rbp - 0x18]
    rcx = t228;

    // 0x181443cdc: mov r11, r10
    r11 = v44736;

    // 0x181443cfb: or ebx, dword ptr [rbp - 0x30]
    rbx = t229;

    // 0x181443cfe: and ebx, edx
    rbx = t230;

    // 0x181443d07: xor r11, r10
    r11 = v44736;

    // 0x181443d15: add rsi, rdi
    rsi = v44683;

    // 0x181443d28: imul rdi, rbx
    rdi = t231;

    // 0x181443d2c: add rdi, rsi
    rdi = t232;

    // 0x181443d39: sub r10, rdi
    r10 = t233;

    // 0x181443d3c: imul r10, rax
    r10 = v44876;

    // 0x181443d40: mov rax, qword ptr [rbp - 0x2b0]
    rax = v26861;

    // 0x181443d47: or rax, qword ptr [rbp - 0x1f0]
    rax = t234;

    // 0x181443d58: mov r13, qword ptr [rbp - 0x90]
    r13 = v26585;

    // 0x181443d5f: sete r8b
    r8 = t235;

    // 0x181443d63: xor r13, rax
    r13 = t236;

    // 0x181443d66: imul r13, rax
    r13 = t237;

    // 0x181443d6a: mov rax, r13
    rax = v44910;

    // 0x181443d73: shr rax, cl
    rax = t238;

    // 0x181443d76: mov rdx, r13
    rdx = v44910;

    // 0x181443d79: shr rdx, 0x20
    rdx = t239;

    // 0x181443d7d: mov ecx, eax
    rcx = t240;

    // 0x181443d7f: shr rdx, cl
    rdx = t241;

    // 0x181443d93: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v26983;

    // 0x181443d9a: xor rdx, rax
    rdx = t242;

    // 0x181443d9d: imul rdx, rax
    rdx = t243;

    // 0x181443da8: mov rax, rdx
    rax = v44966;

    // 0x181443dab: mov cl, byte ptr [rbp - 0x2a8]
    rcx = t244;

    // 0x181443db1: shr rax, cl
    rax = t245;

    // 0x181443db4: shr rdx, 0x20
    rdx = t246;

    // 0x181443db8: mov ecx, eax
    rcx = t247;

    // 0x181443dba: shr rdx, cl
    rdx = t248;

    // 0x181443dc4: mov rax, qword ptr [rbp - 0x20]
    rax = v44219;

    // 0x181443dd6: mov rdx, r12
    rdx = v44660;

    // 0x181443df8: or r9, r15
    r9 = v44687;

    // 0x181443e02: mov rax, qword ptr [rbp - 0x190]
    rax = v27522;

    // 0x181443e09: lea r12, [rcx + rax]
    r12 = t249;

    // 0x181443e0d: imul r9, r12
    r9 = v45095;

    // 0x181443e18: mov r15, rcx
    r15 = v45056;

    // 0x181443e1b: sub r15, r9
    r15 = t250;

    // 0x181443e26: lea rbx, [r15 + rsi]
    rbx = v45114;

    // 0x181443e3e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v25926;

    // 0x181443e42: mov r9, rsi
    r9 = v45161;

    // 0x181443e45: xor r9, rax
    r9 = v45159;

    // 0x181443e53: mov rax, r9
    rax = v45172;

    // 0x181443e7b: mov r9, rsi
    r9 = v45161;

    // 0x181443e7e: xor r9, rax
    r9 = v45227;

    // 0x181443e8c: mov rax, r9
    rax = v45238;

    // 0x181443ea4: and r8b, byte ptr [rbp - 0x258]
    r8 = t251;

    // 0x181443eab: movzx ecx, r8b
    rcx = t252;

    // 0x181443eb9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v44455;

    // 0x181443ec1: mov r11, qword ptr [rbp - 0x268]
    r11 = v26968;

    // 0x181443ec8: and r11d, ecx
    r11 = t253;

    // 0x181443ecb: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v44937;

    // 0x181443ed2: xor rcx, r13
    rcx = t254;

    // 0x181443edf: imul rcx, rdx
    rcx = t255;

    // 0x181443ee3: xor rcx, qword ptr [rbp - 0x2f0]
    rcx = t256;

    // 0x181443ef1: sub rcx, rdi
    rcx = t257;

    // 0x181443ef4: sub rcx, r10
    rcx = t258;

    // 0x181443f01: add rdx, rcx
    rdx = t259;

    // 0x181443f04: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v45002;

    // 0x181443f0b: xor rcx, qword ptr [rbp - 0xa0]
    rcx = t260;

    // 0x181443f1c: imul rcx, rsi
    rcx = t261;

    // 0x181443f20: xor rcx, qword ptr [rbp - 0x2c8]
    rcx = t262;

    // 0x181443f2e: imul rdx, r11
    rdx = t263;

    // 0x181443f32: lea rax, [r10 + rdx]
    rax = t264;

    // 0x181443f36: add rax, rdi
    rax = t265;

    // 0x181443f39: sub rcx, rdi
    rcx = t266;

    // 0x181443f3c: sub rcx, r10
    rcx = t267;

    // 0x181443f3f: sub rcx, rdx
    rcx = t268;

    // 0x181443f4c: sub rdx, rax
    rdx = t269;

    // 0x181443f4f: mov r13, qword ptr [rbp - 0x230]
    r13 = v27378;

    // 0x181443f56: imul rdx, r13
    rdx = v45450;

    // 0x181443f5a: sub rcx, rdx
    rcx = t270;

    // 0x181443f67: add r14, rcx
    r14 = t271;

    // 0x181443f6a: add rax, qword ptr [rbp - 0x390]
    rax = t272;

    // 0x181443f71: add rax, rdx
    rax = t273;

    // 0x181443f74: mov r9, qword ptr [rbp - 0x310]
    r9 = v27339;

    // 0x181443f7b: imul r14, r9
    r14 = t274;

    // 0x181443f89: add rax, rcx
    rax = t275;

    // 0x181443f8c: add rax, r14
    rax = t276;

    // 0x181443fa0: imul rdx, qword ptr [rbp - 0x190]
    rdx = t277;

    // 0x181443fb9: mov rcx, rax
    rcx = v45541;

    // 0x181443fc0: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v44800;

    // 0x181443fc7: imul rbx, r10
    rbx = t278;

    // 0x181443fcb: mov rax, qword ptr [rbp - 0x1f0]
    rax = v45097;

    // 0x181443fd2: sub r12, rax
    r12 = t279;

    // 0x181443fd5: sub r12, rbx
    r12 = t280;

    // 0x181443fd8: add rdx, r15
    rdx = t281;

    // 0x181443fdb: sub rdx, rbx
    rdx = t282;

    // 0x181443fe8: mov rdi, qword ptr [rbp - 0x90]
    rdi = v26585;

    // 0x181443fef: imul r14, rdi
    r14 = t283;

    // 0x181443ff3: add r14, r15
    r14 = t284;

    // 0x181443ff6: add r15, rdi
    r15 = t285;

    // 0x181443ff9: sub r15, rbx
    r15 = t286;

    // 0x181443ffc: sub r14, rbx
    r14 = t287;

    // 0x181443fff: add rax, rcx
    rax = t288;

    // 0x181444002: add rax, rbx
    rax = t289;

    // 0x181444005: mov rsi, qword ptr [rbp - 0x88]
    rsi = v44778;

    // 0x18144400c: imul r12, rsi
    r12 = v45578;

    // 0x181444010: sub rdx, r12
    rdx = t290;

    // 0x181444013: sub r15, r12
    r15 = t291;

    // 0x181444016: sub r14, r12
    r14 = t292;

    // 0x181444019: add rax, r12
    rax = t293;

    // 0x18144401c: imul rdx, r11
    rdx = t294;

    // 0x181444020: sub r15, rdx
    r15 = t295;

    // 0x181444023: sub r14, rdx
    r14 = t296;

    // 0x181444026: add rax, rdx
    rax = t297;

    // 0x181444029: mov rcx, r13
    rcx = v45458;

    // 0x18144402c: imul r15, r13
    r15 = v45700;

    // 0x181444030: sub r14, r15
    r14 = t298;

    // 0x181444033: add rax, r15
    rax = t299;

    // 0x181444036: imul r14, r9
    r14 = t300;

    // 0x18144403a: add rax, r14
    rax = t301;

    // 0x181444044: mov r14, qword ptr [rbp - 0x2c0]
    r14 = v27576;

    // 0x18144404f: sub r14, r8
    r14 = v45769;

    // 0x181444052: mov r13, qword ptr [rbp - 0xc8]
    r13 = v45075;

    // 0x181444059: mov rdx, r13
    rdx = v45790;

    // 0x18144405c: imul rdx, r14
    rdx = v45782;

    // 0x181444060: lea rbx, [rdx + r8]
    rbx = v45794;

    // 0x181444064: mov rax, qword ptr [rbp - 0x270]
    rax = v45141;

    // 0x18144406b: sub rax, rbx
    rax = t302;

    // 0x18144406e: imul rax, r10
    rax = t303;

    // 0x181444072: add rbx, rax
    rbx = t304;

    // 0x181444075: add rax, rdx
    rax = t305;

    // 0x181444078: sub r14, rax
    r14 = t306;

    // 0x18144407b: mov r8, r11
    r8 = v45311;

    // 0x18144407e: mov rdx, r11
    rdx = v45311;

    // 0x181444081: or rdx, rsi
    rdx = t307;

    // 0x181444084: imul r14, rdx
    r14 = t308;

    // 0x181444088: add r14, rbx
    r14 = t309;

    // 0x181444095: mov rax, qword ptr [rbp - 0xd8]
    rax = v25911;

    // 0x18144409f: sub r11, r14
    r11 = t310;

    // 0x1814440ac: add rbx, r11
    rbx = t311;

    // 0x1814440af: imul rbx, rcx
    rbx = v45882;

    // 0x1814440b3: lea r11, [r14 + rbx]
    r11 = t312;

    // 0x1814440b7: neg r14
    r14 = t313;

    // 0x1814440ba: sub r14, rbx
    r14 = t314;

    // 0x1814440c7: add rcx, r14
    rcx = t315;

    // 0x1814440ca: imul rcx, r9
    rcx = t316;

    // 0x1814440ce: add rcx, r11
    rcx = t317;

    // 0x1814440ef: mov r12, qword ptr [rbp - 0x2d0]
    r12 = v27615;

    // 0x1814440f6: imul r11, r12
    r11 = t318;

    // 0x1814440fa: sub r12, rbx
    r12 = t319;

    // 0x181444107: lea r14, [r12 + r15]
    r14 = t320;

    // 0x18144410b: imul r14, r13
    r14 = v45972;

    // 0x181444119: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v27589;

    // 0x181444120: imul rax, rcx
    rax = t321;

    // 0x181444124: sub rcx, rdi
    rcx = t322;

    // 0x181444127: imul r13, rcx
    r13 = v45986;

    // 0x18144412b: add rdi, r13
    rdi = t323;

    // 0x18144412e: sub rax, rdi
    rax = t324;

    // 0x181444131: imul rax, r10
    rax = t325;

    // 0x181444135: add r13, rax
    r13 = t326;

    // 0x181444138: sub rcx, r13
    rcx = t327;

    // 0x18144413b: imul rcx, rdx
    rcx = t328;

    // 0x18144413f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v45306;

    // 0x181444143: mov rdx, rsi
    rdx = v46038;

    // 0x181444146: sub rdx, rdi
    rdx = t329;

    // 0x181444157: sub r13, rdi
    r13 = t329;

    // 0x18144415a: lea rsi, [rdi + rax]
    rsi = t330;

    // 0x18144415e: sub rdx, rax
    rdx = t331;

    // 0x181444161: sub r13, rax
    r13 = t332;

    // 0x181444164: add rsi, rcx
    rsi = t333;

    // 0x181444167: sub rdx, rcx
    rdx = t334;

    // 0x18144416a: sub r13, rcx
    r13 = t335;

    // 0x18144416d: imul rdx, qword ptr [rbp - 0x230]
    rdx = v46090;

    // 0x181444175: add rsi, rdx
    rsi = t336;

    // 0x181444178: sub r13, rdx
    r13 = t337;

    // 0x18144417b: imul r13, r9
    r13 = t338;

    // 0x18144417f: add r13, rsi
    r13 = t339;

    // 0x181444189: mov r13, r10
    r13 = v45562;

    // 0x181444193: or r13, r8
    r13 = t340;

    // 0x181444196: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v44666;

    // 0x18144419d: mov r10, qword ptr [rbp - 0x88]
    r10 = v44778;

    // 0x1814441a4: or rdi, r10
    rdi = v46169;

    // 0x1814441a7: mov rsi, rdi
    rsi = v46173;

    // 0x1814441aa: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v26346;

    // 0x1814441b1: or rsi, r9
    rsi = v46180;

    // 0x1814441b4: or rsi, r13
    rsi = t341;

    // 0x1814441b7: mov rdx, qword ptr [rbp - 0x3b8]
    rdx = v27602;

    // 0x1814441be: mov rcx, qword ptr [rbp - 0x30]
    rcx = v45056;

    // 0x1814441c2: lea rax, [rcx + rdx]
    rax = t342;

    // 0x1814441c6: imul rsi, rax
    rsi = t343;

    // 0x1814441d4: imul rax, rdx
    rax = t344;

    // 0x1814441d8: add rcx, rax
    rcx = t345;

    // 0x1814441db: sub rcx, rsi
    rcx = t346;

    // 0x1814441de: add rsi, qword ptr [rbp - 0x10]
    rsi = t347;

    // 0x1814441e2: mov rdx, qword ptr [rbp - 0x2e8]
    rdx = v27391;

    // 0x1814441e9: imul rcx, rdx
    rcx = t348;

    // 0x1814441ed: add rsi, rcx
    rsi = t349;

    // 0x1814441f7: sub r15, r14
    r15 = t350;

    // 0x1814441fa: mov rcx, r15
    rcx = v46263;

    // 0x1814441fd: add r15, r12
    r15 = t351;

    // 0x181444200: sub rcx, rbx
    rcx = t352;

    // 0x181444203: mov rsi, qword ptr [rbp - 0x20]
    rsi = v45306;

    // 0x181444207: add rsi, rcx
    rsi = v46281;

    // 0x18144420a: add r11, rcx
    r11 = t353;

    // 0x18144420d: add rcx, rax
    rcx = t354;

    // 0x181444210: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v44800;

    // 0x181444217: imul rsi, r12
    rsi = t355;

    // 0x18144421b: sub r15, rsi
    r15 = t356;

    // 0x18144421e: imul r15, r10
    r15 = v46321;

    // 0x181444222: sub r11, rsi
    r11 = t357;

    // 0x181444225: sub r11, r15
    r11 = t358;

    // 0x181444228: imul r11, r8
    r11 = t359;

    // 0x18144422c: sub rcx, rsi
    rcx = t360;

    // 0x18144422f: sub rcx, r15
    rcx = t361;

    // 0x181444232: sub rcx, r11
    rcx = t362;

    // 0x181444235: imul rcx, rdx
    rcx = t363;

    // 0x181444239: add r14, rbx
    r14 = t364;

    // 0x18144423c: add r14, rsi
    r14 = t365;

    // 0x18144423f: add r14, r15
    r14 = t366;

    // 0x181444242: add r14, r11
    r14 = t367;

    // 0x18144424f: add rax, r14
    rax = t368;

    // 0x181444252: add rax, rcx
    rax = t369;

    // 0x181444263: or rdi, r13
    rdi = t370;

    // 0x18144426a: mov rax, qword ptr [rbp - 0x2e0]
    rax = v27628;

    // 0x181444271: mov r10, qword ptr [rbp - 0x48]
    r10 = v25926;

    // 0x181444275: sub rax, r10
    rax = v46467;

    // 0x181444278: mov r14, qword ptr [rbp - 0x310]
    r14 = v27339;

    // 0x18144427f: or r9, r14
    r9 = v46479;

    // 0x181444282: or r9, rdi
    r9 = t371;

    // 0x181444285: imul r9, rax
    r9 = t372;

    // 0x181444289: mov rax, qword ptr [rbp - 0x2a8]
    rax = v45209;

    // 0x181444290: xor rax, qword ptr [rbp - 0x2b0]
    rax = v45172;

    // 0x1814442a5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v45273;

    // 0x1814442ac: xor rcx, qword ptr [rbp - 0x1d0]
    rcx = v45238;

    // 0x1814442e8: mov rcx, rsi
    rcx = v46547;

    // 0x1814442ee: mov rdx, qword ptr [rbp - 0x58]
    rdx = v25907;

    // 0x1814442f9: add r9, r10
    r9 = v46495;

    // 0x18144431a: mov rdx, qword ptr [rbp - 0x138]
    rdx = v28436;

    // 0x181444321: mov r9, rdx
    r9 = v46628;

    // 0x181444324: xor r9, r8
    r9 = v46626;

    // 0x18144432b: mov rax, r9
    rax = v46639;

    // 0x181444336: mov r10, r9
    r10 = v46639;

    // 0x18144434c: mov rcx, rdx
    rcx = v46628;

    // 0x18144434f: xor rcx, r15
    rcx = v46674;

    // 0x181444356: mov rax, rcx
    rax = v46685;

    // 0x181444359: mov rdx, rcx
    rdx = v46685;

    // 0x181444361: mov r11, rdx
    r11 = v46691;

    // 0x181444377: mov rbx, r15
    rbx = v46674;

    // 0x181444380: mov r10, qword ptr [rbp - 0xd8]
    r10 = v25911;

    // 0x1814443a4: mov rax, qword ptr [rbp - 0x1e0]
    rax = v26100;

    // 0x1814443b2: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v26329;

    // 0x1814443bc: or rcx, qword ptr [rbp - 0x20]
    rcx = t373;

    // 0x1814443c0: mov rdi, rcx
    rdi = v46822;

    // 0x1814443df: mov rsi, qword ptr [rbp - 0x308]
    rsi = v27641;

    // 0x1814443e6: lea rdx, [rcx + rsi]
    rdx = t374;

    // 0x1814443ea: imul rdx, rdi
    rdx = t375;

    // 0x1814443f8: imul rdi, rsi
    rdi = t376;

    // 0x1814443fc: add rdi, rcx
    rdi = t377;

    // 0x1814443ff: add rax, rdx
    rax = t378;

    // 0x181444402: sub rdi, rdx
    rdi = t379;

    // 0x181444405: imul rdi, r14
    rdi = t380;

    // 0x181444409: add rdi, rax
    rdi = t381;

    // 0x18144441d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v25926;

    // 0x181444433: mov r9, qword ptr [rbp - 0x300]
    r9 = v27784;

    // 0x181444453: sub rdx, r15
    rdx = v46920;

    // 0x181444463: imul rdi, qword ptr [rbp - 0x1b8]
    rdi = v46946;

    // 0x181444478: add r9, r15
    r9 = v46918;

    // 0x18144447e: mov r10, r9
    r10 = v46967;

    // 0x181444491: imul r9, r12
    r9 = t382;

    // 0x181444495: lea r8, [rdi + r9]
    r8 = t383;

    // 0x181444499: sub rdx, r8
    rdx = t384;

    // 0x18144449c: add rdx, rsi
    rdx = t385;

    // 0x1814444a2: add rcx, rsi
    rcx = v47025;

    // 0x1814444a5: add rax, rsi
    rax = v47025;

    // 0x1814444ae: sub rcx, r9
    rcx = t386;

    // 0x1814444b1: sub rax, r9
    rax = t387;

    // 0x1814444b4: add r15, qword ptr [rbp - 0x2f8]
    r15 = v27804;

    // 0x1814444bb: add r15, r8
    r15 = t388;

    // 0x1814444be: mov rsi, rdx
    rsi = v47017;

    // 0x1814444c1: imul rsi, qword ptr [rbp - 0x88]
    rsi = v47097;

    // 0x1814444c9: sub rcx, rsi
    rcx = t389;

    // 0x1814444cc: sub rdx, rsi
    rdx = t390;

    // 0x1814444cf: sub rax, rsi
    rax = t391;

    // 0x1814444d2: add r15, rsi
    r15 = t392;

    // 0x1814444d5: imul rcx, qword ptr [rbp - 0x268]
    rcx = t393;

    // 0x1814444dd: sub rdx, rcx
    rdx = t394;

    // 0x1814444e0: sub rax, rcx
    rax = t395;

    // 0x1814444e3: add r15, rcx
    r15 = t396;

    // 0x1814444e6: imul rdx, qword ptr [rbp - 0x230]
    rdx = v47139;

    // 0x1814444ee: sub rax, rdx
    rax = t397;

    // 0x1814444f1: add r15, rdx
    r15 = t398;

    // 0x1814444f4: imul rax, r14
    rax = t399;

    // 0x1814444f8: add r15, rax
    r15 = t400;

    // 0x18144450c: mov rax, qword ptr [rbp - 0x260]
    rax = v27548;

    // 0x181444555: mov r8, rcx
    r8 = v47293;

    // 0x1814445ec: mov rsi, r8
    rsi = v47516;

    // 0x1814445f6: mov rax, rsi
    rax = v47536;

    // 0x1814445f9: mov r12b, byte ptr [rbp - 0x18]
    r12 = t401;

    // 0x1814445fd: mov ecx, r12d
    rcx = t402;

    // 0x181444603: mov r9, rsi
    r9 = v47536;

    // 0x181444619: mov rbx, r8
    rbx = v47516;

    // 0x181444623: mov rax, rbx
    rax = v47583;

    // 0x181444626: mov ecx, r12d
    rcx = t403;

    // 0x18144462c: mov r10, rbx
    r10 = v47583;

    // 0x181444642: mov r14, r8
    r14 = v47516;

    // 0x18144464c: mov rax, r14
    rax = v47628;

    // 0x18144464f: mov ecx, r12d
    rcx = t404;

    // 0x181444655: mov r15, r14
    r15 = v47628;

    // 0x181444672: mov rax, r8
    rax = v47671;

    // 0x181444675: mov ecx, r12d
    rcx = t405;

    // 0x1814446aa: mov rdx, r8
    rdx = v47671;

    // 0x1814446b6: xor r9, rsi
    r9 = v47536;

    // 0x1814446e8: xor r15, r14
    r15 = v47628;

    // 0x18144470c: xor rdx, r8
    rdx = v47671;

    // 0x18144474d: mov rax, qword ptr [rbp - 0x138]
    rax = v46744;

    // 0x18144475d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v28949;

    // 0x1814447b3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v47315;

    // 0x18144481b: mov rbx, r8
    rbx = v48241;

    // 0x181444825: mov rax, rbx
    rax = v48259;

    // 0x181444831: mov rdx, rbx
    rdx = v48259;

    // 0x181444847: mov r14, r8
    r14 = v48241;

    // 0x181444851: mov rax, r14
    rax = v48305;

    // 0x181444859: mov r12, r14
    r12 = v48305;

    // 0x181444865: mov r15, r8
    r15 = v48241;

    // 0x181444879: mov rax, r15
    rax = v48349;

    // 0x181444881: mov r13, r15
    r13 = v48349;

    // 0x18144489e: mov rax, r8
    rax = v48391;

    // 0x1814448af: mov rdi, qword ptr [rbp - 0x108]
    rdi = v30972;

    // 0x1814448c9: mov rsi, r8
    rsi = v48391;

    // 0x1814448d5: xor rdx, rbx
    rdx = v48259;

    // 0x181444907: xor r13, r15
    r13 = v48349;

    // 0x18144496e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v47956;

    // 0x181444988: mov rdx, qword ptr [rbp - 0x140]
    rdx = v30344;

    // 0x181444991: mov rsi, qword ptr [rbp - 0x48]
    rsi = v47293;

    // 0x1814449b7: mov rdi, qword ptr [rbp - 0x158]
    rdi = v31196;

    // 0x1814449f2: mov r9, qword ptr [rbp - 0x218]
    r9 = v31315;

    // 0x181444a25: mov r9, qword ptr [rbp - 0xf8]
    r9 = v28667;

    // 0x181444a45: mov rsi, qword ptr [rbp - 0x30]
    rsi = v47263;

    // 0x181444a68: mov rax, qword ptr [rbp - 0x10]
    rax = v47315;

    // 0x181444ac5: mov rsi, rdx
    rsi = v49098;

    // 0x181444acf: mov rax, rsi
    rax = v49116;

    // 0x181444adc: mov r13, rsi
    r13 = v49116;

    // 0x181444af2: mov r10, rdx
    r10 = v49098;

    // 0x181444afc: mov rax, r10
    rax = v49162;

    // 0x181444b05: mov r12, r10
    r12 = v49162;

    // 0x181444b1b: mov r9, rdx
    r9 = v49098;

    // 0x181444b25: mov r8, r9
    r8 = v49206;

    // 0x181444b61: mov r15, r9
    r15 = v49206;

    // 0x181444b7f: mov r8, rdx
    r8 = v49318;

    // 0x181444ba2: mov r11, rdx
    r11 = v49318;

    // 0x181444baf: xor r13, rsi
    r13 = v49116;

    // 0x181444be1: xor r15, r9
    r15 = v49206;

    // 0x181444c05: xor r11, rdx
    r11 = v49318;

    // 0x181444c41: mov rsi, qword ptr [rbp - 0x138]
    rsi = v46744;

    // 0x181444c96: mov rax, qword ptr [rbp - 0x318]
    rax = v32856;

    // 0x181444c9d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v47263;

    // 0x181444cae: mov rdx, qword ptr [rbp - 0x10]
    rdx = v47315;

    // 0x181444d16: mov rdi, r8
    rdi = v49845;

    // 0x181444d20: mov rax, rdi
    rax = v49863;

    // 0x181444d2b: mov r9, rdi
    r9 = v49863;

    // 0x181444d41: mov rbx, r8
    rbx = v49845;

    // 0x181444d4b: mov rax, rbx
    rax = v49909;

    // 0x181444d53: mov r10, rbx
    r10 = v49909;

    // 0x181444d69: mov r14, r8
    r14 = v49845;

    // 0x181444d73: mov rax, r14
    rax = v49953;

    // 0x181444d7b: mov r15, r14
    r15 = v49953;

    // 0x181444d98: mov rax, r8
    rax = v49995;

    // 0x181444da0: mov r13, r8
    r13 = v49995;

    // 0x181444db3: mov rdx, qword ptr [rbp - 0x380]
    rdx = v33255;

    // 0x181444dda: xor r10, rbx
    r10 = v49909;

    // 0x181444dfb: xor r15, r14
    r15 = v49953;

    // 0x181444e59: mov rax, qword ptr [rbp - 0xa0]
    rax = v47956;

    // 0x181444e60: mov rdx, qword ptr [rbp - 0x210]
    rdx = v32625;

    // 0x181444eb6: mov rdx, qword ptr [rbp - 0x3b0]
    rdx = v34373;

    // 0x181444ebf: mov rax, qword ptr [rbp - 0x10]
    rax = v47315;

    // 0x181444ec5: mov rdi, rdx
    rdi = v50375;

    // 0x181444f23: mov r14, r10
    r14 = v50507;

    // 0x181444f2d: mov rax, r14
    rax = v50525;

    // 0x181444f38: mov r11, r14
    r11 = v50525;

    // 0x181444f4e: mov r15, r10
    r15 = v50507;

    // 0x181444f58: mov rax, r15
    rax = v50571;

    // 0x181444f60: mov r12, r15
    r12 = v50571;

    // 0x181444f76: mov rdi, r10
    rdi = v50507;

    // 0x181444f80: mov rax, rdi
    rax = v50615;

    // 0x181444f88: mov r13, rdi
    r13 = v50615;

    // 0x181444fa5: mov rax, r10
    rax = v50657;

    // 0x181444fb6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v34848;

    // 0x181444fca: mov r8, r10
    r8 = v50657;

    // 0x181444fd6: xor r11, r14
    r11 = v50525;

    // 0x181445073: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v35292;

    // 0x18144507c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v47293;

    // 0x181445092: mov rsi, qword ptr [rbp - 0x208]
    rsi = v35412;

    // 0x181445099: mov rax, qword ptr [rbp - 0x1e0]
    rax = v48714;

    // 0x1814450b9: mov rax, rsi
    rax = v50971;

    // 0x1814450cd: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v33791;

    // 0x18144510b: mov r8, qword ptr [rbp - 0x250]
    r8 = v32399;

    // 0x181445139: mov rax, qword ptr [rbp - 0x30]
    rax = v47263;

    // 0x18144514f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v47315;

    // 0x1814451ae: mov r8, r12
    r8 = v51313;

    // 0x1814451b8: mov rax, r8
    rax = v51331;

    // 0x1814451c4: mov r10, r8
    r10 = v51331;

    // 0x1814451da: mov rdx, r12
    rdx = v51313;

    // 0x1814451e4: mov rax, rdx
    rax = v51377;

    // 0x1814451ec: mov r13, rdx
    r13 = v51377;

    // 0x181445202: mov rdi, r12
    rdi = v51313;

    // 0x18144520c: mov rax, rdi
    rax = v51421;

    // 0x181445214: mov r14, rdi
    r14 = v51421;

    // 0x181445231: mov rax, r12
    rax = v51463;

    // 0x181445239: mov rbx, qword ptr [rbp - 0x100]
    rbx = v35629;

    // 0x181445279: mov r9, r12
    r9 = v51463;

    // 0x181445296: xor r13, rdx
    r13 = v51377;

    // 0x1814452b7: xor r14, rdi
    r14 = v51421;

    // 0x18144532c: mov rsi, qword ptr [rbp - 0x138]
    rsi = v46744;

    // 0x1814453b3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v47315;

    // 0x181445415: mov r10, rdi
    r10 = v52103;

    // 0x18144541b: imul r10, rax
    r10 = 0x75d2e49d5c6d81c6;

    // 0x18144541f: mov rax, r10
    rax = v52121;

    // 0x18144542a: mov r8, r10
    r8 = v52121;

    // 0x181445440: mov rbx, rdi
    rbx = v52103;

    // 0x181445446: imul rbx, rax
    rbx = 0x90640ac7114bb2c0;

    // 0x18144544a: mov rax, rbx
    rax = v52167;

    // 0x181445452: mov r9, rbx
    r9 = v52167;

    // 0x181445468: mov r14, rdi
    r14 = v52103;

    // 0x18144546e: imul r14, rax
    r14 = 0x62c0618515dbf316;

    // 0x181445472: mov rax, r14
    rax = v52211;

    // 0x18144547a: mov r15, r14
    r15 = v52211;

    // 0x181445486: movabs r13, 0x8e6c9cb134a5ad8f
    r13 = 0x8e6c9cb134a5ad8f;

    // 0x181445493: imul rdi, r13
    rdi = 0xb299cdd2b54651cc;

    // 0x181445497: mov rax, rdi
    rax = v52253;

    // 0x1814454ae: xor r12b, byte ptr [rbp - 0x20]
    r12 = 0x0;

    // 0x1814454be: mov rdx, rdi
    rdx = v52253;

    // 0x1814454db: xor r9, rbx
    r9 = v52167;

    // 0x1814454e8: imul r9, rax
    r9 = 0xfef52d50e6391240;

    // 0x1814454ec: xor r8, r9
    r8 = 0x1a82d3920894942f;

    // 0x1814454fc: xor r15, r14
    r15 = v52211;

    // 0x18144550d: xor r15, r9
    r15 = 0xf1df08f5acf0e66e;

    // 0x181445520: xor rdx, rdi
    rdx = v52253;

    // 0x181445527: xor rdx, r9
    rdx = 0xfddc777f16339eb4;

    // 0x181445537: or rax, rcx
    rax = 0xff7ffefffffdbff9;

    // 0x18144553a: not sil
    rsi = 0xfe;

    // 0x181445540: and cl, sil
    rcx = 0xfb7bfeffffd59f00;

    // 0x181445543: xor r11b, cl
    r11 = 0x0;

    // 0x1803b3496: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x34;
    *(uint64_t*)0x7fff001fee38 = 0x1803b349b;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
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
    *(uint8_t*)0x7fff001fee7f = t413;
    *(uint8_t*)0x7fff001fee7e = t414;
    *(uint8_t*)0x7fff001fee7d = t415;
    *(uint8_t*)0x7fff001fee7c = t416;
    *(uint8_t*)0x7fff001fee7b = t417;
    *(uint8_t*)0x7fff001fee7a = t418;
    *(uint8_t*)0x7fff001fee79 = t419;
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
    *(uint8_t*)0x7fff001fee27 = t420;
    *(uint8_t*)0x7fff001fee26 = t421;
    *(uint8_t*)0x7fff001fee25 = t422;
    *(uint8_t*)0x7fff001fee24 = t423;
    *(uint8_t*)0x7fff001fee23 = t424;
    *(uint8_t*)0x7fff001fee22 = t425;
    *(uint8_t*)0x7fff001fee21 = t426;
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
    *(uint8_t*)0x7fff001feebf = t427;
    *(uint8_t*)0x7fff001feebe = t428;
    *(uint8_t*)0x7fff001feebd = t429;
    *(uint8_t*)0x7fff001feebc = t430;
    *(uint8_t*)0x7fff001feebb = t431;
    *(uint8_t*)0x7fff001feeba = t432;
    *(uint8_t*)0x7fff001feeb9 = t433;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t434;
    *(uint8_t*)0x7fff001feec6 = t435;
    *(uint8_t*)0x7fff001feec5 = t436;
    *(uint8_t*)0x7fff001feec4 = t437;
    *(uint8_t*)0x7fff001feec3 = t438;
    *(uint8_t*)0x7fff001feec2 = t439;
    *(uint8_t*)0x7fff001feec1 = t440;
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
    *(uint8_t*)0x7fff001feee7 = t441;
    *(uint8_t*)0x7fff001feee6 = t442;
    *(uint8_t*)0x7fff001feee5 = t443;
    *(uint8_t*)0x7fff001feee4 = t444;
    *(uint8_t*)0x7fff001feee3 = t445;
    *(uint8_t*)0x7fff001feee2 = t446;
    *(uint8_t*)0x7fff001feee1 = t447;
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
    *(uint8_t*)0x7fff001feeff = t448;
    *(uint8_t*)0x7fff001feefe = t449;
    *(uint8_t*)0x7fff001feefd = t450;
    *(uint8_t*)0x7fff001feefc = t451;
    *(uint8_t*)0x7fff001feefb = t452;
    *(uint8_t*)0x7fff001feefa = t453;
    *(uint8_t*)0x7fff001feef9 = t454;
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
    *(uint8_t*)0x7fff001fef0f = t455;
    *(uint8_t*)0x7fff001fef0e = t456;
    *(uint8_t*)0x7fff001fef0d = t457;
    *(uint8_t*)0x7fff001fef0c = t458;
    *(uint8_t*)0x7fff001fef0b = t459;
    *(uint8_t*)0x7fff001fef0a = t460;
    *(uint8_t*)0x7fff001fef09 = t461;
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
    *(uint8_t*)0x7fff001fef37 = t462;
    *(uint8_t*)0x7fff001fef36 = t463;
    *(uint8_t*)0x7fff001fef35 = t464;
    *(uint8_t*)0x7fff001fef34 = t465;
    *(uint8_t*)0x7fff001fef33 = t466;
    *(uint8_t*)0x7fff001fef32 = t467;
    *(uint8_t*)0x7fff001fef31 = t468;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t469;
    *(uint8_t*)0x7fff001fef66 = t470;
    *(uint8_t*)0x7fff001fef65 = t471;
    *(uint8_t*)0x7fff001fef64 = t472;
    *(uint8_t*)0x7fff001fef63 = t473;
    *(uint8_t*)0x7fff001fef62 = t474;
    *(uint8_t*)0x7fff001fef61 = t475;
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
    *(uint8_t*)0x7fff001fef7f = t476;
    *(uint8_t*)0x7fff001fef7e = t477;
    *(uint8_t*)0x7fff001fef7d = t478;
    *(uint8_t*)0x7fff001fef7c = t479;
    *(uint8_t*)0x7fff001fef7b = t480;
    *(uint8_t*)0x7fff001fef7a = t481;
    *(uint8_t*)0x7fff001fef79 = t482;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t483;
    *(uint8_t*)0x7fff001fefbe = t484;
    *(uint8_t*)0x7fff001fefbd = t485;
    *(uint8_t*)0x7fff001fefbc = t486;
    *(uint8_t*)0x7fff001fefbb = t487;
    *(uint8_t*)0x7fff001fefba = t488;
    *(uint8_t*)0x7fff001fefb9 = t489;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b34a5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ce930b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ce931c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ca73c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t483;
    *(uint8_t*)0x7fff001fee36 = t484;
    *(uint8_t*)0x7fff001fee35 = t485;
    *(uint8_t*)0x7fff001fee34 = t486;
    *(uint8_t*)0x7fff001fee33 = t487;
    *(uint8_t*)0x7fff001fee32 = t488;
    *(uint8_t*)0x7fff001fee31 = t489;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ca73d7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x180ca73f0: mov qword ptr [rbp - 0x288], rax
    *(uint64_t*)0x7fff001feba8 = v2805;

    // 0x180ca7411: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x180ca74f8: mov qword ptr [rbp - 0x2f8], rcx
    *(uint64_t*)0x7fff001feb38 = v3109;

    // 0x180ca753f: mov qword ptr [rbp - 0x2f0], rcx
    *(uint64_t*)0x7fff001feb40 = v3191;

    // 0x180ca7553: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v3046;

    // 0x180ca7576: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x96749a3f040e7c60;

    // 0x180ca75b6: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v3244;

    // 0x180ca75c6: mov qword ptr [rbp - 0x338], rdx
    *(uint64_t*)0x7fff001feaf8 = v3354;

    // 0x180ca75da: mov qword ptr [rbp - 0x2a8], rdx
    *(uint64_t*)0x7fff001feb88 = v3375;

    // 0x180ca75e6: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t490;
    *(uint8_t*)0x7fff001fed2e = t491;
    *(uint8_t*)0x7fff001fed2d = t492;
    *(uint8_t*)0x7fff001fed2c = t493;
    *(uint8_t*)0x7fff001fed2b = t494;
    *(uint8_t*)0x7fff001fed2a = t495;
    *(uint8_t*)0x7fff001fed29 = t496;
    *(uint64_t*)0x7fff001fed28 = v3388;

    // 0x180ca75f2: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v3401;

    // 0x180ca75fe: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v3414;

    // 0x180ca760a: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = t497;
    *(uint8_t*)0x7fff001feb5e = t498;
    *(uint8_t*)0x7fff001feb5d = t499;
    *(uint8_t*)0x7fff001feb5c = t500;
    *(uint8_t*)0x7fff001feb5b = t501;
    *(uint8_t*)0x7fff001feb5a = t502;
    *(uint8_t*)0x7fff001feb59 = t503;
    *(uint64_t*)0x7fff001feb58 = v3427;

    // 0x180ca7616: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = t504;
    *(uint8_t*)0x7fff001febfe = t505;
    *(uint8_t*)0x7fff001febfd = t506;
    *(uint8_t*)0x7fff001febfc = t507;
    *(uint8_t*)0x7fff001febfb = t508;
    *(uint8_t*)0x7fff001febfa = t509;
    *(uint8_t*)0x7fff001febf9 = t510;
    *(uint64_t*)0x7fff001febf8 = v3440;

    // 0x180ca7625: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = t511;
    *(uint8_t*)0x7fff001feb56 = t512;
    *(uint8_t*)0x7fff001feb55 = t513;
    *(uint8_t*)0x7fff001feb54 = t514;
    *(uint8_t*)0x7fff001feb53 = t515;
    *(uint8_t*)0x7fff001feb52 = t516;
    *(uint8_t*)0x7fff001feb51 = t517;
    *(uint64_t*)0x7fff001feb50 = v3453;

    // 0x180ca7634: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t518;
    *(uint8_t*)0x7fff001fecd6 = t519;
    *(uint8_t*)0x7fff001fecd5 = t520;
    *(uint8_t*)0x7fff001fecd4 = t521;
    *(uint8_t*)0x7fff001fecd3 = t522;
    *(uint8_t*)0x7fff001fecd2 = t523;
    *(uint8_t*)0x7fff001fecd1 = t524;
    *(uint64_t*)0x7fff001fecd0 = v3466;

    // 0x180ca7643: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = t525;
    *(uint8_t*)0x7fff001feb4e = t526;
    *(uint8_t*)0x7fff001feb4d = t527;
    *(uint8_t*)0x7fff001feb4c = t528;
    *(uint8_t*)0x7fff001feb4b = t529;
    *(uint8_t*)0x7fff001feb4a = t530;
    *(uint8_t*)0x7fff001feb49 = t531;
    *(uint64_t*)0x7fff001feb48 = v3479;

    // 0x180ca7652: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = t532;
    *(uint8_t*)0x7fff001febbe = t533;
    *(uint8_t*)0x7fff001febbd = t534;
    *(uint8_t*)0x7fff001febbc = t535;
    *(uint8_t*)0x7fff001febbb = t536;
    *(uint8_t*)0x7fff001febba = t537;
    *(uint8_t*)0x7fff001febb9 = t538;
    *(uint64_t*)0x7fff001febb8 = v3492;

    // 0x180ca7661: mov qword ptr [rbp - 0x308], rdx
    *(uint64_t*)0x7fff001feb28 = v3505;

    // 0x180ca7670: mov qword ptr [rbp - 0x300], rdx
    *(uint64_t*)0x7fff001feb30 = v3518;

    // 0x180ca767f: mov qword ptr [rbp - 0x2a0], rdx
    *(uint64_t*)0x7fff001feb90 = v3531;

    // 0x180ca768e: mov qword ptr [rbp - 0x298], rdx
    *(uint64_t*)0x7fff001feb98 = v3544;

    // 0x180ca769d: mov qword ptr [rbp - 0x330], rdx
    *(uint64_t*)0x7fff001feb00 = v3557;

    // 0x180ca76f1: movups xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001feae0 = 0x0;

    // 0x180ca7738: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3710;

    // 0x180ca7786: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3265;

    // 0x180ca77c1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3866;

    // 0x180ca77d5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3895;

    // 0x180ca77e6: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3918;

    // 0x180ca7828: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca782e: cmp r15b, al
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca7847: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3959;

    // 0x180ca785e: mov qword ptr [rbp - 0x290], r12
    *(uint64_t*)0x7fff001feba0 = v2673;

    // 0x180ca786f: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4128;

    // 0x180ca7893: mov dword ptr [rbp - 0x220], edx
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x180ca78a0: mov qword ptr [rbp - 0x320], rcx
    *(uint64_t*)0x7fff001feb10 = v4202;

    // 0x180ca78b1: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4224;

    // 0x180ca78c3: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4253;

    // 0x180ca78ce: cmp r15b, al
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca78db: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca78f7: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4150;

    // 0x180ca7908: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4380;

    // 0x180ca791f: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4370;

    // 0x180ca7938: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca793e: cmp r15b, al
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca7962: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v3837;

    // 0x180ca7979: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v4583;

    // 0x180ca79a5: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca79ab: cmp r15b, al
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca79b3: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4699;

    // 0x180ca7a40: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x23d565e184dcf258;

    // 0x180ca7a5d: mov qword ptr [rbp - 0x228], r9
    *(uint64_t*)0x7fff001fec08 = v4728;

    // 0x180ca7a8f: mov qword ptr [rbp - 0x230], rdi
    *(uint64_t*)0x7fff001fec00 = v4869;

    // 0x180ca7aa2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7fe17f5cc3416164;

    // 0x180ca7aeb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x24c8b528abbb5dd3;

    // 0x180ca7b1c: mov dword ptr [rbp - 0x1e8], edx
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x180ca7b38: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca7b43: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca7b49: mov qword ptr [rbp - 0x208], rsi
    *(uint64_t*)0x7fff001fec28 = v5235;

    // 0x180ca7b80: mov qword ptr [rbp - 0x328], rcx
    *(uint64_t*)0x7fff001feb08 = v5331;

    // 0x180ca7b98: cmp r15b, r8b
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca7ba1: mov dword ptr [rbp - 0x218], esi
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x180ca7ba7: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca7bb0: mov dword ptr [rbp - 0x200], eax
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x180ca7c06: mov dword ptr [rbp - 0x258], r8d
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x180ca7c0d: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca7c12: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca7c1a: mov dword ptr [rbp - 0x254], eax
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x180ca7c23: mov dword ptr [rbp - 0x1d8], eax
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x180ca7c4b: mov qword ptr [rbp - 0x210], rcx
    *(uint64_t*)0x7fff001fec20 = v5639;

    // 0x180ca7c86: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca7c8c: cmp r15b, al
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca7c94: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5763;

    // 0x180ca7cc5: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v5829;

    // 0x180ca7cee: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca7cf4: cmp r15b, al
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca7cfd: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5943;

    // 0x180ca7d2b: mov qword ptr [rbp - 0x1f0], rcx
    *(uint64_t*)0x7fff001fec40 = v5989;

    // 0x180ca7d54: cmp al, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca7d5d: cmp r15b, r13b
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca7d66: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v6091;

    // 0x180ca7da0: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v6157;

    // 0x180ca7dee: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca7dfc: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca7e04: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v6320;

    // 0x180ca7e28: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v6250;

    // 0x180ca7e69: cmp r15b, r8b
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca7e72: mov qword ptr [rbp - 0x198], rbx
    *(uint64_t*)0x7fff001fec98 = v6480;

    // 0x180ca7e79: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca7e81: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v6514;

    // 0x180ca7eda: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v6556;

    // 0x180ca7f10: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v6673;

    // 0x180ca7f23: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcbe73afd63c21a0;

    // 0x180ca7f29: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180ca7f6a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1c4733c87f7bcb58;

    // 0x180ca7f8b: mov dword ptr [rbp - 0x1e0], ecx
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180ca7fa3: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca7fa9: cmp r15b, al
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca7fb0: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180ca7fd4: cmp r15b, r12b
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca7fde: mov dword ptr [rbp - 0x250], edx
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x180ca7fe4: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca7fee: mov dword ptr [rbp - 0x24c], edx
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x180ca8000: mov qword ptr [rbp - 0x280], rax
    *(uint64_t*)0x7fff001febb0 = v7059;

    // 0x180ca8033: mov qword ptr [rbp - 0x1d0], rdi
    *(uint64_t*)0x7fff001fec60 = v7122;

    // 0x180ca805e: cmp r15b, dl
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca806d: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca8075: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v7249;

    // 0x180ca80a4: mov qword ptr [rbp - 0x2d0], rcx
    *(uint64_t*)0x7fff001feb60 = v7313;

    // 0x180ca80df: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v7399;

    // 0x180ca80fd: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca8102: cmp r15b, r12b
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca810b: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v7487;

    // 0x180ca8158: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca8166: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca8170: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v7654;

    // 0x180ca81de: mov qword ptr [rbp - 0x1b0], rdx
    *(uint64_t*)0x7fff001fec80 = v7791;

    // 0x180ca81e5: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca81eb: cmp r15b, r9b
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca81f5: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v7841;

    // 0x180ca8225: mov qword ptr [rbp - 0x1c8], rdx
    *(uint64_t*)0x7fff001fec68 = v7904;

    // 0x180ca823c: cmp r15b, r8b
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca8245: mov qword ptr [rbp - 0x318], rax
    *(uint64_t*)0x7fff001feb18 = v7954;

    // 0x180ca824c: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca8257: mov qword ptr [rbp - 0x310], rax
    *(uint64_t*)0x7fff001feb20 = v7988;

    // 0x180ca8265: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v8003;

    // 0x180ca8292: mov qword ptr [rbp - 0x2b8], rdx
    *(uint64_t*)0x7fff001feb78 = v8063;

    // 0x180ca82ba: cmp r15b, al
    *(bytes<0>*)<sym> = 0x6;

    // 0x180ca82c7: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca82cf: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v8179;

    // 0x180ca835a: mov qword ptr [rbp - 0x1c0], r11
    *(uint64_t*)0x7fff001fec70 = v8300;

    // 0x180ca836d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2fb12a59db3ddf84;

    // 0x180ca83bf: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf4f50a10101a335;

    // 0x180ca83d8: mov qword ptr [rbp - 0x2b0], rsi
    *(uint64_t*)0x7fff001feb80 = v8221;

    // 0x180ca8414: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2f15dfdc2c37cc6a;

    // 0x180ca841d: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x180ca8462: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9286443448bf70ee;

    // 0x180ca8468: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180ca84b0: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8739;

    // 0x180ca84f0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8799;

    // 0x180ca854f: mov qword ptr [rbp - 0x2c8], rcx
    *(uint64_t*)0x7fff001feb68 = v8899;

    // 0x180ca8605: mov qword ptr [rbp - 0x2c0], r13
    *(uint64_t*)0x7fff001feb70 = v9123;

    // 0x180ca861d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9151;

    // 0x180ca8632: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v9173;

    // 0x180ca863b: mov dword ptr [rbp - 0x244], ecx
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x180ca8646: mov dword ptr [rbp - 0x240], ecx
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x180ca8659: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca8667: mov dword ptr [rbp - 0x1b8], edx
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x180ca8671: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca8689: mov dword ptr [rbp - 0x23c], eax
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x180ca8697: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v8795;

    // 0x180ca86a0: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca86ad: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca86e0: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v9439;

    // 0x180ca87d8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x10098b976551be88;

    // 0x180ca881b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6894d4faa8d43f62;

    // 0x180ca8860: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2d2f3ed5c9812a3b;

    // 0x180ca8879: mov qword ptr [rbp - 0x218], rcx
    *(uint64_t*)0x7fff001fec18 = v9962;

    // 0x180ca8a1c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbe5131f76d86dbc5;

    // 0x180ca8a41: mov qword ptr [rbp - 0x200], rcx
    *(uint64_t*)0x7fff001fec30 = v10452;

    // 0x180ca8bcd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x103447ed429727cc;

    // 0x180ca8c11: cmp r9, rax
    *(bytes<0>*)<sym> = 0xee9b3cd566e4e301;

    // 0x180ca8c55: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb9496f0b9dc4c3e;

    // 0x180ca8c95: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc2244b60f51dc345;

    // 0x180ca8cd6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9e45d62c25c10a32;

    // 0x180ca8d27: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11294;

    // 0x180ca8d39: mov qword ptr [rbp - 0x1e8], rdi
    *(uint64_t*)0x7fff001fec48 = v11311;

    // 0x180ca8d4e: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v11328;

    // 0x180ca8d67: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t539;
    *(uint8_t*)0x7fff001fec46 = t540;
    *(uint8_t*)0x7fff001fec45 = t541;
    *(uint8_t*)0x7fff001fec44 = t542;
    *(uint8_t*)0x7fff001fec43 = t543;
    *(uint8_t*)0x7fff001fec42 = t544;
    *(uint8_t*)0x7fff001fec41 = t545;
    *(uint64_t*)0x7fff001fec40 = v11355;

    // 0x180ca8d7f: mov dword ptr [rbp - 0x94], ecx
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x180ca8d9b: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v11378;

    // 0x180ca8da6: mov qword ptr [rbp - 0x1e0], r8
    *(uint64_t*)0x7fff001fec50 = v11426;

    // 0x180ca8daf: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca8dcf: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca8dde: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca8f2c: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca8f3b: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca8f5c: mov qword ptr [rbp - 0x1d8], r8
    *(uint64_t*)0x7fff001fec58 = v11980;

    // 0x180ca8f72: mov qword ptr [rbp - 0x1c8], r11
    *(uint64_t*)0x7fff001fec68 = v12002;

    // 0x180ca8f7c: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca8f91: mov qword ptr [rbp - 0x1d0], r8
    *(uint64_t*)0x7fff001fec60 = v12038;

    // 0x180ca90e4: mov qword ptr [rbp - 0x1b0], r13
    *(uint64_t*)0x7fff001fec80 = v12442;

    // 0x180ca90ef: mov qword ptr [rbp - 0x1b8], r12
    *(uint64_t*)0x7fff001fec78 = v12457;

    // 0x180ca9110: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v12484;

    // 0x180ca915c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdea65047b3b2f1fc;

    // 0x180ca91e3: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v12716;

    // 0x180ca9241: mov qword ptr [rbp - 0x220], r14
    *(uint64_t*)0x7fff001fec10 = v12830;

    // 0x180ca9262: mov qword ptr [rbp - 0x228], r13
    *(uint64_t*)0x7fff001fec08 = v12877;

    // 0x180ca9298: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180ca92c9: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v13008;

    // 0x180ca9304: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v13077;

    // 0x180ca931d: mov qword ptr [rbp - 0x230], rdi
    *(uint64_t*)0x7fff001fec00 = v13108;

    // 0x180ca9329: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v13123;

    // 0x180ca9351: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v13168;

    // 0x180ca9381: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v13220;

    // 0x180ca938f: mov ecx, eax
    *(bytes<0>*)<sym> = t546;

    // 0x180ca93ce: mov ecx, eax
    *(bytes<0>*)<sym> = t547;

    // 0x180ca93e7: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180ca940a: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v13405;

    // 0x180ca9424: cmp r10, rax
    *(bytes<0>*)<sym> = t548;

    // 0x180ca942a: mov r14d, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x180ca942d: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = t549;

    // 0x180ca9456: mov ecx, eax
    *(bytes<0>*)<sym> = t550;

    // 0x180ca9478: cmp r15, rax
    *(bytes<0>*)<sym> = t551;

    // 0x180ca947f: mov dword ptr [rbp - 0x8c], r8d
    *(uint8_t*)0x7fff001feda4 = t552;
    *(uint32_t*)0x7fff001feda4 = t553;

    // 0x180ca94a9: mov ecx, eax
    *(bytes<0>*)<sym> = t554;

    // 0x180ca94c4: cmp r15, rax
    *(bytes<0>*)<sym> = t555;

    // 0x180ca94ca: mov r15d, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x180ca94cd: mov dword ptr [rbp - 0x1a0], ecx
    *(uint32_t*)0x7fff001fec90 = t556;

    // 0x180ca94f6: mov ecx, eax
    *(bytes<0>*)<sym> = t557;

    // 0x180ca94fb: mov eax, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x180ca94fe: and eax, r15d
    *(bytes<0>*)<sym> = t558;

    // 0x180ca9507: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v13709;

    // 0x180ca9522: mov qword ptr [rbp - 0x210], r10
    *(uint8_t*)0x7fff001fec27 = t559;
    *(uint8_t*)0x7fff001fec26 = t560;
    *(uint8_t*)0x7fff001fec25 = t561;
    *(uint8_t*)0x7fff001fec24 = t562;
    *(uint8_t*)0x7fff001fec23 = t563;
    *(uint8_t*)0x7fff001fec22 = t564;
    *(uint8_t*)0x7fff001fec21 = t565;
    *(uint64_t*)0x7fff001fec20 = v13742;

    // 0x180ca9581: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb3 = 0x7d;
    *(uint8_t*)0x7fff001fedb2 = 0xd9;
    *(uint8_t*)0x7fff001fedb1 = 0xe9;
    *(uint64_t*)0x7fff001fedb0 = v13866;

    // 0x180ca9599: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13898;

    // 0x180ca95db: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca9607: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca9631: mov qword ptr [rbp - 0x1f8], r10
    *(uint64_t*)0x7fff001fec38 = v13950;

    // 0x180ca9645: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca9685: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca96e2: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca970e: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca9742: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca9782: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca97f0: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca9826: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca985d: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca98a7: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca9904: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca9935: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca9970: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca99b1: mov ecx, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x180ca9a03: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v15235;

    // 0x180ca9a75: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v13889;

    // 0x180ca9aa3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v15418;

    // 0x180ca9aee: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v15524;

    // 0x180ca9b4d: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v15591;

    // 0x180ca9b5f: mov ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t549;

    // 0x180ca9b68: mov edx, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t553;

    // 0x180ca9b85: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v15722;

    // 0x180ca9b94: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v15780;

    // 0x180ca9b9b: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v15799;

    // 0x180ca9c11: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca9c1b: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ca9c4b: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca9ca9: cmp dword ptr [rbp - 0x94], r11d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ca9cb6: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ca9cdc: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca9cf6: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca9d7a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t567;
    *(uint8_t*)0x7fff001fee0e = t568;
    *(uint8_t*)0x7fff001fee0d = t569;
    *(uint8_t*)0x7fff001fee0c = t570;
    *(uint8_t*)0x7fff001fee0b = t571;
    *(uint8_t*)0x7fff001fee0a = t572;
    *(uint8_t*)0x7fff001fee09 = t573;
    *(uint64_t*)0x7fff001fee08 = v16452;

    // 0x180ca9dde: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = t574;
    *(uint8_t*)0x7fff001febfe = t575;
    *(uint8_t*)0x7fff001febfd = t576;
    *(uint8_t*)0x7fff001febfc = t577;
    *(uint8_t*)0x7fff001febfb = t578;
    *(uint8_t*)0x7fff001febfa = t579;
    *(uint8_t*)0x7fff001febf9 = t580;
    *(uint64_t*)0x7fff001febf8 = v16580;

    // 0x180ca9e2b: cmp r12d, dword ptr [rbp - 0x240]
    *(bytes<0>*)<sym> = 0x28;

    // 0x180ca9e45: cmp ebx, dword ptr [rbp - 0x244]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca9e62: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v16725;

    // 0x180ca9ebe: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v16578;

    // 0x180ca9ec8: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t581;
    *(uint8_t*)0x7fff001fee1e = t582;
    *(uint8_t*)0x7fff001fee1d = t583;
    *(uint8_t*)0x7fff001fee1c = t584;
    *(uint8_t*)0x7fff001fee1b = t585;
    *(uint8_t*)0x7fff001fee1a = t586;
    *(uint8_t*)0x7fff001fee19 = t587;
    *(uint64_t*)0x7fff001fee18 = v16872;

    // 0x180ca9eff: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v16942;

    // 0x180ca9f32: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t588;
    *(uint8_t*)0x7fff001fedae = t589;
    *(uint8_t*)0x7fff001fedad = t590;
    *(uint8_t*)0x7fff001fedac = t591;
    *(uint8_t*)0x7fff001fedab = t592;
    *(uint8_t*)0x7fff001fedaa = t593;
    *(uint8_t*)0x7fff001feda9 = t594;
    *(uint64_t*)0x7fff001feda8 = v16997;

    // 0x180ca9fb5: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t595;
    *(uint8_t*)0x7fff001fedfe = t596;
    *(uint8_t*)0x7fff001fedfd = t597;
    *(uint8_t*)0x7fff001fedfc = t598;
    *(uint8_t*)0x7fff001fedfb = t599;
    *(uint8_t*)0x7fff001fedfa = t600;
    *(uint8_t*)0x7fff001fedf9 = t601;
    *(uint64_t*)0x7fff001fedf8 = v17167;

    // 0x180ca9ff1: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t602;
    *(uint8_t*)0x7fff001fedc6 = t603;
    *(uint8_t*)0x7fff001fedc5 = t604;
    *(uint8_t*)0x7fff001fedc4 = t605;
    *(uint8_t*)0x7fff001fedc3 = t606;
    *(uint8_t*)0x7fff001fedc2 = t607;
    *(uint8_t*)0x7fff001fedc1 = t608;
    *(uint64_t*)0x7fff001fedc0 = v17235;

    // 0x180caa0e9: mov qword ptr [rbp - 0x160], r14
    *(uint64_t*)0x7fff001fecd0 = v17552;

    // 0x180caa0f3: mov qword ptr [rbp - 0x138], r15
    *(uint64_t*)0x7fff001fecf8 = v17571;

    // 0x180caa365: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v18286;

    // 0x180caa499: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v18659;

    // 0x180caa6c7: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v19327;

    // 0x180caa7e5: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x180caa8fb: mov dword ptr [rbp - 0x178], ecx
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x180caab27: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x180caac46: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v20972;

    // 0x180caad57: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v21287;

    // 0x180caae68: mov dword ptr [rbp - 0x140], edx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x180caaf7d: mov dword ptr [rbp - 0x180], ecx
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x180cab095: mov dword ptr [rbp - 0x128], ecx
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x180cab1a7: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180cab324: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v23058;

    // 0x180cab332: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v23079;

    // 0x180cab342: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v23100;

    // 0x180cab876: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cab881: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffe00100000000;

    // 0x180cab8f6: cmp rdi, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cab8ff: test r12, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cab90e: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xffffe00000000001;

    // 0x180cab91c: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = 0x43;
    *(uint8_t*)0x7fff001fee46 = 0xe9;
    *(uint8_t*)0x7fff001fee45 = 0x69;
    *(uint8_t*)0x7fff001fee44 = 0x33;
    *(uint8_t*)0x7fff001fee43 = 0x7d;
    *(uint8_t*)0x7fff001fee42 = 0xd9;
    *(uint8_t*)0x7fff001fee41 = 0xe9;
    *(uint64_t*)0x7fff001fee40 = v24956;

    // 0x180cab923: mov qword ptr [r10 + 0x20], rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v24969;

    // 0x180cab92b: mov qword ptr [r10 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v24982;

    // 0x180cab933: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t609;
    *(uint8_t*)0x7fff001fee7e = t610;
    *(uint8_t*)0x7fff001fee7d = t611;
    *(uint8_t*)0x7fff001fee7c = t612;
    *(uint8_t*)0x7fff001fee7b = t613;
    *(uint8_t*)0x7fff001fee7a = t614;
    *(uint8_t*)0x7fff001fee79 = t615;
    *(uint64_t*)0x7fff001fee78 = v24995;

    // 0x180cab93e: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t616;
    *(uint8_t*)0x7fff001feebe = t617;
    *(uint8_t*)0x7fff001feebd = t618;
    *(uint8_t*)0x7fff001feebc = t619;
    *(uint8_t*)0x7fff001feebb = t620;
    *(uint8_t*)0x7fff001feeba = t621;
    *(uint8_t*)0x7fff001feeb9 = t622;
    *(uint64_t*)0x7fff001feeb8 = v25008;

    // 0x180cab946: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t623;
    *(uint8_t*)0x7fff001feec6 = t624;
    *(uint8_t*)0x7fff001feec5 = t625;
    *(uint8_t*)0x7fff001feec4 = t626;
    *(uint8_t*)0x7fff001feec3 = t627;
    *(uint8_t*)0x7fff001feec2 = t628;
    *(uint8_t*)0x7fff001feec1 = t629;
    *(uint64_t*)0x7fff001feec0 = v25021;

    // 0x180cab954: mov qword ptr [r10 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t630;
    *(uint8_t*)0x7fff001feee6 = t631;
    *(uint8_t*)0x7fff001feee5 = t632;
    *(uint8_t*)0x7fff001feee4 = t633;
    *(uint8_t*)0x7fff001feee3 = t634;
    *(uint8_t*)0x7fff001feee2 = t635;
    *(uint8_t*)0x7fff001feee1 = t636;
    *(uint64_t*)0x7fff001feee0 = v25034;

    // 0x180cab95f: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t637;
    *(uint8_t*)0x7fff001fef0e = t638;
    *(uint8_t*)0x7fff001fef0d = t639;
    *(uint8_t*)0x7fff001fef0c = t640;
    *(uint8_t*)0x7fff001fef0b = t641;
    *(uint8_t*)0x7fff001fef0a = t642;
    *(uint8_t*)0x7fff001fef09 = t643;
    *(uint64_t*)0x7fff001fef08 = v25047;

    // 0x180cab96a: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t644;
    *(uint8_t*)0x7fff001fef66 = t645;
    *(uint8_t*)0x7fff001fef65 = t646;
    *(uint8_t*)0x7fff001fef64 = t647;
    *(uint8_t*)0x7fff001fef63 = t648;
    *(uint8_t*)0x7fff001fef62 = t649;
    *(uint8_t*)0x7fff001fef61 = t650;
    *(uint64_t*)0x7fff001fef60 = v25060;

    // 0x180cab978: mov qword ptr [r10 + 0x148], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v25073;

    // 0x180caba19: mov qword ptr [r10 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v25267;

    // 0x180caba86: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v25399;

    // 0x180cabaaf: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v25466;

    // 0x180cabab7: mov qword ptr [r12 + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v25458;

    // 0x180cabaec: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v25519;

    // 0x180cabb8c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf8;
    *(uint8_t*)0x7fff001fefde = 0x3c;
    *(uint8_t*)0x7fff001fefdd = 0x5b;
    *(uint8_t*)0x7fff001fefdc = 0x84;
    *(uint8_t*)0x7fff001fefdb = 0x9;
    *(uint8_t*)0x7fff001fefda = 0x6a;
    *(uint8_t*)0x7fff001fefd9 = 0x2f;
    *(uint64_t*)0x7fff001fefd8 = v25672;

    // 0x18144053c: push rbp
    *(uint8_t*)0x7fff001fee37 = t651;
    *(uint8_t*)0x7fff001fee36 = t652;
    *(uint8_t*)0x7fff001fee35 = t653;
    *(uint8_t*)0x7fff001fee34 = t654;
    *(uint8_t*)0x7fff001fee33 = t655;
    *(uint8_t*)0x7fff001fee32 = t656;
    *(uint8_t*)0x7fff001fee31 = t657;
    *(uint64_t*)0x7fff001fee30 = v25869;

    // 0x181440547: mov qword ptr [rbp - 0x320], r12
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x7f;
    *(uint8_t*)0x7fff001feb14 = 0xff;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x1f;
    *(uint8_t*)0x7fff001feb11 = 0xee;
    *(uint64_t*)0x7fff001feb10 = v25401;

    // 0x1814405b3: mov qword ptr [rbp - 0x1b8], rbx
    *(uint64_t*)0x7fff001fec78 = v25982;

    // 0x181440613: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v26100;

    // 0x18144062a: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v25926;

    // 0x18144065e: mov qword ptr [rbp - 0x1f8], rdx
    *(uint64_t*)0x7fff001fec38 = v26073;

    // 0x181440677: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v26221;

    // 0x1814406c6: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbb8cda0b884222af;

    // 0x1814406cc: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v26329;

    // 0x1814406dd: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v26346;

    // 0x1814406f8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa6cd1bcade398d85;

    // 0x1814406ff: mov qword ptr [rbp - 0x398], rdi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v26387;

    // 0x181440712: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa6cd1bcade398d86;

    // 0x181440718: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v26417;

    // 0x181440726: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v25907;

    // 0x18144072d: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v26443;

    // 0x181440747: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v26498;

    // 0x181440757: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4e91f2badf444611;

    // 0x18144075d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v26534;

    // 0x18144076d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1590c27b4d27dbea;

    // 0x181440773: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v26564;

    // 0x1814407a2: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xf8;
    *(uint8_t*)0x7fff001fed5e = 0x3c;
    *(uint8_t*)0x7fff001fed5d = 0x5b;
    *(uint8_t*)0x7fff001fed5c = 0x84;
    *(uint8_t*)0x7fff001fed5b = 0x9;
    *(uint8_t*)0x7fff001fed5a = 0x6a;
    *(uint8_t*)0x7fff001fed59 = 0x2f;
    *(uint64_t*)0x7fff001fed58 = v25911;

    // 0x1814407be: mov ecx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x1814407ed: mov ecx, eax
    *(bytes<0>*)<sym> = t659;

    // 0x18144080c: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t660;
    *(uint8_t*)0x7fff001fec46 = t661;
    *(uint8_t*)0x7fff001fec45 = t662;
    *(uint8_t*)0x7fff001fec44 = t663;
    *(uint8_t*)0x7fff001fec43 = t664;
    *(uint8_t*)0x7fff001fec42 = t665;
    *(uint8_t*)0x7fff001fec41 = t666;
    *(uint64_t*)0x7fff001fec40 = v26741;

    // 0x181440824: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t667;
    *(uint8_t*)0x7fff001feda6 = t668;
    *(uint8_t*)0x7fff001feda5 = t669;
    *(uint8_t*)0x7fff001feda4 = t670;
    *(uint8_t*)0x7fff001feda3 = t671;
    *(uint8_t*)0x7fff001feda2 = t672;
    *(uint8_t*)0x7fff001feda1 = t673;
    *(uint64_t*)0x7fff001feda0 = v26585;

    // 0x181440847: mov ecx, eax
    *(bytes<0>*)<sym> = t674;

    // 0x181440859: mov qword ptr [rbp - 0x2f0], r11
    *(uint8_t*)0x7fff001feb47 = t675;
    *(uint8_t*)0x7fff001feb46 = t676;
    *(uint8_t*)0x7fff001feb45 = t677;
    *(uint8_t*)0x7fff001feb44 = t678;
    *(uint8_t*)0x7fff001feb43 = t679;
    *(uint8_t*)0x7fff001feb42 = t680;
    *(uint8_t*)0x7fff001feb41 = t681;
    *(uint64_t*)0x7fff001feb40 = v26691;

    // 0x181440870: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = t682;
    *(uint8_t*)0x7fff001feb86 = t683;
    *(uint8_t*)0x7fff001feb85 = t684;
    *(uint8_t*)0x7fff001feb84 = t685;
    *(uint8_t*)0x7fff001feb83 = t686;
    *(uint8_t*)0x7fff001feb82 = t687;
    *(uint8_t*)0x7fff001feb81 = t688;
    *(uint64_t*)0x7fff001feb80 = v26861;

    // 0x18144089e: mov ecx, eax
    *(bytes<0>*)<sym> = t689;

    // 0x1814408bc: cmp r11, rax
    *(bytes<0>*)<sym> = t690;

    // 0x1814408c2: mov qword ptr [rbp - 0x268], rcx
    *(uint64_t*)0x7fff001febc8 = v26968;

    // 0x181440900: mov ecx, eax
    *(bytes<0>*)<sym> = t691;

    // 0x181440928: mov ecx, eax
    *(bytes<0>*)<sym> = t692;

    // 0x181440941: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t693;
    *(uint8_t*)0x7fff001fed96 = t694;
    *(uint8_t*)0x7fff001fed95 = t695;
    *(uint8_t*)0x7fff001fed94 = t696;
    *(uint8_t*)0x7fff001fed93 = t697;
    *(uint8_t*)0x7fff001fed92 = t698;
    *(uint8_t*)0x7fff001fed91 = t699;
    *(uint64_t*)0x7fff001fed90 = v26983;

    // 0x181440971: mov ecx, eax
    *(bytes<0>*)<sym> = t700;

    // 0x18144098d: mov qword ptr [rbp - 0x2c8], rdx
    *(uint8_t*)0x7fff001feb6f = t701;
    *(uint8_t*)0x7fff001feb6e = t702;
    *(uint8_t*)0x7fff001feb6d = t703;
    *(uint8_t*)0x7fff001feb6c = t704;
    *(uint8_t*)0x7fff001feb6b = t705;
    *(uint8_t*)0x7fff001feb6a = t706;
    *(uint8_t*)0x7fff001feb69 = t707;
    *(uint64_t*)0x7fff001feb68 = v27099;

    // 0x1814409dd: mov ecx, eax
    *(bytes<0>*)<sym> = t708;

    // 0x1814409f9: cmp r15, rax
    *(bytes<0>*)<sym> = t709;

    // 0x181440a04: movzx eax, r10b
    *(bytes<0>*)<sym> = t710;
    *(bytes<0>*)<sym> = t711;

    // 0x181440a08: and ecx, eax
    *(bytes<0>*)<sym> = t712;

    // 0x181440a0a: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = t713;
    *(uint8_t*)0x7fff001feb26 = t714;
    *(uint8_t*)0x7fff001feb25 = t715;
    *(uint8_t*)0x7fff001feb24 = t716;
    *(uint8_t*)0x7fff001feb23 = t717;
    *(uint8_t*)0x7fff001feb22 = t718;
    *(uint8_t*)0x7fff001feb21 = t719;
    *(uint64_t*)0x7fff001feb20 = v27339;

    // 0x181440a1e: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v27378;

    // 0x181440a28: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t720;
    *(uint8_t*)0x7fff001feb4e = t721;
    *(uint8_t*)0x7fff001feb4d = t722;
    *(uint8_t*)0x7fff001feb4c = t723;
    *(uint8_t*)0x7fff001feb4b = t724;
    *(uint8_t*)0x7fff001feb4a = t725;
    *(uint8_t*)0x7fff001feb49 = t726;
    *(uint64_t*)0x7fff001feb48 = v27391;

    // 0x181440a77: mov qword ptr [rbp - 0x3d0], rsi
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v27450;

    // 0x181440a86: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v27465;

    // 0x181440aa6: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x1;
    *(uint8_t*)0x7fff001fea53 = 0x7f;
    *(uint8_t*)0x7fff001fea52 = 0xff;
    *(uint8_t*)0x7fff001fea51 = 0xb6;
    *(uint64_t*)0x7fff001fea50 = v27488;

    // 0x181440ab7: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x43;
    *(uint8_t*)0x7fff001feaa6 = 0xe9;
    *(uint8_t*)0x7fff001feaa5 = 0x69;
    *(uint8_t*)0x7fff001feaa4 = 0x33;
    *(uint8_t*)0x7fff001feaa3 = 0x7d;
    *(uint8_t*)0x7fff001feaa2 = 0xd9;
    *(uint8_t*)0x7fff001feaa1 = 0xe9;
    *(uint64_t*)0x7fff001feaa0 = v27509;

    // 0x181440ac2: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t727;
    *(uint8_t*)0x7fff001feca6 = t728;
    *(uint8_t*)0x7fff001feca5 = t729;
    *(uint8_t*)0x7fff001feca4 = t730;
    *(uint8_t*)0x7fff001feca3 = t731;
    *(uint8_t*)0x7fff001feca2 = t732;
    *(uint8_t*)0x7fff001feca1 = t733;
    *(uint64_t*)0x7fff001feca0 = v27522;

    // 0x181440acd: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v27535;

    // 0x181440ad8: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v27548;

    // 0x181440ae3: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v27561;

    // 0x181440af2: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = t734;
    *(uint8_t*)0x7fff001feb76 = t735;
    *(uint8_t*)0x7fff001feb75 = t736;
    *(uint8_t*)0x7fff001feb74 = t737;
    *(uint8_t*)0x7fff001feb73 = t738;
    *(uint8_t*)0x7fff001feb72 = t739;
    *(uint8_t*)0x7fff001feb71 = t740;
    *(uint64_t*)0x7fff001feb70 = v27576;

    // 0x181440b00: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = t741;
    *(uint8_t*)0x7fff001feb5e = t742;
    *(uint8_t*)0x7fff001feb5d = t743;
    *(uint8_t*)0x7fff001feb5c = t744;
    *(uint8_t*)0x7fff001feb5b = t745;
    *(uint8_t*)0x7fff001feb5a = t746;
    *(uint8_t*)0x7fff001feb59 = t747;
    *(uint64_t*)0x7fff001feb58 = v27589;

    // 0x181440b0e: mov qword ptr [rbp - 0x3b8], r9
    *(uint8_t*)0x7fff001fea7f = t748;
    *(uint8_t*)0x7fff001fea7e = t749;
    *(uint8_t*)0x7fff001fea7d = t750;
    *(uint8_t*)0x7fff001fea7c = t751;
    *(uint8_t*)0x7fff001fea7b = t752;
    *(uint8_t*)0x7fff001fea7a = t753;
    *(uint8_t*)0x7fff001fea79 = t754;
    *(uint64_t*)0x7fff001fea78 = v27602;

    // 0x181440b1c: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = t755;
    *(uint8_t*)0x7fff001feb66 = t756;
    *(uint8_t*)0x7fff001feb65 = t757;
    *(uint8_t*)0x7fff001feb64 = t758;
    *(uint8_t*)0x7fff001feb63 = t759;
    *(uint8_t*)0x7fff001feb62 = t760;
    *(uint8_t*)0x7fff001feb61 = t761;
    *(uint64_t*)0x7fff001feb60 = v27615;

    // 0x181440b2a: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = t762;
    *(uint8_t*)0x7fff001feb56 = t763;
    *(uint8_t*)0x7fff001feb55 = t764;
    *(uint8_t*)0x7fff001feb54 = t765;
    *(uint8_t*)0x7fff001feb53 = t766;
    *(uint8_t*)0x7fff001feb52 = t767;
    *(uint8_t*)0x7fff001feb51 = t768;
    *(uint64_t*)0x7fff001feb50 = v27628;

    // 0x181440b38: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = t769;
    *(uint8_t*)0x7fff001feb2e = t770;
    *(uint8_t*)0x7fff001feb2d = t771;
    *(uint8_t*)0x7fff001feb2c = t772;
    *(uint8_t*)0x7fff001feb2b = t773;
    *(uint8_t*)0x7fff001feb2a = t774;
    *(uint8_t*)0x7fff001feb29 = t775;
    *(uint64_t*)0x7fff001feb28 = v27641;

    // 0x181440b46: mov qword ptr [rbp - 0x3c8], rax
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v27654;

    // 0x181440b54: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v27667;

    // 0x181440bcb: mov qword ptr [rbp - 0x300], rcx
    *(uint64_t*)0x7fff001feb30 = v27784;

    // 0x181440be9: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fea30 = v27804;

    // 0x181440bf0: mov qword ptr [rbp - 0x2f8], rdx
    *(uint64_t*)0x7fff001feb38 = v27804;

    // 0x181440c50: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001fea30 = v27918;

    // 0x181440c93: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fea30 = v27825;

    // 0x181440cd6: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint8_t*)0x7fff001fea38 = 0x0;
    *(uint128_t*)0x7fff001fea30 = 0x0;

    // 0x181440d1c: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fea37 = 0x54;
    *(uint8_t*)0x7fff001fea36 = 0xc6;
    *(uint8_t*)0x7fff001fea35 = 0x31;
    *(uint8_t*)0x7fff001fea34 = 0x1a;
    *(uint64_t*)0x7fff001fea30 = v27918;

    // 0x181440d4b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x4e91f2badf444612;

    // 0x181440d55: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v28229;

    // 0x181440d9e: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v28309;

    // 0x181440ddb: mov qword ptr [rbp - 0x2a0], rcx
    *(uint64_t*)0x7fff001feb90 = v28342;

    // 0x181440e09: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0xaa;
    *(uint8_t*)0x7fff001fee1a = 0x61;
    *(uint8_t*)0x7fff001fee19 = 0xf8;
    *(uint64_t*)0x7fff001fee18 = v28411;

    // 0x181440e20: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v28436;

    // 0x181440e2b: mov qword ptr [rbp - 0x290], rsi
    *(uint64_t*)0x7fff001feba0 = v28451;

    // 0x181440e3f: mov qword ptr [rbp - 0x298], rsi
    *(uint64_t*)0x7fff001feb98 = v28468;

    // 0x181440e4c: mov qword ptr [rbp - 0x1d8], rsi
    *(uint64_t*)0x7fff001fec58 = v28495;

    // 0x181440e66: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v28532;

    // 0x181440e6d: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v28547;

    // 0x181440e92: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440e9d: cmp dl, bl
    *(bytes<0>*)<sym> = 0xff;

    // 0x181440eb8: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v28667;

    // 0x181440ecd: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v28583;

    // 0x181440ed9: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v28723;

    // 0x181440eed: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440ef7: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440f05: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0xff;

    // 0x181440f12: test dil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x181440f3a: mov qword ptr [rbp - 0x158], r14
    *(uint64_t*)0x7fff001fecd8 = v28884;

    // 0x181440f6d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v28949;

    // 0x181440faa: cmp dil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440fbb: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440fc5: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440fe0: cmp sil, r12b
    *(bytes<0>*)<sym> = 0xf7;

    // 0x181441001: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x18144100e: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0xdd;

    // 0x181441020: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x1d;

    // 0x18144102e: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x181441034: mov dword ptr [rbp - 0x374], ecx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint32_t*)0x7fff001feabc = 0x0;

    // 0x18144103d: mov dword ptr [rbp - 0x370], esi
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x0;
    *(uint32_t*)0x7fff001feac0 = 0x0;

    // 0x181441056: mov dword ptr [rbp - 0x378], eax
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint8_t*)0x7fff001feab8 = 0x0;
    *(uint32_t*)0x7fff001feab8 = 0x0;

    // 0x1814411c7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v29810;

    // 0x181441209: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v29922;

    // 0x181441213: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v28396;

    // 0x181441231: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v29982;

    // 0x18144124c: mov dword ptr [rbp - 0x100], edi
    *(uint32_t*)0x7fff001fed30 = 0xaa61;

    // 0x181441258: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441266: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v30064;

    // 0x181441275: cmp al, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x18144128c: mov qword ptr [rbp - 0x218], rcx
    *(uint64_t*)0x7fff001fec18 = v30129;

    // 0x1814412aa: mov qword ptr [rbp - 0x220], rax
    *(uint64_t*)0x7fff001fec10 = v30177;

    // 0x1814412c2: cmp r10b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814412cb: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814412d9: cmp sil, r13b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1814412e5: test r9b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x181441300: mov qword ptr [rbp - 0x160], r10
    *(uint64_t*)0x7fff001fecd0 = v30323;

    // 0x181441314: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x54;
    *(uint64_t*)0x7fff001fecf0 = v30344;

    // 0x181441345: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v30416;

    // 0x18144135c: cmp r14b, al
    *(bytes<0>*)<sym> = 0xdf;

    // 0x18144136f: cmp dil, sil
    *(bytes<0>*)<sym> = 0xd7;

    // 0x181441378: test r8b, 0x3f
    *(bytes<0>*)<sym> = 0x29;

    // 0x18144139a: mov byte ptr [rbp - 0x75], r9b
    *(uint8_t*)0x7fff001fedbb = 0x0;

    // 0x1814413a3: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0xdf;

    // 0x1814413b3: cmp al, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1814413bd: cmp r8b, sil
    *(bytes<0>*)<sym> = 0xd7;

    // 0x1814413c0: mov byte ptr [rbp - 0x74], r8b
    *(uint8_t*)0x7fff001fedbc = 0x0;

    // 0x1814413cc: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x17;

    // 0x1814413da: cmp al, r8b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1814413e1: mov dword ptr [rbp - 0x368], eax
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint8_t*)0x7fff001feac8 = 0x0;
    *(uint32_t*)0x7fff001feac8 = 0x0;

    // 0x1814413eb: mov dword ptr [rbp - 0x36c], ecx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint32_t*)0x7fff001feac4 = 0x0;

    // 0x1814413fb: mov dword ptr [rbp - 0x364], edx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint32_t*)0x7fff001feacc = 0x0;

    // 0x1814414c2: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v30954;

    // 0x181441567: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v30972;

    // 0x18144158c: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x15;
    *(uint8_t*)0x7fff001fecda = 0x4c;
    *(uint8_t*)0x7fff001fecd9 = 0x3f;
    *(uint64_t*)0x7fff001fecd8 = v31196;

    // 0x1814415f4: mov qword ptr [rbp - 0x218], r15
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x15;
    *(uint64_t*)0x7fff001fec18 = v31315;

    // 0x181441606: mov byte ptr [rbp - 0x72], r9b
    *(uint8_t*)0x7fff001fedbe = 0x0;

    // 0x181441649: cmp al, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x181441654: cmp dil, dl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x18144167c: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x96a3030;

    // 0x18144169a: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x181441758: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x181441769: mov byte ptr [rbp - 0x76], dl
    *(uint8_t*)0x7fff001fedba = 0xa1;

    // 0x18144185c: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x54c6311a;

    // 0x181441877: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v32217;

    // 0x181441896: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v32264;

    // 0x1814418bc: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814418c2: mov byte ptr [rbp - 0x77], r10b
    *(uint8_t*)0x7fff001fedb9 = 0x0;

    // 0x1814418c6: cmp r10b, bl
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1814418dc: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0xa;
    *(uint8_t*)0x7fff001fec0a = 0x98;
    *(uint8_t*)0x7fff001fec09 = 0xc6;
    *(uint64_t*)0x7fff001fec08 = v32369;

    // 0x1814418f7: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x54;
    *(uint8_t*)0x7fff001febe2 = 0xc6;
    *(uint8_t*)0x7fff001febe1 = 0x30;
    *(uint64_t*)0x7fff001febe0 = v32399;

    // 0x18144190c: mov qword ptr [rbp - 0x200], rcx
    *(uint64_t*)0x7fff001fec30 = v32430;

    // 0x181441924: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144192e: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144193f: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x18144194a: test dl, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x18144195a: mov qword ptr [rbp - 0x208], rdx
    *(uint64_t*)0x7fff001fec28 = v32560;

    // 0x181441983: mov qword ptr [rbp - 0x210], r11
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x54;
    *(uint8_t*)0x7fff001fec22 = 0xc6;
    *(uint8_t*)0x7fff001fec21 = 0x30;
    *(uint64_t*)0x7fff001fec20 = v32625;

    // 0x1814419af: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v32694;

    // 0x1814419c6: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814419d8: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814419e2: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814419fe: mov byte ptr [rbp - 0x73], sil
    *(uint8_t*)0x7fff001fedbd = 0x0;

    // 0x181441a02: cmp sil, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x181441a0a: cmp sil, dil
    *(bytes<0>*)<sym> = 0xe6;

    // 0x181441a15: mov qword ptr [rbp - 0x318], r11
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v32856;

    // 0x181441a27: mov byte ptr [rbp - 0x71], al
    *(uint8_t*)0x7fff001fedbf = 0x0;

    // 0x181441a35: cmp sil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441a3d: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441a49: cmp r14b, dl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x181441a54: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x3c;

    // 0x181441a65: mov dword ptr [rbp - 0x35c], eax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint32_t*)0x7fff001fead4 = 0x0;

    // 0x181441a79: mov dword ptr [rbp - 0x360], eax
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x181441bd1: mov qword ptr [rbp - 0x380], r8
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v33255;

    // 0x181441bf1: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181441c28: mov dword ptr [rbp - 0xe8], r14d
    *(uint32_t*)0x7fff001fed48 = 0x54c6;

    // 0x181441c4e: mov dword ptr [rbp - 0x248], ecx
    *(uint32_t*)0x7fff001febe8 = 0x54c63000;

    // 0x181441c66: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v33633;

    // 0x181441c84: mov qword ptr [rbp - 0x238], rax
    *(uint64_t*)0x7fff001febf8 = v33678;

    // 0x181441ca3: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441cb0: cmp r11b, cl
    *(bytes<0>*)<sym> = 0xfa;

    // 0x181441cce: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0xa;
    *(uint64_t*)0x7fff001fec88 = v33791;

    // 0x181441ce6: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v33831;

    // 0x181441d08: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441d12: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441d23: cmp dl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441d2e: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441d47: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v33990;

    // 0x181441d5b: mov qword ptr [rbp - 0x240], r13
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0xa;
    *(uint64_t*)0x7fff001febf0 = v34025;

    // 0x181441d7b: mov qword ptr [rbp - 0x288], rdi
    *(uint64_t*)0x7fff001feba8 = v34068;

    // 0x181441da5: cmp r8b, dl
    *(bytes<0>*)<sym> = 0xfa;

    // 0x181441db8: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0xed;

    // 0x181441dc2: test r11b, 0x3f
    *(bytes<0>*)<sym> = 0x13;

    // 0x181441dda: cmp r11b, sil
    *(bytes<0>*)<sym> = 0xfa;

    // 0x181441ded: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0xed;

    // 0x181441df4: mov dword ptr [rbp - 0x354], r10d
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint32_t*)0x7fff001feadc = 0x0;

    // 0x181441e04: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x2d;

    // 0x181441e1b: cmp r11b, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x181441e2c: cmp dl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441e36: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441e3c: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v34373;

    // 0x181441e57: mov dword ptr [rbp - 0x358], eax
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint32_t*)0x7fff001fead8 = 0x0;

    // 0x181441fd4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v34848;

    // 0x181441fed: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x181442013: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x181442144: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v35292;

    // 0x18144219e: mov qword ptr [rbp - 0x208], r8
    *(uint64_t*)0x7fff001fec28 = v35412;

    // 0x1814421f6: cmp bl, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x1814421ff: test r12b, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x18144220e: cmp r8b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442227: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v35629;

    // 0x1814422bb: mov qword ptr [rbp - 0x178], r9
    *(uint64_t*)0x7fff001fecb8 = v35871;

    // 0x1814422c9: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v35891;

    // 0x18144230e: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144231c: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v36010;

    // 0x181442332: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144233d: test r8b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442351: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v36071;

    // 0x18144235c: mov dword ptr [rbp - 0x60], r8d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x181442363: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442368: mov byte ptr [rbp - 0x6f], bl
    *(uint8_t*)0x7fff001fedc1 = 0x0;

    // 0x18144237a: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442387: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144239e: cmp r11b, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1814423b0: cmp cl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814423b7: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814423bd: mov dword ptr [rbp - 0x34c], eax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint32_t*)0x7fff001feae4 = 0x0;

    // 0x1814423d5: mov dword ptr [rbp - 0x350], eax
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint32_t*)0x7fff001feae0 = 0x0;

    // 0x181442547: mov dword ptr [rbp - 0x50], r8d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1814425d8: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814425e6: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442608: mov qword ptr [rbp - 0x248], r8
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v36994;

    // 0x181442635: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144263f: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144264d: cmp r13b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442658: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442670: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v37162;

    // 0x181442684: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v37197;

    // 0x1814426b7: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814426c7: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814426d4: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814426ef: mov dword ptr [rbp - 0x340], r11d
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x1814426f9: mov byte ptr [rbp - 0x6d], bl
    *(uint8_t*)0x7fff001fedc3 = 0x0;

    // 0x1814426fc: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144270f: mov byte ptr [rbp - 0x6e], dl
    *(uint8_t*)0x7fff001fedc2 = 0x0;

    // 0x181442712: cmp bl, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x181442723: cmp bl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442729: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442734: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442740: test r9b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442752: mov dword ptr [rbp - 0x344], eax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x181442769: mov dword ptr [rbp - 0x348], eax
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x18144283f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v37810;

    // 0x1814428ce: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v37828;

    // 0x18144292e: cmp byte ptr [rbp - 0x118], r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442940: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144296b: mov byte ptr [rbp - 0x22], r10b
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x181442979: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v38205;

    // 0x181442980: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144298a: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442996: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814429a5: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814429ba: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v38315;

    // 0x1814429cc: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v38344;

    // 0x1814429e2: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v38379;

    // 0x1814429f3: mov byte ptr [rbp - 0x6c], dil
    *(uint8_t*)0x7fff001fedc4 = 0x4f;

    // 0x181442a05: mov qword ptr [rbp - 0x3a8], r9
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x9;
    *(uint8_t*)0x7fff001fea8a = 0x6a;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v38432;

    // 0x181442a31: mov byte ptr [rbp - 0x6b], al
    *(uint8_t*)0x7fff001fedc5 = 0x0;

    // 0x181442a3f: mov dword ptr [rbp - 0x33c], eax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x181442b7e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v38850;

    // 0x181442be5: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v38972;

    // 0x181442c45: cmp al, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x181442c4e: test r11b, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x181442c5d: cmp r8b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442c71: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x181442cf7: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v39398;

    // 0x181442d38: mov byte ptr [rbp - 0x69], al
    *(uint8_t*)0x7fff001fedc7 = 0x0;

    // 0x181442d49: mov byte ptr [rbp - 0x6a], r9b
    *(uint8_t*)0x7fff001fedc6 = 0x0;

    // 0x181442d8d: mov dword ptr [rbp - 0x338], edx
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint32_t*)0x7fff001feaf8 = 0x0;

    // 0x181442db7: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v39680;

    // 0x181442dc5: mov dword ptr [rbp - 0x334], ebx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint32_t*)0x7fff001feafc = 0x0;

    // 0x181442dce: mov dword ptr [rbp - 0x330], r8d
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint32_t*)0x7fff001feb00 = 0x0;

    // 0x181442dd9: mov qword ptr [rbp - 0x3a0], rsi
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v39731;

    // 0x181442e09: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442e16: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442e33: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x181442e52: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442e5c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442e68: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442e74: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442e85: mov qword ptr [rbp - 0x178], r8
    *(uint64_t*)0x7fff001fecb8 = v40000;

    // 0x181442e95: mov byte ptr [rbp - 0x67], al
    *(uint8_t*)0x7fff001fedc9 = 0x0;

    // 0x181442e9b: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x181442eae: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v40063;

    // 0x181442ee3: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442ef4: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442efe: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442f1b: cmp dil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442f35: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x181442f42: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442f4f: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442f60: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x181442f66: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v40367;

    // 0x181442f70: mov dword ptr [rbp - 0x198], ecx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x181442f7c: mov dword ptr [rbp - 0x168], esi
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1814430d7: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v40657;

    // 0x1814430e2: mov byte ptr [rbp - 0x65], al
    *(uint8_t*)0x7fff001fedcb = 0x0;

    // 0x18144310a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v40894;

    // 0x181443142: mov byte ptr [rbp - 0x66], al
    *(uint8_t*)0x7fff001fedca = 0x0;

    // 0x181443147: mov dword ptr [rbp - 0x32c], ecx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x18144317a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181443186: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814431a1: mov qword ptr [rbp - 0x238], r10
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v41115;

    // 0x1814431cd: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814431d7: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814431e4: cmp r13b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814431f1: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144320f: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v41283;

    // 0x18144324f: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144325f: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181443268: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181443286: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181443296: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144329c: mov dword ptr [rbp - 0x194], esi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1814432a9: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814432b6: cmp dl, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1814432bc: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v41582;

    // 0x1814432cc: cmp cl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814432d6: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814432dc: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v41631;

    // 0x1814432f8: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x18144346a: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v41954;

    // 0x1814435c2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x9;
    *(uint8_t*)0x7fff001fed7a = 0x6a;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v42504;

    // 0x1814435df: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v42543;

    // 0x181443666: cmp cl, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x181443678: cmp dil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144367f: test al, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x18144369c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v42853;

    // 0x1814437c0: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814437cd: cmp eax, dword ptr [rbp - 0x334]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814438a8: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0xc6;
    *(uint8_t*)0x7fff001feb9e = 0x2d;
    *(uint8_t*)0x7fff001feb9d = 0x3d;
    *(uint8_t*)0x7fff001feb9c = 0xe5;
    *(uint8_t*)0x7fff001feb9b = 0xe0;
    *(uint8_t*)0x7fff001feb9a = 0x7a;
    *(uint8_t*)0x7fff001feb99 = 0x85;
    *(uint64_t*)0x7fff001feb98 = v43546;

    // 0x1814438c3: mov qword ptr [rbp - 0x1d0], r13
    *(uint64_t*)0x7fff001fec60 = v43533;

    // 0x1814438d7: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0xe6;
    *(uint8_t*)0x7fff001feb96 = 0xd3;
    *(uint8_t*)0x7fff001feb95 = 0xf2;
    *(uint8_t*)0x7fff001feb94 = 0x89;
    *(uint8_t*)0x7fff001feb93 = 0x50;
    *(uint8_t*)0x7fff001feb92 = 0x4a;
    *(uint8_t*)0x7fff001feb91 = 0xc8;
    *(uint64_t*)0x7fff001feb90 = v43599;

    // 0x181443921: mov dword ptr [rax + rcx], ebx
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint32_t*)0x7fff001fea30 = 0x0;

    // 0x18144393b: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x11;
    *(uint8_t*)0x7fff001feba6 = 0x42;
    *(uint8_t*)0x7fff001feba5 = 0x6e;
    *(uint8_t*)0x7fff001feba4 = 0x75;
    *(uint8_t*)0x7fff001feba3 = 0x54;
    *(uint8_t*)0x7fff001feba2 = 0xae;
    *(uint8_t*)0x7fff001feba1 = 0x32;
    *(uint64_t*)0x7fff001feba0 = v43710;

    // 0x18144394c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v43732;

    // 0x181443961: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v43758;

    // 0x181443994: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1814439aa: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814439c4: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v43912;

    // 0x1814439e0: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v43947;

    // 0x181443a02: mov qword ptr [rbp - 0x1d8], r15
    *(uint8_t*)0x7fff001fec5f = t776;
    *(uint8_t*)0x7fff001fec5e = t777;
    *(uint8_t*)0x7fff001fec5d = t778;
    *(uint8_t*)0x7fff001fec5c = t779;
    *(uint8_t*)0x7fff001fec5b = t780;
    *(uint8_t*)0x7fff001fec5a = t781;
    *(uint8_t*)0x7fff001fec59 = t782;
    *(uint64_t*)0x7fff001fec58 = v43978;

    // 0x181443a19: mov ecx, eax
    *(bytes<0>*)<sym> = t783;

    // 0x181443a35: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = t784;
    *(uint8_t*)0x7fff001fecc6 = t785;
    *(uint8_t*)0x7fff001fecc5 = t786;
    *(uint8_t*)0x7fff001fecc4 = t787;
    *(uint8_t*)0x7fff001fecc3 = t788;
    *(uint8_t*)0x7fff001fecc2 = t789;
    *(uint8_t*)0x7fff001fecc1 = t790;
    *(uint64_t*)0x7fff001fecc0 = v44036;

    // 0x181443a4a: mov ecx, eax
    *(bytes<0>*)<sym> = t791;

    // 0x181443a72: mov ecx, eax
    *(bytes<0>*)<sym> = t792;

    // 0x181443a97: mov ecx, eax
    *(bytes<0>*)<sym> = t793;

    // 0x181443acd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v44219;

    // 0x181443ba2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v44455;

    // 0x181443bc9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x21;
    *(uint8_t*)0x7fff001fece6 = 0xd;
    *(uint8_t*)0x7fff001fece5 = 0xa7;
    *(uint8_t*)0x7fff001fece4 = 0xc9;
    *(uint8_t*)0x7fff001fece3 = 0xd9;
    *(uint8_t*)0x7fff001fece2 = 0xa0;
    *(uint8_t*)0x7fff001fece1 = 0x24;
    *(uint64_t*)0x7fff001fece0 = v44489;

    // 0x181443c0d: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t794;
    *(uint8_t*)0x7fff001fecc6 = t795;
    *(uint8_t*)0x7fff001fecc5 = t796;
    *(uint8_t*)0x7fff001fecc4 = t797;
    *(uint8_t*)0x7fff001fecc3 = t798;
    *(uint8_t*)0x7fff001fecc2 = t799;
    *(uint8_t*)0x7fff001fecc1 = t800;
    *(uint64_t*)0x7fff001fecc0 = v44542;

    // 0x181443c35: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t801;
    *(uint8_t*)0x7fff001fec5e = t802;
    *(uint8_t*)0x7fff001fec5d = t803;
    *(uint8_t*)0x7fff001fec5c = t804;
    *(uint8_t*)0x7fff001fec5b = t805;
    *(uint8_t*)0x7fff001fec5a = t806;
    *(uint8_t*)0x7fff001fec59 = t807;
    *(uint64_t*)0x7fff001fec58 = v44584;

    // 0x181443c60: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = t808;
    *(uint8_t*)0x7fff001febae = t809;
    *(uint8_t*)0x7fff001febad = t810;
    *(uint8_t*)0x7fff001febac = t811;
    *(uint8_t*)0x7fff001febab = t812;
    *(uint8_t*)0x7fff001febaa = t813;
    *(uint8_t*)0x7fff001feba9 = t814;
    *(uint64_t*)0x7fff001feba8 = v44624;

    // 0x181443ca6: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v44666;

    // 0x181443cf4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v44778;

    // 0x181443cfb: or ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t815;

    // 0x181443cfe: and ebx, edx
    *(bytes<0>*)<sym> = t816;

    // 0x181443d00: mov qword ptr [rbp - 0x1e8], rbx
    *(uint8_t*)0x7fff001fec4f = t817;
    *(uint8_t*)0x7fff001fec4e = t818;
    *(uint8_t*)0x7fff001fec4d = t819;
    *(uint8_t*)0x7fff001fec4c = t820;
    *(uint8_t*)0x7fff001fec4b = t821;
    *(uint8_t*)0x7fff001fec4a = t822;
    *(uint8_t*)0x7fff001fec49 = t823;
    *(uint64_t*)0x7fff001fec48 = v44800;

    // 0x181443d7d: mov ecx, eax
    *(bytes<0>*)<sym> = t824;

    // 0x181443d82: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t825;
    *(uint8_t*)0x7fff001fec86 = t826;
    *(uint8_t*)0x7fff001fec85 = t827;
    *(uint8_t*)0x7fff001fec84 = t828;
    *(uint8_t*)0x7fff001fec83 = t829;
    *(uint8_t*)0x7fff001fec82 = t830;
    *(uint8_t*)0x7fff001fec81 = t831;
    *(uint64_t*)0x7fff001fec80 = v44937;

    // 0x181443da1: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t832;
    *(uint8_t*)0x7fff001fed96 = t833;
    *(uint8_t*)0x7fff001fed95 = t834;
    *(uint8_t*)0x7fff001fed94 = t835;
    *(uint8_t*)0x7fff001fed93 = t836;
    *(uint8_t*)0x7fff001fed92 = t837;
    *(uint8_t*)0x7fff001fed91 = t838;
    *(uint64_t*)0x7fff001fed90 = v44966;

    // 0x181443db8: mov ecx, eax
    *(bytes<0>*)<sym> = t839;

    // 0x181443dbd: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t840;
    *(uint8_t*)0x7fff001fec3e = t841;
    *(uint8_t*)0x7fff001fec3d = t842;
    *(uint8_t*)0x7fff001fec3c = t843;
    *(uint8_t*)0x7fff001fec3b = t844;
    *(uint8_t*)0x7fff001fec3a = t845;
    *(uint8_t*)0x7fff001fec39 = t846;
    *(uint64_t*)0x7fff001fec38 = v45002;

    // 0x181443de0: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x3;
    *(uint8_t*)0x7fff001feb7e = 0x9;
    *(uint8_t*)0x7fff001feb7d = 0x66;
    *(uint8_t*)0x7fff001feb7c = 0xaa;
    *(uint8_t*)0x7fff001feb7b = 0x38;
    *(uint8_t*)0x7fff001feb7a = 0x67;
    *(uint8_t*)0x7fff001feb79 = 0xa4;
    *(uint64_t*)0x7fff001feb78 = v45035;

    // 0x181443df4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v45056;

    // 0x181443dfb: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v45075;

    // 0x181443e11: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = t847;
    *(uint8_t*)0x7fff001fec46 = t848;
    *(uint8_t*)0x7fff001fec45 = t849;
    *(uint8_t*)0x7fff001fec44 = t850;
    *(uint8_t*)0x7fff001fec43 = t851;
    *(uint8_t*)0x7fff001fec42 = t852;
    *(uint8_t*)0x7fff001fec41 = t853;
    *(uint64_t*)0x7fff001fec40 = v45097;

    // 0x181443e2d: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v45141;

    // 0x181443e4c: mov qword ptr [rbp - 0x2b0], r9
    *(uint8_t*)0x7fff001feb87 = 0xf0;
    *(uint8_t*)0x7fff001feb86 = 0x49;
    *(uint8_t*)0x7fff001feb85 = 0x4a;
    *(uint8_t*)0x7fff001feb84 = 0x5b;
    *(uint8_t*)0x7fff001feb83 = 0xc7;
    *(uint8_t*)0x7fff001feb82 = 0xea;
    *(uint8_t*)0x7fff001feb81 = 0x85;
    *(uint64_t*)0x7fff001feb80 = v45172;

    // 0x181443e6a: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v45209;

    // 0x181443e85: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0xde;
    *(uint8_t*)0x7fff001fec66 = 0x83;
    *(uint8_t*)0x7fff001fec65 = 0xab;
    *(uint8_t*)0x7fff001fec64 = 0x81;
    *(uint8_t*)0x7fff001fec63 = 0x3d;
    *(uint8_t*)0x7fff001fec62 = 0x44;
    *(uint8_t*)0x7fff001fec61 = 0xc6;
    *(uint64_t*)0x7fff001fec60 = v45238;

    // 0x181443e9d: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v45273;

    // 0x181443eab: movzx ecx, r8b
    *(bytes<0>*)<sym> = t854;
    *(bytes<0>*)<sym> = t855;

    // 0x181443ec8: and r11d, ecx
    *(bytes<0>*)<sym> = t856;

    // 0x181443eea: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t857;
    *(uint8_t*)0x7fff001fec86 = t858;
    *(uint8_t*)0x7fff001fec85 = t859;
    *(uint8_t*)0x7fff001fec84 = t860;
    *(uint8_t*)0x7fff001fec83 = t861;
    *(uint8_t*)0x7fff001fec82 = t862;
    *(uint8_t*)0x7fff001fec81 = t863;
    *(uint64_t*)0x7fff001fec80 = v45333;

    // 0x181443f27: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t864;
    *(uint8_t*)0x7fff001fec3e = t865;
    *(uint8_t*)0x7fff001fec3d = t866;
    *(uint8_t*)0x7fff001fec3c = t867;
    *(uint8_t*)0x7fff001fec3b = t868;
    *(uint8_t*)0x7fff001fec3a = t869;
    *(uint8_t*)0x7fff001fec39 = t870;
    *(uint64_t*)0x7fff001fec38 = v45392;

    // 0x181443f8f: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = t871;
    *(uint8_t*)0x7fff001feb46 = t872;
    *(uint8_t*)0x7fff001feb45 = t873;
    *(uint8_t*)0x7fff001feb44 = t874;
    *(uint8_t*)0x7fff001feb43 = t875;
    *(uint8_t*)0x7fff001feb42 = t876;
    *(uint8_t*)0x7fff001feb41 = t877;
    *(uint64_t*)0x7fff001feb40 = v45514;

    // 0x181443fbc: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v45541;

    // 0x18144403d: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t878;
    *(uint8_t*)0x7fff001fec46 = t879;
    *(uint8_t*)0x7fff001fec45 = t880;
    *(uint8_t*)0x7fff001fec44 = t881;
    *(uint8_t*)0x7fff001fec43 = t882;
    *(uint8_t*)0x7fff001fec42 = t883;
    *(uint8_t*)0x7fff001fec41 = t884;
    *(uint64_t*)0x7fff001fec40 = v45750;

    // 0x18144404b: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v45306;

    // 0x1814440d1: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = t885;
    *(uint8_t*)0x7fff001feb6e = t886;
    *(uint8_t*)0x7fff001feb6d = t887;
    *(uint8_t*)0x7fff001feb6c = t888;
    *(uint8_t*)0x7fff001feb6b = t889;
    *(uint8_t*)0x7fff001feb6a = t890;
    *(uint8_t*)0x7fff001feb69 = t891;
    *(uint64_t*)0x7fff001feb68 = v45926;

    // 0x181444182: mov qword ptr [rbp - 0x2d8], r13
    *(uint8_t*)0x7fff001feb5f = t892;
    *(uint8_t*)0x7fff001feb5e = t893;
    *(uint8_t*)0x7fff001feb5d = t894;
    *(uint8_t*)0x7fff001feb5c = t895;
    *(uint8_t*)0x7fff001feb5b = t896;
    *(uint8_t*)0x7fff001feb5a = t897;
    *(uint8_t*)0x7fff001feb59 = t898;
    *(uint64_t*)0x7fff001feb58 = v46130;

    // 0x18144418c: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = t899;
    *(uint8_t*)0x7fff001febce = t900;
    *(uint8_t*)0x7fff001febcd = t901;
    *(uint8_t*)0x7fff001febcc = t902;
    *(uint8_t*)0x7fff001febcb = t903;
    *(uint8_t*)0x7fff001febca = t904;
    *(uint8_t*)0x7fff001febc9 = t905;
    *(uint64_t*)0x7fff001febc8 = v45838;

    // 0x1814441f0: mov qword ptr [rbp - 0x2d0], rsi
    *(uint8_t*)0x7fff001feb67 = t906;
    *(uint8_t*)0x7fff001feb66 = t907;
    *(uint8_t*)0x7fff001feb65 = t908;
    *(uint8_t*)0x7fff001feb64 = t909;
    *(uint8_t*)0x7fff001feb63 = t910;
    *(uint8_t*)0x7fff001feb62 = t911;
    *(uint8_t*)0x7fff001feb61 = t912;
    *(uint64_t*)0x7fff001feb60 = v46244;

    // 0x181444255: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = t913;
    *(uint8_t*)0x7fff001feb4e = t914;
    *(uint8_t*)0x7fff001feb4d = t915;
    *(uint8_t*)0x7fff001feb4c = t916;
    *(uint8_t*)0x7fff001feb4b = t917;
    *(uint8_t*)0x7fff001feb4a = t918;
    *(uint8_t*)0x7fff001feb49 = t919;
    *(uint64_t*)0x7fff001feb48 = v46423;

    // 0x181444266: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t920;
    *(uint8_t*)0x7fff001fee16 = t921;
    *(uint8_t*)0x7fff001fee15 = t922;
    *(uint8_t*)0x7fff001fee14 = t923;
    *(uint8_t*)0x7fff001fee13 = t924;
    *(uint8_t*)0x7fff001fee12 = t925;
    *(uint8_t*)0x7fff001fee11 = t926;
    *(uint64_t*)0x7fff001fee10 = v46449;

    // 0x1814442fc: mov qword ptr [rbp - 0x2e0], r9
    *(uint8_t*)0x7fff001feb57 = t927;
    *(uint8_t*)0x7fff001feb56 = t928;
    *(uint8_t*)0x7fff001feb55 = t929;
    *(uint8_t*)0x7fff001feb54 = t930;
    *(uint8_t*)0x7fff001feb53 = t931;
    *(uint8_t*)0x7fff001feb52 = t932;
    *(uint8_t*)0x7fff001feb51 = t933;
    *(uint64_t*)0x7fff001feb50 = v46577;

    // 0x18144430b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x18144438f: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x89;
    *(uint8_t*)0x7fff001fecfa = 0x9c;
    *(uint8_t*)0x7fff001fecf9 = 0xd6;
    *(uint64_t*)0x7fff001fecf8 = v46744;

    // 0x18144440c: mov qword ptr [rbp - 0x308], rdi
    *(uint8_t*)0x7fff001feb2f = t934;
    *(uint8_t*)0x7fff001feb2e = t935;
    *(uint8_t*)0x7fff001feb2d = t936;
    *(uint8_t*)0x7fff001feb2c = t937;
    *(uint8_t*)0x7fff001feb2b = t938;
    *(uint8_t*)0x7fff001feb2a = t939;
    *(uint8_t*)0x7fff001feb29 = t940;
    *(uint64_t*)0x7fff001feb28 = v46885;

    // 0x1814444fb: mov qword ptr [rbp - 0x300], r15
    *(uint8_t*)0x7fff001feb37 = t941;
    *(uint8_t*)0x7fff001feb36 = t942;
    *(uint8_t*)0x7fff001feb35 = t943;
    *(uint8_t*)0x7fff001feb34 = t944;
    *(uint8_t*)0x7fff001feb33 = t945;
    *(uint8_t*)0x7fff001feb32 = t946;
    *(uint8_t*)0x7fff001feb31 = t947;
    *(uint64_t*)0x7fff001feb30 = v47187;

    // 0x181444516: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v47210;

    // 0x181444545: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x76;
    *(uint8_t*)0x7fff001fee02 = 0x63;
    *(uint8_t*)0x7fff001fee01 = 0xae;
    *(uint64_t*)0x7fff001fee00 = v47263;

    // 0x181444558: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v47293;

    // 0x181444563: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x1;
    *(uint8_t*)0x7fff001fee22 = 0xd9;
    *(uint8_t*)0x7fff001fee21 = 0x8e;
    *(uint64_t*)0x7fff001fee20 = v47315;

    // 0x181444588: cmp byte ptr [rbp - 6], al
    *(bytes<0>*)<sym> = 0xc5;

    // 0x18144459d: cmp byte ptr [rbp - 0x21], dl
    *(bytes<0>*)<sym> = 0xc5;

    // 0x1814445a3: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x3b;

    // 0x1814445fd: mov ecx, r12d
    *(bytes<0>*)<sym> = t948;

    // 0x181444626: mov ecx, r12d
    *(bytes<0>*)<sym> = t948;

    // 0x18144464f: mov ecx, r12d
    *(bytes<0>*)<sym> = t948;

    // 0x181444675: mov ecx, r12d
    *(bytes<0>*)<sym> = t948;

    // 0x181444691: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18144473c: mov dword ptr [rbp - 0x64], r11d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x181444756: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x89;
    *(uint8_t*)0x7fff001fed92 = 0x9c;
    *(uint8_t*)0x7fff001fed91 = 0xd6;
    *(uint64_t*)0x7fff001fed90 = v47956;

    // 0x181444770: mov byte ptr [rbp - 0x21], al
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x181444779: mov dword ptr [rbp - 0x2c0], edx
    *(uint8_t*)0x7fff001feb73 = 0x15;
    *(uint8_t*)0x7fff001feb72 = 0x4c;
    *(uint8_t*)0x7fff001feb71 = 0x3f;
    *(uint32_t*)0x7fff001feb70 = 0x154c3f00;

    // 0x1814447ad: cmp byte ptr [rbp - 0x75], al
    *(bytes<0>*)<sym> = 0xc5;

    // 0x1814447c7: cmp byte ptr [rbp - 0x74], dl
    *(bytes<0>*)<sym> = 0xc5;

    // 0x1814447cd: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x3b;

    // 0x1814449b0: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x6c;
    *(uint8_t*)0x7fff001fec52 = 0x6;
    *(uint8_t*)0x7fff001fec51 = 0x9;
    *(uint64_t*)0x7fff001fec50 = v48714;

    // 0x1814449d7: mov byte ptr [rbp - 5], sil
    *(uint8_t*)0x7fff001fee2b = 0x3;

    // 0x181444a3b: mov dword ptr [rbp - 0x98], r14d
    *(uint8_t*)0x7fff001fed9b = 0x89;
    *(uint8_t*)0x7fff001fed9a = 0x9c;
    *(uint8_t*)0x7fff001fed99 = 0xd6;
    *(uint32_t*)0x7fff001fed98 = 0x899cd6ea;

    // 0x181444a62: cmp byte ptr [rbp - 0xc8], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181444a7a: cmp byte ptr [rbp - 0x90], sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181444a88: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181444b32: mov byte ptr [rbp - 0x64], r15b
    *(uint8_t*)0x7fff001fedcc = 0x1;

    // 0x181444ca8: cmp byte ptr [rbp - 0x73], cl
    *(bytes<0>*)<sym> = 0xc5;

    // 0x181444cc4: cmp byte ptr [rbp - 0x71], bl
    *(bytes<0>*)<sym> = 0xc5;

    // 0x181444cca: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x3b;

    // 0x181444e6d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xea;

    // 0x181444e7f: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fed23 = 0x54;
    *(uint8_t*)0x7fff001fed22 = 0xc6;
    *(uint8_t*)0x7fff001fed21 = 0x30;
    *(uint32_t*)0x7fff001fed20 = 0x54c63000;

    // 0x181444ead: cmp byte ptr [rbp - 0xc8], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181444ecd: cmp byte ptr [rbp - 0x90], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181444ed6: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144505c: mov byte ptr [rbp - 6], r15b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x181445149: cmp r8b, dl
    *(bytes<0>*)<sym> = 0xc5;

    // 0x18144515f: cmp dil, r8b
    *(bytes<0>*)<sym> = 0xc5;

    // 0x18144516a: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x3b;

    // 0x181445361: mov byte ptr [rbp - 7], cl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x181445375: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v51875;

    // 0x181445383: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v51888;

    // 0x18144538f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v51908;

    // 0x1814453ad: cmp byte ptr [rbp - 0x6f], al
    *(bytes<0>*)<sym> = 0xc5;

    // 0x1814453c9: cmp byte ptr [rbp - 0x70], dl
    *(bytes<0>*)<sym> = 0xc5;

    // 0x1814453cf: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x3b;
```

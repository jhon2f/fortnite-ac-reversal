# Devirtualized pseudocode — chain bdll_1803d7e4c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d7e4c` |
| seed | `0xaed47c80de282d2b` |
| insns_emulated | `4000` |
| expected_insns | `2577` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dcd18` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2389 |
| raw mem_writes | 5131 |
| stmts after lifting | 4978 |
| constant-only writes before fold | 2755 |
| constant-only writes after fold  | 2755 |
| byte-stores coalesced | 354 |
| stmts killed by DCE | 1997 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.84 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dcd1a
```

## CSE common sub-expressions

```
    t1 = (v4736 - v4738)
    t2 = (v4740 + v4315)
    t3 = (v4785 - v4738)
    t4 = (v4776 + v4787)
    t5 = (v4797 - v4247)
    t6 = (v4821 + v4813)
    t7 = (v4833 - v4738)
    t8 = (v4728 + v4835)
    t9 = (v4859 + v4738)
   t10 = (v5147 - v4795)
   t11 = (v5175 + v4787)
   t12 = (v5182 - v5118)
   t13 = (v5212 + v5204)
   t14 = (v5139 + v4835)
   t15 = (v5118 + v4795)
   t16 = (v5334 - v5353)
   t17 = (v5369 - v5353)
   t18 = (v5392 + v5384)
   t19 = (v5410 - v5444)
   t20 = (v5446 + v5437)
   t21 = (v5462 + v5454)
   t22 = (v6079 ^ v6075)
   t23 = (v6081 * v6075)
   t24 = (v6092 >> 0x3c)
   t25 = (v6118 >> 0x2a)
   t26 = zext<?>(v6129)
   t27 = (v6122 >> (zext<64>(extract<7:0>(v6094)) & 0x3f))
   t28 = (v6132 ^ v6088)
   t29 = (v6139 * v6075)
   t30 = (v6152 ^ v6150)
   t31 = (v6154 * v6150)
   t32 = (v6165 >> 0x3c)
   t33 = (v6174 >> 0x2a)
   t34 = zext<?>(v6185)
   t35 = (v6178 >> (zext<64>(extract<7:0>(v6167)) & 0x3f))
   t36 = (v6188 ^ v6161)
   t37 = (v6195 * v6150)
   t38 = (v6202 ^ v6146)
   t39 = concat(0x0, ((v6279 == 1) ? 0x1 : 0x0))
   t40 = (v6298 ^ v6296)
   t41 = (v6300 * v6296)
   t42 = (v6311 >> 0x3c)
   t43 = (v6320 >> 0x2a)
   t44 = zext<?>(v6331)
   t45 = (v6324 >> (zext<64>(extract<7:0>(v6313)) & 0x3f))
   t46 = (v6334 ^ v6307)
   t47 = (v6358 * v6296)
   t48 = (v6365 ^ v6146)
   t49 = concat(0x0, ((v6384 == 1) ? 0x1 : 0x0))
   t50 = (v6394 ^ v6392)
   t51 = (v6396 * v6392)
   t52 = (v6407 >> 0x3c)
   t53 = (v6416 >> 0x2a)
   t54 = zext<?>(v6427)
   t55 = (v6420 >> (zext<64>(extract<7:0>(v6409)) & 0x3f))
   t56 = (v6430 ^ v6403)
   t57 = (v6437 * v6392)
   t58 = zext<?>(v6448)
   t59 = concat(extract<63:8>(v6449), (((v6279 == 1) ? 0x1 : 0x0) & ((v6384 == 1) ? 0x1 : 0x0)))
   t60 = concat(extract<63:8>(v6449), 0x0)
   t61 = (v6444 ^ v6146)
   t62 = concat(0x0, ((v6487 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v6491)
   t64 = (v6503 ^ v6501)
   t65 = (v6505 * v6501)
   t66 = (v6516 >> 0x3c)
   t67 = (v6525 >> 0x2a)
   t68 = zext<?>(v6538)
   t69 = (v6531 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
   t70 = (v6541 ^ v6527)
   t71 = (v6548 * v6501)
   t72 = (v6555 ^ v6146)
   t73 = (v6593 + v6574)
   t74 = (v7295 - v7288)
   t75 = (v7305 + v7297)
   t76 = (v7372 - v7357)
   t77 = (v7388 + v7380)
   t78 = (v7307 - v7357)
   t79 = (v7357 + v7288)
   t80 = (v7436 + v7428)
   t81 = (v7528 - v7521)
   t82 = (v7553 - v7540)
   t83 = (v7569 + v7561)
   t84 = (v7540 + v7521)
   t85 = (v7530 - v7540)
   t86 = (v7745 - v7363)
   t87 = (v7755 + v7747)
   t88 = (v7796 + v7790)
   t89 = zext<?>(v8054)
   t90 = concat(extract<63:8>(v8055), (((v6487 == 1) ? 0x1 : 0x0) & ((v6384 == 1) ? 0x1 : 0x0)))
   t91 = concat(extract<63:8>(v8055), 0x0)
   t92 = (0x10 + v11099)
   t93 = (v11103 & v11101)
   t94 = (v11127 >> 0x24)
   t95 = zext<?>(v11144)
   t96 = (v11145 << 0x24)
   t97 = (v11153 | v11105)
   t98 = (v11167 - v11160)
   t99 = -((v11099 + zext<?>(v11171)))
  t100 = (v11099 + zext<?>(v11223))
  t101 = zext<?>(v11241)
  t102 = zext<?>(v11244)
  t103 = (v11252 >> 0x1c)
  t104 = concat(0x0, ((v11270 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v11278)
  t106 = (v11287 << 0x1c)
  t107 = (v11245 | v11289)
  t108 = (v11303 >> 0x38)
  t109 = concat(extract<63:8>(v11279), ((v11328 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, (((v11270 == 1) ? 0x1 : 0x0) & ((v11328 == 1) ? 0x1 : 0x0)))
  t111 = concat(0x0, ((((v11270 == 1) ? 0x1 : 0x0) & ((v11328 == 1) ? 0x1 : 0x0)) + extract<7:0>(v11316)))
  t112 = (v11347 & v11296)
  t113 = zext<?>(v11357)
  t114 = (v11358 << 0x38)
  t115 = (v11349 | v11360)
  t116 = (v11385 - v11160)
  t117 = (v11417 - (v11099 + zext<?>(v11400)))
  t118 = (v11419 - zext<?>(v11440))
  t119 = (v11231 + zext<?>(v11464))
  t120 = (v11478 - v11160)
  t121 = -((v11099 + zext<?>(v11482)))
  t122 = (v11528 - zext<?>(v11522))
  t123 = (v11530 - zext<?>(v11540))
  t124 = (v11470 + zext<?>(v11564))
  t125 = (v11602 ^ v11600)
  t126 = (v11604 * v11600)
  t127 = (v11615 >> 0x3c)
  t128 = (v11643 >> 0x20)
  t129 = zext<?>(v11654)
  t130 = (v11647 >> (zext<64>(extract<7:0>(v11617)) & 0x3f))
  t131 = (v11666 ^ v11664)
  t132 = (v11668 * v11664)
  t133 = (v11679 >> 0x3c)
  t134 = (v11688 >> 0x20)
  t135 = zext<?>(v11699)
  t136 = (v11692 >> (zext<64>(extract<7:0>(v11681)) & 0x3f))
  t137 = (v11657 ^ v11611)
  t138 = (v11709 * v11600)
  t139 = (v11702 ^ v11675)
  t140 = (v11720 * v11664)
  t141 = (v11733 ^ v11731)
  t142 = (v11735 * v11731)
  t143 = (v11746 >> 0x3c)
  t144 = (v11755 >> 0x20)
  t145 = zext<?>(v11766)
  t146 = (v11759 >> (zext<64>(extract<7:0>(v11748)) & 0x3f))
  t147 = (v11769 ^ v11742)
  t148 = (v11776 * v11731)
  t149 = (v11716 ^ v11727)
  t150 = (v11805 + v11787)
  t151 = (v11783 ^ v11727)
  t152 = concat(0x0, ((v11837 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v11841)
  t154 = (v11853 ^ v11851)
  t155 = (v11866 * v11851)
  t156 = (v11877 >> 0x3c)
  t157 = (v11886 >> 0x20)
  t158 = zext<?>(v11897)
  t159 = (v11890 >> (zext<64>(extract<7:0>(v11879)) & 0x3f))
  t160 = (v11900 ^ v11873)
  t161 = (v11907 * v11851)
  t162 = (v11914 ^ v11727)
  t163 = concat(0x0, ((v11940 == 1) ? 0x1 : 0x0))
  t164 = (v11953 ^ v11951)
  t165 = (v11955 * v11951)
  t166 = (v11966 >> 0x3c)
  t167 = (v11975 >> 0x20)
  t168 = zext<?>(v11986)
  t169 = (v11979 >> (zext<64>(extract<7:0>(v11968)) & 0x3f))
  t170 = (v11989 ^ v11962)
  t171 = (v11996 * v11951)
  t172 = (v12003 ^ v11727)
  t173 = zext<?>(v12014)
  t174 = concat(0x0, ((v12046 == 1) ? 0x1 : 0x0))
  t175 = concat(extract<63:8>(v11842), 0x80)
  t176 = zext<?>(v12085)
  t177 = zext<?>(v12139)
  t178 = zext<?>(v12175)
  t179 = (v11807 * v12176)
  t180 = (v12209 - v12194)
  t181 = zext<?>(v12299)
  t182 = concat(extract<63:8>(v12022), 0x0)
  t183 = zext<?>(v12389)
  t184 = zext<?>(v12496)
  t185 = (v12526 - v12533)
  t186 = (v12549 + v12541)
  t187 = (v12589 ^ v12585)
  t188 = (v12591 * v12585)
  t189 = (v12602 >> 0x3c)
  t190 = (v12630 >> 0x12)
  t191 = zext<?>(v12641)
  t192 = (v12634 >> (zext<64>(extract<7:0>(v12604)) & 0x3f))
  t193 = (v12674 ^ v12672)
  t194 = (v12678 * v12672)
  t195 = (v12689 >> 0x3c)
  t196 = (v12698 >> 0x12)
  t197 = zext<?>(v12709)
  t198 = (v12702 >> (zext<64>(extract<7:0>(v12691)) & 0x3f))
  t199 = (v12644 ^ v12598)
  t200 = (v12719 * v12585)
  t201 = (v12712 ^ v12685)
  t202 = (v12730 * v12672)
  t203 = (v12767 - v12659)
  t204 = (v12726 ^ v12737)
  t205 = (v12803 ^ v12796)
  t206 = concat(0x0, ((v12817 == 1) ? 0x1 : 0x0))
  t207 = (v12845 ^ v12843)
  t208 = (v12847 * v12843)
  t209 = (v12858 >> 0x3c)
  t210 = (v12867 >> 0x12)
  t211 = zext<?>(v12878)
  t212 = (v12871 >> (zext<64>(extract<7:0>(v12860)) & 0x3f))
  t213 = (v12881 ^ v12854)
  t214 = (v13000 * v12843)
  t215 = (v13007 ^ v12737)
  t216 = (v13018 ^ v13011)
  t217 = concat(0x7fff001fed, ((v13025 == 1) ? 0x1 : 0x0))
  t218 = (v13046 ^ v13044)
  t219 = (v13048 * v13044)
  t220 = (v13059 >> 0x3c)
  t221 = (v13068 >> 0x12)
  t222 = zext<?>(v13079)
  t223 = (v13072 >> (zext<64>(extract<7:0>(v13061)) & 0x3f))
  t224 = (v13082 ^ v13055)
  t225 = (v13089 * v13044)
  t226 = zext<?>(v13100)
  t227 = concat(extract<63:8>(v13101), (((v12817 == 1) ? 0x1 : 0x0) & ((v13025 == 1) ? 0x1 : 0x0)))
  t228 = concat(extract<63:8>(v13101), 0x0)
  t229 = (v13096 ^ v12737)
  t230 = (v13124 ^ v13117)
  t231 = concat(0x0, ((v13138 == 1) ? 0x1 : 0x0))
  t232 = (v13162 ^ v13160)
  t233 = (v13164 * v13160)
  t234 = (v13175 >> 0x3c)
  t235 = (v13184 >> 0x12)
  t236 = zext<?>(v13195)
  t237 = (v13188 >> (zext<64>(extract<7:0>(v13177)) & 0x3f))
  t238 = (v13198 ^ v13171)
  t239 = (v13232 * v13160)
  t240 = (v13239 ^ v12737)
  t241 = (v13243 - v13261)
  t242 = (v13340 + v13284)
  t243 = (v13465 - v13457)
  t244 = (v13798 - v12651)
  t245 = (v13832 + v13824)
  t246 = (v13457 + v12890)
  t247 = (v13858 + v13850)
  t248 = zext<?>(v13926)
  t249 = zext<?>(v13934)
  t250 = zext<?>(v13962)
  t251 = zext<?>(v13981)
  t252 = (v13991 - v13989)
  t253 = zext<?>(v14001)
  t254 = (v14009 * v13993)
  t255 = (v14016 + v13989)
  t256 = (v14050 * v12916)
  t257 = (v14052 - v14043)
  t258 = (v14056 + v14064)
  t259 = (v14066 * v14074)
  t260 = (v14076 + v14043)
  t261 = (v14090 - v14080)
  t262 = (v14105 + v14097)
  t263 = (v12916 - v14080)
  t264 = (v14127 + v14064)
  t265 = (v14151 - v14080)
  t266 = (v14182 + v14174)
  t267 = (v14200 - v14080)
  t268 = (v14271 + v14263)
  t269 = (v14335 + v14327)
  t270 = (v14368 | v12812)
  t271 = (v14397 - v14399)
  t272 = (v14370 | v13020)
  t273 = concat(extract<63:8>(v14442), ((v14447 == 0) ? 0x1 : 0x0))
  t274 = concat(extract<63:8>(v14442), (((v14447 == 0) ? 0x1 : 0x0) | 0x1))
  t275 = concat(0x0, (0xd & (((v14447 == 0) ? 0x1 : 0x0) | 0x1)))
  t276 = zext<?>(v14466)
  t277 = (v14469 * v14401)
  t278 = (v14476 + v14399)
  t279 = (v14501 - v14503)
  t280 = (v14561 * v14505)
  t281 = (v14568 + v14503)
  t282 = -(v14503)
  t283 = -((v14499 + zext<?>(v14586)))
  t284 = zext<?>(v14602)
  t285 = concat(extract<63:8>(v14603), (((v12046 == 1) ? 0x1 : 0x0) & v11948))
  t286 = zext<?>(v14613)
  t287 = zext<?>(v14616)
  t288 = (v14635 * v14594)
  t289 = (v14617 * v14584)
  t290 = (v14572 + v14641)
  t291 = ((v14653 + v14499) + zext<?>(v14647))
  t292 = -(v14683)
  t293 = -((v14637 + zext<?>(v14687)))
  t294 = (v14703 - v14641)
  t295 = (v14713 - (v14637 + zext<?>(v14707)))
  t296 = (v14655 + zext<?>(v14733))
  t297 = (v14695 - zext<?>(v14776))
  t298 = (v14584 + v14774)
  t299 = ((v14594 + v14782) + zext<?>(v14792))
  t300 = (v14739 + zext<?>(v14827))
  t301 = zext<?>(v14843)
  t302 = concat(extract<63:8>(v14844), (((v13138 == 1) ? 0x1 : 0x0) & ((v13025 == 1) ? 0x1 : 0x0)))
  t303 = concat(extract<63:8>(v14844), 0x0)
  t304 = (v14889 + v14774)
  t305 = ((v14899 + v14782) + zext<?>(v14893))
  t306 = (v14901 - zext<?>(v14931))
  t307 = (v14833 + zext<?>(v14977))
  t308 = (v14774 + v11480)
  t309 = ((v14782 + v11501) + zext<?>(v15036))
  t310 = (v15042 - zext<?>(v15069))
  t311 = zext<?>(v15083)
  t312 = (v15075 - zext<?>(v15088))
  t313 = zext<?>(v15102)
  t314 = (v14983 + zext<?>(v15126))
  t315 = zext<?>(v15140)
  t316 = -(v15250)
  t317 = -(zext<?>(v15254))
  t318 = -(v15248)
  t319 = -(zext<?>(v15289))
  t320 = (v15331 * v15310)
  t321 = (v15329 * v15287)
  t322 = -(v15352)
  t323 = -((v15333 + zext<?>(v15356)))
  t324 = (v15252 - v15337)
  t325 = (v15262 - (v15333 + zext<?>(v15387)))
  t326 = (v15422 + zext<?>(v15405))
  t327 = (v15364 - zext<?>(v15499))
  t328 = (v15497 + v15287)
  t329 = ((v15505 + v15310) + zext<?>(v15515))
  t330 = (v15385 + v11239)
  t331 = (v15393 + zext<?>(v15541))
  t332 = (v15547 - zext<?>(v15568))
  t333 = (v15574 - zext<?>(v15584))
  t334 = (v15424 + zext<?>(v15639))
  t335 = (v15645 - zext<?>(v15655))
  t336 = zext<?>(v15681)
  t337 = (v15679 + v15337)
  t338 = ((v15687 + v15333) + zext<?>(v15708))
  t339 = (v15714 + zext<?>(v15737))
  t340 = (v15743 + zext<?>(v15753))
  t341 = (v15759 + zext<?>(v15769))
  t342 = (v15807 - v15805)
  t343 = (v15817 + v15809)
  t344 = (v15833 - v15805)
  t345 = (v15853 + v15851)
  t346 = (v15805 + v12890)
  t347 = (v15879 + v15871)
  t348 = (v15914 * v15916)
  t349 = (v15922 * v15916)
  t350 = (v15928 + v15924)
  t351 = (v15950 + v15942)
  t352 = (v15972 + v15964)
  t353 = (v15994 + v15986)
  t354 = (v16016 + v16008)
  t355 = (v15918 + v9879)
  t356 = (v16078 + v16070)
  t357 = (v16080 + v13872)
  t358 = zext<?>(v16170)
  t359 = zext<?>(v16181)
  t360 = (v16288 * v16286)
  t361 = (v16294 >> 0x20)
  t362 = (v16303 >> 0x3c)
  t363 = (v16296 >> (zext<64>(extract<7:0>(v16305)) & 0x3f))
  t364 = (v16312 ^ v16290)
  t365 = (v16319 * v16286)
  t366 = (v16326 ^ v16284)
  t367 = (v16337 * v16330)
  t368 = -(v16339)
  t369 = (v16355 * v16330)
  t370 = -(v16357)
  t371 = (v16373 * v16330)
  t372 = -(v16375)
  t373 = (v16391 * v16330)
  t374 = -(v16393)
  t375 = (v16409 * v16330)
  t376 = (v16415 ^ v16284)
  t377 = (v16417 ^ v16411)
  t378 = (v16431 * v16330)
  t379 = (v16437 - v16433)
  t380 = extract<63:56>(v2059)
  t381 = extract<55:48>(v2059)
  t382 = extract<47:40>(v2059)
  t383 = extract<39:32>(v2059)
  t384 = extract<31:24>(v2059)
  t385 = extract<23:16>(v2059)
  t386 = extract<15:8>(v2059)
  t387 = extract<63:56>(v2050)
  t388 = extract<55:48>(v2050)
  t389 = extract<47:40>(v2050)
  t390 = extract<39:32>(v2050)
  t391 = extract<31:24>(v2050)
  t392 = extract<23:16>(v2050)
  t393 = extract<15:8>(v2050)
  t394 = extract<63:56>(v2056)
  t395 = extract<55:48>(v2056)
  t396 = extract<47:40>(v2056)
  t397 = extract<39:32>(v2056)
  t398 = extract<31:24>(v2056)
  t399 = extract<23:16>(v2056)
  t400 = extract<15:8>(v2056)
  t401 = extract<63:56>(v2048)
  t402 = extract<55:48>(v2048)
  t403 = extract<47:40>(v2048)
  t404 = extract<39:32>(v2048)
  t405 = extract<31:24>(v2048)
  t406 = extract<23:16>(v2048)
  t407 = extract<15:8>(v2048)
  t408 = extract<63:56>(v2049)
  t409 = extract<55:48>(v2049)
  t410 = extract<47:40>(v2049)
  t411 = extract<39:32>(v2049)
  t412 = extract<31:24>(v2049)
  t413 = extract<23:16>(v2049)
  t414 = extract<15:8>(v2049)
  t415 = extract<63:56>(v2055)
  t416 = extract<55:48>(v2055)
  t417 = extract<47:40>(v2055)
  t418 = extract<39:32>(v2055)
  t419 = extract<31:24>(v2055)
  t420 = extract<23:16>(v2055)
  t421 = extract<15:8>(v2055)
  t422 = extract<63:56>(v2054)
  t423 = extract<55:48>(v2054)
  t424 = extract<47:40>(v2054)
  t425 = extract<39:32>(v2054)
  t426 = extract<31:24>(v2054)
  t427 = extract<23:16>(v2054)
  t428 = extract<15:8>(v2054)
  t429 = extract<63:56>(v2051)
  t430 = extract<55:48>(v2051)
  t431 = extract<47:40>(v2051)
  t432 = extract<39:32>(v2051)
  t433 = extract<31:24>(v2051)
  t434 = extract<23:16>(v2051)
  t435 = extract<15:8>(v2051)
  t436 = extract<63:56>(v2247)
  t437 = extract<55:48>(v2247)
  t438 = extract<47:40>(v2247)
  t439 = extract<39:32>(v2247)
  t440 = extract<31:24>(v2247)
  t441 = extract<23:16>(v2247)
  t442 = extract<15:8>(v2247)
  t443 = extract<63:56>(v2058)
  t444 = extract<55:48>(v2058)
  t445 = extract<47:40>(v2058)
  t446 = extract<39:32>(v2058)
  t447 = extract<31:24>(v2058)
  t448 = extract<23:16>(v2058)
  t449 = extract<15:8>(v2058)
  t450 = extract<63:56>(v2053)
  t451 = extract<55:48>(v2053)
  t452 = extract<47:40>(v2053)
  t453 = extract<39:32>(v2053)
  t454 = extract<31:24>(v2053)
  t455 = extract<23:16>(v2053)
  t456 = extract<15:8>(v2053)
  t457 = extract<63:56>(v2057)
  t458 = extract<55:48>(v2057)
  t459 = extract<47:40>(v2057)
  t460 = extract<39:32>(v2057)
  t461 = extract<31:24>(v2057)
  t462 = extract<23:16>(v2057)
  t463 = extract<15:8>(v2057)
  t464 = extract<63:56>(v2880)
  t465 = extract<55:48>(v2880)
  t466 = extract<47:40>(v2880)
  t467 = extract<39:32>(v2880)
  t468 = extract<31:24>(v2880)
  t469 = extract<23:16>(v2880)
  t470 = extract<15:8>(v2880)
  t471 = extract<63:56>(v2995)
  t472 = extract<55:48>(v2995)
  t473 = extract<47:40>(v2995)
  t474 = extract<39:32>(v2995)
  t475 = extract<31:24>(v2995)
  t476 = extract<23:16>(v2995)
  t477 = extract<15:8>(v2995)
  t478 = extract<63:56>(v3008)
  t479 = extract<55:48>(v3008)
  t480 = extract<47:40>(v3008)
  t481 = extract<39:32>(v3008)
  t482 = extract<31:24>(v3008)
  t483 = extract<23:16>(v3008)
  t484 = extract<15:8>(v3008)
  t485 = extract<63:56>(v3021)
  t486 = extract<55:48>(v3021)
  t487 = extract<47:40>(v3021)
  t488 = extract<39:32>(v3021)
  t489 = extract<31:24>(v3021)
  t490 = extract<23:16>(v3021)
  t491 = extract<15:8>(v3021)
  t492 = extract<63:56>(v3034)
  t493 = extract<55:48>(v3034)
  t494 = extract<47:40>(v3034)
  t495 = extract<39:32>(v3034)
  t496 = extract<31:24>(v3034)
  t497 = extract<23:16>(v3034)
  t498 = extract<15:8>(v3034)
  t499 = extract<63:56>(v3047)
  t500 = extract<55:48>(v3047)
  t501 = extract<47:40>(v3047)
  t502 = extract<39:32>(v3047)
  t503 = extract<31:24>(v3047)
  t504 = extract<23:16>(v3047)
  t505 = extract<15:8>(v3047)
  t506 = extract<63:56>(v3060)
  t507 = extract<55:48>(v3060)
  t508 = extract<47:40>(v3060)
  t509 = extract<39:32>(v3060)
  t510 = extract<31:24>(v3060)
  t511 = extract<23:16>(v3060)
  t512 = extract<15:8>(v3060)
  t513 = extract<63:56>(v3075)
  t514 = extract<55:48>(v3075)
  t515 = extract<47:40>(v3075)
  t516 = extract<39:32>(v3075)
  t517 = extract<31:24>(v3075)
  t518 = extract<23:16>(v3075)
  t519 = extract<15:8>(v3075)
  t520 = extract<63:56>(v3092)
  t521 = extract<55:48>(v3092)
  t522 = extract<47:40>(v3092)
  t523 = extract<39:32>(v3092)
  t524 = extract<31:24>(v3092)
  t525 = extract<23:16>(v3092)
  t526 = extract<15:8>(v3092)
  t527 = extract<63:56>(v3088)
  t528 = extract<55:48>(v3088)
  t529 = extract<47:40>(v3088)
  t530 = extract<39:32>(v3088)
  t531 = extract<31:24>(v3088)
  t532 = extract<23:16>(v3088)
  t533 = extract<15:8>(v3088)
  t534 = extract<63:56>(v3503)
  t535 = extract<55:48>(v3503)
  t536 = extract<47:40>(v3503)
  t537 = extract<39:32>(v3503)
  t538 = extract<31:24>(v3503)
  t539 = extract<23:16>(v3503)
  t540 = extract<15:8>(v3503)
  t541 = extract<63:56>(v3626)
  t542 = extract<55:48>(v3626)
  t543 = extract<47:40>(v3626)
  t544 = extract<39:32>(v3626)
  t545 = extract<31:24>(v3626)
  t546 = extract<23:16>(v3626)
  t547 = extract<15:8>(v3626)
  t548 = extract<63:56>(v4903)
  t549 = extract<55:48>(v4903)
  t550 = extract<47:40>(v4903)
  t551 = extract<39:32>(v4903)
  t552 = extract<31:24>(v4903)
  t553 = extract<23:16>(v4903)
  t554 = extract<15:8>(v4903)
  t555 = extract<63:56>(v5280)
  t556 = extract<55:48>(v5280)
  t557 = extract<47:40>(v5280)
  t558 = extract<39:32>(v5280)
  t559 = extract<31:24>(v5280)
  t560 = extract<23:16>(v5280)
  t561 = extract<15:8>(v5280)
  t562 = extract<63:56>(v5416)
  t563 = extract<55:48>(v5416)
  t564 = extract<47:40>(v5416)
  t565 = extract<39:32>(v5416)
  t566 = extract<31:24>(v5416)
  t567 = extract<23:16>(v5416)
  t568 = extract<15:8>(v5416)
  t569 = extract<31:0>(v6094)
  t570 = extract<31:0>(v6167)
  t571 = (v6257 - v6264)
  t572 = extract<31:0>(v6313)
  t573 = (v6369 - v6376)
  t574 = extract<31:0>(v6409)
  t575 = extract<31:0>(v6283)
  t576 = (v6465 - v6472)
  t577 = extract<31:0>(v6489)
  t578 = ((v6487 == 1) ? 0x1 : 0x0)
  t579 = extract<31:0>(v6518)
  t580 = extract<63:56>(v7130)
  t581 = extract<55:48>(v7130)
  t582 = extract<47:40>(v7130)
  t583 = extract<39:32>(v7130)
  t584 = extract<31:24>(v7130)
  t585 = extract<23:16>(v7130)
  t586 = extract<15:8>(v7130)
  t587 = extract<63:56>(v7468)
  t588 = extract<55:48>(v7468)
  t589 = extract<47:40>(v7468)
  t590 = extract<39:32>(v7468)
  t591 = extract<31:24>(v7468)
  t592 = extract<23:16>(v7468)
  t593 = extract<15:8>(v7468)
  t594 = extract<63:56>(v7615)
  t595 = extract<55:48>(v7615)
  t596 = extract<47:40>(v7615)
  t597 = extract<39:32>(v7615)
  t598 = extract<31:24>(v7615)
  t599 = extract<23:16>(v7615)
  t600 = extract<15:8>(v7615)
  t601 = extract<63:56>(v7724)
  t602 = extract<55:48>(v7724)
  t603 = extract<47:40>(v7724)
  t604 = extract<39:32>(v7724)
  t605 = extract<31:24>(v7724)
  t606 = extract<23:16>(v7724)
  t607 = extract<15:8>(v7724)
  t608 = extract<63:56>(v7804)
  t609 = extract<55:48>(v7804)
  t610 = extract<47:40>(v7804)
  t611 = extract<39:32>(v7804)
  t612 = extract<31:24>(v7804)
  t613 = extract<23:16>(v7804)
  t614 = extract<15:8>(v7804)
  t615 = extract<63:56>(v8473)
  t616 = extract<55:48>(v8473)
  t617 = extract<47:40>(v8473)
  t618 = extract<39:32>(v8473)
  t619 = extract<31:24>(v8473)
  t620 = extract<23:16>(v8473)
  t621 = extract<15:8>(v8473)
  t622 = (v11105 - 0x10)
  t623 = (extract<31:0>(v11129) + zext<?>(v11138))
  t624 = extract<63:56>(v11169)
  t625 = extract<55:48>(v11169)
  t626 = extract<47:40>(v11169)
  t627 = extract<39:32>(v11169)
  t628 = extract<31:24>(v11169)
  t629 = extract<23:16>(v11169)
  t630 = extract<15:8>(v11169)
  t631 = extract<63:56>(v11190)
  t632 = extract<55:48>(v11190)
  t633 = extract<47:40>(v11190)
  t634 = extract<39:32>(v11190)
  t635 = extract<31:24>(v11190)
  t636 = extract<23:16>(v11190)
  t637 = extract<15:8>(v11190)
  t638 = extract<31:0>((0x10 + v11239))
  t639 = (v11241 & 0xfffffff)
  t640 = (v11244 - 0x10)
  t641 = (extract<31:0>(v11254) + extract<31:0>(v11276))
  t642 = extract<63:56>(v11239)
  t643 = extract<55:48>(v11239)
  t644 = extract<47:40>(v11239)
  t645 = extract<39:32>(v11239)
  t646 = extract<31:24>(v11239)
  t647 = extract<23:16>(v11239)
  t648 = extract<15:8>(v11239)
  t649 = (v11278 & 0xfffffff)
  t650 = ((((v11270 == 1) ? 0x1 : 0x0) & ((v11328 == 1) ? 0x1 : 0x0)) + extract<7:0>(v11316))
  t651 = zext<?>(v11356)
  t652 = extract<63:56>(v11367)
  t653 = extract<55:48>(v11367)
  t654 = extract<47:40>(v11367)
  t655 = extract<39:32>(v11367)
  t656 = extract<31:24>(v11367)
  t657 = extract<23:16>(v11367)
  t658 = extract<15:8>(v11367)
  t659 = extract<63:56>(v11160)
  t660 = extract<55:48>(v11160)
  t661 = extract<47:40>(v11160)
  t662 = extract<39:32>(v11160)
  t663 = extract<31:24>(v11160)
  t664 = extract<23:16>(v11160)
  t665 = extract<15:8>(v11160)
  t666 = extract<63:56>(v11398)
  t667 = extract<55:48>(v11398)
  t668 = extract<47:40>(v11398)
  t669 = extract<39:32>(v11398)
  t670 = extract<31:24>(v11398)
  t671 = extract<23:16>(v11398)
  t672 = extract<15:8>(v11398)
  t673 = extract<63:56>(v11419)
  t674 = extract<55:48>(v11419)
  t675 = extract<47:40>(v11419)
  t676 = extract<39:32>(v11419)
  t677 = extract<31:24>(v11419)
  t678 = extract<23:16>(v11419)
  t679 = extract<15:8>(v11419)
  t680 = extract<63:56>(v11480)
  t681 = extract<55:48>(v11480)
  t682 = extract<47:40>(v11480)
  t683 = extract<39:32>(v11480)
  t684 = extract<31:24>(v11480)
  t685 = extract<23:16>(v11480)
  t686 = extract<15:8>(v11480)
  t687 = extract<63:56>(v11501)
  t688 = extract<55:48>(v11501)
  t689 = extract<47:40>(v11501)
  t690 = extract<39:32>(v11501)
  t691 = extract<31:24>(v11501)
  t692 = extract<23:16>(v11501)
  t693 = extract<15:8>(v11501)
  t694 = extract<63:56>(v11562)
  t695 = extract<55:48>(v11562)
  t696 = extract<47:40>(v11562)
  t697 = extract<39:32>(v11562)
  t698 = extract<31:24>(v11562)
  t699 = extract<23:16>(v11562)
  t700 = extract<15:8>(v11562)
  t701 = extract<63:56>(v11581)
  t702 = extract<55:48>(v11581)
  t703 = extract<47:40>(v11581)
  t704 = extract<39:32>(v11581)
  t705 = extract<31:24>(v11581)
  t706 = extract<23:16>(v11581)
  t707 = extract<15:8>(v11581)
  t708 = extract<31:0>(v11617)
  t709 = extract<31:0>(v11681)
  t710 = extract<31:0>(v11748)
  t711 = extract<63:56>(v11787)
  t712 = extract<55:48>(v11787)
  t713 = extract<47:40>(v11787)
  t714 = extract<39:32>(v11787)
  t715 = extract<31:24>(v11787)
  t716 = extract<23:16>(v11787)
  t717 = extract<15:8>(v11787)
  t718 = (v11815 - v11822)
  t719 = extract<31:0>(v11839)
  t720 = ((v11837 == 1) ? 0x1 : 0x0)
  t721 = extract<63:56>(v11099)
  t722 = extract<55:48>(v11099)
  t723 = extract<47:40>(v11099)
  t724 = extract<39:32>(v11099)
  t725 = extract<31:24>(v11099)
  t726 = extract<23:16>(v11099)
  t727 = extract<15:8>(v11099)
  t728 = extract<31:0>(v11879)
  t729 = (v11918 - v11925)
  t730 = extract<31:0>(v11942)
  t731 = extract<31:0>(v11968)
  t732 = (extract<31:0>(v11942) & v11841)
  t733 = extract<31:24>(v12014)
  t734 = extract<23:16>(v12014)
  t735 = extract<15:8>(v12014)
  t736 = (v12007 - v12031)
  t737 = extract<31:0>(v12048)
  t738 = extract<31:0>(v12083)
  t739 = (v12014 & extract<31:0>(v12048))
  t740 = extract<63:56>(v12176)
  t741 = extract<55:48>(v12176)
  t742 = extract<47:40>(v12176)
  t743 = extract<39:32>(v12176)
  t744 = extract<31:24>(v12175)
  t745 = extract<23:16>(v12175)
  t746 = extract<15:8>(v12175)
  t747 = extract<31:0>(v12604)
  t748 = extract<63:56>(v12651)
  t749 = extract<55:48>(v12651)
  t750 = extract<47:40>(v12651)
  t751 = extract<39:32>(v12651)
  t752 = extract<31:24>(v12651)
  t753 = extract<23:16>(v12651)
  t754 = extract<15:8>(v12651)
  t755 = extract<31:0>(v12691)
  t756 = extract<63:56>(v12812)
  t757 = extract<55:48>(v12812)
  t758 = extract<47:40>(v12812)
  t759 = extract<39:32>(v12812)
  t760 = extract<31:24>(v12812)
  t761 = extract<23:16>(v12812)
  t762 = extract<15:8>(v12812)
  t763 = extract<31:0>(v12860)
  t764 = extract<63:56>(v12903)
  t765 = extract<55:48>(v12903)
  t766 = extract<47:40>(v12903)
  t767 = extract<39:32>(v12903)
  t768 = extract<31:24>(v12903)
  t769 = extract<23:16>(v12903)
  t770 = extract<15:8>(v12903)
  t771 = extract<63:56>(v12918)
  t772 = extract<55:48>(v12918)
  t773 = extract<47:40>(v12918)
  t774 = extract<39:32>(v12918)
  t775 = extract<31:24>(v12918)
  t776 = extract<23:16>(v12918)
  t777 = extract<15:8>(v12918)
  t778 = extract<63:56>(v12957)
  t779 = extract<55:48>(v12957)
  t780 = extract<47:40>(v12957)
  t781 = extract<39:32>(v12957)
  t782 = extract<31:24>(v12957)
  t783 = extract<23:16>(v12957)
  t784 = extract<15:8>(v12957)
  t785 = extract<63:56>(v13020)
  t786 = extract<55:48>(v13020)
  t787 = extract<47:40>(v13020)
  t788 = extract<39:32>(v13020)
  t789 = extract<31:24>(v13020)
  t790 = extract<23:16>(v13020)
  t791 = extract<15:8>(v13020)
  t792 = ((v13025 == 1) ? 0x1 : 0x0)
  t793 = extract<31:0>(v13061)
  t794 = extract<31:0>(v12830)
  t795 = extract<63:56>(v13133)
  t796 = extract<55:48>(v13133)
  t797 = extract<47:40>(v13133)
  t798 = extract<39:32>(v13133)
  t799 = extract<31:24>(v13133)
  t800 = extract<23:16>(v13133)
  t801 = extract<15:8>(v13133)
  t802 = extract<31:0>(v13151)
  t803 = extract<31:0>(v13177)
  t804 = extract<63:56>(v13243)
  t805 = extract<55:48>(v13243)
  t806 = extract<47:40>(v13243)
  t807 = extract<39:32>(v13243)
  t808 = extract<31:24>(v13243)
  t809 = extract<23:16>(v13243)
  t810 = extract<15:8>(v13243)
  t811 = extract<63:56>(v13872)
  t812 = extract<55:48>(v13872)
  t813 = extract<47:40>(v13872)
  t814 = extract<39:32>(v13872)
  t815 = extract<31:24>(v13872)
  t816 = extract<23:16>(v13872)
  t817 = extract<15:8>(v13872)
  t818 = (0xd & extract<31:0>(v12048))
  t819 = (v13926 & v12014)
  t820 = (v13934 & 0xd)
  t821 = (0xd & v13962)
  t822 = (v13981 & 0x1)
  t823 = extract<63:56>(v14020)
  t824 = extract<55:48>(v14020)
  t825 = extract<47:40>(v14020)
  t826 = extract<39:32>(v14020)
  t827 = extract<31:24>(v14020)
  t828 = extract<23:16>(v14020)
  t829 = extract<15:8>(v14020)
  t830 = extract<63:56>(v14349)
  t831 = extract<55:48>(v14349)
  t832 = extract<47:40>(v14349)
  t833 = extract<39:32>(v14349)
  t834 = extract<31:24>(v14349)
  t835 = extract<23:16>(v14349)
  t836 = extract<15:8>(v14349)
  t837 = (0xd & (((v14447 == 0) ? 0x1 : 0x0) | 0x1))
  t838 = zext<?>(v14465)
  t839 = extract<63:56>(v14480)
  t840 = extract<55:48>(v14480)
  t841 = extract<47:40>(v14480)
  t842 = extract<39:32>(v14480)
  t843 = extract<31:24>(v14480)
  t844 = extract<23:16>(v14480)
  t845 = extract<15:8>(v14480)
  t846 = (((v12046 == 1) ? 0x1 : 0x0) & v11948)
  t847 = zext<?>(v14612)
  t848 = (v14613 & extract<31:0>(v11839))
  t849 = extract<63:56>(v14617)
  t850 = extract<55:48>(v14617)
  t851 = extract<47:40>(v14617)
  t852 = extract<39:32>(v14617)
  t853 = extract<31:24>(v14616)
  t854 = extract<23:16>(v14616)
  t855 = extract<15:8>(v14616)
  t856 = concat(0x0, v11581)
  t857 = concat(0x0, v11562)
  t858 = concat(v11581, v11562)
  t859 = extract<7:0>(v11581)
  t860 = extract<63:56>(v15272)
  t861 = extract<55:48>(v15272)
  t862 = extract<47:40>(v15272)
  t863 = extract<39:32>(v15272)
  t864 = extract<31:24>(v15272)
  t865 = extract<23:16>(v15272)
  t866 = extract<15:8>(v15272)
  t867 = extract<63:56>(v15287)
  t868 = extract<55:48>(v15287)
  t869 = extract<47:40>(v15287)
  t870 = extract<39:32>(v15287)
  t871 = extract<31:24>(v15287)
  t872 = extract<23:16>(v15287)
  t873 = extract<15:8>(v15287)
  t874 = extract<63:56>(v15310)
  t875 = extract<55:48>(v15310)
  t876 = extract<47:40>(v15310)
  t877 = extract<39:32>(v15310)
  t878 = extract<31:24>(v15310)
  t879 = extract<23:16>(v15310)
  t880 = extract<15:8>(v15310)
  t881 = extract<63:56>(v15337)
  t882 = extract<55:48>(v15337)
  t883 = extract<47:40>(v15337)
  t884 = extract<39:32>(v15337)
  t885 = extract<31:24>(v15337)
  t886 = extract<23:16>(v15337)
  t887 = extract<15:8>(v15337)
  t888 = extract<63:56>(v15372)
  t889 = extract<55:48>(v15372)
  t890 = extract<47:40>(v15372)
  t891 = extract<39:32>(v15372)
  t892 = extract<31:24>(v15372)
  t893 = extract<23:16>(v15372)
  t894 = extract<15:8>(v15372)
  t895 = extract<63:56>(v15403)
  t896 = extract<55:48>(v15403)
  t897 = extract<47:40>(v15403)
  t898 = extract<39:32>(v15403)
  t899 = extract<31:24>(v15403)
  t900 = extract<23:16>(v15403)
  t901 = extract<15:8>(v15403)
  t902 = extract<63:56>(v15432)
  t903 = extract<55:48>(v15432)
  t904 = extract<47:40>(v15432)
  t905 = extract<39:32>(v15432)
  t906 = extract<31:24>(v15432)
  t907 = extract<23:16>(v15432)
  t908 = extract<15:8>(v15432)
  t909 = extract<63:56>(v15484)
  t910 = extract<55:48>(v15484)
  t911 = extract<47:40>(v15484)
  t912 = extract<39:32>(v15484)
  t913 = extract<31:24>(v15484)
  t914 = extract<23:16>(v15484)
  t915 = extract<15:8>(v15484)
  t916 = extract<63:56>(v14574)
  t917 = extract<55:48>(v14574)
  t918 = extract<47:40>(v14574)
  t919 = extract<39:32>(v14574)
  t920 = extract<31:24>(v14574)
  t921 = extract<23:16>(v14574)
  t922 = extract<15:8>(v14574)
  t923 = extract<63:56>(v15132)
  t924 = extract<55:48>(v15132)
  t925 = extract<47:40>(v15132)
  t926 = extract<39:32>(v15132)
  t927 = extract<31:24>(v15132)
  t928 = extract<23:16>(v15132)
  t929 = extract<15:8>(v15132)
  t930 = extract<63:56>(v15124)
  t931 = extract<55:48>(v15124)
  t932 = extract<47:40>(v15124)
  t933 = extract<39:32>(v15124)
  t934 = extract<31:24>(v15124)
  t935 = extract<23:16>(v15124)
  t936 = extract<15:8>(v15124)
  t937 = extract<63:56>(v15775)
  t938 = extract<55:48>(v15775)
  t939 = extract<47:40>(v15775)
  t940 = extract<39:32>(v15775)
  t941 = extract<31:24>(v15775)
  t942 = extract<23:16>(v15775)
  t943 = extract<15:8>(v15775)
  t944 = extract<63:56>(v15767)
  t945 = extract<55:48>(v15767)
  t946 = extract<47:40>(v15767)
  t947 = extract<39:32>(v15767)
  t948 = extract<31:24>(v15767)
  t949 = extract<23:16>(v15767)
  t950 = extract<15:8>(v15767)
  t951 = extract<63:56>(v15895)
  t952 = extract<55:48>(v15895)
  t953 = extract<47:40>(v15895)
  t954 = extract<39:32>(v15895)
  t955 = extract<31:24>(v15895)
  t956 = extract<23:16>(v15895)
  t957 = extract<15:8>(v15895)
  t958 = concat(v15627, v15628, v15629, v15630, v15631, v15632, v15633, v15634, v15696, v15697, v15698, v15699, v15700, v15701, v15702, v15703)
  t959 = concat(v15784, v15785, v15786, v15787, v15788, v15789, v15790, v15791, v15795, v15796, v15797, v15798, v15799, v15800, v15801, v15802)
  t960 = extract<63:56>(v16144)
  t961 = extract<55:48>(v16144)
  t962 = extract<47:40>(v16144)
  t963 = extract<39:32>(v16144)
  t964 = extract<31:24>(v16144)
  t965 = extract<23:16>(v16144)
  t966 = extract<15:8>(v16144)
  t967 = extract<63:56>(v16148)
  t968 = extract<55:48>(v16148)
  t969 = extract<47:40>(v16148)
  t970 = extract<39:32>(v16148)
  t971 = extract<31:24>(v16148)
  t972 = extract<23:16>(v16148)
  t973 = extract<15:8>(v16148)
  t974 = extract<63:56>(v16164)
  t975 = extract<55:48>(v16164)
  t976 = extract<47:40>(v16164)
  t977 = extract<39:32>(v16164)
  t978 = extract<31:24>(v16164)
  t979 = extract<23:16>(v16164)
  t980 = extract<15:8>(v16164)
  t981 = extract<63:56>(v16122)
  t982 = extract<55:48>(v16122)
  t983 = extract<47:40>(v16122)
  t984 = extract<39:32>(v16122)
  t985 = extract<31:24>(v16122)
  t986 = extract<23:16>(v16122)
  t987 = extract<15:8>(v16122)
  t988 = extract<63:56>(v16156)
  t989 = extract<55:48>(v16156)
  t990 = extract<47:40>(v16156)
  t991 = extract<39:32>(v16156)
  t992 = extract<31:24>(v16156)
  t993 = extract<23:16>(v16156)
  t994 = extract<15:8>(v16156)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18157c1db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b18c6f: mov rbp, rsp
    rbp = v2770;

    // 0x180b18c79: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b18c84: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180b18c8c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180b18cab: mov rdx, r8
    rdx = v2820;

    // 0x180b18cd0: mov r9, rax
    r9 = v2865;

    // 0x180b18cd7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180b18d11: or r10, r9
    r10 = v2940;

    // 0x180b18d14: imul rsi, r10
    rsi = v2840;

    // 0x180b18d1e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180b18d33: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180b18d3f: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180b18d4e: mov r15, qword ptr [r12 + 0xa0]
    r15 = v2055;

    // 0x180b18d5a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180b18d69: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180b18d75: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180b18d89: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180b18d98: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x180b18da0: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180b18da8: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180b18ded: mov r14, r8
    r14 = v2820;

    // 0x180b18e00: imul r15, r10
    r15 = v3165;

    // 0x180b18e25: mov r14, r8
    r14 = v2820;

    // 0x180b18e38: imul r15, r10
    r15 = v3227;

    // 0x180b18e5d: mov rbx, r8
    rbx = v2820;

    // 0x180b18e70: imul r14, r10
    r14 = v3289;

    // 0x180b18e74: mov rcx, rdi
    rcx = v2805;

    // 0x180b18e98: mov r11, r8
    r11 = v2820;

    // 0x180b18eab: imul rbx, r10
    rbx = v3353;

    // 0x180b18eb6: mov r14, rcx
    r14 = v3301;

    // 0x180b18ed7: mov rdi, r8
    rdi = v2820;

    // 0x180b18eea: imul rbx, r10
    rbx = v3428;

    // 0x180b18efb: mov rdi, r15
    rdi = v3456;

    // 0x180b18efe: sub rdi, r9
    rdi = v3458;

    // 0x180b18f30: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2880;

    // 0x180b18f45: mov r11, r14
    r11 = v3384;

    // 0x180b18f48: sub r11, r9
    r11 = v3525;

    // 0x180b18f4e: mov rdx, r10
    rdx = v3499;

    // 0x180b18f59: sub r11, rdx
    r11 = v3535;

    // 0x180b18f69: sub rdi, rdx
    rdi = v3460;

    // 0x180b18f6c: mov rsi, r9
    rsi = v3090;

    // 0x180b18f6f: add rdx, r9
    rdx = v3090;

    // 0x180b18f72: mov r11, qword ptr [rbp - 0x50]
    r11 = v2910;

    // 0x180b18f7a: add rdx, rbx
    rdx = v3598;

    // 0x180b18f7d: sub rdi, rbx
    rdi = v3578;

    // 0x180b18f80: mov r9, qword ptr [rbp - 0x48]
    r9 = v2865;

    // 0x180b18f88: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3092;

    // 0x180b18f8c: sub rcx, rsi
    rcx = v3624;

    // 0x180b18f97: add r11, rsi
    r11 = v3586;

    // 0x180b18f9e: mov r11, rsi
    r11 = v3586;

    // 0x180b18fb3: mov rdi, rdx
    rdi = v3677;

    // 0x180b18fc7: or rbx, rdi
    rbx = v3683;

    // 0x180b18fca: mov rdi, r15
    rdi = v3456;

    // 0x180b18fd0: mov r15, rdi
    r15 = v3724;

    // 0x180b18ff1: sub r12, r15
    r12 = v3766;

    // 0x180b19001: add rbx, r15
    rbx = v3715;

    // 0x180b19004: sub rdi, r15
    rdi = v3724;

    // 0x180b19007: mov r10, qword ptr [rbp - 0x50]
    r10 = v2910;

    // 0x180b1900f: add rbx, rax
    rbx = v3792;

    // 0x180b19012: sub rdi, rax
    rdi = v3800;

    // 0x180b19019: mov r12, r9
    r12 = v3618;

    // 0x180b1901c: mov rax, qword ptr [rbp - 0x10]
    rax = v3060;

    // 0x180b19020: sub rax, rsi
    rax = v3836;

    // 0x180b19027: add rax, rsi
    rax = v3586;

    // 0x180b1904b: imul rdi, qword ptr [rbp - 0x38]
    rdi = v3888;

    // 0x180b1908a: or rdi, rcx
    rdi = v3931;

    // 0x180b190ab: mov rax, rbx
    rax = v4019;

    // 0x180b190b1: mov rcx, rax
    rcx = v4023;

    // 0x180b190b4: mov r14, qword ptr [rbp - 0x18]
    r14 = v3499;

    // 0x180b190d0: add rdi, rcx
    rdi = v3984;

    // 0x180b190d3: sub r8, rcx
    r8 = v4060;

    // 0x180b190d6: sub rax, rcx
    rax = v4023;

    // 0x180b190dd: add rdi, r8
    rdi = v4068;

    // 0x180b190e0: sub rax, r8
    rax = v4084;

    // 0x180b190f0: sub rcx, rsi
    rcx = v4114;

    // 0x180b19108: add r8, rsi
    r8 = v3586;

    // 0x180b19113: mov r9, rsi
    r9 = v3586;

    // 0x180b19125: or r11, rax
    r11 = v4170;

    // 0x180b19128: mov rax, rbx
    rax = v4019;

    // 0x180b19132: mov r15, r13
    r15 = v2807;

    // 0x180b19160: mov rax, rsi
    rax = v3586;

    // 0x180b19169: mov r11, rsi
    r11 = v3586;

    // 0x180b19182: or r11, rdx
    r11 = v4265;

    // 0x180b1918f: mov r14, rsi
    r14 = v3586;

    // 0x180b19192: xor r14, r8
    r14 = v4322;

    // 0x180b19199: mov rdx, r14
    rdx = v4333;

    // 0x180b191ad: mov rax, r14
    rax = v4333;

    // 0x180b191bd: xor rax, r14
    rax = v4333;

    // 0x180b191ce: mov r14, rsi
    r14 = v3586;

    // 0x180b191d1: xor r14, r8
    r14 = v4407;

    // 0x180b191d8: mov rdx, r14
    rdx = v4418;

    // 0x180b191df: mov rsi, r14
    rsi = v4418;

    // 0x180b191ec: xor rsi, r14
    rsi = v4418;

    // 0x180b191f6: mov rdi, rsi
    rdi = v4458;

    // 0x180b19206: mov rsi, rcx
    rsi = v4473;

    // 0x180b1921a: mov r8, r9
    r8 = v4168;

    // 0x180b1921d: xor r8, rax
    r8 = v4493;

    // 0x180b19224: mov rdx, r8
    rdx = v4504;

    // 0x180b1922b: mov r14, r8
    r14 = v4504;

    // 0x180b1923b: xor r14, r8
    r14 = v4504;

    // 0x180b19242: mov rbx, rdi
    rbx = v4469;

    // 0x180b19267: mov r14, r12
    r14 = v4592;

    // 0x180b1927f: mov r8, r9
    r8 = v4168;

    // 0x180b19282: xor r8, rdi
    r8 = v4620;

    // 0x180b19289: mov rsi, r8
    rsi = v4631;

    // 0x180b19290: mov rdx, r8
    rdx = v4631;

    // 0x180b1929e: xor rdx, r8
    rdx = v4631;

    // 0x180b192c6: mov rdx, rcx
    rdx = v4706;

    // 0x180b192da: mov rax, rcx
    rax = v4728;

    // 0x180b192dd: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3060;

    // 0x180b192e1: sub rax, rbx
    rax = t1;

    // 0x180b192e4: add rax, r11
    rax = t2;

    // 0x180b192eb: add rax, r14
    rax = v4748;

    // 0x180b192ee: mov r13, qword ptr [rbp - 0x18]
    r13 = v3499;

    // 0x180b19303: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2980;

    // 0x180b1930a: mov r11, rdi
    r11 = v4783;

    // 0x180b1930d: sub r11, rbx
    r11 = t3;

    // 0x180b19310: mov r15, rbx
    r15 = v4738;

    // 0x180b19313: add rdx, r11
    rdx = t4;

    // 0x180b19316: sub rdx, r10
    rdx = t5;

    // 0x180b19319: sub rdx, rax
    rdx = v4805;

    // 0x180b19326: add rsi, rdx
    rsi = t6;

    // 0x180b19330: mov r8, r14
    r8 = v4831;

    // 0x180b19333: sub r8, rbx
    r8 = t7;

    // 0x180b19336: add rcx, r8
    rcx = t8;

    // 0x180b19339: sub rcx, rax
    rcx = v4843;

    // 0x180b1933c: mov rdx, r10
    rdx = v4247;

    // 0x180b1933f: add rdx, rbx
    rdx = t9;

    // 0x180b19342: add rdx, rax
    rdx = v4861;

    // 0x180b19345: mov r10, qword ptr [rbp - 0x50]
    r10 = v2910;

    // 0x180b1934d: sub rcx, rsi
    rcx = v4851;

    // 0x180b19350: add rdx, rsi
    rdx = v4869;

    // 0x180b19358: add rdx, rcx
    rdx = v4891;

    // 0x180b1935f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3626;

    // 0x180b19367: mov r13, r9
    r13 = v4168;

    // 0x180b1936a: mov rax, qword ptr [rbp - 0x30]
    rax = v4041;

    // 0x180b1936e: sub rax, r9
    rax = v4930;

    // 0x180b19371: sub rax, rcx
    rax = v4932;

    // 0x180b19374: add rcx, r9
    rcx = v4168;

    // 0x180b1937b: add rax, rcx
    rax = v4948;

    // 0x180b1938c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2807;

    // 0x180b193a6: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5008;

    // 0x180b193ae: mov r9, rdi
    r9 = v4783;

    // 0x180b193f4: sub r12, r13
    r12 = v4592;

    // 0x180b19409: mov rcx, rax
    rcx = v5139;

    // 0x180b1940c: sub rcx, r15
    rcx = t10;

    // 0x180b1940f: add rcx, r13
    rcx = v5149;

    // 0x180b19412: add rcx, r12
    rcx = v5157;

    // 0x180b19422: add rsi, r11
    rsi = t11;

    // 0x180b19425: mov r11, qword ptr [rbp - 0x18]
    r11 = v3499;

    // 0x180b1942d: sub rsi, rdx
    rsi = t12;

    // 0x180b19430: sub rsi, rcx
    rsi = v5196;

    // 0x180b1943d: add rdi, rsi
    rdi = t13;

    // 0x180b19440: add rax, r8
    rax = t14;

    // 0x180b19443: add rdx, r15
    rdx = t15;

    // 0x180b19446: sub rax, rcx
    rax = v5222;

    // 0x180b19449: add rdx, rcx
    rdx = v5230;

    // 0x180b19450: sub rax, rdi
    rax = v5238;

    // 0x180b19453: add rdx, rdi
    rdx = v5246;

    // 0x180b19456: mov r12, qword ptr [rbp - 0x48]
    r12 = v2865;

    // 0x180b1945e: add rdx, rax
    rdx = v5266;

    // 0x180b19498: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3034;

    // 0x180b1949f: sub rax, rdx
    rax = t16;

    // 0x180b194b3: sub rcx, rdx
    rcx = t17;

    // 0x180b194b6: sub rcx, rax
    rcx = v5376;

    // 0x180b194c3: add rsi, rcx
    rsi = t18;

    // 0x180b194c6: add rax, rdx
    rax = v5353;

    // 0x180b194c9: mov rcx, rdx
    rcx = v5353;

    // 0x180b194d0: add rsi, rax
    rsi = v5402;

    // 0x180b194ee: sub rcx, rdx
    rcx = t19;

    // 0x180b194f1: add rcx, rax
    rcx = t20;

    // 0x180b194fe: add rax, rcx
    rax = t21;

    // 0x180b19501: mov r15, rax
    r15 = v5464;

    // 0x180b1950e: mov r14, r13
    r14 = v4928;

    // 0x180b19511: mov rdi, r13
    rdi = v4928;

    // 0x180b19514: xor rdi, rax
    rdi = v5474;

    // 0x180b1951b: mov rsi, rdi
    rsi = v5487;

    // 0x180b19524: mov r13, rbx
    r13 = v4981;

    // 0x180b1952d: mov r10, rdi
    r10 = v5487;

    // 0x180b1954b: mov rdi, r14
    rdi = v5476;

    // 0x180b1954e: mov rbx, r14
    rbx = v5476;

    // 0x180b19551: xor rdi, rax
    rdi = v5550;

    // 0x180b19558: mov rsi, rdi
    rsi = v5563;

    // 0x180b1955f: mov r11, rdi
    r11 = v5563;

    // 0x180b1958d: mov rdi, r14
    rdi = v5476;

    // 0x180b19590: xor rdi, r11
    rdi = v5624;

    // 0x180b19597: mov rsi, rdi
    rsi = v5635;

    // 0x180b1959e: mov r14, rdi
    r14 = v5635;

    // 0x180b195cc: mov rdi, rbx
    rdi = v5554;

    // 0x180b195cf: xor rdi, r8
    rdi = v5695;

    // 0x180b195d6: mov rsi, rdi
    rsi = v5706;

    // 0x180b195dd: mov r14, rdi
    r14 = v5706;

    // 0x180b19625: mov r11, rbx
    r11 = v5554;

    // 0x180b19628: xor r11, rdi
    r11 = v5797;

    // 0x180b1962f: mov rsi, r11
    rsi = v5819;

    // 0x180b19636: mov r14, r11
    r14 = v5819;

    // 0x180b19664: mov rdi, rcx
    rdi = v5884;

    // 0x180b19678: xor rbx, rax
    rbx = v5904;

    // 0x180b1967f: mov rdx, rbx
    rdx = v5913;

    // 0x180b19686: mov r10, rbx
    r10 = v5913;

    // 0x180b19694: xor r10, rbx
    r10 = v5913;

    // 0x180b196a3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4706;

    // 0x180b196a7: mov rax, qword ptr [rbp - 0x18]
    rax = v3499;

    // 0x180b196c2: sub rcx, r9
    rcx = v6008;

    // 0x180b196d0: add rcx, r9
    rcx = v5997;

    // 0x180b196d3: mov rax, r10
    rax = v5957;

    // 0x180b196d6: sub rax, rcx
    rax = v6043;

    // 0x180b196ea: add rbx, rcx
    rbx = v6035;

    // 0x180b196f7: mov r9, qword ptr [rbp - 0x80]
    r9 = v3047;

    // 0x180b196fb: mov r8, r9
    r8 = v6077;

    // 0x180b196fe: xor r8, rdi
    r8 = t22;

    // 0x180b19701: imul r8, rdi
    r8 = t23;

    // 0x180b19705: mov rdx, r8
    rdx = v6088;

    // 0x180b19708: shr rdx, 0x3c
    rdx = t24;

    // 0x180b19713: mov rsi, r8
    rsi = v6088;

    // 0x180b19718: shr rsi, cl
    rsi = t25;

    // 0x180b1971b: mov ecx, edx
    rcx = t26;

    // 0x180b1971d: shr rsi, cl
    rsi = t27;

    // 0x180b19720: xor rsi, r8
    rsi = t28;

    // 0x180b19723: imul rsi, rdi
    rsi = t29;

    // 0x180b19731: mov r8, r9
    r8 = v6077;

    // 0x180b19734: xor r8, rdi
    r8 = t30;

    // 0x180b19737: imul r8, rdi
    r8 = t31;

    // 0x180b1973b: mov rdx, r8
    rdx = v6161;

    // 0x180b1973e: shr rdx, 0x3c
    rdx = t32;

    // 0x180b19742: mov r10, r8
    r10 = v6161;

    // 0x180b19747: shr r10, cl
    r10 = t33;

    // 0x180b1974a: mov ecx, edx
    rcx = t34;

    // 0x180b1974c: shr r10, cl
    r10 = t35;

    // 0x180b1974f: xor r10, r8
    r10 = t36;

    // 0x180b19752: imul r10, rdi
    r10 = t37;

    // 0x180b19756: mov r11, qword ptr [rbp - 0x50]
    r11 = v2910;

    // 0x180b1976a: sub rdx, rbx
    rdx = v6217;

    // 0x180b19782: mov r12, rdx
    r12 = v6251;

    // 0x180b19785: xor r10, rsi
    r10 = t38;

    // 0x180b19797: sete dl
    rdx = t39;

    // 0x180b1979a: mov r14, rdx
    r14 = v6281;

    // 0x180b197ae: mov r8, r9
    r8 = v6077;

    // 0x180b197b1: xor r8, rdi
    r8 = t40;

    // 0x180b197b4: imul r8, rdi
    r8 = t41;

    // 0x180b197b8: mov rdx, r8
    rdx = v6307;

    // 0x180b197bb: shr rdx, 0x3c
    rdx = t42;

    // 0x180b197bf: mov r10, r8
    r10 = v6307;

    // 0x180b197c4: shr r10, cl
    r10 = t43;

    // 0x180b197c7: mov ecx, edx
    rcx = t44;

    // 0x180b197c9: shr r10, cl
    r10 = t45;

    // 0x180b197d6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4903;

    // 0x180b197da: mov r15, qword ptr [rbp - 0x30]
    r15 = v4960;

    // 0x180b197e2: xor r10, r8
    r10 = t46;

    // 0x180b197e5: imul r10, rdi
    r10 = t47;

    // 0x180b197e9: xor r10, rsi
    r10 = t48;

    // 0x180b197f9: sete r15b
    r15 = t49;

    // 0x180b1980b: mov r8, r9
    r8 = v6077;

    // 0x180b1980e: xor r8, rdi
    r8 = t50;

    // 0x180b19811: imul r8, rdi
    r8 = t51;

    // 0x180b19815: mov rdx, r8
    rdx = v6403;

    // 0x180b19818: shr rdx, 0x3c
    rdx = t52;

    // 0x180b1981c: mov r10, r8
    r10 = v6403;

    // 0x180b19821: shr r10, cl
    r10 = t53;

    // 0x180b19824: mov ecx, edx
    rcx = t54;

    // 0x180b19826: shr r10, cl
    r10 = t55;

    // 0x180b19829: xor r10, r8
    r10 = t56;

    // 0x180b1982c: imul r10, rdi
    r10 = t57;

    // 0x180b19830: mov edi, r14d
    rdi = t58;

    // 0x180b19833: and dil, r15b
    rdi = t59;

    // 0x180b19836: and dil, r11b
    rdi = t60;

    // 0x180b19839: xor r10, rsi
    r10 = t61;

    // 0x180b1984b: sete dl
    rdx = t62;

    // 0x180b1984e: mov r13d, edx
    r13 = t63;

    // 0x180b19861: mov rcx, r9
    rcx = v6077;

    // 0x180b19864: xor rcx, r8
    rcx = t64;

    // 0x180b19867: imul rcx, r8
    rcx = t65;

    // 0x180b1986b: mov rdx, rcx
    rdx = v6512;

    // 0x180b1986e: shr rdx, 0x3c
    rdx = t66;

    // 0x180b19872: mov r11, rcx
    r11 = v6512;

    // 0x180b19875: mov r9, rcx
    r9 = v6512;

    // 0x180b1987a: shr r11, cl
    r11 = t67;

    // 0x180b1987d: mov ecx, edx
    rcx = t68;

    // 0x180b1987f: shr r11, cl
    r11 = t69;

    // 0x180b19882: xor r11, r9
    r11 = t70;

    // 0x180b19885: imul r11, r8
    r11 = t71;

    // 0x180b19889: xor r11, rsi
    r11 = t72;

    // 0x180b1988c: sub r11, rbx
    r11 = v6559;

    // 0x180b1988f: sub r11, r12
    r11 = v6566;

    // 0x180b198a3: add r10, r11
    r10 = t73;

    // 0x180b198b0: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5554;

    // 0x180b198b7: mov r11, r9
    r11 = v6605;

    // 0x180b198ba: xor r11, rsi
    r11 = v6603;

    // 0x180b198c1: mov rdx, r11
    rdx = v6616;

    // 0x180b198c8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2807;

    // 0x180b198d2: mov r8, r11
    r8 = v6616;

    // 0x180b198ec: mov r14, r9
    r14 = v6605;

    // 0x180b198ef: xor r14, r11
    r14 = v6675;

    // 0x180b198f6: mov rdx, r14
    rdx = v6686;

    // 0x180b198fd: mov r15, r14
    r15 = v6686;

    // 0x180b1992b: mov rdx, rbx
    rdx = v6629;

    // 0x180b19938: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2865;

    // 0x180b19942: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6067;

    // 0x180b19949: add r11, r13
    r11 = v6797;

    // 0x180b19956: sub r14, r11
    r14 = v6807;

    // 0x180b19986: mov rdi, r9
    rdi = v6605;

    // 0x180b19989: xor rdi, rsi
    rdi = v6857;

    // 0x180b19990: mov rdx, rdi
    rdx = v6868;

    // 0x180b19997: mov r15, rdi
    r15 = v6868;

    // 0x180b199dc: mov r15, r9
    r15 = v6605;

    // 0x180b199df: xor r15, r10
    r15 = v6955;

    // 0x180b199e6: mov rdx, r15
    rdx = v6966;

    // 0x180b199ed: mov rdi, r15
    rdi = v6966;

    // 0x180b19a04: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5030;

    // 0x180b19a41: xor r9, r12
    r9 = v7084;

    // 0x180b19a48: mov rdi, r9
    rdi = v7093;

    // 0x180b19a4f: mov rbx, r9
    rbx = v7093;

    // 0x180b19a66: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5280;

    // 0x180b19a6a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5416;

    // 0x180b19a75: mov rax, qword ptr [rbp - 0x58]
    rax = v3021;

    // 0x180b19a80: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5766;

    // 0x180b19a94: mov rax, rbx
    rax = v7164;

    // 0x180b19a97: sub rax, r13
    rax = v7171;

    // 0x180b19a9a: sub rax, qword ptr [rbp - 0xd0]
    rax = v7173;

    // 0x180b19aa1: sub rax, qword ptr [rbp - 0xd8]
    rax = v7181;

    // 0x180b19aa8: sub rax, r14
    rax = v7189;

    // 0x180b19ab8: add r11, qword ptr [rbp - 0xc0]
    r11 = v2792;

    // 0x180b19abf: add r11, r14
    r11 = v7215;

    // 0x180b19ade: add rax, rcx
    rax = v7233;

    // 0x180b19aef: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2807;

    // 0x180b19af6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2995;

    // 0x180b19afd: sub rcx, rax
    rcx = t74;

    // 0x180b19b0a: add r15, rcx
    r15 = t75;

    // 0x180b19b29: or rdx, qword ptr [rbp - 0x20]
    rdx = v7341;

    // 0x180b19b2d: mov r11, rdx
    r11 = v7348;

    // 0x180b19b30: imul r11, r15
    r11 = v7307;

    // 0x180b19b41: mov rdi, r10
    rdi = v7363;

    // 0x180b19b47: sub rdi, r11
    rdi = t76;

    // 0x180b19b54: add r9, rdi
    r9 = t77;

    // 0x180b19b57: sub r15, r11
    r15 = t78;

    // 0x180b19b5a: add r11, rax
    r11 = t79;

    // 0x180b19b5d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6238;

    // 0x180b19b68: sub r15, r9
    r15 = v7398;

    // 0x180b19b6b: add r11, r9
    r11 = v7406;

    // 0x180b19b78: add rsi, r11
    rsi = t80;

    // 0x180b19b7b: mov r8, qword ptr [rbp - 0x18]
    r8 = v6736;

    // 0x180b19b7f: or r8, qword ptr [rbp - 0x30]
    r8 = v6817;

    // 0x180b19b83: mov r11, r8
    r11 = v7448;

    // 0x180b19b86: or r11, qword ptr [rbp - 0x58]
    r11 = v7243;

    // 0x180b19b8e: add rsi, r15
    rsi = v7438;

    // 0x180b19b91: mov rax, qword ptr [rbp - 0x148]
    rax = v3916;

    // 0x180b19bb0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4274;

    // 0x180b19bbe: or rcx, rax
    rcx = v7480;

    // 0x180b19bc1: mov r12, qword ptr [rbp - 0x168]
    r12 = v3008;

    // 0x180b19bc8: sub r12, rcx
    r12 = t81;

    // 0x180b19bcb: mov rdi, rdx
    rdi = v7348;

    // 0x180b19bce: imul rdi, r12
    rdi = v7530;

    // 0x180b19be3: sub r9, rdi
    r9 = t82;

    // 0x180b19bf0: add rax, r9
    rax = t83;

    // 0x180b19bf3: lea r9, [rdi + rcx]
    r9 = t84;

    // 0x180b19bf7: sub r12, rdi
    r12 = t85;

    // 0x180b19bfe: add r9, rax
    r9 = v7579;

    // 0x180b19c01: mov rdi, r12
    rdi = v7581;

    // 0x180b19c04: sub rdi, rax
    rdi = v7601;

    // 0x180b19c0b: add rdi, r9
    rdi = v7593;

    // 0x180b19c0e: mov rax, qword ptr [rbp - 0x128]
    rax = v4684;

    // 0x180b19c1c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5554;

    // 0x180b19c23: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3034;

    // 0x180b19c2a: sub r9, rcx
    r9 = v7634;

    // 0x180b19c34: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x180b19c3b: mov rax, qword ptr [rbp - 0x10]
    rax = v7265;

    // 0x180b19c5d: or rax, r14
    rax = v7704;

    // 0x180b19c60: or rax, r11
    rax = v7706;

    // 0x180b19c63: imul rax, r9
    rax = v7636;

    // 0x180b19c67: add rax, rcx
    rax = v7720;

    // 0x180b19c6a: mov rsi, rcx
    rsi = v7632;

    // 0x180b19c75: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3075;

    // 0x180b19c7c: sub rcx, r10
    rcx = t86;

    // 0x180b19c89: add rax, rcx
    rax = t87;

    // 0x180b19c8c: mov r9, qword ptr [rbp - 0x170]
    r9 = v2940;

    // 0x180b19c93: or r15, r9
    r15 = v7765;

    // 0x180b19c96: mov r13, qword ptr [rbp - 0x58]
    r13 = v7243;

    // 0x180b19c9a: or r15, r13
    r15 = v7767;

    // 0x180b19c9d: or r15, r8
    r15 = v7776;

    // 0x180b19ca0: imul r15, rax
    r15 = v7757;

    // 0x180b19cb1: add rax, r15
    rax = t88;

    // 0x180b19cbc: mov rcx, rsi
    rcx = v7732;

    // 0x180b19cd3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4000;

    // 0x180b19cda: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2980;

    // 0x180b19ceb: imul rdx, rax
    rdx = v7835;

    // 0x180b19cf2: mov rdi, rcx
    rdi = v7867;

    // 0x180b19d09: sub rax, rcx
    rax = v7891;

    // 0x180b19d17: add rdx, rcx
    rdx = v7887;

    // 0x180b19d1a: add rdx, rax
    rdx = v7907;

    // 0x180b19d1d: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3118;

    // 0x180b19d35: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3105;

    // 0x180b19d57: mov rcx, r9
    rcx = v7765;

    // 0x180b19d66: mov rax, qword ptr [rbp - 0x48]
    rax = v2865;

    // 0x180b19d75: or rax, rcx
    rax = v8022;

    // 0x180b19d7b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6942;

    // 0x180b19d81: or rdx, rax
    rdx = v8029;

    // 0x180b19d84: mov eax, dword ptr [rbp - 0x8c]
    rax = t89;

    // 0x180b19d8a: and al, byte ptr [rbp - 0x60]
    rax = t90;

    // 0x180b19d8d: and al, byte ptr [rbp - 0x50]
    rax = t91;

    // 0x180b19d93: mov rax, qword ptr [rbp - 0xf0]
    rax = v6281;

    // 0x180b19d9c: or rax, rdx
    rax = v8047;

    // 0x180b19d9f: mov rcx, rax
    rcx = v8082;

    // 0x180b19da2: mul r10
    rax = v7959;

    // 0x180b19da5: imul rdi, rcx
    rdi = v7967;

    // 0x180b19da9: add rdx, rdi
    rdx = v8096;

    // 0x180b19dd2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5979;

    // 0x180b19de4: sub rcx, rax
    rcx = v8162;

    // 0x180b19de7: mov r11, qword ptr [rbp - 0x30]
    r11 = v6817;

    // 0x180b19def: sub rbx, rax
    rbx = v7164;

    // 0x180b19df2: sub rbx, rcx
    rbx = v8178;

    // 0x180b19e02: add rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x180b19e09: add rax, rcx
    rax = v8204;

    // 0x180b19e1d: add rcx, rdx
    rcx = v8222;

    // 0x180b19e32: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5884;

    // 0x180b19e55: add rcx, rdx
    rcx = v8267;

    // 0x180b19e5d: sub rdx, rcx
    rdx = v8263;

    // 0x180b19e6a: add rsi, rdx
    rsi = v8289;

    // 0x180b19e71: sub rdx, rsi
    rdx = v8281;

    // 0x180b19e7e: add rdi, rdx
    rdi = v8311;

    // 0x180b19e85: sub rdx, rdi
    rdx = v8303;

    // 0x180b19e92: add r9, rdx
    r9 = v8333;

    // 0x180b19e9a: sub rdx, r9
    rdx = v8325;

    // 0x180b19ea7: add r10, rdx
    r10 = v8355;

    // 0x180b19eae: sub rdx, r10
    rdx = v8347;

    // 0x180b19ebb: add r11, rdx
    r11 = v8377;

    // 0x180b19ec2: add rax, r8
    rax = v7845;

    // 0x180b19ec5: add rax, rcx
    rax = v8391;

    // 0x180b19ec8: add rax, rsi
    rax = v8399;

    // 0x180b19ecb: add rax, rdi
    rax = v8407;

    // 0x180b19ece: add rax, r9
    rax = v8415;

    // 0x180b19ed1: add rax, r10
    rax = v8423;

    // 0x180b19ed4: add rax, r11
    rax = v8431;

    // 0x180b19eef: pop rbp
    rbp = v2057;

    // 0x18103cf74: mov rbp, rsp
    rbp = v8478;

    // 0x18103cf7e: mov rdi, qword ptr [r12 + 0x170]
    rdi = v7927;

    // 0x18103cf99: mov rdx, rdi
    rdx = v8500;

    // 0x18103cfb7: mov rdx, rcx
    rdx = v8582;

    // 0x18103cfbe: or r9, rdx
    r9 = v8522;

    // 0x18103cfc1: mov rdx, rdi
    rdx = v8500;

    // 0x18103cfed: or r9, rax
    r9 = v8655;

    // 0x18103cffa: mov rsi, rdi
    rsi = v8500;

    // 0x18103cffd: xor rsi, rdx
    rsi = v8669;

    // 0x18103d004: mov rax, rsi
    rax = v8680;

    // 0x18103d00b: mov r15, qword ptr [r12 + 0x198]
    r15 = v8234;

    // 0x18103d01c: mov r10, rsi
    r10 = v8680;

    // 0x18103d021: shr r10, cl
    r10 = v8712;

    // 0x18103d03a: mov r11, rdi
    r11 = v8500;

    // 0x18103d03d: xor r11, rsi
    r11 = v8743;

    // 0x18103d044: mov rax, r11
    rax = v8754;

    // 0x18103d04b: mov rdx, r11
    rdx = v8754;

    // 0x18103d050: shr rdx, cl
    rdx = v8767;

    // 0x18103d079: mov r11, rdi
    r11 = v8500;

    // 0x18103d07c: xor r11, r10
    r11 = v8814;

    // 0x18103d083: mov rax, r11
    rax = v8825;

    // 0x18103d08a: mov r14, r11
    r14 = v8825;

    // 0x18103d095: shr r14, cl
    r14 = v8838;

    // 0x18103d0c8: mov r11, rdi
    r11 = v8500;

    // 0x18103d0cb: xor r11, rsi
    r11 = v8905;

    // 0x18103d0d2: mov rax, r11
    rax = v8916;

    // 0x18103d0d9: mov r14, r11
    r14 = v8916;

    // 0x18103d0de: shr r14, cl
    r14 = v8929;

    // 0x18103d116: mov rbx, rax
    rbx = v8999;

    // 0x18103d119: mov r14, rax
    r14 = v8999;

    // 0x18103d17f: add rbx, r9
    rbx = v8662;

    // 0x18103d195: imul rcx, rax
    rcx = v9124;

    // 0x18103d1d1: mov r9, rdi
    r9 = v8500;

    // 0x18103d1d4: mov rcx, rdi
    rcx = v8500;

    // 0x18103d1de: mov rsi, rdi
    rsi = v8500;

    // 0x18103d201: mov r13, rdi
    r13 = v8500;

    // 0x18103d204: xor r13, rdx
    r13 = v9273;

    // 0x18103d20b: mov rax, r13
    rax = v9284;

    // 0x18103d224: mov r12, r13
    r12 = v9284;

    // 0x18103d236: or rsi, r11
    rsi = v9250;

    // 0x18103d24a: mov r13, rdi
    r13 = v8500;

    // 0x18103d24d: xor r13, rdx
    r13 = v9370;

    // 0x18103d254: mov rax, r13
    rax = v9381;

    // 0x18103d25b: mov r11, r13
    r11 = v9381;

    // 0x18103d28a: mov rax, r9
    rax = v9206;

    // 0x18103d28d: xor rax, rdi
    rax = v9441;

    // 0x18103d294: mov r12, rax
    r12 = v9452;

    // 0x18103d29b: mov r13, rax
    r13 = v9452;

    // 0x18103d2c8: mov r12, r14
    r12 = v9003;

    // 0x18103d2e2: mov rax, r9
    rax = v9206;

    // 0x18103d2e5: xor rax, r8
    rax = v9542;

    // 0x18103d2ec: mov rdx, rax
    rdx = v9553;

    // 0x18103d2f3: mov rdi, rax
    rdi = v9553;

    // 0x18103d327: mov rdx, rax
    rdx = v9618;

    // 0x18103d331: add rsi, r12
    rsi = v9625;

    // 0x18103d334: mov rax, qword ptr [rbp - 0x20]
    rax = v9145;

    // 0x18103d33b: mov r11, rsi
    r11 = v9660;

    // 0x18103d377: add rcx, rax
    rcx = v9691;

    // 0x18103d37a: mov r8, rcx
    r8 = v9729;

    // 0x18103d388: sub rdi, r9
    rdi = v9750;

    // 0x18103d38b: mov r14, qword ptr [rbp - 0xa8]
    r14 = v8981;

    // 0x18103d392: mov rax, r14
    rax = v9760;

    // 0x18103d3a0: sub rsi, r9
    rsi = v9768;

    // 0x18103d3a3: sub rsi, rax
    rsi = v9770;

    // 0x18103d3aa: sub rdi, rax
    rdi = v9786;

    // 0x18103d3ad: add rax, r9
    rax = v9206;

    // 0x18103d3b0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9132;

    // 0x18103d3b4: imul rsi, rdx
    rsi = v9778;

    // 0x18103d3b8: add rax, rsi
    rax = v9808;

    // 0x18103d3c2: mov r10, rdi
    r10 = v9831;

    // 0x18103d3ef: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7651;

    // 0x18103d3f6: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2234;

    // 0x18103d411: mov rax, qword ptr [rbp - 0x30]
    rax = v9191;

    // 0x18103d419: add rsi, rdi
    rsi = v9902;

    // 0x18103d42e: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2398;

    // 0x18103d45b: mov r10, qword ptr [rbp - 0x28]
    r10 = v8531;

    // 0x18103d463: mov r8, rdi
    r8 = v10016;

    // 0x18103d46a: or rax, r8
    rax = v9990;

    // 0x18103d47a: mov r11, qword ptr [rbp - 0x70]
    r11 = v8602;

    // 0x18103d496: or rax, rsi
    rax = v10071;

    // 0x18103d4a0: mov r12, r8
    r12 = v10085;

    // 0x18103d4aa: add r12, rax
    r12 = v10078;

    // 0x18103d4b7: imul rax, rdx
    rax = v10111;

    // 0x18103d4bb: mov rsi, rax
    rsi = v10119;

    // 0x18103d4d3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9230;

    // 0x18103d4de: or rdi, rax
    rdi = v10129;

    // 0x18103d4e1: mov rax, r8
    rax = v10085;

    // 0x18103d4e4: mov rbx, r8
    rbx = v10085;

    // 0x18103d4f2: add rdi, rax
    rdi = v10180;

    // 0x18103d513: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9191;

    // 0x18103d530: mov rdx, r9
    rdx = v9206;

    // 0x18103d549: mov r8, rdi
    r8 = v10332;

    // 0x18103d550: or r12, r8
    r12 = v10308;

    // 0x18103d56e: or r12, rsi
    r12 = v10383;

    // 0x18103d571: mov r13, rbx
    r13 = v10170;

    // 0x18103d57b: mov rcx, r14
    rcx = v9760;

    // 0x18103d57e: add r13, r12
    r13 = v10390;

    // 0x18103d58b: mov r9, qword ptr [rbp - 0x48]
    r9 = v9132;

    // 0x18103d58f: imul rsi, r9
    rsi = v10423;

    // 0x18103d593: mov rdi, rsi
    rdi = v10433;

    // 0x18103d596: mov r12, rdx
    r12 = v10304;

    // 0x18103d5aa: mov rax, qword ptr [rbp - 0x50]
    rax = v9210;

    // 0x18103d5b1: mov r10, qword ptr [rbp - 0x18]
    r10 = v9230;

    // 0x18103d5c0: or r8, rsi
    r8 = v10445;

    // 0x18103d5c3: mov rsi, rbx
    rsi = v10170;

    // 0x18103d5c9: mov r14, qword ptr [rbp - 0x40]
    r14 = v9618;

    // 0x18103d5d4: add r8, rsi
    r8 = v10500;

    // 0x18103d5e4: mov r13, qword ptr [rbp - 0x30]
    r13 = v9191;

    // 0x18103d606: mov rdx, r15
    rdx = v8693;

    // 0x18103d633: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8531;

    // 0x18103d641: or rdi, rsi
    rdi = v10630;

    // 0x18103d648: mov rsi, r11
    rsi = v10050;

    // 0x18103d664: or rdi, rsi
    rdi = v10696;

    // 0x18103d66e: mov rsi, r11
    rsi = v10719;

    // 0x18103d682: mov r8, rdi
    r8 = v10712;

    // 0x18103d685: sub rcx, rsi
    rcx = v10737;

    // 0x18103d688: imul rcx, r9
    rcx = v10747;

    // 0x18103d68c: mov r9, rcx
    r9 = v10755;

    // 0x18103d6a1: lea r15, [rsi + r8]
    r15 = v10745;

    // 0x18103d6a5: mov rbx, r8
    rbx = v10745;

    // 0x18103d6bd: or r10, rdi
    r10 = v10765;

    // 0x18103d6c4: mov rdi, r11
    rdi = v10719;

    // 0x18103d6dc: add rdi, r10
    rdi = v10850;

    // 0x18103d6df: sub rdi, rsi
    rdi = v10880;

    // 0x18103d6e5: mov r8, rdi
    r8 = v10896;

    // 0x18103d72a: add rsi, rdi
    rsi = v10952;

    // 0x18103d73e: mov rax, rdx
    rax = v10586;

    // 0x18103d74b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9729;

    // 0x18103d76f: mov r15, qword ptr [rbp - 0x110]
    r15 = v9048;

    // 0x18103d77a: sub rcx, rsi
    rcx = v11034;

    // 0x18103d78a: add rsi, qword ptr [rbp - 0x68]
    rsi = v9952;

    // 0x18103d792: add rsi, rdx
    rsi = v11066;

    // 0x18103d79c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v7651;

    // 0x18103d7a3: mov r11, qword ptr [r9 + 0xf0]
    r11 = v2247;

    // 0x18103d7aa: lea rcx, [r11 + 0x10]
    rcx = t92;

    // 0x18103d7b8: and rdx, rcx
    rdx = t93;

    // 0x18103d7c6: mov r10, r11
    r10 = v11099;

    // 0x18103d7c9: shr r10, 0x24
    r10 = t94;

    // 0x18103d7d1: adc r10d, 0
    r10 = t95;

    // 0x18103d7d5: shl r10, 0x24
    r10 = t96;

    // 0x18103d7d9: or r10, rdx
    r10 = t97;

    // 0x18103d7dc: mov rdi, rbx
    rdi = v10774;

    // 0x18103d7df: sub rdi, r10
    rdi = t98;

    // 0x18103d7e9: mov rsi, r12
    rsi = v10439;

    // 0x18103d7ec: sbb rsi, r11
    rsi = t99;

    // 0x18103d7f6: mov rax, qword ptr [rbp - 0xb8]
    rax = v9078;

    // 0x18103d805: mov rcx, rdi
    rcx = v11215;

    // 0x18103d808: add rcx, r10
    rcx = v11160;

    // 0x18103d80b: mov rdx, rsi
    rdx = v11211;

    // 0x18103d80e: adc rdx, r11
    rdx = t100;

    // 0x18103d811: mov rax, qword ptr [r9 + 0xb8]
    rax = v7724;

    // 0x18103d818: lea r8d, [rax + 0x10]
    r8 = t101;

    // 0x18103d81c: and r8d, 0xfffffff
    r8 = t102;

    // 0x18103d823: mov r9, rax
    r9 = v11239;

    // 0x18103d826: shr r9, 0x1c
    r9 = t103;

    // 0x18103d830: setb bl
    rbx = t104;

    // 0x18103d833: add r9d, ebx
    r9 = t105;

    // 0x18103d836: mov r14, r9
    r14 = v11279;

    // 0x18103d839: shl r14, 0x1c
    r14 = t106;

    // 0x18103d83d: or r8, r14
    r8 = t107;

    // 0x18103d840: mov r14, rax
    r14 = v11239;

    // 0x18103d847: shr r14, 0x38
    r14 = t108;

    // 0x18103d852: sete r9b
    r9 = t109;

    // 0x18103d856: and bl, r9b
    rbx = t110;

    // 0x18103d859: add bl, r14b
    rbx = t111;

    // 0x18103d866: and r9, r8
    r9 = t112;

    // 0x18103d869: movzx r8d, bl
    r8 = t113;

    // 0x18103d86d: shl r8, 0x38
    r8 = t114;

    // 0x18103d871: or r9, r8
    r9 = t115;

    // 0x18103d87b: mov r8, r9
    r8 = v11367;

    // 0x18103d885: sub r8, r10
    r8 = t116;

    // 0x18103d88f: mov r9, rax
    r9 = v11239;

    // 0x18103d892: sbb r9, r11
    r9 = t117;

    // 0x18103d89c: sub r8, rdi
    r8 = v11398;

    // 0x18103d89f: sbb r9, rsi
    r9 = t118;

    // 0x18103d8aa: add rcx, r8
    rcx = v11221;

    // 0x18103d8ad: adc rdx, r9
    rdx = t119;

    // 0x18103d8b0: mov r15, qword ptr [rbp - 0x18]
    r15 = v10818;

    // 0x18103d8b4: sub r15, r10
    r15 = t120;

    // 0x18103d8bb: mov rbx, r12
    rbx = v10439;

    // 0x18103d8be: sbb rbx, r11
    rbx = t121;

    // 0x18103d8c8: sub r15, rdi
    r15 = v11480;

    // 0x18103d8cb: mov rdi, rbx
    rdi = v11501;

    // 0x18103d8ce: sbb rdi, rsi
    rdi = t122;

    // 0x18103d8d1: sub r15, r8
    r15 = v11520;

    // 0x18103d8d4: sbb rdi, r9
    rdi = t123;

    // 0x18103d8df: add r15, rcx
    r15 = v11462;

    // 0x18103d8e9: adc rdi, rdx
    rdi = t124;

    // 0x18103d8fd: mov r9, r11
    r9 = v11099;

    // 0x18103d900: xor r9, rdx
    r9 = t125;

    // 0x18103d903: imul r9, rdx
    r9 = t126;

    // 0x18103d907: mov rdi, r9
    rdi = v11611;

    // 0x18103d90a: shr rdi, 0x3c
    rdi = t127;

    // 0x18103d90e: mov r13, qword ptr [rbp - 0x90]
    r13 = v10586;

    // 0x18103d920: mov r10, r9
    r10 = v11611;

    // 0x18103d925: shr r10, cl
    r10 = t128;

    // 0x18103d928: mov ecx, edi
    rcx = t129;

    // 0x18103d92a: shr r10, cl
    r10 = t130;

    // 0x18103d937: mov r14, r11
    r14 = v11099;

    // 0x18103d93a: xor r14, rbx
    r14 = t131;

    // 0x18103d93d: imul r14, rbx
    r14 = t132;

    // 0x18103d941: mov rdi, r14
    rdi = v11675;

    // 0x18103d944: shr rdi, 0x3c
    rdi = t133;

    // 0x18103d948: mov r8, r14
    r8 = v11675;

    // 0x18103d94d: shr r8, cl
    r8 = t134;

    // 0x18103d950: mov ecx, edi
    rcx = t135;

    // 0x18103d952: shr r8, cl
    r8 = t136;

    // 0x18103d955: xor r10, r9
    r10 = t137;

    // 0x18103d958: imul r10, rdx
    r10 = t138;

    // 0x18103d95c: xor r8, r14
    r8 = t139;

    // 0x18103d95f: imul r8, rbx
    r8 = t140;

    // 0x18103d96d: mov r9, r11
    r9 = v11099;

    // 0x18103d970: xor r9, rdx
    r9 = t141;

    // 0x18103d973: imul r9, rdx
    r9 = t142;

    // 0x18103d977: mov rdi, r9
    rdi = v11742;

    // 0x18103d97a: shr rdi, 0x3c
    rdi = t143;

    // 0x18103d97e: mov rbx, r9
    rbx = v11742;

    // 0x18103d983: shr rbx, cl
    rbx = t144;

    // 0x18103d986: mov ecx, edi
    rcx = t145;

    // 0x18103d988: shr rbx, cl
    rbx = t146;

    // 0x18103d98b: xor rbx, r9
    rbx = t147;

    // 0x18103d98e: imul rbx, rdx
    rbx = t148;

    // 0x18103d992: xor r10, r8
    r10 = t149;

    // 0x18103d9a6: add rdx, r10
    rdx = t150;

    // 0x18103d9a9: xor rbx, r8
    rbx = t151;

    // 0x18103d9bb: sete dil
    rdi = t152;

    // 0x18103d9bf: mov r10d, edi
    r10 = t153;

    // 0x18103d9d2: mov rbx, r11
    rbx = v11099;

    // 0x18103d9d9: xor rbx, r9
    rbx = t154;

    // 0x18103d9dc: imul rbx, r9
    rbx = t155;

    // 0x18103d9e0: mov rdi, rbx
    rdi = v11873;

    // 0x18103d9e3: shr rdi, 0x3c
    rdi = t156;

    // 0x18103d9e7: mov r14, rbx
    r14 = v11873;

    // 0x18103d9ec: shr r14, cl
    r14 = t157;

    // 0x18103d9ef: mov ecx, edi
    rcx = t158;

    // 0x18103d9f1: shr r14, cl
    r14 = t159;

    // 0x18103d9f4: xor r14, rbx
    r14 = t160;

    // 0x18103d9f7: imul r14, r9
    r14 = t161;

    // 0x18103d9fb: xor r14, r8
    r14 = t162;

    // 0x18103da0d: sete al
    rax = t163;

    // 0x18103da20: mov rbx, r11
    rbx = v11099;

    // 0x18103da23: xor rbx, r9
    rbx = t164;

    // 0x18103da26: imul rbx, r9
    rbx = t165;

    // 0x18103da2a: mov rdi, rbx
    rdi = v11962;

    // 0x18103da2d: shr rdi, 0x3c
    rdi = t166;

    // 0x18103da31: mov r14, rbx
    r14 = v11962;

    // 0x18103da36: shr r14, cl
    r14 = t167;

    // 0x18103da39: mov ecx, edi
    rcx = t168;

    // 0x18103da3b: shr r14, cl
    r14 = t169;

    // 0x18103da3e: xor r14, rbx
    r14 = t170;

    // 0x18103da41: imul r14, r9
    r14 = t171;

    // 0x18103da45: xor r14, r8
    r14 = t172;

    // 0x18103da48: and eax, r10d
    rax = t173;

    // 0x18103da4b: mov r11d, eax
    r11 = t173;

    // 0x18103da63: sete al
    rax = t174;

    // 0x18103da73: mov r9, r12
    r9 = v10439;

    // 0x18103da76: xor r9, rdi
    r9 = v12057;

    // 0x18103da7d: mov rsi, r9
    rsi = v12068;

    // 0x18103da84: mov r8, r9
    r8 = v12068;

    // 0x18103da87: mov r10b, byte ptr [rbp - 0x88]
    r10 = t175;

    // 0x18103da8e: mov ecx, r10d
    rcx = t176;

    // 0x18103da91: shr r8, cl
    r8 = v12081;

    // 0x18103daa6: mov rbx, r12
    rbx = v10439;

    // 0x18103daa9: mov r15, r12
    r15 = v10439;

    // 0x18103daac: xor rbx, r9
    rbx = v12111;

    // 0x18103dab3: mov rsi, rbx
    rsi = v12124;

    // 0x18103daba: mov r14, rbx
    r14 = v12124;

    // 0x18103dabd: mov ecx, r10d
    rcx = t177;

    // 0x18103dac0: shr r14, cl
    r14 = v12137;

    // 0x18103dad3: mov ecx, r11d
    rcx = t173;

    // 0x18103dad6: and ecx, eax
    rcx = t178;

    // 0x18103dadf: imul rdx, rcx
    rdx = t179;

    // 0x18103dae3: mov r12, qword ptr [rbp - 0xb8]
    r12 = v9078;

    // 0x18103dafa: sub rdi, rdx
    rdi = t180;

    // 0x18103db2b: mov rbx, r15
    rbx = v12115;

    // 0x18103db2e: xor rbx, r9
    rbx = v12273;

    // 0x18103db35: mov rsi, rbx
    rsi = v12284;

    // 0x18103db3c: mov r14, rbx
    r14 = v12284;

    // 0x18103db3f: mov ecx, r10d
    rcx = t181;

    // 0x18103db42: shr r14, cl
    r14 = v12297;

    // 0x18103db61: sete r11b
    r11 = t182;

    // 0x18103db73: mov rbx, r15
    rbx = v12115;

    // 0x18103db7d: xor rbx, r9
    rbx = v12352;

    // 0x18103db84: mov rsi, rbx
    rsi = v12374;

    // 0x18103db8b: mov r14, rbx
    r14 = v12374;

    // 0x18103db8e: mov ecx, r10d
    rcx = t183;

    // 0x18103db91: shr r14, cl
    r14 = v12387;

    // 0x18103dbd1: mov r14, r15
    r14 = v12115;

    // 0x18103dbd4: xor r14, rbx
    r14 = v12470;

    // 0x18103dbdb: mov rsi, r14
    rsi = v12481;

    // 0x18103dbe2: mov r15, r14
    r15 = v12481;

    // 0x18103dbe5: mov ecx, r10d
    rcx = t184;

    // 0x18103dbe8: shr r15, cl
    r15 = v12494;

    // 0x18103dbfa: add rdi, rdx
    rdi = v12194;

    // 0x18103dbfd: sub r15, rdi
    r15 = t185;

    // 0x18103dc0a: add rcx, r15
    rcx = t186;

    // 0x18103dc1f: mov rax, rcx
    rax = v12579;

    // 0x18103dc2c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11239;

    // 0x18103dc30: mov r9, rdx
    r9 = v12587;

    // 0x18103dc33: xor r9, r8
    r9 = t187;

    // 0x18103dc36: imul r9, r8
    r9 = t188;

    // 0x18103dc3a: mov rsi, r9
    rsi = v12598;

    // 0x18103dc3d: shr rsi, 0x3c
    rsi = t189;

    // 0x18103dc41: mov r10, r13
    r10 = v11624;

    // 0x18103dc4d: mov r15, r9
    r15 = v12598;

    // 0x18103dc52: shr r15, cl
    r15 = t190;

    // 0x18103dc55: mov ecx, esi
    rcx = t191;

    // 0x18103dc57: shr r15, cl
    r15 = t192;

    // 0x18103dc5a: add rax, rdi
    rax = v12533;

    // 0x18103dc5d: mov r12, rax
    r12 = v12651;

    // 0x18103dc6e: mov r13, rdx
    r13 = v12587;

    // 0x18103dc71: mov r11, rdx
    r11 = v12587;

    // 0x18103dc74: xor r13, rdi
    r13 = t193;

    // 0x18103dc77: imul r13, rdi
    r13 = t194;

    // 0x18103dc7b: mov rsi, r13
    rsi = v12685;

    // 0x18103dc7e: shr rsi, 0x3c
    rsi = t195;

    // 0x18103dc82: mov r14, r13
    r14 = v12685;

    // 0x18103dc87: shr r14, cl
    r14 = t196;

    // 0x18103dc8a: mov ecx, esi
    rcx = t197;

    // 0x18103dc8c: shr r14, cl
    r14 = t198;

    // 0x18103dc8f: xor r15, r9
    r15 = t199;

    // 0x18103dc92: imul r15, r8
    r15 = t200;

    // 0x18103dc96: xor r14, r13
    r14 = t201;

    // 0x18103dc99: imul r14, rdi
    r14 = t202;

    // 0x18103dc9d: mov rax, r10
    rax = v12611;

    // 0x18103dcaa: mov rax, qword ptr [rbp - 0x110]
    rax = v9048;

    // 0x18103dcbd: sub rdx, r12
    rdx = t203;

    // 0x18103dccb: mov r12, rdx
    r12 = v12790;

    // 0x18103dcce: xor r15, r14
    r15 = t204;

    // 0x18103dcde: xor rdx, r15
    rdx = t205;

    // 0x18103dce8: sete r9b
    r9 = t206;

    // 0x18103dcfa: mov rsi, r11
    rsi = v12676;

    // 0x18103dcfd: xor rsi, r15
    rsi = t207;

    // 0x18103dd00: imul rsi, r15
    rsi = t208;

    // 0x18103dd04: mov rdi, rsi
    rdi = v12854;

    // 0x18103dd07: shr rdi, 0x3c
    rdi = t209;

    // 0x18103dd0b: mov r13, rsi
    r13 = v12854;

    // 0x18103dd10: shr r13, cl
    r13 = t210;

    // 0x18103dd13: mov ecx, edi
    rcx = t211;

    // 0x18103dd15: shr r13, cl
    r13 = t212;

    // 0x18103dd18: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7651;

    // 0x18103dd1f: mov rcx, qword ptr [rdx]
    rcx = v7653;

    // 0x18103dd29: mov rcx, qword ptr [rdx + 0x78]
    rcx = v7468;

    // 0x18103dd34: mov rdi, qword ptr [rdx + 0x80]
    rdi = v7615;

    // 0x18103dd3b: mov rcx, qword ptr [rdx + 0x120]
    rcx = v7804;

    // 0x18103dd65: mov rcx, qword ptr [rdx + 0x178]
    rcx = v2057;

    // 0x18103dd6c: mov r8, qword ptr [rdx + 0x188]
    r8 = v8116;

    // 0x18103dd7a: mov r8, qword ptr [rdx + 0x180]
    r8 = v8108;

    // 0x18103dd85: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9670;

    // 0x18103dd89: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9935;

    // 0x18103dd94: xor r13, rsi
    r13 = t213;

    // 0x18103dd97: imul r13, r15
    r13 = t214;

    // 0x18103dd9b: xor r13, r14
    r13 = t215;

    // 0x18103dda8: xor rcx, r13
    rcx = t216;

    // 0x18103ddb2: sete dl
    rdx = t217;

    // 0x18103ddc2: mov r15, r11
    r15 = v12676;

    // 0x18103ddc5: xor r15, r10
    r15 = t218;

    // 0x18103ddc8: imul r15, r10
    r15 = t219;

    // 0x18103ddcc: mov rsi, r15
    rsi = v13055;

    // 0x18103ddcf: shr rsi, 0x3c
    rsi = t220;

    // 0x18103ddd3: mov r13, r15
    r13 = v13055;

    // 0x18103ddd8: shr r13, cl
    r13 = t221;

    // 0x18103dddb: mov ecx, esi
    rcx = t222;

    // 0x18103dddd: shr r13, cl
    r13 = t223;

    // 0x18103dde0: xor r13, r15
    r13 = t224;

    // 0x18103dde3: imul r13, r10
    r13 = t225;

    // 0x18103dde7: mov r10d, r9d
    r10 = t226;

    // 0x18103ddea: and r10b, dl
    r10 = t227;

    // 0x18103dded: and r10b, al
    r10 = t228;

    // 0x18103ddf0: xor r13, r14
    r13 = t229;

    // 0x18103ddff: xor rcx, r13
    rcx = t230;

    // 0x18103de09: sete al
    rax = t231;

    // 0x18103de1c: mov r13, r11
    r13 = v12676;

    // 0x18103de1f: xor r13, r15
    r13 = t232;

    // 0x18103de22: imul r13, r15
    r13 = t233;

    // 0x18103de26: mov rsi, r13
    rsi = v13171;

    // 0x18103de29: shr rsi, 0x3c
    rsi = t234;

    // 0x18103de2d: mov r11, r13
    r11 = v13171;

    // 0x18103de32: shr r11, cl
    r11 = t235;

    // 0x18103de35: mov ecx, esi
    rcx = t236;

    // 0x18103de37: shr r11, cl
    r11 = t237;

    // 0x18103de3a: mov rax, qword ptr [rbp - 0x60]
    rax = v9812;

    // 0x18103de3e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9916;

    // 0x18103de45: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9971;

    // 0x18103de50: mov rax, qword ptr [rbp - 0xe0]
    rax = v10208;

    // 0x18103de57: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10275;

    // 0x18103de64: xor r11, r13
    r11 = t238;

    // 0x18103de67: imul r11, r15
    r11 = t239;

    // 0x18103de6b: xor r11, r14
    r11 = t240;

    // 0x18103de75: mov rbx, qword ptr [rbp - 0x58]
    rbx = v12651;

    // 0x18103de79: sub r11, rbx
    r11 = t241;

    // 0x18103de7c: mov rsi, r12
    rsi = v12794;

    // 0x18103de86: sub r11, r12
    r11 = v13263;

    // 0x18103de93: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v12115;

    // 0x18103de9a: mov r15, rdx
    r15 = v13294;

    // 0x18103de9d: xor r15, rax
    r15 = v13292;

    // 0x18103dea4: mov rax, r15
    rax = v13305;

    // 0x18103deab: mov r14, r15
    r14 = v13305;

    // 0x18103deca: add r12, r11
    r12 = t242;

    // 0x18103ded7: mov rax, rdx
    rax = v13294;

    // 0x18103deda: mov r9, rdx
    r9 = v13294;

    // 0x18103dedd: xor rax, r13
    rax = v13350;

    // 0x18103dee4: mov rdx, rax
    rdx = v13363;

    // 0x18103deeb: mov r11, rax
    r11 = v13363;

    // 0x18103df23: mov rax, qword ptr [rbp - 0x90]
    rax = v10586;

    // 0x18103df2a: mov r13, qword ptr [rbp - 0x30]
    r13 = v9191;

    // 0x18103df35: add r10, rbx
    r10 = v13261;

    // 0x18103df42: sub rbx, r10
    rbx = t243;

    // 0x18103df78: mov r14, r9
    r14 = v13354;

    // 0x18103df7b: xor r14, rsi
    r14 = v13525;

    // 0x18103df82: mov rax, r14
    rax = v13536;

    // 0x18103df89: mov r15, r14
    r15 = v13536;

    // 0x18103dfc8: mov r15, r9
    r15 = v13354;

    // 0x18103dfcb: xor r15, rdx
    r15 = v13624;

    // 0x18103dfd2: mov rax, r15
    rax = v13635;

    // 0x18103dfd9: mov r13, r15
    r13 = v13635;

    // 0x18103e013: mov r13, rax
    r13 = v13716;

    // 0x18103e020: mov r14, r9
    r14 = v13354;

    // 0x18103e023: xor r14, rdx
    r14 = v13725;

    // 0x18103e02a: mov rax, r14
    rax = v13736;

    // 0x18103e031: mov r9, r14
    r9 = v13736;

    // 0x18103e050: mov rax, r9
    rax = v13780;

    // 0x18103e053: sub rax, qword ptr [rbp - 0x58]
    rax = t244;

    // 0x18103e057: sub rax, qword ptr [rbp - 0x158]
    rax = v13800;

    // 0x18103e05e: sub rax, r12
    rax = v13808;

    // 0x18103e061: sub rax, rbx
    rax = v13816;

    // 0x18103e06e: add rcx, rax
    rcx = t245;

    // 0x18103e071: add r10, qword ptr [rbp - 0xa8]
    r10 = t246;

    // 0x18103e078: add r10, rbx
    r10 = v13842;

    // 0x18103e085: add rax, r10
    rax = t247;

    // 0x18103e08c: add rax, rcx
    rax = v13860;

    // 0x18103e0af: and ecx, dword ptr [rbp - 0x10]
    rcx = t248;

    // 0x18103e0b2: and ecx, dword ptr [rbp - 0xd0]
    rcx = t249;

    // 0x18103e0c2: mov rbx, qword ptr [rbp - 0x128]
    rbx = v12561;

    // 0x18103e0c9: or ecx, ebx
    rcx = t249;

    // 0x18103e0ce: and ecx, eax
    rcx = t250;

    // 0x18103e0d0: mov r10, qword ptr [rbp - 0x60]
    r10 = v13422;

    // 0x18103e0d4: or ecx, r10d
    rcx = t250;

    // 0x18103e0da: and edx, ecx
    rdx = t251;

    // 0x18103e0dc: mov rcx, qword ptr [rbp - 0x160]
    rcx = v12918;

    // 0x18103e0e3: mov rsi, qword ptr [rbp - 0x168]
    rsi = v12903;

    // 0x18103e0ea: sub rsi, rcx
    rsi = t252;

    // 0x18103e0ed: and edx, 1
    rdx = t253;

    // 0x18103e0f0: or edx, r13d
    rdx = t253;

    // 0x18103e0f3: imul rdx, rsi
    rdx = t254;

    // 0x18103e0f7: add rdx, rcx
    rdx = t255;

    // 0x18103e10b: mov r15, qword ptr [rbp - 0x90]
    r15 = v10586;

    // 0x18103e11f: imul rcx, rdi
    rcx = t256;

    // 0x18103e123: sub rcx, rdx
    rcx = t257;

    // 0x18103e130: add rcx, rsi
    rcx = t258;

    // 0x18103e133: mov r11, qword ptr [rbp - 0x130]
    r11 = v12176;

    // 0x18103e13a: imul rcx, r11
    rcx = t259;

    // 0x18103e13e: add rcx, rdx
    rcx = t260;

    // 0x18103e14e: sub r8, rcx
    r8 = t261;

    // 0x18103e15b: add rdx, r8
    rdx = t262;

    // 0x18103e163: sub rdi, rcx
    rdi = t263;

    // 0x18103e166: sub rdi, rdx
    rdi = v14119;

    // 0x18103e169: add rdi, rsi
    rdi = t264;

    // 0x18103e16c: mov rsi, rdi
    rsi = v14135;

    // 0x18103e180: sub r8, rcx
    r8 = t265;

    // 0x18103e183: sub r8, rdx
    r8 = v14158;

    // 0x18103e186: sub r8, rsi
    r8 = v14166;

    // 0x18103e193: add r9, r8
    r9 = t266;

    // 0x18103e196: mov r14, qword ptr [rbp - 0x68]
    r14 = v12777;

    // 0x18103e1ab: sub r8, rcx
    r8 = t267;

    // 0x18103e1ae: sub r8, rdx
    r8 = v14207;

    // 0x18103e1b1: sub r8, rsi
    r8 = v14215;

    // 0x18103e1b4: add rsi, r9
    rsi = v14194;

    // 0x18103e1b7: sub r8, r9
    r8 = v14223;

    // 0x18103e1ba: sub rdi, rsi
    rdi = v14135;

    // 0x18103e1bd: mov r9, rdi
    r9 = v14247;

    // 0x18103e1c4: mov r15, r10
    r15 = v13970;

    // 0x18103e1c7: sub r8, r9
    r8 = v14239;

    // 0x18103e1d4: add r10, r8
    r10 = t268;

    // 0x18103e1d7: add rdx, rcx
    rdx = v14080;

    // 0x18103e1da: add rdx, rsi
    rdx = v14281;

    // 0x18103e1dd: sub rdi, r9
    rdi = v14247;

    // 0x18103e1e0: add rdx, r9
    rdx = v14289;

    // 0x18103e1e3: mov r8, qword ptr [rbp - 0x98]
    r8 = v13475;

    // 0x18103e1ee: sub rdi, r10
    rdi = v14297;

    // 0x18103e1f1: add rdx, r10
    rdx = v14305;

    // 0x18103e1fe: add rcx, rdx
    rcx = t269;

    // 0x18103e205: add rcx, rdi
    rcx = v14337;

    // 0x18103e20f: mov rdx, qword ptr [rbp - 0x178]
    rdx = v13133;

    // 0x18103e216: or rdx, qword ptr [rbp - 0x188]
    rdx = t270;

    // 0x18103e21d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13913;

    // 0x18103e228: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11239;

    // 0x18103e22c: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v11367;

    // 0x18103e233: sub rcx, rsi
    rcx = t271;

    // 0x18103e236: mov rdi, r13
    rdi = v13723;

    // 0x18103e240: or rdi, r8
    rdi = v14313;

    // 0x18103e24a: mov r10, r8
    r10 = v14313;

    // 0x18103e24d: or rdx, qword ptr [rbp - 0x180]
    rdx = t272;

    // 0x18103e254: setne dl
    rdx = t273;

    // 0x18103e257: or dl, r12b
    rdx = t274;

    // 0x18103e25a: and al, dl
    rax = t275;

    // 0x18103e25c: movzx eax, al
    rax = t276;

    // 0x18103e25f: or rax, rdi
    rax = v14467;

    // 0x18103e262: imul rax, rcx
    rax = t277;

    // 0x18103e266: add rax, rsi
    rax = t278;

    // 0x18103e270: mov r12, qword ptr [rbp - 0x48]
    r12 = v11099;

    // 0x18103e274: mov rax, r12
    rax = v14499;

    // 0x18103e277: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v11160;

    // 0x18103e27e: sub rax, rdx
    rax = t279;

    // 0x18103e281: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12219;

    // 0x18103e285: or rcx, rbx
    rcx = v13951;

    // 0x18103e28c: or r10, r14
    r10 = v14192;

    // 0x18103e28f: or r10, r11
    r10 = v14074;

    // 0x18103e292: or r10, r13
    r10 = v14540;

    // 0x18103e295: or r10, rcx
    r10 = v14547;

    // 0x18103e298: or r10, r15
    r10 = v14554;

    // 0x18103e29b: imul r10, rax
    r10 = t280;

    // 0x18103e29f: mov r11, rdx
    r11 = v14503;

    // 0x18103e2a2: add r10, rdx
    r10 = t281;

    // 0x18103e2a5: mov r13, qword ptr [rbp - 0x190]
    r13 = v12944;

    // 0x18103e2ac: sub r13, rdx
    r13 = t282;

    // 0x18103e2af: mov r15, qword ptr [rbp - 0x198]
    r15 = v12931;

    // 0x18103e2b6: sbb r15, r12
    r15 = t283;

    // 0x18103e2b9: mov eax, dword ptr [rbp - 0x10]
    rax = t284;

    // 0x18103e2bc: and al, byte ptr [rbp - 0x118]
    rax = t285;

    // 0x18103e2c2: movzx r9d, al
    r9 = t286;

    // 0x18103e2c6: and r9d, dword ptr [rbp - 0x11c]
    r9 = t287;

    // 0x18103e2d1: mov rdi, r9
    rdi = v14617;

    // 0x18103e2d4: imul rdi, r15
    rdi = t288;

    // 0x18103e2d8: imul r9, r13
    r9 = t289;

    // 0x18103e2dc: add r11, r9
    r11 = t290;

    // 0x18103e2df: mov rdx, rdi
    rdx = v14637;

    // 0x18103e2e2: adc rdx, r12
    rdx = t291;

    // 0x18103e2e5: mov rax, qword ptr [rbp - 0x90]
    rax = v10586;

    // 0x18103e2ef: mov r14, qword ptr [rbp - 0xb8]
    r14 = v9078;

    // 0x18103e2fb: mov r8, r9
    r8 = v14641;

    // 0x18103e2fe: neg r8
    r8 = t292;

    // 0x18103e306: sbb rsi, rdi
    rsi = t293;

    // 0x18103e309: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v11169;

    // 0x18103e310: sub rbx, r9
    rbx = t294;

    // 0x18103e313: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v11190;

    // 0x18103e31a: sbb r9, rdi
    r9 = t295;

    // 0x18103e325: add r11, rbx
    r11 = v14645;

    // 0x18103e328: adc rdx, r9
    rdx = t296;

    // 0x18103e33c: mov r14, qword ptr [rbp - 0x40]
    r14 = v12260;

    // 0x18103e343: sub r8, rbx
    r8 = v14685;

    // 0x18103e346: sbb rsi, r9
    rsi = t297;

    // 0x18103e349: add r13, r8
    r13 = t298;

    // 0x18103e34c: adc r15, rsi
    r15 = t299;

    // 0x18103e35b: add r11, r13
    r11 = v14731;

    // 0x18103e35e: adc rdx, r15
    rdx = t300;

    // 0x18103e361: mov rbx, r15
    rbx = v14817;

    // 0x18103e364: mov r9d, dword ptr [rbp - 0xa0]
    r9 = t301;

    // 0x18103e36b: and r9b, byte ptr [rbp - 2]
    r9 = t302;

    // 0x18103e36f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9048;

    // 0x18103e378: and r9b, dil
    r9 = t303;

    // 0x18103e37f: mov r9, qword ptr [rbp - 0x70]
    r9 = v12830;

    // 0x18103e389: mov r15, r9
    r15 = v14880;

    // 0x18103e38c: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v11398;

    // 0x18103e393: add r14, r8
    r14 = t304;

    // 0x18103e396: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v11419;

    // 0x18103e39d: adc r12, rsi
    r12 = t305;

    // 0x18103e3a0: mov rax, qword ptr [rbp - 0x220]
    rax = v10566;

    // 0x18103e3a7: mov rdi, qword ptr [rbp - 0x218]
    rdi = v10611;

    // 0x18103e3b5: sub r14, r13
    r14 = v14891;

    // 0x18103e3b8: sbb r12, rbx
    r12 = t306;

    // 0x18103e3bb: mov rdi, qword ptr [rbp - 0x230]
    rdi = v10528;

    // 0x18103e3c2: mov r9, qword ptr [rbp - 0x228]
    r9 = v10549;

    // 0x18103e3d9: add r11, r14
    r11 = v14825;

    // 0x18103e3dc: adc rdx, r12
    rdx = t307;

    // 0x18103e3df: mov rax, qword ptr [rbp - 0x30]
    rax = v9191;

    // 0x18103e407: add r8, qword ptr [rbp - 0x18]
    r8 = t308;

    // 0x18103e40b: adc rsi, qword ptr [rbp - 0x1d8]
    rsi = t309;

    // 0x18103e412: mov rax, qword ptr [rbp - 0x210]
    rax = v10776;

    // 0x18103e419: mov rdi, qword ptr [rbp - 0x208]
    rdi = v10964;

    // 0x18103e420: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v11112;

    // 0x18103e42b: sub r8, r13
    r8 = v15034;

    // 0x18103e42e: sbb rsi, rbx
    rsi = t310;

    // 0x18103e431: movsd xmm0, qword ptr [rbp - 0x1d0]
    zmm0 = t311;

    // 0x18103e439: sub r8, r14
    r8 = v15067;

    // 0x18103e43c: sbb rsi, r12
    rsi = t312;

    // 0x18103e43f: movsd xmm1, qword ptr [rbp - 0x1e0]
    zmm1 = t313;

    // 0x18103e453: add r8, r11
    r8 = v14975;

    // 0x18103e456: adc rsi, rdx
    rsi = t314;

    // 0x18103e459: movlhps xmm1, xmm0
    zmm1 = t315;

    // 0x18103e466: mov rdx, qword ptr [rbp - 0x200]
    rdx = v11078;

    // 0x18103e471: mov rdi, qword ptr [rbp - 0x20]
    rdi = v14379;

    // 0x18103e475: or rdi, qword ptr [rbp - 0x68]
    rdi = v15166;

    // 0x18103e479: or rdi, qword ptr [rbp - 0x128]
    rdi = v15168;

    // 0x18103e480: mov r9, qword ptr [rbp - 0xb0]
    r9 = v12115;

    // 0x18103e487: mov rax, r9
    rax = v15182;

    // 0x18103e48a: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v10745;

    // 0x18103e494: or rdi, qword ptr [rbp - 0x60]
    rdi = v15175;

    // 0x18103e498: imul rdi, rax
    rdi = v15188;

    // 0x18103e49f: mov rax, qword ptr [rbp - 0x50]
    rax = v10850;

    // 0x18103e4ae: add rax, rdx
    rax = v15207;

    // 0x18103e4b5: mov rax, qword ptr [rbp - 0x48]
    rax = v11099;

    // 0x18103e4b9: mov rdx, rax
    rdx = v15248;

    // 0x18103e4bc: neg rdx
    rdx = t316;

    // 0x18103e4c5: sbb r11, r11
    r11 = t317;

    // 0x18103e4c8: mov r12, qword ptr [rbp - 0xc0]
    r12 = v7651;

    // 0x18103e4cf: mov rdi, qword ptr [rbp - 0x58]
    rdi = v13872;

    // 0x18103e4d7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12972;

    // 0x18103e4db: sub rdi, rax
    rdi = t318;

    // 0x18103e4e2: mov rax, qword ptr [rbp - 0x88]
    rax = v12959;

    // 0x18103e4ef: sbb rax, r15
    rax = t319;

    // 0x18103e4f9: mov r14, qword ptr [rbp - 0x10]
    r14 = v14617;

    // 0x18103e4fd: mov rbx, r14
    rbx = v15329;

    // 0x18103e500: imul rbx, rax
    rbx = t320;

    // 0x18103e504: imul r14, rdi
    r14 = t321;

    // 0x18103e50c: mov r13, r14
    r13 = v15337;

    // 0x18103e50f: neg r13
    r13 = t322;

    // 0x18103e517: sbb rax, rbx
    rax = t323;

    // 0x18103e51a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v14020;

    // 0x18103e526: sub rdx, r14
    rdx = t324;

    // 0x18103e529: sbb r11, rbx
    r11 = t325;

    // 0x18103e52c: mov rdi, r9
    rdi = v15182;

    // 0x18103e52f: add rdi, rdx
    rdi = v15385;

    // 0x18103e539: mov r9, r11
    r9 = v15393;

    // 0x18103e53c: adc r9, 0
    r9 = t326;

    // 0x18103e540: mov r14, qword ptr [rbp - 0xf8]
    r14 = v14349;

    // 0x18103e54f: mov r14, rcx
    r14 = v14676;

    // 0x18103e55a: mov rdi, rcx
    rdi = v15451;

    // 0x18103e560: sbb r15, r14
    r15 = v15308;

    // 0x18103e567: mov r15, qword ptr [rbp - 0x108]
    r15 = v14480;

    // 0x18103e576: sub r13, rcx
    r13 = v15354;

    // 0x18103e579: sbb rax, r14
    rax = t327;

    // 0x18103e57c: add r13, qword ptr [rbp - 0x80]
    r13 = t328;

    // 0x18103e580: adc rax, qword ptr [rbp - 0x88]
    rax = t329;

    // 0x18103e587: mov r15, qword ptr [rbp - 0x40]
    r15 = v14767;

    // 0x18103e593: add rdx, qword ptr [rbp - 0x78]
    rdx = t330;

    // 0x18103e597: adc r11, 0
    r11 = t331;

    // 0x18103e5a3: sub rdx, rcx
    rdx = v15539;

    // 0x18103e5a6: sbb r11, r14
    r11 = t332;

    // 0x18103e5a9: sub rdx, r13
    rdx = v15566;

    // 0x18103e5ac: sbb r11, rax
    r11 = t333;

    // 0x18103e5af: mov r10, qword ptr [rbp - 0x70]
    r10 = v14887;

    // 0x18103e5bb: sub rdi, r13
    rdi = v15457;

    // 0x18103e5be: mov r10, qword ptr [rbp - 0x18]
    r10 = v15465;

    // 0x18103e5c2: sbb r10, rax
    r10 = v15616;

    // 0x18103e5cd: add rdi, qword ptr [rbp - 0xb0]
    rdi = v15403;

    // 0x18103e5d4: adc r10, r9
    r10 = t334;

    // 0x18103e5d7: sub rdi, rdx
    rdi = v15637;

    // 0x18103e5da: sbb r10, r11
    r10 = t335;

    // 0x18103e5dd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v15027;

    // 0x18103e5e9: add rcx, qword ptr [rbp - 0x48]
    rcx = v11099;

    // 0x18103e5ed: adc r14, 0
    r14 = t336;

    // 0x18103e5f9: add rcx, qword ptr [rbp - 0x10]
    rcx = t337;

    // 0x18103e5fd: adc r14, rbx
    r14 = t338;

    // 0x18103e600: mov rsi, qword ptr [rbp - 0x50]
    rsi = v15229;

    // 0x18103e60c: add rcx, r13
    rcx = v15706;

    // 0x18103e60f: adc r14, rax
    r14 = t339;

    // 0x18103e612: add rcx, rdx
    rcx = v15735;

    // 0x18103e615: adc r14, r11
    r14 = t340;

    // 0x18103e618: add rcx, rdi
    rcx = v15751;

    // 0x18103e61b: adc r14, r10
    r14 = t341;

    // 0x18103e62e: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v11787;

    // 0x18103e635: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v13243;

    // 0x18103e63c: sub rcx, rdx
    rcx = t342;

    // 0x18103e649: add rax, rcx
    rax = t343;

    // 0x18103e64c: mov r8, qword ptr [rbp - 0x60]
    r8 = v13422;

    // 0x18103e654: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v13780;

    // 0x18103e65b: sub rcx, rdx
    rcx = t344;

    // 0x18103e65e: sub rcx, rax
    rcx = v15835;

    // 0x18103e661: mov rsi, rcx
    rsi = v15843;

    // 0x18103e66e: add rcx, rsi
    rcx = t345;

    // 0x18103e671: add rdx, qword ptr [rbp - 0xa8]
    rdx = t346;

    // 0x18103e678: add rdx, rax
    rdx = v15863;

    // 0x18103e685: add rax, rdx
    rax = t347;

    // 0x18103e688: mov r10, qword ptr [rbp - 0x170]
    r10 = v13723;

    // 0x18103e693: add rax, rcx
    rax = v15881;

    // 0x18103e6a8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v12176;

    // 0x18103e6af: imul rax, rcx
    rax = t348;

    // 0x18103e6bd: imul rdx, rcx
    rdx = t349;

    // 0x18103e6cb: add rcx, rdx
    rcx = t350;

    // 0x18103e6d3: sub rdx, rcx
    rdx = v15924;

    // 0x18103e6e0: add rsi, rdx
    rsi = t351;

    // 0x18103e6e8: sub rdx, rsi
    rdx = v15942;

    // 0x18103e6f5: add rdi, rdx
    rdi = t352;

    // 0x18103e6fc: sub rdx, rdi
    rdx = v15964;

    // 0x18103e709: add r8, rdx
    r8 = t353;

    // 0x18103e714: sub rdx, r8
    rdx = v15986;

    // 0x18103e721: add r9, rdx
    r9 = t354;

    // 0x18103e728: add rax, qword ptr [rbp - 0x138]
    rax = t355;

    // 0x18103e72f: add rax, rcx
    rax = v16030;

    // 0x18103e732: add rax, rsi
    rax = v16038;

    // 0x18103e735: add rax, rdi
    rax = v16046;

    // 0x18103e738: add rax, r8
    rax = v16054;

    // 0x18103e73b: add rax, r9
    rax = v16062;

    // 0x18103e748: add rcx, rax
    rcx = t356;

    // 0x18103e74b: add rcx, qword ptr [rbp - 0x58]
    rcx = t357;

    // 0x18103e756: pop rbp
    rbp = v8473;

    // 0x1803aa309: mov rsp, r12
    rsp = v15270;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15372;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15432;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v15484;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14574;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7804;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t358;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15722;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t359;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v16138;

    // 0x180185aa0: mov rbx, rcx
    rbx = v16136;

    // 0x180185aad: mov rdx, rcx
    rdx = v16136;

    // 0x180185ab0: imul rdx, rax
    rdx = t360;

    // 0x180185ab4: mov r15, rdx
    r15 = v16290;

    // 0x180185ab7: shr r15, 0x20
    r15 = t361;

    // 0x180185abb: mov rcx, rdx
    rcx = v16290;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t362;

    // 0x180185ac2: shr r15, cl
    r15 = t363;

    // 0x180185ac5: xor r15, rdx
    r15 = t364;

    // 0x180185ac8: imul r15, rax
    r15 = t365;

    // 0x180185acc: xor r15, rbx
    r15 = t366;

    // 0x180185ad9: imul rax, r15
    rax = t367;

    // 0x180185ae4: neg rax
    rax = t368;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t369;

    // 0x180185b00: neg rax
    rax = t370;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t371;

    // 0x180185b1c: neg rax
    rax = t372;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t373;

    // 0x180185b38: neg rax
    rax = t374;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t375;

    // 0x180185b57: xor r8, rbx
    r8 = t376;

    // 0x180185b5a: xor r8, rax
    r8 = t377;

    // 0x180185b67: imul rax, r15
    rax = t378;

    // 0x180185b72: sub r9, rax
    r9 = t379;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t380;
    *(uint8_t*)0x7fff001fee4e = t381;
    *(uint8_t*)0x7fff001fee4d = t382;
    *(uint8_t*)0x7fff001fee4c = t383;
    *(uint8_t*)0x7fff001fee4b = t384;
    *(uint8_t*)0x7fff001fee4a = t385;
    *(uint8_t*)0x7fff001fee49 = t386;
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
    *(uint8_t*)0x7fff001fee7f = t387;
    *(uint8_t*)0x7fff001fee7e = t388;
    *(uint8_t*)0x7fff001fee7d = t389;
    *(uint8_t*)0x7fff001fee7c = t390;
    *(uint8_t*)0x7fff001fee7b = t391;
    *(uint8_t*)0x7fff001fee7a = t392;
    *(uint8_t*)0x7fff001fee79 = t393;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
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
    *(uint8_t*)0x7fff001feebf = t401;
    *(uint8_t*)0x7fff001feebe = t402;
    *(uint8_t*)0x7fff001feebd = t403;
    *(uint8_t*)0x7fff001feebc = t404;
    *(uint8_t*)0x7fff001feebb = t405;
    *(uint8_t*)0x7fff001feeba = t406;
    *(uint8_t*)0x7fff001feeb9 = t407;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t408;
    *(uint8_t*)0x7fff001feec6 = t409;
    *(uint8_t*)0x7fff001feec5 = t410;
    *(uint8_t*)0x7fff001feec4 = t411;
    *(uint8_t*)0x7fff001feec3 = t412;
    *(uint8_t*)0x7fff001feec2 = t413;
    *(uint8_t*)0x7fff001feec1 = t414;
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
    *(uint8_t*)0x7fff001feee7 = t415;
    *(uint8_t*)0x7fff001feee6 = t416;
    *(uint8_t*)0x7fff001feee5 = t417;
    *(uint8_t*)0x7fff001feee4 = t418;
    *(uint8_t*)0x7fff001feee3 = t419;
    *(uint8_t*)0x7fff001feee2 = t420;
    *(uint8_t*)0x7fff001feee1 = t421;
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
    *(uint8_t*)0x7fff001feeff = t422;
    *(uint8_t*)0x7fff001feefe = t423;
    *(uint8_t*)0x7fff001feefd = t424;
    *(uint8_t*)0x7fff001feefc = t425;
    *(uint8_t*)0x7fff001feefb = t426;
    *(uint8_t*)0x7fff001feefa = t427;
    *(uint8_t*)0x7fff001feef9 = t428;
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
    *(uint8_t*)0x7fff001fef0f = t429;
    *(uint8_t*)0x7fff001fef0e = t430;
    *(uint8_t*)0x7fff001fef0d = t431;
    *(uint8_t*)0x7fff001fef0c = t432;
    *(uint8_t*)0x7fff001fef0b = t433;
    *(uint8_t*)0x7fff001fef0a = t434;
    *(uint8_t*)0x7fff001fef09 = t435;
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
    *(uint8_t*)0x7fff001fef37 = t436;
    *(uint8_t*)0x7fff001fef36 = t437;
    *(uint8_t*)0x7fff001fef35 = t438;
    *(uint8_t*)0x7fff001fef34 = t439;
    *(uint8_t*)0x7fff001fef33 = t440;
    *(uint8_t*)0x7fff001fef32 = t441;
    *(uint8_t*)0x7fff001fef31 = t442;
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
    *(uint8_t*)0x7fff001fef67 = t443;
    *(uint8_t*)0x7fff001fef66 = t444;
    *(uint8_t*)0x7fff001fef65 = t445;
    *(uint8_t*)0x7fff001fef64 = t446;
    *(uint8_t*)0x7fff001fef63 = t447;
    *(uint8_t*)0x7fff001fef62 = t448;
    *(uint8_t*)0x7fff001fef61 = t449;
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
    *(uint8_t*)0x7fff001fef7f = t450;
    *(uint8_t*)0x7fff001fef7e = t451;
    *(uint8_t*)0x7fff001fef7d = t452;
    *(uint8_t*)0x7fff001fef7c = t453;
    *(uint8_t*)0x7fff001fef7b = t454;
    *(uint8_t*)0x7fff001fef7a = t455;
    *(uint8_t*)0x7fff001fef79 = t456;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t457;
    *(uint8_t*)0x7fff001fefbe = t458;
    *(uint8_t*)0x7fff001fefbd = t459;
    *(uint8_t*)0x7fff001fefbc = t460;
    *(uint8_t*)0x7fff001fefbb = t461;
    *(uint8_t*)0x7fff001fefba = t462;
    *(uint8_t*)0x7fff001fefb9 = t463;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d7e63: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18157c1ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18157c1fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b18c6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t457;
    *(uint8_t*)0x7fff001fee36 = t458;
    *(uint8_t*)0x7fff001fee35 = t459;
    *(uint8_t*)0x7fff001fee34 = t460;
    *(uint8_t*)0x7fff001fee33 = t461;
    *(uint8_t*)0x7fff001fee32 = t462;
    *(uint8_t*)0x7fff001fee31 = t463;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b18c7d: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x180b18cca: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7986d560240c7e22;

    // 0x180b18cd3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x180b18cdc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t464;
    *(uint8_t*)0x7fff001fee16 = t465;
    *(uint8_t*)0x7fff001fee15 = t466;
    *(uint8_t*)0x7fff001fee14 = t467;
    *(uint8_t*)0x7fff001fee13 = t468;
    *(uint8_t*)0x7fff001fee12 = t469;
    *(uint8_t*)0x7fff001fee11 = t470;
    *(uint64_t*)0x7fff001fee10 = v2880;

    // 0x180b18cec: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe2f3ef8cb54b3938;

    // 0x180b18cf2: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2910;

    // 0x180b18d03: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe2f3ef8cb54b3937;

    // 0x180b18d0a: mov qword ptr [rbp - 0x170], r10
    *(uint64_t*)0x7fff001fecc0 = v2940;

    // 0x180b18d23: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2980;

    // 0x180b18d38: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t471;
    *(uint8_t*)0x7fff001fedae = t472;
    *(uint8_t*)0x7fff001fedad = t473;
    *(uint8_t*)0x7fff001fedac = t474;
    *(uint8_t*)0x7fff001fedab = t475;
    *(uint8_t*)0x7fff001fedaa = t476;
    *(uint8_t*)0x7fff001feda9 = t477;
    *(uint64_t*)0x7fff001feda8 = v2995;

    // 0x180b18d47: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t478;
    *(uint8_t*)0x7fff001fecce = t479;
    *(uint8_t*)0x7fff001feccd = t480;
    *(uint8_t*)0x7fff001feccc = t481;
    *(uint8_t*)0x7fff001feccb = t482;
    *(uint8_t*)0x7fff001fecca = t483;
    *(uint8_t*)0x7fff001fecc9 = t484;
    *(uint64_t*)0x7fff001fecc8 = v3008;

    // 0x180b18d56: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t485;
    *(uint8_t*)0x7fff001fedde = t486;
    *(uint8_t*)0x7fff001feddd = t487;
    *(uint8_t*)0x7fff001feddc = t488;
    *(uint8_t*)0x7fff001feddb = t489;
    *(uint8_t*)0x7fff001fedda = t490;
    *(uint8_t*)0x7fff001fedd9 = t491;
    *(uint64_t*)0x7fff001fedd8 = v3021;

    // 0x180b18d62: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t492;
    *(uint8_t*)0x7fff001fed86 = t493;
    *(uint8_t*)0x7fff001fed85 = t494;
    *(uint8_t*)0x7fff001fed84 = t495;
    *(uint8_t*)0x7fff001fed83 = t496;
    *(uint8_t*)0x7fff001fed82 = t497;
    *(uint8_t*)0x7fff001fed81 = t498;
    *(uint64_t*)0x7fff001fed80 = v3034;

    // 0x180b18d71: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t499;
    *(uint8_t*)0x7fff001fedb6 = t500;
    *(uint8_t*)0x7fff001fedb5 = t501;
    *(uint8_t*)0x7fff001fedb4 = t502;
    *(uint8_t*)0x7fff001fedb3 = t503;
    *(uint8_t*)0x7fff001fedb2 = t504;
    *(uint8_t*)0x7fff001fedb1 = t505;
    *(uint64_t*)0x7fff001fedb0 = v3047;

    // 0x180b18d7d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t506;
    *(uint8_t*)0x7fff001fee26 = t507;
    *(uint8_t*)0x7fff001fee25 = t508;
    *(uint8_t*)0x7fff001fee24 = t509;
    *(uint8_t*)0x7fff001fee23 = t510;
    *(uint8_t*)0x7fff001fee22 = t511;
    *(uint8_t*)0x7fff001fee21 = t512;
    *(uint64_t*)0x7fff001fee20 = v3060;

    // 0x180b18d91: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t513;
    *(uint8_t*)0x7fff001fecd6 = t514;
    *(uint8_t*)0x7fff001fecd5 = t515;
    *(uint8_t*)0x7fff001fecd4 = t516;
    *(uint8_t*)0x7fff001fecd3 = t517;
    *(uint8_t*)0x7fff001fecd2 = t518;
    *(uint8_t*)0x7fff001fecd1 = t519;
    *(uint64_t*)0x7fff001fecd0 = v3075;

    // 0x180b18db0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t520;
    *(uint8_t*)0x7fff001fee0e = t521;
    *(uint8_t*)0x7fff001fee0d = t522;
    *(uint8_t*)0x7fff001fee0c = t523;
    *(uint8_t*)0x7fff001fee0b = t524;
    *(uint8_t*)0x7fff001fee0a = t525;
    *(uint8_t*)0x7fff001fee09 = t526;
    *(uint64_t*)0x7fff001fee08 = v3092;

    // 0x180b18dbc: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v3105;

    // 0x180b18dcb: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v3118;

    // 0x180b18ddc: mov qword ptr [r14 + r11], r15
    *(uint8_t*)0x7fff001fed97 = t485;
    *(uint8_t*)0x7fff001fed96 = t486;
    *(uint8_t*)0x7fff001fed95 = t487;
    *(uint8_t*)0x7fff001fed94 = t488;
    *(uint8_t*)0x7fff001fed93 = t489;
    *(uint8_t*)0x7fff001fed92 = t490;
    *(uint8_t*)0x7fff001fed91 = t491;
    *(uint64_t*)0x7fff001fed90 = v3021;

    // 0x180b18e14: mov qword ptr [r14 + r11], rcx
    *(uint8_t*)0x7fff001fed97 = t492;
    *(uint8_t*)0x7fff001fed96 = t493;
    *(uint8_t*)0x7fff001fed95 = t494;
    *(uint8_t*)0x7fff001fed94 = t495;
    *(uint8_t*)0x7fff001fed93 = t496;
    *(uint8_t*)0x7fff001fed92 = t497;
    *(uint8_t*)0x7fff001fed91 = t498;
    *(uint64_t*)0x7fff001fed90 = v3034;

    // 0x180b18e4c: mov qword ptr [r14 + r11], rbx
    *(uint8_t*)0x7fff001fed97 = t527;
    *(uint8_t*)0x7fff001fed96 = t528;
    *(uint8_t*)0x7fff001fed95 = t529;
    *(uint8_t*)0x7fff001fed94 = t530;
    *(uint8_t*)0x7fff001fed93 = t531;
    *(uint8_t*)0x7fff001fed92 = t532;
    *(uint8_t*)0x7fff001fed91 = t533;
    *(uint64_t*)0x7fff001fed90 = v3088;

    // 0x180b18e87: mov qword ptr [rbx + r11], rdx
    *(uint64_t*)0x7fff001fed90 = v3073;

    // 0x180b18eaf: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2953;

    // 0x180b18ec6: mov qword ptr [r11 + rdi], rax
    *(uint8_t*)0x7fff001fed97 = t513;
    *(uint8_t*)0x7fff001fed96 = t514;
    *(uint8_t*)0x7fff001fed95 = t515;
    *(uint8_t*)0x7fff001fed94 = t516;
    *(uint8_t*)0x7fff001fed93 = t517;
    *(uint8_t*)0x7fff001fed92 = t518;
    *(uint8_t*)0x7fff001fed91 = t519;
    *(uint64_t*)0x7fff001fed90 = v3075;

    // 0x180b18f0b: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xeb4d77090ff2bae1;

    // 0x180b18f1f: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xeb4d77090ff2bae2;

    // 0x180b18f34: mov qword ptr [rbx + r11], rcx
    *(uint8_t*)0x7fff001fed97 = t534;
    *(uint8_t*)0x7fff001fed96 = t535;
    *(uint8_t*)0x7fff001fed95 = t536;
    *(uint8_t*)0x7fff001fed94 = t537;
    *(uint8_t*)0x7fff001fed93 = t538;
    *(uint8_t*)0x7fff001fed92 = t539;
    *(uint8_t*)0x7fff001fed91 = t540;
    *(uint64_t*)0x7fff001fed90 = v3503;

    // 0x180b18f51: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3499;

    // 0x180b18f8f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t541;
    *(uint8_t*)0x7fff001fee0e = t542;
    *(uint8_t*)0x7fff001fee0d = t543;
    *(uint8_t*)0x7fff001fee0c = t544;
    *(uint8_t*)0x7fff001fee0b = t545;
    *(uint8_t*)0x7fff001fee0a = t546;
    *(uint8_t*)0x7fff001fee09 = t547;
    *(uint64_t*)0x7fff001fee08 = v3626;

    // 0x180b18f9a: mov qword ptr [rdi + rdx], r11
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3649;

    // 0x180b18fb9: cmp rdi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b18fd7: mov qword ptr [rbp - 0x158], r12
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x180b1902a: mov qword ptr [rdi + rbx], rax
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v3850;

    // 0x180b1905a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3916;

    // 0x180b1906e: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1909d: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xa8;
    *(uint8_t*)0x7fff001fece6 = 0x3f;
    *(uint8_t*)0x7fff001fece5 = 0xc2;
    *(uint8_t*)0x7fff001fece4 = 0x9e;
    *(uint8_t*)0x7fff001fece3 = 0x75;
    *(uint8_t*)0x7fff001fece2 = 0xf1;
    *(uint8_t*)0x7fff001fece1 = 0xd4;
    *(uint64_t*)0x7fff001fece0 = v4000;

    // 0x180b190c9: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4041;

    // 0x180b1910b: mov qword ptr [rax + rdi], r8
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v4147;

    // 0x180b19119: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b19144: mov word ptr [rax + r11], cx
    *(uint8_t*)0x19 = 0x1;
    *(uint8_t*)0x18 = 0x1;
    *(uint16_t*)0x18 = 0x101;

    // 0x180b19170: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4274;

    // 0x180b19177: cmp rdx, rax
    *(bytes<0>*)<sym> = v4265;

    // 0x180b191a3: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x180b19209: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v4473;

    // 0x180b19245: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4469;

    // 0x180b19259: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4574;

    // 0x180b192b5: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4684;

    // 0x180b192c9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4706;

    // 0x180b1935b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t548;
    *(uint8_t*)0x7fff001fedd6 = t549;
    *(uint8_t*)0x7fff001fedd5 = t550;
    *(uint8_t*)0x7fff001fedd4 = t551;
    *(uint8_t*)0x7fff001fedd3 = t552;
    *(uint8_t*)0x7fff001fedd2 = t553;
    *(uint8_t*)0x7fff001fedd1 = t554;
    *(uint64_t*)0x7fff001fedd0 = v4903;

    // 0x180b1937e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4960;

    // 0x180b193b4: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5030;

    // 0x180b193c5: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed13 = 0x37;
    *(uint8_t*)0x7fff001fed12 = 0x38;
    *(uint8_t*)0x7fff001fed11 = 0x47;
    *(uint64_t*)0x7fff001fed10 = v5051;

    // 0x180b193db: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5078;

    // 0x180b193e3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5097;

    // 0x180b19461: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t555;
    *(uint8_t*)0x7fff001fee26 = t556;
    *(uint8_t*)0x7fff001fee25 = t557;
    *(uint8_t*)0x7fff001fee24 = t558;
    *(uint8_t*)0x7fff001fee23 = t559;
    *(uint8_t*)0x7fff001fee22 = t560;
    *(uint8_t*)0x7fff001fee21 = t561;
    *(uint64_t*)0x7fff001fee20 = v5280;

    // 0x180b19472: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5301;

    // 0x180b1947d: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5319;

    // 0x180b19491: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5334;

    // 0x180b194d3: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t562;
    *(uint8_t*)0x7fff001fed3e = t563;
    *(uint8_t*)0x7fff001fed3d = t564;
    *(uint8_t*)0x7fff001fed3c = t565;
    *(uint8_t*)0x7fff001fed3b = t566;
    *(uint8_t*)0x7fff001fed3a = t567;
    *(uint8_t*)0x7fff001fed39 = t568;
    *(uint64_t*)0x7fff001fed38 = v5416;

    // 0x180b19605: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v5766;

    // 0x180b1961e: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v5554;

    // 0x180b19657: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd156b454eed51f1e;

    // 0x180b19667: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5884;

    // 0x180b1969f: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v5957;

    // 0x180b196ad: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5979;

    // 0x180b196c8: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6018;

    // 0x180b1971b: mov ecx, edx
    *(bytes<0>*)<sym> = t569;

    // 0x180b1974a: mov ecx, edx
    *(bytes<0>*)<sym> = t570;

    // 0x180b1976d: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v6067;

    // 0x180b19777: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v6238;

    // 0x180b19794: cmp r10, rcx
    *(bytes<0>*)<sym> = t571;

    // 0x180b1979d: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v6281;

    // 0x180b197c7: mov ecx, edx
    *(bytes<0>*)<sym> = t572;

    // 0x180b197de: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x0;
    *(uint8_t*)0x6b = 0x0;
    *(uint8_t*)0x6a = 0x0;
    *(uint8_t*)0x69 = 0x0;
    *(uint64_t*)0x68 = v6345;

    // 0x180b197f6: cmp r10, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x180b19824: mov ecx, edx
    *(bytes<0>*)<sym> = t574;

    // 0x180b19830: mov edi, r14d
    *(bytes<0>*)<sym> = t575;

    // 0x180b19848: cmp r10, rcx
    *(bytes<0>*)<sym> = t576;

    // 0x180b1984e: mov r13d, edx
    *(bytes<0>*)<sym> = t577;

    // 0x180b19851: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda4 = t578;
    *(uint32_t*)0x7fff001feda4 = t577;

    // 0x180b1987d: mov ecx, edx
    *(bytes<0>*)<sym> = t579;

    // 0x180b19892: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v6255;

    // 0x180b1991c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6736;

    // 0x180b19924: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v6754;

    // 0x180b1995c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6817;

    // 0x180b19971: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x19c85c2a7e5908cd;

    // 0x180b199ba: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xec25c05add8231cb;

    // 0x180b199ce: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v6942;

    // 0x180b19a08: movups xmmword ptr [rcx + rdx], xmm0
    *(uint128_t*)0x7fff001fed90 = 0x7ebaa5c4e730b53a;

    // 0x180b19a2b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x24b76bf3f92e1529;

    // 0x180b19a34: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180b19a71: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7f = t580;
    *(uint8_t*)0x7e = t581;
    *(uint8_t*)0x7d = t582;
    *(uint8_t*)0x7c = t583;
    *(uint8_t*)0x7b = t584;
    *(uint8_t*)0x7a = t585;
    *(uint8_t*)0x79 = t586;
    *(uint64_t*)0x78 = v7130;

    // 0x180b19ad6: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v7243;

    // 0x180b19ae1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7265;

    // 0x180b19b18: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v7315;

    // 0x180b19bac: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b19c3f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7653;

    // 0x180b19c43: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t587;
    *(uint8_t*)0x7fff001feebe = t588;
    *(uint8_t*)0x7fff001feebd = t589;
    *(uint8_t*)0x7fff001feebc = t590;
    *(uint8_t*)0x7fff001feebb = t591;
    *(uint8_t*)0x7fff001feeba = t592;
    *(uint8_t*)0x7fff001feeb9 = t593;
    *(uint64_t*)0x7fff001feeb8 = v7468;

    // 0x180b19c48: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t594;
    *(uint8_t*)0x7fff001feec6 = t595;
    *(uint8_t*)0x7fff001feec5 = t596;
    *(uint8_t*)0x7fff001feec4 = t597;
    *(uint8_t*)0x7fff001feec3 = t598;
    *(uint8_t*)0x7fff001feec2 = t599;
    *(uint8_t*)0x7fff001feec1 = t600;
    *(uint64_t*)0x7fff001feec0 = v7615;

    // 0x180b19c6d: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t601;
    *(uint8_t*)0x7fff001feefe = t602;
    *(uint8_t*)0x7fff001feefd = t603;
    *(uint8_t*)0x7fff001feefc = t604;
    *(uint8_t*)0x7fff001feefb = t605;
    *(uint8_t*)0x7fff001feefa = t606;
    *(uint8_t*)0x7fff001feef9 = t607;
    *(uint64_t*)0x7fff001feef8 = v7724;

    // 0x180b19cb4: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t608;
    *(uint8_t*)0x7fff001fef66 = t609;
    *(uint8_t*)0x7fff001fef65 = t610;
    *(uint8_t*)0x7fff001fef64 = t611;
    *(uint8_t*)0x7fff001fef63 = t612;
    *(uint8_t*)0x7fff001fef62 = t613;
    *(uint8_t*)0x7fff001fef61 = t614;
    *(uint64_t*)0x7fff001fef60 = v7804;

    // 0x180b19d4f: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v7927;

    // 0x180b19d84: mov eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t577;

    // 0x180b19db4: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8116;

    // 0x180b19dbc: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8108;

    // 0x180b19e20: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8234;

    // 0x18103cf73: push rbp
    *(uint8_t*)0x7fff001fee37 = t615;
    *(uint8_t*)0x7fff001fee36 = t616;
    *(uint8_t*)0x7fff001fee35 = t617;
    *(uint8_t*)0x7fff001fee34 = t618;
    *(uint8_t*)0x7fff001fee33 = t619;
    *(uint8_t*)0x7fff001fee32 = t620;
    *(uint8_t*)0x7fff001fee31 = t621;
    *(uint64_t*)0x7fff001fee30 = v8473;

    // 0x18103cf8f: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18103cfa2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8531;

    // 0x18103cfa8: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18103cfad: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103cfc8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v8602;

    // 0x18103cfcc: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d0fa: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbf2daee9cb623a0a;

    // 0x18103d108: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v8981;

    // 0x18103d12d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb5e4b7ef0109e4b5;

    // 0x18103d143: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb5e4b7ef0109e4b6;

    // 0x18103d149: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9048;

    // 0x18103d15c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc329e84ef7094c16;

    // 0x18103d162: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9078;

    // 0x18103d173: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc329e84ef7094c15;

    // 0x18103d191: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9132;

    // 0x18103d199: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9145;

    // 0x18103d1a7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x56994dc052f6869d;

    // 0x18103d1bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x56994dc052f6869e;

    // 0x18103d1c3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9191;

    // 0x18103d1da: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9210;

    // 0x18103d1e5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9230;

    // 0x18103d1f0: cmp r11, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d21d: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v7651;

    // 0x18103d315: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc5d6011bb8742e55;

    // 0x18103d32a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9618;

    // 0x18103d341: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9670;

    // 0x18103d37d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9729;

    // 0x18103d3bb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v9812;

    // 0x18103d3fa: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v9879;

    // 0x18103d41c: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v9916;

    // 0x18103d427: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9935;

    // 0x18103d438: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9952;

    // 0x18103d440: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v9971;

    // 0x18103d454: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d46d: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d4cf: cmp rax, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v10129;

    // 0x18103d4fb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v10208;

    // 0x18103d520: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10275;

    // 0x18103d53d: cmp r12d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d553: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d5ae: cmp rsi, rax
    *(bytes<0>*)<sym> = v10445;

    // 0x18103d5dd: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x7f;
    *(uint8_t*)0x7fff001fec04 = 0xff;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x1f;
    *(uint8_t*)0x7fff001fec01 = 0xed;
    *(uint64_t*)0x7fff001fec00 = v10528;

    // 0x18103d5ec: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10549;

    // 0x18103d5fc: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0xc0;
    *(uint8_t*)0x7fff001fec12 = 0x78;
    *(uint8_t*)0x7fff001fec11 = 0x92;
    *(uint64_t*)0x7fff001fec10 = v10566;

    // 0x18103d61b: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v10611;

    // 0x18103d630: cmp edi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x10;

    // 0x18103d644: cmp r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d6ab: mov qword ptr [rbp - 0x210], r15
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xed;
    *(uint64_t*)0x7fff001fec20 = v10776;

    // 0x18103d6b2: cmp rdi, rax
    *(bytes<0>*)<sym> = v10765;

    // 0x18103d6c0: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v10818;

    // 0x18103d6d1: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v10850;

    // 0x18103d6d5: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v10745;

    // 0x18103d72d: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0xa8;
    *(uint8_t*)0x7fff001fec2e = 0xac;
    *(uint8_t*)0x7fff001fec2d = 0x5d;
    *(uint8_t*)0x7fff001fec2c = 0x8;
    *(uint8_t*)0x7fff001fec2b = 0x7f;
    *(uint8_t*)0x7fff001fec2a = 0x2e;
    *(uint8_t*)0x7fff001fec29 = 0x48;
    *(uint64_t*)0x7fff001fec28 = v10964;

    // 0x18103d741: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x19;
    *(uint8_t*)0x7fff001feda6 = 0x26;
    *(uint8_t*)0x7fff001feda5 = 0x19;
    *(uint8_t*)0x7fff001feda4 = 0xde;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x52;
    *(uint8_t*)0x7fff001feda1 = 0x65;
    *(uint64_t*)0x7fff001feda0 = v10586;

    // 0x18103d795: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0xa3;
    *(uint8_t*)0x7fff001fec36 = 0x32;
    *(uint8_t*)0x7fff001fec35 = 0xbf;
    *(uint8_t*)0x7fff001fec34 = 0x29;
    *(uint8_t*)0x7fff001fec33 = 0xa7;
    *(uint8_t*)0x7fff001fec32 = 0xeb;
    *(uint8_t*)0x7fff001fec31 = 0x6e;
    *(uint64_t*)0x7fff001fec30 = v11078;

    // 0x18103d7bf: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v11112;

    // 0x18103d7cd: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t622;

    // 0x18103d7d1: adc r10d, 0
    *(bytes<0>*)<sym> = t623;

    // 0x18103d7e2: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t624;
    *(uint8_t*)0x7fff001fec86 = t625;
    *(uint8_t*)0x7fff001fec85 = t626;
    *(uint8_t*)0x7fff001fec84 = t627;
    *(uint8_t*)0x7fff001fec83 = t628;
    *(uint8_t*)0x7fff001fec82 = t629;
    *(uint8_t*)0x7fff001fec81 = t630;
    *(uint64_t*)0x7fff001fec80 = v11169;

    // 0x18103d7ef: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t631;
    *(uint8_t*)0x7fff001fec6e = t632;
    *(uint8_t*)0x7fff001fec6d = t633;
    *(uint8_t*)0x7fff001fec6c = t634;
    *(uint8_t*)0x7fff001fec6b = t635;
    *(uint8_t*)0x7fff001fec6a = t636;
    *(uint8_t*)0x7fff001fec69 = t637;
    *(uint64_t*)0x7fff001fec68 = v11190;

    // 0x18103d818: lea r8d, [rax + 0x10]
    *(bytes<0>*)<sym> = t638;

    // 0x18103d81c: and r8d, 0xfffffff
    *(bytes<0>*)<sym> = t639;

    // 0x18103d82c: cmp r8d, 0x10
    *(bytes<0>*)<sym> = t640;

    // 0x18103d833: add r9d, ebx
    *(bytes<0>*)<sym> = t641;

    // 0x18103d843: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t642;
    *(uint8_t*)0x7fff001fedbe = t643;
    *(uint8_t*)0x7fff001fedbd = t644;
    *(uint8_t*)0x7fff001fedbc = t645;
    *(uint8_t*)0x7fff001fedbb = t646;
    *(uint8_t*)0x7fff001fedba = t647;
    *(uint8_t*)0x7fff001fedb9 = t648;
    *(uint64_t*)0x7fff001fedb8 = v11239;

    // 0x18103d84b: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t649;

    // 0x18103d869: movzx r8d, bl
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x18103d874: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t652;
    *(uint8_t*)0x7fff001fec96 = t653;
    *(uint8_t*)0x7fff001fec95 = t654;
    *(uint8_t*)0x7fff001fec94 = t655;
    *(uint8_t*)0x7fff001fec93 = t656;
    *(uint8_t*)0x7fff001fec92 = t657;
    *(uint8_t*)0x7fff001fec91 = t658;
    *(uint64_t*)0x7fff001fec90 = v11367;

    // 0x18103d87e: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t659;
    *(uint8_t*)0x7fff001fec8e = t660;
    *(uint8_t*)0x7fff001fec8d = t661;
    *(uint8_t*)0x7fff001fec8c = t662;
    *(uint8_t*)0x7fff001fec8b = t663;
    *(uint8_t*)0x7fff001fec8a = t664;
    *(uint8_t*)0x7fff001fec89 = t665;
    *(uint64_t*)0x7fff001fec88 = v11160;

    // 0x18103d888: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t666;
    *(uint8_t*)0x7fff001fec76 = t667;
    *(uint8_t*)0x7fff001fec75 = t668;
    *(uint8_t*)0x7fff001fec74 = t669;
    *(uint8_t*)0x7fff001fec73 = t670;
    *(uint8_t*)0x7fff001fec72 = t671;
    *(uint8_t*)0x7fff001fec71 = t672;
    *(uint64_t*)0x7fff001fec70 = v11398;

    // 0x18103d895: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t673;
    *(uint8_t*)0x7fff001fec7e = t674;
    *(uint8_t*)0x7fff001fec7d = t675;
    *(uint8_t*)0x7fff001fec7c = t676;
    *(uint8_t*)0x7fff001fec7b = t677;
    *(uint8_t*)0x7fff001fec7a = t678;
    *(uint8_t*)0x7fff001fec79 = t679;
    *(uint64_t*)0x7fff001fec78 = v11419;

    // 0x18103d8b7: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t680;
    *(uint8_t*)0x7fff001fee1e = t681;
    *(uint8_t*)0x7fff001fee1d = t682;
    *(uint8_t*)0x7fff001fee1c = t683;
    *(uint8_t*)0x7fff001fee1b = t684;
    *(uint8_t*)0x7fff001fee1a = t685;
    *(uint8_t*)0x7fff001fee19 = t686;
    *(uint64_t*)0x7fff001fee18 = v11480;

    // 0x18103d8c1: mov qword ptr [rbp - 0x1d8], rbx
    *(uint8_t*)0x7fff001fec5f = t687;
    *(uint8_t*)0x7fff001fec5e = t688;
    *(uint8_t*)0x7fff001fec5d = t689;
    *(uint8_t*)0x7fff001fec5c = t690;
    *(uint8_t*)0x7fff001fec5b = t691;
    *(uint8_t*)0x7fff001fec5a = t692;
    *(uint8_t*)0x7fff001fec59 = t693;
    *(uint64_t*)0x7fff001fec58 = v11501;

    // 0x18103d8e2: mov qword ptr [rbp - 0x1e0], r15
    *(uint8_t*)0x7fff001fec57 = t694;
    *(uint8_t*)0x7fff001fec56 = t695;
    *(uint8_t*)0x7fff001fec55 = t696;
    *(uint8_t*)0x7fff001fec54 = t697;
    *(uint8_t*)0x7fff001fec53 = t698;
    *(uint8_t*)0x7fff001fec52 = t699;
    *(uint8_t*)0x7fff001fec51 = t700;
    *(uint64_t*)0x7fff001fec50 = v11562;

    // 0x18103d8ec: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = t701;
    *(uint8_t*)0x7fff001fec66 = t702;
    *(uint8_t*)0x7fff001fec65 = t703;
    *(uint8_t*)0x7fff001fec64 = t704;
    *(uint8_t*)0x7fff001fec63 = t705;
    *(uint8_t*)0x7fff001fec62 = t706;
    *(uint8_t*)0x7fff001fec61 = t707;
    *(uint64_t*)0x7fff001fec60 = v11581;

    // 0x18103d928: mov ecx, edi
    *(bytes<0>*)<sym> = t708;

    // 0x18103d950: mov ecx, edi
    *(bytes<0>*)<sym> = t709;

    // 0x18103d986: mov ecx, edi
    *(bytes<0>*)<sym> = t710;

    // 0x18103d995: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = t711;
    *(uint8_t*)0x7fff001fec4e = t712;
    *(uint8_t*)0x7fff001fec4d = t713;
    *(uint8_t*)0x7fff001fec4c = t714;
    *(uint8_t*)0x7fff001fec4b = t715;
    *(uint8_t*)0x7fff001fec4a = t716;
    *(uint8_t*)0x7fff001fec49 = t717;
    *(uint64_t*)0x7fff001fec48 = v11787;

    // 0x18103d9b8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t718;

    // 0x18103d9bf: mov r10d, edi
    *(bytes<0>*)<sym> = t719;

    // 0x18103d9c2: mov dword ptr [rbp - 0x11c], edi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = t720;
    *(uint32_t*)0x7fff001fed14 = t719;

    // 0x18103d9d5: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t721;
    *(uint8_t*)0x7fff001fedee = t722;
    *(uint8_t*)0x7fff001feded = t723;
    *(uint8_t*)0x7fff001fedec = t724;
    *(uint8_t*)0x7fff001fedeb = t725;
    *(uint8_t*)0x7fff001fedea = t726;
    *(uint8_t*)0x7fff001fede9 = t727;
    *(uint64_t*)0x7fff001fede8 = v11099;

    // 0x18103d9ef: mov ecx, edi
    *(bytes<0>*)<sym> = t728;

    // 0x18103da0a: cmp r14, rcx
    *(bytes<0>*)<sym> = t729;

    // 0x18103da10: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = t730;

    // 0x18103da39: mov ecx, edi
    *(bytes<0>*)<sym> = t731;

    // 0x18103da48: and eax, r10d
    *(bytes<0>*)<sym> = t732;

    // 0x18103da4e: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = t733;
    *(uint8_t*)0x7fff001fed62 = t734;
    *(uint8_t*)0x7fff001fed61 = t735;
    *(uint32_t*)0x7fff001fed60 = v12014;

    // 0x18103da60: cmp r14, rcx
    *(bytes<0>*)<sym> = t736;

    // 0x18103da66: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = t737;

    // 0x18103da8e: mov ecx, r10d
    *(bytes<0>*)<sym> = t738;

    // 0x18103dabd: mov ecx, r10d
    *(bytes<0>*)<sym> = t738;

    // 0x18103dad6: and ecx, eax
    *(bytes<0>*)<sym> = t739;

    // 0x18103dad8: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t740;
    *(uint8_t*)0x7fff001fed06 = t741;
    *(uint8_t*)0x7fff001fed05 = t742;
    *(uint8_t*)0x7fff001fed04 = t743;
    *(uint8_t*)0x7fff001fed03 = t744;
    *(uint8_t*)0x7fff001fed02 = t745;
    *(uint8_t*)0x7fff001fed01 = t746;
    *(uint64_t*)0x7fff001fed00 = v12176;

    // 0x18103db00: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12219;

    // 0x18103db17: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x302d75e57c1b5796;

    // 0x18103db1d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12260;

    // 0x18103db3f: mov ecx, r10d
    *(bytes<0>*)<sym> = t738;

    // 0x18103db5e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5aab49880233c06e;

    // 0x18103db65: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18103db76: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v12115;

    // 0x18103db8e: mov ecx, r10d
    *(bytes<0>*)<sym> = t738;

    // 0x18103dbb8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x365a687a0f388999;

    // 0x18103dbc1: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x18103dbe5: mov ecx, r10d
    *(bytes<0>*)<sym> = t738;

    // 0x18103dc14: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12561;

    // 0x18103dc55: mov ecx, esi
    *(bytes<0>*)<sym> = t747;

    // 0x18103dc60: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t748;
    *(uint8_t*)0x7fff001fedde = t749;
    *(uint8_t*)0x7fff001feddd = t750;
    *(uint8_t*)0x7fff001feddc = t751;
    *(uint8_t*)0x7fff001feddb = t752;
    *(uint8_t*)0x7fff001fedda = t753;
    *(uint8_t*)0x7fff001fedd9 = t754;
    *(uint64_t*)0x7fff001fedd8 = v12651;

    // 0x18103dc8a: mov ecx, esi
    *(bytes<0>*)<sym> = t755;

    // 0x18103dca5: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xc;

    // 0x18103dcc3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12777;

    // 0x18103dce1: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t756;
    *(uint8_t*)0x7fff001fecae = t757;
    *(uint8_t*)0x7fff001fecad = t758;
    *(uint8_t*)0x7fff001fecac = t759;
    *(uint8_t*)0x7fff001fecab = t760;
    *(uint8_t*)0x7fff001fecaa = t761;
    *(uint8_t*)0x7fff001feca9 = t762;
    *(uint64_t*)0x7fff001feca8 = v12812;

    // 0x18103dcec: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v12830;

    // 0x18103dd13: mov ecx, edi
    *(bytes<0>*)<sym> = t763;

    // 0x18103dd22: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1c;
    *(uint8_t*)0x7fff001fed8e = 0xee;
    *(uint8_t*)0x7fff001fed8d = 0x80;
    *(uint8_t*)0x7fff001fed8c = 0xf4;
    *(uint8_t*)0x7fff001fed8b = 0x43;
    *(uint8_t*)0x7fff001fed8a = 0x12;
    *(uint8_t*)0x7fff001fed89 = 0x21;
    *(uint64_t*)0x7fff001fed88 = v12890;

    // 0x18103dd2d: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t764;
    *(uint8_t*)0x7fff001fecce = t765;
    *(uint8_t*)0x7fff001feccd = t766;
    *(uint8_t*)0x7fff001feccc = t767;
    *(uint8_t*)0x7fff001feccb = t768;
    *(uint8_t*)0x7fff001fecca = t769;
    *(uint8_t*)0x7fff001fecc9 = t770;
    *(uint64_t*)0x7fff001fecc8 = v12903;

    // 0x18103dd42: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t771;
    *(uint8_t*)0x7fff001fecd6 = t772;
    *(uint8_t*)0x7fff001fecd5 = t773;
    *(uint8_t*)0x7fff001fecd4 = t774;
    *(uint8_t*)0x7fff001fecd3 = t775;
    *(uint8_t*)0x7fff001fecd2 = t776;
    *(uint8_t*)0x7fff001fecd1 = t777;
    *(uint64_t*)0x7fff001fecd0 = v12918;

    // 0x18103dd50: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v12931;

    // 0x18103dd5e: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v12944;

    // 0x18103dd73: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v12959;

    // 0x18103dd81: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v12972;

    // 0x18103dd90: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fed6f = t778;
    *(uint8_t*)0x7fff001fed6e = t779;
    *(uint8_t*)0x7fff001fed6d = t780;
    *(uint8_t*)0x7fff001fed6c = t781;
    *(uint8_t*)0x7fff001fed6b = t782;
    *(uint8_t*)0x7fff001fed6a = t783;
    *(uint8_t*)0x7fff001fed69 = t784;
    *(uint64_t*)0x7fff001fed68 = v12957;

    // 0x18103ddab: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t785;
    *(uint8_t*)0x7fff001fecb6 = t786;
    *(uint8_t*)0x7fff001fecb5 = t787;
    *(uint8_t*)0x7fff001fecb4 = t788;
    *(uint8_t*)0x7fff001fecb3 = t789;
    *(uint8_t*)0x7fff001fecb2 = t790;
    *(uint8_t*)0x7fff001fecb1 = t791;
    *(uint64_t*)0x7fff001fecb0 = v13020;

    // 0x18103ddb5: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t792;
    *(uint8_t*)0x7fff001fee2e = t792;

    // 0x18103dddb: mov ecx, esi
    *(bytes<0>*)<sym> = t793;

    // 0x18103dde7: mov r10d, r9d
    *(bytes<0>*)<sym> = t794;

    // 0x18103de02: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t795;
    *(uint8_t*)0x7fff001fecbe = t796;
    *(uint8_t*)0x7fff001fecbd = t797;
    *(uint8_t*)0x7fff001fecbc = t798;
    *(uint8_t*)0x7fff001fecbb = t799;
    *(uint8_t*)0x7fff001fecba = t800;
    *(uint8_t*)0x7fff001fecb9 = t801;
    *(uint64_t*)0x7fff001fecb8 = v13133;

    // 0x18103de0c: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = t802;

    // 0x18103de35: mov ecx, esi
    *(bytes<0>*)<sym> = t803;

    // 0x18103de4c: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fed68 = v13207;

    // 0x18103de6e: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t804;
    *(uint8_t*)0x7fff001fed4e = t805;
    *(uint8_t*)0x7fff001fed4d = t806;
    *(uint8_t*)0x7fff001fed4c = t807;
    *(uint8_t*)0x7fff001fed4b = t808;
    *(uint8_t*)0x7fff001fed4a = t809;
    *(uint8_t*)0x7fff001fed49 = t810;
    *(uint64_t*)0x7fff001fed48 = v13243;

    // 0x18103de7f: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12794;

    // 0x18103df1b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13422;

    // 0x18103df48: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13475;

    // 0x18103df62: cmp r14, rax
    *(bytes<0>*)<sym> = 0xea6d2f749b4dc8d5;

    // 0x18103df68: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18103dfb3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdf1ff2c32c15b957;

    // 0x18103dfbb: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18103dffb: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd3921fafa14f9f4;

    // 0x18103e006: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18103e049: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x48;
    *(uint8_t*)0x7fff001fed46 = 0xe6;
    *(uint8_t*)0x7fff001fed45 = 0xc1;
    *(uint8_t*)0x7fff001fed44 = 0xd3;
    *(uint8_t*)0x7fff001fed43 = 0xa2;
    *(uint8_t*)0x7fff001fed42 = 0x83;
    *(uint8_t*)0x7fff001fed41 = 0xfe;
    *(uint64_t*)0x7fff001fed40 = v13780;

    // 0x18103e08f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t811;
    *(uint8_t*)0x7fff001fedde = t812;
    *(uint8_t*)0x7fff001feddd = t813;
    *(uint8_t*)0x7fff001feddc = t814;
    *(uint8_t*)0x7fff001feddb = t815;
    *(uint8_t*)0x7fff001fedda = t816;
    *(uint8_t*)0x7fff001fedd9 = t817;
    *(uint64_t*)0x7fff001fedd8 = v13872;

    // 0x18103e0ab: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v13913;

    // 0x18103e0af: and ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t818;

    // 0x18103e0b2: and ecx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t819;

    // 0x18103e0ce: and ecx, eax
    *(bytes<0>*)<sym> = t820;

    // 0x18103e0da: and edx, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x18103e0ed: and edx, 1
    *(bytes<0>*)<sym> = t822;

    // 0x18103e0fa: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t823;
    *(uint8_t*)0x7fff001fed36 = t824;
    *(uint8_t*)0x7fff001fed35 = t825;
    *(uint8_t*)0x7fff001fed34 = t826;
    *(uint8_t*)0x7fff001fed33 = t827;
    *(uint8_t*)0x7fff001fed32 = t828;
    *(uint8_t*)0x7fff001fed31 = t829;
    *(uint64_t*)0x7fff001fed30 = v14020;

    // 0x18103e208: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t830;
    *(uint8_t*)0x7fff001fed3e = t831;
    *(uint8_t*)0x7fff001fed3d = t832;
    *(uint8_t*)0x7fff001fed3c = t833;
    *(uint8_t*)0x7fff001fed3b = t834;
    *(uint8_t*)0x7fff001fed3a = t835;
    *(uint8_t*)0x7fff001fed39 = t836;
    *(uint64_t*)0x7fff001fed38 = v14349;

    // 0x18103e224: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14379;

    // 0x18103e239: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v13723;

    // 0x18103e243: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14422;

    // 0x18103e25c: movzx eax, al
    *(bytes<0>*)<sym> = t837;
    *(bytes<0>*)<sym> = t838;

    // 0x18103e269: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t839;
    *(uint8_t*)0x7fff001fed2e = t840;
    *(uint8_t*)0x7fff001fed2d = t841;
    *(uint8_t*)0x7fff001fed2c = t842;
    *(uint8_t*)0x7fff001fed2b = t843;
    *(uint8_t*)0x7fff001fed2a = t844;
    *(uint8_t*)0x7fff001fed29 = t845;
    *(uint64_t*)0x7fff001fed28 = v14480;

    // 0x18103e288: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14515;

    // 0x18103e2b9: mov eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t737;

    // 0x18103e2c2: movzx r9d, al
    *(bytes<0>*)<sym> = t846;
    *(bytes<0>*)<sym> = t847;

    // 0x18103e2c6: and r9d, dword ptr [rbp - 0x11c]
    *(bytes<0>*)<sym> = t848;

    // 0x18103e2cd: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t849;
    *(uint8_t*)0x7fff001fee26 = t850;
    *(uint8_t*)0x7fff001fee25 = t851;
    *(uint8_t*)0x7fff001fee24 = t852;
    *(uint8_t*)0x7fff001fee23 = t853;
    *(uint8_t*)0x7fff001fee22 = t854;
    *(uint8_t*)0x7fff001fee21 = t855;
    *(uint64_t*)0x7fff001fee20 = v14617;

    // 0x18103e34f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14767;

    // 0x18103e364: mov r9d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t802;

    // 0x18103e3c9: mov dword ptr [r9 + rdi], eax
    *(uint32_t*)0x7fff001fed68 = 0xfcfeeb7a;

    // 0x18103e3cd: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14887;

    // 0x18103e427: mov qword ptr [r9 + rax], rdi
    *(uint8_t*)0x7fff001fed6f = 0xa8;
    *(uint8_t*)0x7fff001fed6e = 0xac;
    *(uint8_t*)0x7fff001fed6d = 0x5d;
    *(uint8_t*)0x7fff001fed6c = 0x8;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0x2e;
    *(uint8_t*)0x7fff001fed69 = 0x48;
    *(uint64_t*)0x7fff001fed68 = v15052;

    // 0x18103e431: movsd xmm0, qword ptr [rbp - 0x1d0]
    *(bytes<0>*)<sym> = t856;

    // 0x18103e43f: movsd xmm1, qword ptr [rbp - 0x1e0]
    *(bytes<0>*)<sym> = t857;

    // 0x18103e447: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15027;

    // 0x18103e459: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t858;

    // 0x18103e46d: movups xmmword ptr [rax + rdx], xmm1
    *(uint8_t*)0x7fff001ff2ff = t701;
    *(uint8_t*)0x7fff001ff2fe = t702;
    *(uint8_t*)0x7fff001ff2fd = t703;
    *(uint8_t*)0x7fff001ff2fc = t704;
    *(uint8_t*)0x7fff001ff2fb = t705;
    *(uint8_t*)0x7fff001ff2fa = t706;
    *(uint8_t*)0x7fff001ff2f9 = t707;
    *(uint8_t*)0x7fff001ff2f8 = t859;
    *(uint8_t*)0x7fff001ff2f7 = t694;
    *(uint8_t*)0x7fff001ff2f6 = t695;
    *(uint8_t*)0x7fff001ff2f5 = t696;
    *(uint8_t*)0x7fff001ff2f4 = t697;
    *(uint8_t*)0x7fff001ff2f3 = t698;
    *(uint8_t*)0x7fff001ff2f2 = t699;
    *(uint8_t*)0x7fff001ff2f1 = t700;
    *(uint128_t*)0x7fff001ff2f0 = v15140;

    // 0x18103e4b1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15229;

    // 0x18103e4d3: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t860;
    *(uint8_t*)0x7fff001fee46 = t861;
    *(uint8_t*)0x7fff001fee45 = t862;
    *(uint8_t*)0x7fff001fee44 = t863;
    *(uint8_t*)0x7fff001fee43 = t864;
    *(uint8_t*)0x7fff001fee42 = t865;
    *(uint8_t*)0x7fff001fee41 = t866;
    *(uint64_t*)0x7fff001fee40 = v15272;

    // 0x18103e4de: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t867;
    *(uint8_t*)0x7fff001fedb6 = t868;
    *(uint8_t*)0x7fff001fedb5 = t869;
    *(uint8_t*)0x7fff001fedb4 = t870;
    *(uint8_t*)0x7fff001fedb3 = t871;
    *(uint8_t*)0x7fff001fedb2 = t872;
    *(uint8_t*)0x7fff001fedb1 = t873;
    *(uint64_t*)0x7fff001fedb0 = v15287;

    // 0x18103e4f2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t874;
    *(uint8_t*)0x7fff001fedae = t875;
    *(uint8_t*)0x7fff001fedad = t876;
    *(uint8_t*)0x7fff001fedac = t877;
    *(uint8_t*)0x7fff001fedab = t878;
    *(uint8_t*)0x7fff001fedaa = t879;
    *(uint8_t*)0x7fff001feda9 = t880;
    *(uint64_t*)0x7fff001feda8 = v15310;

    // 0x18103e508: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t881;
    *(uint8_t*)0x7fff001fee26 = t882;
    *(uint8_t*)0x7fff001fee25 = t883;
    *(uint8_t*)0x7fff001fee24 = t884;
    *(uint8_t*)0x7fff001fee23 = t885;
    *(uint8_t*)0x7fff001fee22 = t886;
    *(uint8_t*)0x7fff001fee21 = t887;
    *(uint64_t*)0x7fff001fee20 = v15337;

    // 0x18103e521: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t888;
    *(uint8_t*)0x7fff001feebe = t889;
    *(uint8_t*)0x7fff001feebd = t890;
    *(uint8_t*)0x7fff001feebc = t891;
    *(uint8_t*)0x7fff001feebb = t892;
    *(uint8_t*)0x7fff001feeba = t893;
    *(uint8_t*)0x7fff001feeb9 = t894;
    *(uint64_t*)0x7fff001feeb8 = v15372;

    // 0x18103e532: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t895;
    *(uint8_t*)0x7fff001fed86 = t896;
    *(uint8_t*)0x7fff001fed85 = t897;
    *(uint8_t*)0x7fff001fed84 = t898;
    *(uint8_t*)0x7fff001fed83 = t899;
    *(uint8_t*)0x7fff001fed82 = t900;
    *(uint8_t*)0x7fff001fed81 = t901;
    *(uint64_t*)0x7fff001fed80 = v15403;

    // 0x18103e547: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t902;
    *(uint8_t*)0x7fff001feec6 = t903;
    *(uint8_t*)0x7fff001feec5 = t904;
    *(uint8_t*)0x7fff001feec4 = t905;
    *(uint8_t*)0x7fff001feec3 = t906;
    *(uint8_t*)0x7fff001feec2 = t907;
    *(uint8_t*)0x7fff001feec1 = t908;
    *(uint64_t*)0x7fff001feec0 = v15432;

    // 0x18103e563: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15465;

    // 0x18103e56e: mov qword ptr [r12 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t909;
    *(uint8_t*)0x7fff001feefe = t910;
    *(uint8_t*)0x7fff001feefd = t911;
    *(uint8_t*)0x7fff001feefc = t912;
    *(uint8_t*)0x7fff001feefb = t913;
    *(uint8_t*)0x7fff001feefa = t914;
    *(uint8_t*)0x7fff001feef9 = t915;
    *(uint64_t*)0x7fff001feef8 = v15484;

    // 0x18103e59b: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t916;
    *(uint8_t*)0x7fff001fef36 = t917;
    *(uint8_t*)0x7fff001fef35 = t918;
    *(uint8_t*)0x7fff001fef34 = t919;
    *(uint8_t*)0x7fff001fef33 = t920;
    *(uint8_t*)0x7fff001fef32 = t921;
    *(uint8_t*)0x7fff001fef31 = t922;
    *(uint64_t*)0x7fff001fef30 = v14574;

    // 0x18103e5c5: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = t923;
    *(uint8_t*)0x7fff001fef8e = t924;
    *(uint8_t*)0x7fff001fef8d = t925;
    *(uint8_t*)0x7fff001fef8c = t926;
    *(uint8_t*)0x7fff001fef8b = t927;
    *(uint8_t*)0x7fff001fef8a = t928;
    *(uint8_t*)0x7fff001fef89 = t929;
    *(uint64_t*)0x7fff001fef88 = v15132;

    // 0x18103e5f1: mov qword ptr [r12 + 0x140], r8
    *(uint8_t*)0x7fff001fef87 = t930;
    *(uint8_t*)0x7fff001fef86 = t931;
    *(uint8_t*)0x7fff001fef85 = t932;
    *(uint8_t*)0x7fff001fef84 = t933;
    *(uint8_t*)0x7fff001fef83 = t934;
    *(uint8_t*)0x7fff001fef82 = t935;
    *(uint8_t*)0x7fff001fef81 = t936;
    *(uint64_t*)0x7fff001fef80 = v15124;

    // 0x18103e604: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15722;

    // 0x18103e61e: mov qword ptr [r12 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t937;
    *(uint8_t*)0x7fff001fefce = t938;
    *(uint8_t*)0x7fff001fefcd = t939;
    *(uint8_t*)0x7fff001fefcc = t940;
    *(uint8_t*)0x7fff001fefcb = t941;
    *(uint8_t*)0x7fff001fefca = t942;
    *(uint8_t*)0x7fff001fefc9 = t943;
    *(uint64_t*)0x7fff001fefc8 = v15775;

    // 0x18103e626: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = t944;
    *(uint8_t*)0x7fff001fefc6 = t945;
    *(uint8_t*)0x7fff001fefc5 = t946;
    *(uint8_t*)0x7fff001fefc4 = t947;
    *(uint8_t*)0x7fff001fefc3 = t948;
    *(uint8_t*)0x7fff001fefc2 = t949;
    *(uint8_t*)0x7fff001fefc1 = t950;
    *(uint64_t*)0x7fff001fefc0 = v15767;

    // 0x18103e696: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t951;
    *(uint8_t*)0x7fff001fefde = t952;
    *(uint8_t*)0x7fff001fefdd = t953;
    *(uint8_t*)0x7fff001fefdc = t954;
    *(uint8_t*)0x7fff001fefdb = t955;
    *(uint8_t*)0x7fff001fefda = t956;
    *(uint8_t*)0x7fff001fefd9 = t957;
    *(uint64_t*)0x7fff001fefd8 = v15895;

    // 0x1803aa30c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa3;
    *(uint64_t*)0x7fff001fee38 = 0x1803aa311;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t958;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t959;

    // 0x1803aa319: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa3;
    *(uint64_t*)0x7fff001feff8 = 0x1803aa31e;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t960;
    *(uint8_t*)0x7fff001feff6 = t961;
    *(uint8_t*)0x7fff001feff5 = t962;
    *(uint8_t*)0x7fff001feff4 = t963;
    *(uint8_t*)0x7fff001feff3 = t964;
    *(uint8_t*)0x7fff001feff2 = t965;
    *(uint8_t*)0x7fff001feff1 = t966;
    *(uint64_t*)0x7fff001feff0 = v16144;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t967;
    *(uint8_t*)0x7fff001fefee = t968;
    *(uint8_t*)0x7fff001fefed = t969;
    *(uint8_t*)0x7fff001fefec = t970;
    *(uint8_t*)0x7fff001fefeb = t971;
    *(uint8_t*)0x7fff001fefea = t972;
    *(uint8_t*)0x7fff001fefe9 = t973;
    *(uint64_t*)0x7fff001fefe8 = v16148;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v16158;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t974;
    *(uint8_t*)0x7fff001fefde = t975;
    *(uint8_t*)0x7fff001fefdd = t976;
    *(uint8_t*)0x7fff001fefdc = t977;
    *(uint8_t*)0x7fff001fefdb = t978;
    *(uint8_t*)0x7fff001fefda = t979;
    *(uint8_t*)0x7fff001fefd9 = t980;
    *(uint64_t*)0x7fff001fefd8 = v16164;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t981;
    *(uint8_t*)0x7fff001fefd6 = t982;
    *(uint8_t*)0x7fff001fefd5 = t983;
    *(uint8_t*)0x7fff001fefd4 = t984;
    *(uint8_t*)0x7fff001fefd3 = t985;
    *(uint8_t*)0x7fff001fefd2 = t986;
    *(uint8_t*)0x7fff001fefd1 = t987;
    *(uint64_t*)0x7fff001fefd0 = v16122;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t988;
    *(uint8_t*)0x7fff001fefce = t989;
    *(uint8_t*)0x7fff001fefcd = t990;
    *(uint8_t*)0x7fff001fefcc = t991;
    *(uint8_t*)0x7fff001fefcb = t992;
    *(uint8_t*)0x7fff001fefca = t993;
    *(uint8_t*)0x7fff001fefc9 = t994;
    *(uint64_t*)0x7fff001fefc8 = v16156;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;
```

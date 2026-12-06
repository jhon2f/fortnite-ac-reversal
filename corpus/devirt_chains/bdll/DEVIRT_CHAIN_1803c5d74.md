# Devirtualized pseudocode — chain bdll_1803c5d74

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c5d74` |
| seed | `0xb75aa86f5f829413` |
| insns_emulated | `4000` |
| expected_insns | `1477` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18081e54c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3471 |
| raw mem_writes | 3291 |
| stmts after lifting | 6762 |
| constant-only writes before fold | 4496 |
| constant-only writes after fold  | 4496 |
| byte-stores coalesced | 341 |
| stmts killed by DCE | 3264 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x1
   rdx = 0x1
   r12 = 0x19de2b
   r13 = 0x0
   rsp = 0x7fff001fead0
   rip = 0x18081e54e
```

## CSE common sub-expressions

```
    t1 = (v3081 + v2055)
    t2 = (v4904 ^ v4900)
    t3 = (v4906 * v4900)
    t4 = (v4917 >> 0x3c)
    t5 = (v4926 >> 0x20)
    t6 = (v4928 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
    t7 = (v4935 ^ v4913)
    t8 = (v4946 * v4900)
    t9 = (v4959 ^ v4957)
   t10 = (v4961 * v4957)
   t11 = (v4972 >> 0x3c)
   t12 = (v4981 >> 0x20)
   t13 = (v4983 >> (zext<64>(extract<7:0>(v4974)) & 0x3f))
   t14 = (v4990 ^ v4968)
   t15 = (v4997 * v4957)
   t16 = (v4953 ^ v5004)
   t17 = (v5015 ^ v5008)
   t18 = (v5026 ^ v5024)
   t19 = (v5028 * v5024)
   t20 = (v5039 >> 0x3c)
   t21 = (v5048 >> 0x20)
   t22 = (v5050 >> (zext<64>(extract<7:0>(v5041)) & 0x3f))
   t23 = (v5057 ^ v5035)
   t24 = (v5064 * v5024)
   t25 = (v5071 ^ v5004)
   t26 = (v5082 ^ v5075)
   t27 = (v5084 | v5017)
   t28 = concat(0x0, ((v5131 == 1) ? 0x1 : 0x0))
   t29 = (v5137 ^ v5135)
   t30 = (v5139 * v5135)
   t31 = (v5150 >> 0x3c)
   t32 = (v5159 >> 0x20)
   t33 = (v5161 >> (zext<64>(extract<7:0>(v5152)) & 0x3f))
   t34 = (v5168 ^ v5146)
   t35 = (v5175 * v5135)
   t36 = (v5182 ^ v5004)
   t37 = concat(0x0, ((v5201 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5207)
   t39 = (v5461 | v5215)
   t40 = (v5111 * v5479)
   t41 = (v5523 - v5497)
   t42 = (v5614 - v5577)
   t43 = (v5624 + v5616)
   t44 = (v5888 - v5873)
   t45 = -(v5873)
   t46 = (v6086 - v5577)
   t47 = (v6117 + v6109)
   t48 = (v6145 ^ v6141)
   t49 = (v6147 * v6141)
   t50 = (v6158 >> 0x3c)
   t51 = (v6167 >> 0x20)
   t52 = (v6169 >> (zext<64>(extract<7:0>(v6160)) & 0x3f))
   t53 = (v6183 + v6133)
   t54 = (v6176 ^ v6154)
   t55 = (v6193 * v6141)
   t56 = (v6206 ^ v6204)
   t57 = (v6208 * v6204)
   t58 = (v6219 >> 0x3c)
   t59 = (v6228 >> 0x20)
   t60 = (v6230 >> (zext<64>(extract<7:0>(v6221)) & 0x3f))
   t61 = (v6237 ^ v6215)
   t62 = (v6244 * v6204)
   t63 = (v6200 ^ v6251)
   t64 = (v6262 ^ v6255)
   t65 = (v6273 ^ v6271)
   t66 = (v6275 * v6271)
   t67 = (v6286 >> 0x3c)
   t68 = (v6295 >> 0x20)
   t69 = (v6297 >> (zext<64>(extract<7:0>(v6288)) & 0x3f))
   t70 = (v6304 ^ v6282)
   t71 = (v6311 * v6271)
   t72 = (v6318 ^ v6251)
   t73 = (v6329 ^ v6322)
   t74 = (v6331 | v6264)
   t75 = concat(extract<63:8>(v6322), ((v6371 == 1) ? 0x1 : 0x0))
   t76 = concat(extract<63:8>(v6322), 0x0)
   t77 = (v6384 ^ v6382)
   t78 = (v6386 * v6382)
   t79 = (v6397 >> 0x3c)
   t80 = (v6406 >> 0x20)
   t81 = (v6408 >> (zext<64>(extract<7:0>(v6399)) & 0x3f))
   t82 = (v6415 ^ v6393)
   t83 = (v6422 * v6382)
   t84 = (v6429 ^ v6251)
   t85 = concat(0x0, ((v6455 == 1) ? 0x1 : 0x0))
   t86 = (v6461 ^ v6459)
   t87 = (v6463 * v6459)
   t88 = (v6474 >> 0x3c)
   t89 = (v6483 >> 0x20)
   t90 = (v6485 >> (zext<64>(extract<7:0>(v6476)) & 0x3f))
   t91 = (v6492 ^ v6470)
   t92 = (v6508 * v6459)
   t93 = (v6515 ^ v6251)
   t94 = (v6537 - v5577)
   t95 = (v6581 + v6573)
   t96 = (v5577 + v3043)
   t97 = (v6615 + v6629)
   t98 = (v6667 - v6669)
   t99 = (v6671 - v6660)
  t100 = (v6687 + v6679)
  t101 = (v6707 + v6753)
  t102 = zext<?>(v7010)
  t103 = zext<?>(v7015)
  t104 = zext<?>(v7023)
  t105 = zext<?>(v7026)
  t106 = zext<?>(v7034)
  t107 = zext<?>(v7043)
  t108 = zext<?>(v7046)
  t109 = zext<?>(v7054)
  t110 = zext<?>(v7063)
  t111 = zext<?>(v7066)
  t112 = zext<?>(v7075)
  t113 = (v7083 >> 0x1e)
  t114 = zext<?>(v7092)
  t115 = zext<?>(v7095)
  t116 = (v7105 >> 0x1d)
  t117 = zext<?>(v7116)
  t118 = concat(0x0, (((~(v7133) & ~(v7137)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v7149)
  t120 = zext<?>(v7160)
  t121 = zext<?>(v7169)
  t122 = (v7170 << 0x1e)
  t123 = (v7076 | v7180)
  t124 = zext<?>(v7194)
  t125 = (v7202 >> 0x3c)
  t126 = zext<?>(v7211)
  t127 = concat(extract<63:8>(v7204), (extract<7:0>(v7204) + zext<?>(v7221)))
  t128 = zext<?>(v7235)
  t129 = zext<?>(v7244)
  t130 = concat(extract<63:8>(v7096), ((v7258 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, ((((~(v7133) & ~(v7137)) == 1) ? 0x1 : 0x0) & ((v7258 == 1) ? 0x1 : 0x0)))
  t132 = concat(extract<63:8>(v7096), (((~(v7271) & ~(v7275)) == 1) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v7096), ((((~(v7271) & ~(v7275)) == 1) ? 0x1 : 0x0) | ((((~(v7133) & ~(v7137)) == 1) ? 0x1 : 0x0) & ((v7258 == 1) ? 0x1 : 0x0))))
  t134 = concat(extract<63:8>(v7204), ((extract<7:0>(v7204) + zext<?>(v7221)) - ((((~(v7271) & ~(v7275)) == 1) ? 0x1 : 0x0) | ((((~(v7133) & ~(v7137)) == 1) ? 0x1 : 0x0) & ((v7258 == 1) ? 0x1 : 0x0)))))
  t135 = zext<?>(v7295)
  t136 = (v7296 << 0x3c)
  t137 = (v7187 & v7305)
  t138 = (v7307 | v7298)
  t139 = (v7321 | v5461)
  t140 = (v7335 - v7314)
  t141 = (v7328 * v7337)
  t142 = -(v7314)
  t143 = (v7345 + v7314)
  t144 = (v7353 - v7345)
  t145 = (v7337 - v7345)
  t146 = (v7428 + v3096)
  t147 = (v7461 + v7509)
  t148 = (v7557 - v7542)
  t149 = (v7573 + v7565)
  t150 = (v7534 - v7542)
  t151 = (v7779 - v7772)
  t152 = (v7791 + v7772)
  t153 = (v8124 + v3193)
  t154 = (v8136 + v8118)
  t155 = -(v3219)
  t156 = -(v9758)
  t157 = (v9790 * v9754)
  t158 = (v9796 * v9798)
  t159 = (v9804 + v9800)
  t160 = (v9820 + v9828)
  t161 = (v9830 + 0xff08)
  t162 = (v9852 + v9844)
  t163 = (v9876 + v9868)
  t164 = (v10094 - v10096)
  t165 = (v10110 * v10096)
  t166 = (v10136 * v10096)
  t167 = (v10279 - v10225)
  t168 = (v10307 + v10305)
  t169 = (v10376 * v9798)
  t170 = (v10378 + v3128)
  t171 = (v10398 + v10390)
  t172 = (v10420 + v10412)
  t173 = (v10482 + v10474)
  t174 = (v10484 + v6639)
  t175 = (v10584 ^ v10582)
  t176 = (v10586 * v10582)
  t177 = (v10597 >> 0x3c)
  t178 = (v10606 >> 0x20)
  t179 = (v10608 >> (zext<64>(extract<7:0>(v10599)) & 0x3f))
  t180 = (v10615 ^ v10593)
  t181 = (v10631 ^ v10629)
  t182 = (v10635 * v10629)
  t183 = (v10646 >> 0x3c)
  t184 = (v10655 >> 0x20)
  t185 = (v10657 >> (zext<64>(extract<7:0>(v10648)) & 0x3f))
  t186 = (v10622 * v10582)
  t187 = (v10664 ^ v10642)
  t188 = (v10675 * v10629)
  t189 = (v10671 ^ v10682)
  t190 = (v10693 ^ v10686)
  t191 = concat(0x0, ((v10707 == 0) ? 0x1 : 0x0))
  t192 = (v10724 ^ v10722)
  t193 = (v10737 * v10722)
  t194 = (v10748 >> 0x3c)
  t195 = (v10757 >> 0x20)
  t196 = (v10759 >> (zext<64>(extract<7:0>(v10750)) & 0x3f))
  t197 = (v10766 ^ v10744)
  t198 = (v10773 * v10722)
  t199 = (v10780 ^ v10682)
  t200 = (v10802 ^ v10784)
  t201 = concat(0x0, ((v10816 == 0) ? 0x1 : 0x0))
  t202 = (v10811 | v10702)
  t203 = concat(0x0, ((v10843 == 1) ? 0x1 : 0x0))
  t204 = (v10849 ^ v10847)
  t205 = (v10851 * v10847)
  t206 = (v10862 >> 0x3c)
  t207 = (v10871 >> 0x20)
  t208 = (v10873 >> (zext<64>(extract<7:0>(v10864)) & 0x3f))
  t209 = (v10880 ^ v10858)
  t210 = (v10887 * v10847)
  t211 = (v10894 ^ v10682)
  t212 = concat(0x0, ((v10920 == 0) ? 0x1 : 0x0))
  t213 = concat(0x0, ((v10920 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v10939)
  t215 = (v10574 * v10940)
  t216 = (v11019 - v10947)
  t217 = (v11035 + v11027)
  t218 = (v11058 + v10947)
  t219 = (v11086 * v10951)
  t220 = (v11088 + v2234)
  t221 = (v12417 * v11161)
  t222 = zext<?>(v12423)
  t223 = zext<?>(v12428)
  t224 = zext<?>(v12449)
  t225 = zext<?>(v12459)
  t226 = zext<?>(v12462)
  t227 = zext<?>(v12470)
  t228 = zext<?>(v12473)
  t229 = zext<?>(v12482)
  t230 = (v12490 >> 0x1a)
  t231 = (v12499 >> 0x15)
  t232 = zext<?>(v12521)
  t233 = zext<?>(v12524)
  t234 = concat(0x0, (((~(v12548) & ~(v12552)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v12556)
  t236 = zext<?>(v12576)
  t237 = zext<?>(v12590)
  t238 = zext<?>(v12621)
  t239 = (v12622 << 0x1a)
  t240 = (v12483 | v12632)
  t241 = (v12646 >> 0x34)
  t242 = (v12501 >> 0x2f)
  t243 = zext<?>(v12662)
  t244 = zext<?>(v12682)
  t245 = concat(0x0, (((~(v12706) & ~(v12710)) == 1) ? 0x1 : 0x0))
  t246 = concat(0x0, ((v12726 == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v12730)
  t248 = zext<?>(v12738)
  t249 = concat(extract<63:16>(v12761), ((extract<15:0>(v12738) + extract<15:0>(v12662)) + zext<?>(v12755)))
  t250 = zext<?>(v12772)
  t251 = (v12773 << 0x34)
  t252 = (v12639 & v12782)
  t253 = (v12784 | v12775)
  t254 = (v12798 - v12791)
  t255 = (v12791 - v12808)
  t256 = (v12818 + v12810)
  t257 = concat(extract<63:8>(v12598), 0x1)
  t258 = zext<?>(v12923)
  t259 = concat(extract<63:8>(v12924), 0x1)
  t260 = zext<?>(v12944)
  t261 = concat(extract<63:8>(v12947), (extract<7:0>((0x3 + v12926)) - 0x1))
  t262 = concat(extract<63:8>(v12947), ((extract<7:0>((0x3 + v12926)) - 0x1) + 0x5))
  t263 = zext<?>(v12965)
  t264 = concat(extract<63:8>(v12947), (((extract<7:0>((0x3 + v12926)) - 0x1) + 0x5) << 0x3))
  t265 = concat(extract<63:8>(v12947), ((((extract<7:0>((0x3 + v12926)) - 0x1) + 0x5) << 0x3) | 0x6))
  t266 = concat(extract<63:8>(v12966), (((extract<7:0>((0x3 + v12926)) - 0x1) + 0x5) & 0x7))
  t267 = concat(extract<63:8>(v12598), ((v13007 == 1) ? 0x1 : 0x0))
  t268 = concat(0x0, (((~(v13024) & ~(v13028)) == 1) ? 0x1 : 0x0))
  t269 = concat(extract<63:8>(v12924), 0x0)
  t270 = concat(extract<63:8>(v12924), (((~(v13024) & ~(v13028)) == 1) ? 0x1 : 0x0))
  t271 = concat(extract<63:8>(v12598), (((v13007 == 1) ? 0x1 : 0x0) - (((~(v13024) & ~(v13028)) == 1) ? 0x1 : 0x0)))
  t272 = concat(extract<63:8>(v12598), ((((v13007 == 1) ? 0x1 : 0x0) - (((~(v13024) & ~(v13028)) == 1) ? 0x1 : 0x0)) << 0x6))
  t273 = concat(extract<63:8>(v12947), (((((extract<7:0>((0x3 + v12926)) - 0x1) + 0x5) << 0x3) | 0x6) & 0x3f))
  t274 = concat(extract<63:8>(v12947), ((((((extract<7:0>((0x3 + v12926)) - 0x1) + 0x5) << 0x3) | 0x6) & 0x3f) | ((((v13007 == 1) ? 0x1 : 0x0) - (((~(v13024) & ~(v13028)) == 1) ? 0x1 : 0x0)) << 0x6)))
  t275 = (v16510 & v16506)
  t276 = (v16519 >> 0x25)
  t277 = (v16508 + v16528)
  t278 = (v16530 & v16506)
  t279 = zext<?>(v16549)
  t280 = zext<?>(v16552)
  t281 = (v16553 << 0x25)
  t282 = (v16561 | v16534)
  t283 = (v16575 - v16568)
  t284 = (v16645 & v16506)
  t285 = zext<?>(v16662)
  t286 = zext<?>(v16665)
  t287 = zext<?>(v16682)
  t288 = (v16637 + 0x1000)
  t289 = (v16699 & v16506)
  t290 = zext<?>(v16724)
  t291 = zext<?>(v16733)
  t292 = zext<?>(v16741)
  t293 = -(v16532)
  t294 = -(v16749)
  t295 = (v16770 & v16506)
  t296 = (v16751 & v16506)
  t297 = concat(0x0, (((~(v16812) & ~(v16816)) == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v16839)
  t299 = zext<?>(v16848)
  t300 = zext<?>(v16868)
  t301 = zext<?>(v16884)
  t302 = zext<?>(v16892)
  t303 = concat(extract<63:8>(v16900), (extract<7:0>(v16892) & extract<7:0>(v16741)))
  t304 = concat(extract<63:8>(v16900), ((extract<7:0>(v16892) & extract<7:0>(v16741)) ^ extract<7:0>(v16741)))
  t305 = (v16691 << 0x25)
  t306 = (v16916 | v16647)
  t307 = (v16932 ^ v16930)
  t308 = (v16934 * v16930)
  t309 = (v16945 >> 0x3c)
  t310 = (v16954 >> 0x20)
  t311 = (v16956 >> (zext<64>(extract<7:0>(v16947)) & 0x3f))
  t312 = (v16963 ^ v16941)
  t313 = (v16979 ^ v16977)
  t314 = (v16981 * v16977)
  t315 = (v16992 >> 0x3c)
  t316 = (v17001 >> 0x20)
  t317 = (v17003 >> (zext<64>(extract<7:0>(v16994)) & 0x3f))
  t318 = (v16970 * v16930)
  t319 = (v17010 ^ v16988)
  t320 = (v17021 * v16977)
  t321 = (v17028 ^ v17017)
  t322 = (v17041 ^ v17039)
  t323 = (v17043 * v17039)
  t324 = (v17054 >> 0x3c)
  t325 = (v17063 >> 0x20)
  t326 = (v17065 >> (zext<64>(extract<7:0>(v17056)) & 0x3f))
  t327 = (v17079 ^ v17032)
  t328 = (v17072 ^ v17050)
  t329 = (v17088 * v17039)
  t330 = (v17095 ^ v17017)
  t331 = (v17106 ^ v17099)
  t332 = (v17108 | v17081)
  t333 = (v16923 ^ v17122)
  t334 = (v17124 * v17122)
  t335 = (v17135 >> 0x3c)
  t336 = (v17144 >> 0x20)
  t337 = (v17146 >> (zext<64>(extract<7:0>(v17137)) & 0x3f))
  t338 = (v17153 ^ v17131)
  t339 = (v17160 * v17122)
  t340 = (v17167 ^ v17017)
  t341 = (v17178 ^ v17171)
  t342 = (v17180 | v17115)
  t343 = concat(extract<63:8>(v16900), ~(((extract<7:0>(v16892) & extract<7:0>(v16741)) ^ extract<7:0>(v16741))))
  t344 = concat(extract<63:8>(v17187), ((v17192 == 0) ? 0x1 : 0x0))
  t345 = concat(extract<63:8>(v17187), (((v17192 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16892) & extract<7:0>(v16741)) ^ extract<7:0>(v16741)))))
  t346 = concat(extract<63:8>(v16893), (extract<7:0>(v16892) & (((v17192 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16892) & extract<7:0>(v16741)) ^ extract<7:0>(v16741))))))
  t347 = concat(extract<63:8>(v16893), ((extract<7:0>(v16892) & (((v17192 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16892) & extract<7:0>(v16741)) ^ extract<7:0>(v16741))))) ^ (((v17192 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16892) & extract<7:0>(v16741)) ^ extract<7:0>(v16741))))))
  t348 = zext<?>(v17220)
  t349 = (v17221 | v17234)
  t350 = (v17236 * v16577)
  t351 = (v17273 - v16585)
  t352 = (v17275 + v17249)
  t353 = (v17283 + v17269)
  t354 = (v17291 - v17243)
  t355 = (v17307 + v17299)
  t356 = zext<?>(v17327)
  t357 = zext<?>(v17330)
  t358 = zext<?>(v17341)
  t359 = concat(0x0, ((v17358 == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v17368)
  t361 = (v17377 << 0x1a)
  t362 = (v17342 | v17379)
  t363 = concat(0x0, ((v17405 == 1) ? 0x1 : 0x0))
  t364 = zext<?>(v17409)
  t365 = zext<?>(v17419)
  t366 = zext<?>(v17430)
  t367 = (v17431 << 0x34)
  t368 = (v17386 & v17446)
  t369 = (v17448 | v17439)
  t370 = (v17464 - v17455)
  t371 = (v17455 - v17474)
  t372 = (v17486 + v17476)
  t373 = zext<?>(v17498)
  t374 = zext<?>(v17501)
  t375 = zext<?>(v17527)
  t376 = zext<?>(v17545)
  t377 = (v17546 << 0x1a)
  t378 = (v17528 | v17556)
  t379 = zext<?>(v17570)
  t380 = concat(extract<63:16>(v17586), ((extract<15:0>(v12738) + extract<15:0>(v12662)) + zext<?>(v17580)))
  t381 = zext<?>(v17597)
  t382 = (v17598 << 0x34)
  t383 = (v17563 & v17446)
  t384 = (v17607 | v17600)
  t385 = (v17462 - v17614)
  t386 = (v17614 - v17474)
  t387 = (v17637 + v17629)
  t388 = (v17325 ^ v17781)
  t389 = (v17783 * v17781)
  t390 = (v17794 >> 0x3c)
  t391 = (v17803 >> 0x20)
  t392 = (v17805 >> (zext<64>(extract<7:0>(v17796)) & 0x3f))
  t393 = (v17812 ^ v17790)
  t394 = (v17819 * v17781)
  t395 = (v17826 ^ v10682)
  t396 = (v17902 + v17830)
  t397 = (v17904 * v10940)
  t398 = (v17916 - v17912)
  t399 = (v17243 + v17977)
  t400 = (v18427 - v18419)
  t401 = (v18437 + v18429)
  t402 = (v18826 - v18419)
  t403 = (v18849 + v18841)
  t404 = (v18952 - v18419)
  t405 = (v18978 + v18970)
  t406 = (v18419 + v11122)
  t407 = (v19012 + v19004)
  t408 = (v19082 >> 0x9)
  t409 = (v19110 * v19118)
  t410 = (v19166 - v19124)
  t411 = (v19168 * v19159)
  t412 = (v19176 + v19124)
  t413 = zext<?>(v19300)
  t414 = (v19303 | v19201)
  t415 = (v19201 + v19301)
  t416 = -(v19305)
  t417 = (v19320 + v19301)
  t418 = (v19328 + 0x1ff)
  t419 = concat(0x0, (((~(v19353) & ~(v19357)) == 1) ? 0x1 : 0x0))
  t420 = zext<?>(v19369)
  t421 = (v19370 << 0x25)
  t422 = (v19336 & v19284)
  t423 = (v19385 | v19378)
  t424 = (v19399 * v19118)
  t425 = (v19419 * v19421)
  t426 = (v19421 - v19411)
  t427 = (v19438 * v19157)
  t428 = (v19423 - v19411)
  t429 = (v19411 + v19446)
  t430 = (v19450 - v19446)
  t431 = (v19499 & v19501)
  t432 = (v19503 + v19503)
  t433 = (v19497 + v19501)
  t434 = (v19518 - v19510)
  t435 = (v19530 >> 0x24)
  t436 = (v19501 >> 0x24)
  t437 = zext<?>(v19550)
  t438 = (v19539 & v19284)
  t439 = (v19520 & v19284)
  t440 = (v19541 >> 0x25)
  t441 = (v19497 >> 0x25)
  t442 = zext<?>(v19594)
  t443 = (v19522 & v19284)
  t444 = zext<?>(v19618)
  t445 = (v19619 << 0x25)
  t446 = (v19627 | v19603)
  t447 = -(v19634)
  t448 = (v19643 * v19159)
  t449 = (v19651 + v19634)
  t450 = (v19674 + 0x27)
  t451 = (v19676 & v19284)
  t452 = zext<?>(v19701)
  t453 = (v19702 << 0x25)
  t454 = (v19710 | v19684)
  t455 = (v19724 << 0x25)
  t456 = (v19726 + v16785)
  t457 = (v19733 - v19717)
  t458 = (v19752 * v17221)
  t459 = (v19760 + v19717)
  t460 = (v19772 - v19764)
  t461 = (v19774 * v19157)
  t462 = (v19788 - v19764)
  t463 = (v19790 - v19784)
  t464 = (v19784 + v19764)
  t465 = -(v19875)
  t466 = (v19959 * v19961)
  t467 = (v19967 * v19961)
  t468 = (v19961 - v19124)
  t469 = (v19973 * v19782)
  t470 = (v19963 - v19124)
  t471 = (v19969 - v19124)
  t472 = (v19124 + v19981)
  t473 = (v19985 - v19981)
  t474 = (v19993 - v19981)
  t475 = (v20126 | v10818)
  t476 = (v20135 | v20128)
  t477 = (v20174 * v20167)
  t478 = (v20222 + v20176)
  t479 = (v20224 * v11226)
  t480 = (v20397 - v11239)
  t481 = concat(extract<63:8>(v19543), 0x0)
  t482 = zext<?>(v20618)
  t483 = concat(extract<63:8>(v20619), ((v20626 == 1) ? 0x1 : 0x0))
  t484 = concat(extract<63:8>(v20619), 0x0)
  t485 = extract<63:56>(v2059)
  t486 = extract<55:48>(v2059)
  t487 = extract<47:40>(v2059)
  t488 = extract<39:32>(v2059)
  t489 = extract<31:24>(v2059)
  t490 = extract<23:16>(v2059)
  t491 = extract<15:8>(v2059)
  t492 = extract<63:56>(v2050)
  t493 = extract<55:48>(v2050)
  t494 = extract<47:40>(v2050)
  t495 = extract<39:32>(v2050)
  t496 = extract<31:24>(v2050)
  t497 = extract<23:16>(v2050)
  t498 = extract<15:8>(v2050)
  t499 = extract<63:56>(v2056)
  t500 = extract<55:48>(v2056)
  t501 = extract<47:40>(v2056)
  t502 = extract<39:32>(v2056)
  t503 = extract<31:24>(v2056)
  t504 = extract<23:16>(v2056)
  t505 = extract<15:8>(v2056)
  t506 = extract<63:56>(v2048)
  t507 = extract<55:48>(v2048)
  t508 = extract<47:40>(v2048)
  t509 = extract<39:32>(v2048)
  t510 = extract<31:24>(v2048)
  t511 = extract<23:16>(v2048)
  t512 = extract<15:8>(v2048)
  t513 = extract<63:56>(v2049)
  t514 = extract<55:48>(v2049)
  t515 = extract<47:40>(v2049)
  t516 = extract<39:32>(v2049)
  t517 = extract<31:24>(v2049)
  t518 = extract<23:16>(v2049)
  t519 = extract<15:8>(v2049)
  t520 = extract<63:56>(v2055)
  t521 = extract<55:48>(v2055)
  t522 = extract<47:40>(v2055)
  t523 = extract<39:32>(v2055)
  t524 = extract<31:24>(v2055)
  t525 = extract<23:16>(v2055)
  t526 = extract<15:8>(v2055)
  t527 = extract<63:56>(v2054)
  t528 = extract<55:48>(v2054)
  t529 = extract<47:40>(v2054)
  t530 = extract<39:32>(v2054)
  t531 = extract<31:24>(v2054)
  t532 = extract<23:16>(v2054)
  t533 = extract<15:8>(v2054)
  t534 = extract<63:56>(v2051)
  t535 = extract<55:48>(v2051)
  t536 = extract<47:40>(v2051)
  t537 = extract<39:32>(v2051)
  t538 = extract<31:24>(v2051)
  t539 = extract<23:16>(v2051)
  t540 = extract<15:8>(v2051)
  t541 = extract<63:56>(v2247)
  t542 = extract<55:48>(v2247)
  t543 = extract<47:40>(v2247)
  t544 = extract<39:32>(v2247)
  t545 = extract<31:24>(v2247)
  t546 = extract<23:16>(v2247)
  t547 = extract<15:8>(v2247)
  t548 = extract<63:56>(v2058)
  t549 = extract<55:48>(v2058)
  t550 = extract<47:40>(v2058)
  t551 = extract<39:32>(v2058)
  t552 = extract<31:24>(v2058)
  t553 = extract<23:16>(v2058)
  t554 = extract<15:8>(v2058)
  t555 = extract<63:56>(v2053)
  t556 = extract<55:48>(v2053)
  t557 = extract<47:40>(v2053)
  t558 = extract<39:32>(v2053)
  t559 = extract<31:24>(v2053)
  t560 = extract<23:16>(v2053)
  t561 = extract<15:8>(v2053)
  t562 = extract<63:56>(v2057)
  t563 = extract<55:48>(v2057)
  t564 = extract<47:40>(v2057)
  t565 = extract<39:32>(v2057)
  t566 = extract<31:24>(v2057)
  t567 = extract<23:16>(v2057)
  t568 = extract<15:8>(v2057)
  t569 = extract<63:56>(v3096)
  t570 = extract<55:48>(v3096)
  t571 = extract<47:40>(v3096)
  t572 = extract<39:32>(v3096)
  t573 = extract<31:24>(v3096)
  t574 = extract<23:16>(v3096)
  t575 = extract<15:8>(v3096)
  t576 = extract<63:56>(v3115)
  t577 = extract<55:48>(v3115)
  t578 = extract<47:40>(v3115)
  t579 = extract<39:32>(v3115)
  t580 = extract<31:24>(v3115)
  t581 = extract<23:16>(v3115)
  t582 = extract<15:8>(v3115)
  t583 = extract<63:56>(v3141)
  t584 = extract<55:48>(v3141)
  t585 = extract<47:40>(v3141)
  t586 = extract<39:32>(v3141)
  t587 = extract<31:24>(v3141)
  t588 = extract<23:16>(v3141)
  t589 = extract<15:8>(v3141)
  t590 = extract<63:56>(v3154)
  t591 = extract<55:48>(v3154)
  t592 = extract<47:40>(v3154)
  t593 = extract<39:32>(v3154)
  t594 = extract<31:24>(v3154)
  t595 = extract<23:16>(v3154)
  t596 = extract<15:8>(v3154)
  t597 = extract<63:56>(v3167)
  t598 = extract<55:48>(v3167)
  t599 = extract<47:40>(v3167)
  t600 = extract<39:32>(v3167)
  t601 = extract<31:24>(v3167)
  t602 = extract<23:16>(v3167)
  t603 = extract<15:8>(v3167)
  t604 = extract<63:56>(v3180)
  t605 = extract<55:48>(v3180)
  t606 = extract<47:40>(v3180)
  t607 = extract<39:32>(v3180)
  t608 = extract<31:24>(v3180)
  t609 = extract<23:16>(v3180)
  t610 = extract<15:8>(v3180)
  t611 = extract<63:56>(v3193)
  t612 = extract<55:48>(v3193)
  t613 = extract<47:40>(v3193)
  t614 = extract<39:32>(v3193)
  t615 = extract<31:24>(v3193)
  t616 = extract<23:16>(v3193)
  t617 = extract<15:8>(v3193)
  t618 = extract<63:56>(v3206)
  t619 = extract<55:48>(v3206)
  t620 = extract<47:40>(v3206)
  t621 = extract<39:32>(v3206)
  t622 = extract<31:24>(v3206)
  t623 = extract<23:16>(v3206)
  t624 = extract<15:8>(v3206)
  t625 = extract<63:56>(v3219)
  t626 = extract<55:48>(v3219)
  t627 = extract<47:40>(v3219)
  t628 = extract<39:32>(v3219)
  t629 = extract<31:24>(v3219)
  t630 = extract<23:16>(v3219)
  t631 = extract<15:8>(v3219)
  t632 = extract<63:56>(v3245)
  t633 = extract<55:48>(v3245)
  t634 = extract<47:40>(v3245)
  t635 = extract<39:32>(v3245)
  t636 = extract<31:24>(v3245)
  t637 = extract<23:16>(v3245)
  t638 = extract<15:8>(v3245)
  t639 = (v5186 - v5193)
  t640 = (extract<31:0>(v5205) & extract<31:0>(v5133))
  t641 = extract<63:56>(v5208)
  t642 = extract<55:48>(v5208)
  t643 = extract<47:40>(v5208)
  t644 = extract<39:32>(v5208)
  t645 = extract<31:24>(v5207)
  t646 = extract<23:16>(v5207)
  t647 = extract<15:8>(v5207)
  t648 = extract<63:56>(v5479)
  t649 = extract<55:48>(v5479)
  t650 = extract<47:40>(v5479)
  t651 = extract<39:32>(v5479)
  t652 = extract<31:24>(v5479)
  t653 = extract<23:16>(v5479)
  t654 = extract<15:8>(v5479)
  t655 = (v6433 - v6440)
  t656 = extract<63:56>(v6519)
  t657 = extract<55:48>(v6519)
  t658 = extract<47:40>(v6519)
  t659 = extract<39:32>(v6519)
  t660 = extract<31:24>(v6519)
  t661 = extract<23:16>(v6519)
  t662 = extract<15:8>(v6519)
  t663 = extract<63:56>(v6639)
  t664 = extract<55:48>(v6639)
  t665 = extract<47:40>(v6639)
  t666 = extract<39:32>(v6639)
  t667 = extract<31:24>(v6639)
  t668 = extract<23:16>(v6639)
  t669 = extract<15:8>(v6639)
  t670 = extract<63:56>(v6757)
  t671 = extract<55:48>(v6757)
  t672 = extract<47:40>(v6757)
  t673 = extract<39:32>(v6757)
  t674 = extract<31:24>(v6757)
  t675 = extract<23:16>(v6757)
  t676 = extract<15:8>(v6757)
  t677 = extract<31:0>(v7008)
  t678 = (v7010 & 0x3fffffff)
  t679 = (v7023 & 0x16be392)
  t680 = (v7026 + v7026)
  t681 = extract<31:0>((0x216be392 + v7008))
  t682 = (v7043 & 0x3fffffff)
  t683 = -(v7034)
  t684 = extract<31:0>((v7008 + v7055))
  t685 = (v7063 + 0x216be392)
  t686 = (v7066 & 0x3fffffff)
  t687 = extract<31:0>(v7085)
  t688 = (v7092 & 0x3fffffff)
  t689 = (extract<31:0>(v7109) & 0x34fbcbff)
  t690 = (v7075 - v7046)
  t691 = (v7046 - v7015)
  t692 = ((extract<31:0>(v7085) + 0x1a7de5ff) + zext<?>(v7143))
  t693 = (v7149 - v7116)
  t694 = (v7160 - extract<31:0>(v7139))
  t695 = (v7169 & 0x3fffffff)
  t696 = (v7149 & 0x3fffffff)
  t697 = (v7211 - v7095)
  t698 = (v7116 + extract<31:0>(v7139))
  t699 = -(v7235)
  t700 = (v7244 & 0x3fffffff)
  t701 = (v7194 - v7211)
  t702 = ((extract<7:0>(v7204) + zext<?>(v7221)) - ((((~(v7271) & ~(v7275)) == 1) ? 0x1 : 0x0) | ((((~(v7133) & ~(v7137)) == 1) ? 0x1 : 0x0) & ((v7258 == 1) ? 0x1 : 0x0))))
  t703 = zext<?>(v7294)
  t704 = extract<63:56>(v7403)
  t705 = extract<55:48>(v7403)
  t706 = extract<47:40>(v7403)
  t707 = extract<39:32>(v7403)
  t708 = extract<31:24>(v7403)
  t709 = extract<23:16>(v7403)
  t710 = extract<15:8>(v7403)
  t711 = extract<63:56>(v7513)
  t712 = extract<55:48>(v7513)
  t713 = extract<47:40>(v7513)
  t714 = extract<39:32>(v7513)
  t715 = extract<31:24>(v7513)
  t716 = extract<23:16>(v7513)
  t717 = extract<15:8>(v7513)
  t718 = extract<63:56>(v7617)
  t719 = extract<55:48>(v7617)
  t720 = extract<47:40>(v7617)
  t721 = extract<39:32>(v7617)
  t722 = extract<31:24>(v7617)
  t723 = extract<23:16>(v7617)
  t724 = extract<15:8>(v7617)
  t725 = extract<63:56>(v7795)
  t726 = extract<55:48>(v7795)
  t727 = extract<47:40>(v7795)
  t728 = extract<39:32>(v7795)
  t729 = extract<31:24>(v7795)
  t730 = extract<23:16>(v7795)
  t731 = extract<15:8>(v7795)
  t732 = extract<63:56>(v8140)
  t733 = extract<55:48>(v8140)
  t734 = extract<47:40>(v8140)
  t735 = extract<39:32>(v8140)
  t736 = extract<31:24>(v8140)
  t737 = extract<23:16>(v8140)
  t738 = extract<15:8>(v8140)
  t739 = extract<63:56>(v8173)
  t740 = extract<55:48>(v8173)
  t741 = extract<47:40>(v8173)
  t742 = extract<39:32>(v8173)
  t743 = extract<31:24>(v8173)
  t744 = extract<23:16>(v8173)
  t745 = extract<15:8>(v8173)
  t746 = extract<63:56>(v9556)
  t747 = extract<55:48>(v9556)
  t748 = extract<47:40>(v9556)
  t749 = extract<39:32>(v9556)
  t750 = extract<31:24>(v9556)
  t751 = extract<23:16>(v9556)
  t752 = extract<15:8>(v9556)
  t753 = extract<63:56>(v9569)
  t754 = extract<55:48>(v9569)
  t755 = extract<47:40>(v9569)
  t756 = extract<39:32>(v9569)
  t757 = extract<31:24>(v9569)
  t758 = extract<23:16>(v9569)
  t759 = extract<15:8>(v9569)
  t760 = extract<63:56>(v9595)
  t761 = extract<55:48>(v9595)
  t762 = extract<47:40>(v9595)
  t763 = extract<39:32>(v9595)
  t764 = extract<31:24>(v9595)
  t765 = extract<23:16>(v9595)
  t766 = extract<15:8>(v9595)
  t767 = extract<63:56>(v9608)
  t768 = extract<55:48>(v9608)
  t769 = extract<47:40>(v9608)
  t770 = extract<39:32>(v9608)
  t771 = extract<31:24>(v9608)
  t772 = extract<23:16>(v9608)
  t773 = extract<15:8>(v9608)
  t774 = extract<63:56>(v9621)
  t775 = extract<55:48>(v9621)
  t776 = extract<47:40>(v9621)
  t777 = extract<39:32>(v9621)
  t778 = extract<31:24>(v9621)
  t779 = extract<23:16>(v9621)
  t780 = extract<15:8>(v9621)
  t781 = extract<63:56>(v9634)
  t782 = extract<55:48>(v9634)
  t783 = extract<47:40>(v9634)
  t784 = extract<39:32>(v9634)
  t785 = extract<31:24>(v9634)
  t786 = extract<23:16>(v9634)
  t787 = extract<15:8>(v9634)
  t788 = extract<63:56>(v9647)
  t789 = extract<55:48>(v9647)
  t790 = extract<47:40>(v9647)
  t791 = extract<39:32>(v9647)
  t792 = extract<31:24>(v9647)
  t793 = extract<23:16>(v9647)
  t794 = extract<15:8>(v9647)
  t795 = extract<63:56>(v9660)
  t796 = extract<55:48>(v9660)
  t797 = extract<47:40>(v9660)
  t798 = extract<39:32>(v9660)
  t799 = extract<31:24>(v9660)
  t800 = extract<23:16>(v9660)
  t801 = extract<15:8>(v9660)
  t802 = extract<63:56>(v9941)
  t803 = extract<55:48>(v9941)
  t804 = extract<47:40>(v9941)
  t805 = extract<39:32>(v9941)
  t806 = extract<31:24>(v9941)
  t807 = extract<23:16>(v9941)
  t808 = extract<15:8>(v9941)
  t809 = extract<63:56>(v10190)
  t810 = extract<55:48>(v10190)
  t811 = extract<47:40>(v10190)
  t812 = extract<39:32>(v10190)
  t813 = extract<31:24>(v10190)
  t814 = extract<23:16>(v10190)
  t815 = extract<15:8>(v10190)
  t816 = extract<63:56>(v10508)
  t817 = extract<55:48>(v10508)
  t818 = extract<47:40>(v10508)
  t819 = extract<39:32>(v10508)
  t820 = extract<31:24>(v10508)
  t821 = extract<23:16>(v10508)
  t822 = extract<15:8>(v10508)
  t823 = extract<63:56>(v10633)
  t824 = extract<55:48>(v10633)
  t825 = extract<47:40>(v10633)
  t826 = extract<39:32>(v10633)
  t827 = extract<31:24>(v10633)
  t828 = extract<23:16>(v10633)
  t829 = extract<15:8>(v10633)
  t830 = extract<63:56>(v10682)
  t831 = extract<55:48>(v10682)
  t832 = extract<47:40>(v10682)
  t833 = extract<39:32>(v10682)
  t834 = extract<31:24>(v10682)
  t835 = extract<23:16>(v10682)
  t836 = extract<15:8>(v10682)
  t837 = (v10898 - v10905)
  t838 = (extract<31:0>(v10937) & extract<31:0>(v10845))
  t839 = extract<63:56>(v10940)
  t840 = extract<55:48>(v10940)
  t841 = extract<47:40>(v10940)
  t842 = extract<39:32>(v10940)
  t843 = extract<31:24>(v10939)
  t844 = extract<23:16>(v10939)
  t845 = extract<15:8>(v10939)
  t846 = extract<63:56>(v11103)
  t847 = extract<55:48>(v11103)
  t848 = extract<47:40>(v11103)
  t849 = extract<39:32>(v11103)
  t850 = extract<31:24>(v11103)
  t851 = extract<23:16>(v11103)
  t852 = extract<15:8>(v11103)
  t853 = extract<63:56>(v11122)
  t854 = extract<55:48>(v11122)
  t855 = extract<47:40>(v11122)
  t856 = extract<39:32>(v11122)
  t857 = extract<31:24>(v11122)
  t858 = extract<23:16>(v11122)
  t859 = extract<15:8>(v11122)
  t860 = extract<63:56>(v11135)
  t861 = extract<55:48>(v11135)
  t862 = extract<47:40>(v11135)
  t863 = extract<39:32>(v11135)
  t864 = extract<31:24>(v11135)
  t865 = extract<23:16>(v11135)
  t866 = extract<15:8>(v11135)
  t867 = extract<63:56>(v11161)
  t868 = extract<55:48>(v11161)
  t869 = extract<47:40>(v11161)
  t870 = extract<39:32>(v11161)
  t871 = extract<31:24>(v11161)
  t872 = extract<23:16>(v11161)
  t873 = extract<15:8>(v11161)
  t874 = extract<63:56>(v11187)
  t875 = extract<55:48>(v11187)
  t876 = extract<47:40>(v11187)
  t877 = extract<39:32>(v11187)
  t878 = extract<31:24>(v11187)
  t879 = extract<23:16>(v11187)
  t880 = extract<15:8>(v11187)
  t881 = extract<63:56>(v11200)
  t882 = extract<55:48>(v11200)
  t883 = extract<47:40>(v11200)
  t884 = extract<39:32>(v11200)
  t885 = extract<31:24>(v11200)
  t886 = extract<23:16>(v11200)
  t887 = extract<15:8>(v11200)
  t888 = extract<63:56>(v11213)
  t889 = extract<55:48>(v11213)
  t890 = extract<47:40>(v11213)
  t891 = extract<39:32>(v11213)
  t892 = extract<31:24>(v11213)
  t893 = extract<23:16>(v11213)
  t894 = extract<15:8>(v11213)
  t895 = extract<63:56>(v11226)
  t896 = extract<55:48>(v11226)
  t897 = extract<47:40>(v11226)
  t898 = extract<39:32>(v11226)
  t899 = extract<31:24>(v11226)
  t900 = extract<23:16>(v11226)
  t901 = extract<15:8>(v11226)
  t902 = extract<63:56>(v11252)
  t903 = extract<55:48>(v11252)
  t904 = extract<47:40>(v11252)
  t905 = extract<39:32>(v11252)
  t906 = extract<31:24>(v11252)
  t907 = extract<23:16>(v11252)
  t908 = extract<15:8>(v11252)
  t909 = extract<63:56>(v11265)
  t910 = extract<55:48>(v11265)
  t911 = extract<47:40>(v11265)
  t912 = extract<39:32>(v11265)
  t913 = extract<31:24>(v11265)
  t914 = extract<23:16>(v11265)
  t915 = extract<15:8>(v11265)
  t916 = extract<63:56>(v11291)
  t917 = extract<55:48>(v11291)
  t918 = extract<47:40>(v11291)
  t919 = extract<39:32>(v11291)
  t920 = extract<31:24>(v11291)
  t921 = extract<23:16>(v11291)
  t922 = extract<15:8>(v11291)
  t923 = extract<31:0>(v12419)
  t924 = (v12423 << 0x5)
  t925 = extract<63:56>(v12429)
  t926 = extract<55:48>(v12429)
  t927 = extract<47:40>(v12429)
  t928 = extract<39:32>(v12429)
  t929 = extract<31:24>(v12428)
  t930 = extract<23:16>(v12428)
  t931 = extract<15:8>(v12428)
  t932 = (v12428 & 0x3ffffe0)
  t933 = extract<31:0>((v12429 + v12457))
  t934 = (v12459 & 0x3ffffff)
  t935 = (v12470 + 0x9)
  t936 = (v12473 & 0x3ffffff)
  t937 = extract<63:56>(v12426)
  t938 = extract<55:48>(v12426)
  t939 = extract<47:40>(v12426)
  t940 = extract<39:32>(v12426)
  t941 = extract<31:24>(v12426)
  t942 = extract<23:16>(v12426)
  t943 = extract<15:8>(v12426)
  t944 = extract<31:0>(v12514)
  t945 = (v12521 & 0x3ffffff)
  t946 = extract<31:24>(v12462)
  t947 = extract<23:16>(v12462)
  t948 = extract<15:8>(v12462)
  t949 = (v12449 - v12462)
  t950 = (extract<31:0>(v12492) + extract<31:0>(v12554))
  t951 = extract<63:56>(v12514)
  t952 = extract<55:48>(v12514)
  t953 = extract<47:40>(v12514)
  t954 = extract<39:32>(v12514)
  t955 = extract<31:24>(v12514)
  t956 = extract<23:16>(v12514)
  t957 = extract<15:8>(v12514)
  t958 = extract<31:0>((v12557 + v12514))
  t959 = extract<63:56>(v12577)
  t960 = extract<55:48>(v12577)
  t961 = extract<47:40>(v12577)
  t962 = extract<39:32>(v12577)
  t963 = extract<31:24>((v12557 + v12514))
  t964 = extract<23:16>((v12557 + v12514))
  t965 = extract<15:8>((v12557 + v12514))
  t966 = (v12576 & 0x3ffffff)
  t967 = (v12482 - v12462)
  t968 = extract<63:56>(v12557)
  t969 = extract<55:48>(v12557)
  t970 = extract<47:40>(v12557)
  t971 = extract<39:32>(v12557)
  t972 = extract<31:24>(v12556)
  t973 = extract<23:16>(v12556)
  t974 = extract<15:8>(v12556)
  t975 = ((v12556 + extract<31:0>(v12514)) + zext<?>(v12602))
  t976 = (extract<31:0>(v12655) + extract<31:0>(v12648))
  t977 = extract<63:56>(v12663)
  t978 = extract<55:48>(v12663)
  t979 = extract<47:40>(v12663)
  t980 = extract<39:32>(v12663)
  t981 = extract<31:24>(v12662)
  t982 = extract<23:16>(v12662)
  t983 = extract<15:8>(v12662)
  t984 = (v12621 & 0x3ffffff)
  t985 = extract<31:24>(v12590)
  t986 = extract<23:16>(v12590)
  t987 = extract<15:8>(v12590)
  t988 = extract<7:0>(v12590)
  t989 = (v12524 - v12590)
  t990 = (v12556 & 0x3ffffff)
  t991 = (extract<31:0>(v12728) & extract<31:0>(v12554))
  t992 = (v12730 | extract<31:0>(v12712))
  t993 = extract<31:24>(v12738)
  t994 = extract<23:16>(v12738)
  t995 = extract<15:8>(v12738)
  t996 = (v12682 - v12590)
  t997 = ((extract<15:0>(v12738) + extract<15:0>(v12662)) + zext<?>(v12755))
  t998 = zext<?>(v12771)
  t999 = extract<31:0>(v12913)
  t1000 = extract<31:0>((0x3 + v12926))
  t1001 = extract<31:0>(v12957)
  t1002 = (extract<7:0>((0x3 + v12926)) - 0x3)
  t1003 = ((((extract<7:0>((0x3 + v12926)) - 0x1) + 0x5) & 0x7) - extract<7:0>((0x3 + v12926)))
  t1004 = (v16534 - v16528)
  t1005 = extract<31:0>(v16521)
  t1006 = ((v16549 + 0xffffffff) + zext<?>(v16543))
  t1007 = extract<63:56>(v16568)
  t1008 = extract<55:48>(v16568)
  t1009 = extract<47:40>(v16568)
  t1010 = extract<39:32>(v16568)
  t1011 = extract<31:24>(v16568)
  t1012 = extract<23:16>(v16568)
  t1013 = extract<15:8>(v16568)
  t1014 = (v16647 - v16512)
  t1015 = (v16662 + zext<?>(v16656))
  t1016 = ((v16665 + 0xffffffff) + 0x1)
  t1017 = (v16707 - v16647)
  t1018 = (v16682 + zext<?>(v16716))
  t1019 = (v16724 >> 0x1a)
  t1020 = (v16733 & 0x1)
  t1021 = extract<63:56>(v16751)
  t1022 = extract<55:48>(v16751)
  t1023 = extract<47:40>(v16751)
  t1024 = extract<39:32>(v16751)
  t1025 = extract<31:24>(v16751)
  t1026 = extract<23:16>(v16751)
  t1027 = extract<15:8>(v16751)
  t1028 = extract<63:56>(v16785)
  t1029 = extract<55:48>(v16785)
  t1030 = extract<47:40>(v16785)
  t1031 = extract<39:32>(v16785)
  t1032 = extract<31:24>(v16785)
  t1033 = extract<23:16>(v16785)
  t1034 = extract<15:8>(v16785)
  t1035 = -(v16785)
  t1036 = (v16778 - 0x1)
  t1037 = (0xffffffff + zext<?>(v16833))
  t1038 = (v16839 - extract<31:0>(v16521))
  t1039 = extract<63:56>(v16849)
  t1040 = extract<55:48>(v16849)
  t1041 = extract<47:40>(v16849)
  t1042 = extract<39:32>(v16849)
  t1043 = extract<31:24>(v16848)
  t1044 = extract<23:16>(v16848)
  t1045 = extract<15:8>(v16848)
  t1046 = extract<31:0>((v16849 + v16818))
  t1047 = extract<63:56>(v16869)
  t1048 = extract<55:48>(v16869)
  t1049 = extract<47:40>(v16869)
  t1050 = extract<39:32>(v16869)
  t1051 = extract<31:24>((v16849 + v16818))
  t1052 = extract<23:16>((v16849 + v16818))
  t1053 = extract<15:8>((v16849 + v16818))
  t1054 = (v16868 >> 0x1a)
  t1055 = (v16884 & 0x1)
  t1056 = ((extract<7:0>(v16892) & (((v17192 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16892) & extract<7:0>(v16741)) ^ extract<7:0>(v16741))))) ^ (((v17192 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16892) & extract<7:0>(v16741)) ^ extract<7:0>(v16741)))))
  t1057 = zext<?>(v17219)
  t1058 = extract<63:56>(v17221)
  t1059 = extract<55:48>(v17221)
  t1060 = extract<47:40>(v17221)
  t1061 = extract<39:32>(v17221)
  t1062 = extract<31:24>(v17220)
  t1063 = extract<23:16>(v17220)
  t1064 = extract<15:8>(v17220)
  t1065 = extract<31:0>((v17323 + v17325))
  t1066 = (v17327 + 0xa)
  t1067 = (v17330 & 0x3ffffff)
  t1068 = (v17341 - 0xa)
  t1069 = (v12576 + extract<31:0>(v17364))
  t1070 = (v17368 & 0x3ffffff)
  t1071 = (extract<31:0>(v17407) & extract<31:0>(v17364))
  t1072 = (v17409 + v12662)
  t1073 = (v17419 + v12738)
  t1074 = (v17498 + 0xb)
  t1075 = (v17501 & 0x3ffffff)
  t1076 = (v17527 - v12462)
  t1077 = ((v12556 + extract<31:0>(v12514)) + zext<?>(v17537))
  t1078 = (v17545 & 0x3ffffff)
  t1079 = (v17570 - v12590)
  t1080 = ((extract<15:0>(v12738) + extract<15:0>(v12662)) + zext<?>(v17580))
  t1081 = zext<?>(v17596)
  t1082 = extract<63:56>(v17830)
  t1083 = extract<55:48>(v17830)
  t1084 = extract<47:40>(v17830)
  t1085 = extract<39:32>(v17830)
  t1086 = extract<31:24>(v17830)
  t1087 = extract<23:16>(v17830)
  t1088 = extract<15:8>(v17830)
  t1089 = extract<63:56>(v19091)
  t1090 = extract<55:48>(v19091)
  t1091 = extract<47:40>(v19091)
  t1092 = extract<39:32>(v19091)
  t1093 = extract<31:24>(v19091)
  t1094 = extract<23:16>(v19091)
  t1095 = extract<15:8>(v19091)
  t1096 = extract<63:56>(v19180)
  t1097 = extract<55:48>(v19180)
  t1098 = extract<47:40>(v19180)
  t1099 = extract<39:32>(v19180)
  t1100 = extract<31:24>(v19180)
  t1101 = extract<23:16>(v19180)
  t1102 = extract<15:8>(v19180)
  t1103 = extract<31:0>(v19080)
  t1104 = (v19301 - v19312)
  t1105 = (v19312 - v19336)
  t1106 = (extract<31:0>(v19359) - zext<?>(v19363))
  t1107 = extract<63:56>(v19423)
  t1108 = extract<55:48>(v19423)
  t1109 = extract<47:40>(v19423)
  t1110 = extract<39:32>(v19423)
  t1111 = extract<31:24>(v19423)
  t1112 = extract<23:16>(v19423)
  t1113 = extract<15:8>(v19423)
  t1114 = extract<63:56>(v19478)
  t1115 = extract<55:48>(v19478)
  t1116 = extract<47:40>(v19478)
  t1117 = extract<39:32>(v19478)
  t1118 = extract<31:24>(v19478)
  t1119 = extract<23:16>(v19478)
  t1120 = extract<15:8>(v19478)
  t1121 = (extract<31:0>(v19532) & extract<31:0>(v19543))
  t1122 = (v19565 - v19558)
  t1123 = ((extract<31:0>(v19579) + extract<31:0>(v19572)) + zext<?>(v19588))
  t1124 = (v19565 - v19603)
  t1125 = (v19594 - (v19550 + zext<?>(v19612)))
  t1126 = extract<63:56>(v19655)
  t1127 = extract<55:48>(v19655)
  t1128 = extract<47:40>(v19655)
  t1129 = extract<39:32>(v19655)
  t1130 = extract<31:24>(v19655)
  t1131 = extract<23:16>(v19655)
  t1132 = extract<15:8>(v19655)
  t1133 = (v19684 - 0x27)
  t1134 = ((v16848 + concat(v16825, v16826, v16827, v16828)) + zext<?>(v19693))
  t1135 = extract<63:56>(v19733)
  t1136 = extract<55:48>(v19733)
  t1137 = extract<47:40>(v19733)
  t1138 = extract<39:32>(v19733)
  t1139 = extract<31:24>(v19733)
  t1140 = extract<23:16>(v19733)
  t1141 = extract<15:8>(v19733)
  t1142 = extract<63:56>(v19818)
  t1143 = extract<55:48>(v19818)
  t1144 = extract<47:40>(v19818)
  t1145 = extract<39:32>(v19818)
  t1146 = extract<31:24>(v19818)
  t1147 = extract<23:16>(v19818)
  t1148 = extract<15:8>(v19818)
  t1149 = extract<63:56>(v19940)
  t1150 = extract<55:48>(v19940)
  t1151 = extract<47:40>(v19940)
  t1152 = extract<39:32>(v19940)
  t1153 = extract<31:24>(v19940)
  t1154 = extract<23:16>(v19940)
  t1155 = extract<15:8>(v19940)
  t1156 = extract<63:56>(v20107)
  t1157 = extract<55:48>(v20107)
  t1158 = extract<47:40>(v20107)
  t1159 = extract<39:32>(v20107)
  t1160 = extract<31:24>(v20107)
  t1161 = extract<23:16>(v20107)
  t1162 = extract<15:8>(v20107)
  t1163 = extract<63:56>(v20232)
  t1164 = extract<55:48>(v20232)
  t1165 = extract<47:40>(v20232)
  t1166 = extract<39:32>(v20232)
  t1167 = extract<31:24>(v20232)
  t1168 = extract<23:16>(v20232)
  t1169 = extract<15:8>(v20232)
  t1170 = extract<31:0>((v20508 + v20453))
  t1171 = (extract<7:0>((v20508 + v20453)) & 0x7)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18014ab47: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180dbc146: mov rbp, rsp
    rbp = v2770;

    // 0x180dbc150: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180dbc158: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180dbc1b8: or rcx, rsi
    rcx = v2877;

    // 0x180dbc1bb: mov rdx, rcx
    rdx = v2890;

    // 0x180dbc1c8: mov rsi, rcx
    rsi = v2901;

    // 0x180dbc1cb: mov rbx, rcx
    rbx = v2901;

    // 0x180dbc1e5: imul rcx, rdx
    rcx = v2934;

    // 0x180dbc1e9: mov r10, rdx
    r10 = v2897;

    // 0x180dbc239: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180dbc24c: add rax, r8
    rax = v3035;

    // 0x180dbc264: add rcx, qword ptr [r12 + 0xa0]
    rcx = t1;

    // 0x180dbc273: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180dbc27f: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180dbc28b: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180dbc297: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180dbc2a6: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180dbc2b5: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180dbc2c4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180dbc2d3: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180dbc2df: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180dbc2ee: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180dbc2fd: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180dbc327: mov rcx, rbx
    rcx = v2911;

    // 0x180dbc33a: imul rsi, r10
    rsi = v3283;

    // 0x180dbc36c: add rax, r8
    rax = v3349;

    // 0x180dbc39b: mov rax, rbx
    rax = v3395;

    // 0x180dbc3e7: mov rax, rdx
    rax = v3371;

    // 0x180dbc3ed: mov r14, r11
    r14 = v3260;

    // 0x180dbc3f3: mov rcx, rax
    rcx = v3498;

    // 0x180dbc3f6: mov r15, rax
    r15 = v3498;

    // 0x180dbc403: mov r11, rcx
    r11 = v3532;

    // 0x180dbc41c: mov rax, r14
    rax = v3508;

    // 0x180dbc41f: mov r8, r14
    r8 = v3508;

    // 0x180dbc42c: mov r14, rax
    r14 = v3585;

    // 0x180dbc44c: mov rsi, r14
    rsi = v3594;

    // 0x180dbc45d: or rdx, r11
    rdx = v3678;

    // 0x180dbc469: mov r11, r15
    r11 = v3519;

    // 0x180dbc470: mov r13, r11
    r13 = v3703;

    // 0x180dbc4d3: or rdx, rax
    rdx = v3842;

    // 0x180dbc4e0: mov rsi, rdx
    rsi = v3858;

    // 0x180dbc4e3: xor rsi, rax
    rsi = v3865;

    // 0x180dbc4ea: mov rcx, rsi
    rcx = v3876;

    // 0x180dbc4f1: mov r11, rsi
    r11 = v3876;

    // 0x180dbc50c: mov r14, rdx
    r14 = v3858;

    // 0x180dbc50f: xor r14, rsi
    r14 = v3916;

    // 0x180dbc516: mov rcx, r14
    rcx = v3927;

    // 0x180dbc51d: mov rax, r14
    rax = v3927;

    // 0x180dbc548: mov r14, rdx
    r14 = v3858;

    // 0x180dbc54f: xor r14, r11
    r14 = v3983;

    // 0x180dbc556: mov rcx, r14
    rcx = v4005;

    // 0x180dbc55d: mov r15, r14
    r15 = v4005;

    // 0x180dbc581: or rcx, rsi
    rcx = v3976;

    // 0x180dbc592: xor rdx, rsi
    rdx = v4077;

    // 0x180dbc599: mov rcx, rdx
    rcx = v4086;

    // 0x180dbc5a0: mov r15, rdx
    r15 = v4086;

    // 0x180dbc5cc: mov rsi, rcx
    rsi = v4147;

    // 0x180dbc5df: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3415;

    // 0x180dbc5e3: imul rdx, rsi
    rdx = v4174;

    // 0x180dbc5e7: mov r8, rsi
    r8 = v4154;

    // 0x180dbc5f4: mov r14, qword ptr [rbp - 0x40]
    r14 = v2852;

    // 0x180dbc606: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2794;

    // 0x180dbc620: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2901;

    // 0x180dbc62a: lea rsi, [r10 + rcx]
    rsi = v3436;

    // 0x180dbc653: sub rdx, r11
    rdx = v4275;

    // 0x180dbc663: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x180dbc66a: add r10, rcx
    r10 = v4307;

    // 0x180dbc66d: add r10, r11
    r10 = v4315;

    // 0x180dbc675: add r10, rsi
    r10 = v4323;

    // 0x180dbc686: imul rbx, r8
    rbx = v4228;

    // 0x180dbc68d: imul r9, qword ptr [rbp - 0x58]
    r9 = v4351;

    // 0x180dbc6a7: mov rdi, rsi
    rdi = v4345;

    // 0x180dbc6c8: mov r15, rdx
    r15 = v4446;

    // 0x180dbc6cb: mov rdx, rdi
    rdx = v4400;

    // 0x180dbc6d2: mov rsi, rdx
    rsi = v4457;

    // 0x180dbc6d9: mov rdx, rdi
    rdx = v4400;

    // 0x180dbc6dc: mov r13, rdi
    r13 = v4400;

    // 0x180dbc72d: mov rdx, r13
    rdx = v4479;

    // 0x180dbc73b: mov r11, r13
    r11 = v4479;

    // 0x180dbc7a6: mov r9, r13
    r9 = v4479;

    // 0x180dbc7a9: xor r9, r8
    r9 = v4782;

    // 0x180dbc7b0: mov rcx, r9
    rcx = v4793;

    // 0x180dbc7b7: mov rdi, r9
    rdi = v4793;

    // 0x180dbc7dc: mov rsi, r13
    rsi = v4479;

    // 0x180dbc7df: xor rsi, r8
    rsi = v4851;

    // 0x180dbc7e6: mov rcx, rsi
    rcx = v4862;

    // 0x180dbc7ed: mov rdx, rsi
    rdx = v4862;

    // 0x180dbc7fa: mov rbx, rdx
    rbx = v4891;

    // 0x180dbc807: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3245;

    // 0x180dbc80e: mov r10, rdx
    r10 = v4902;

    // 0x180dbc811: xor r10, rsi
    r10 = t2;

    // 0x180dbc814: imul r10, rsi
    r10 = t3;

    // 0x180dbc818: mov rcx, r10
    rcx = v4913;

    // 0x180dbc81b: shr rcx, 0x3c
    rcx = t4;

    // 0x180dbc81f: mov r9, r10
    r9 = v4913;

    // 0x180dbc822: shr r9, 0x20
    r9 = t5;

    // 0x180dbc826: shr r9, cl
    r9 = t6;

    // 0x180dbc82d: xor r9, r10
    r9 = t7;

    // 0x180dbc830: imul r9, rsi
    r9 = t8;

    // 0x180dbc83e: mov r10, rdx
    r10 = v4902;

    // 0x180dbc841: xor r10, rsi
    r10 = t9;

    // 0x180dbc844: imul r10, rsi
    r10 = t10;

    // 0x180dbc848: mov rcx, r10
    rcx = v4968;

    // 0x180dbc84b: shr rcx, 0x3c
    rcx = t11;

    // 0x180dbc84f: mov r8, r10
    r8 = v4968;

    // 0x180dbc852: shr r8, 0x20
    r8 = t12;

    // 0x180dbc856: shr r8, cl
    r8 = t13;

    // 0x180dbc859: xor r8, r10
    r8 = t14;

    // 0x180dbc85c: imul r8, rsi
    r8 = t15;

    // 0x180dbc860: xor r9, r8
    r9 = t16;

    // 0x180dbc86d: xor r10, r9
    r10 = t17;

    // 0x180dbc87a: mov r9, rdx
    r9 = v4902;

    // 0x180dbc87d: xor r9, rsi
    r9 = t18;

    // 0x180dbc880: imul r9, rsi
    r9 = t19;

    // 0x180dbc884: mov rcx, r9
    rcx = v5035;

    // 0x180dbc887: shr rcx, 0x3c
    rcx = t20;

    // 0x180dbc88b: mov r11, r9
    r11 = v5035;

    // 0x180dbc88e: shr r11, 0x20
    r11 = t21;

    // 0x180dbc892: shr r11, cl
    r11 = t22;

    // 0x180dbc895: xor r11, r9
    r11 = t23;

    // 0x180dbc898: imul r11, rsi
    r11 = t24;

    // 0x180dbc89c: xor r11, r8
    r11 = t25;

    // 0x180dbc8a9: xor rcx, r11
    rcx = t26;

    // 0x180dbc8c5: or rcx, r10
    rcx = t27;

    // 0x180dbc8c8: sete bl
    rbx = t28;

    // 0x180dbc8d5: mov r10, rdx
    r10 = v4902;

    // 0x180dbc8d8: xor r10, rsi
    r10 = t29;

    // 0x180dbc8db: imul r10, rsi
    r10 = t30;

    // 0x180dbc8df: mov rcx, r10
    rcx = v5146;

    // 0x180dbc8e2: shr rcx, 0x3c
    rcx = t31;

    // 0x180dbc8e6: mov r11, r10
    r11 = v5146;

    // 0x180dbc8e9: shr r11, 0x20
    r11 = t32;

    // 0x180dbc8ed: shr r11, cl
    r11 = t33;

    // 0x180dbc8f0: xor r11, r10
    r11 = t34;

    // 0x180dbc8f3: imul r11, rsi
    r11 = t35;

    // 0x180dbc8f7: xor r11, r8
    r11 = t36;

    // 0x180dbc90c: sete cl
    rcx = t37;

    // 0x180dbc90f: and ecx, ebx
    rcx = t38;

    // 0x180dbc911: mov rdx, rcx
    rdx = v5208;

    // 0x180dbc925: mov r8, r13
    r8 = v4479;

    // 0x180dbc928: xor r8, rsi
    r8 = v5228;

    // 0x180dbc92f: mov rcx, r8
    rcx = v5239;

    // 0x180dbc936: mov r10, r8
    r10 = v5239;

    // 0x180dbc961: mov r10, r13
    r10 = v4479;

    // 0x180dbc968: xor r10, r8
    r10 = v5295;

    // 0x180dbc96f: mov rcx, r10
    rcx = v5317;

    // 0x180dbc976: mov r11, r10
    r11 = v5317;

    // 0x180dbc999: or rcx, rsi
    rcx = v5288;

    // 0x180dbc9a9: mov r8, r13
    r8 = v4479;

    // 0x180dbc9ac: xor r8, rsi
    r8 = v5389;

    // 0x180dbc9b3: mov rcx, r8
    rcx = v5400;

    // 0x180dbc9ba: mov r10, r8
    r10 = v5400;

    // 0x180dbc9ec: or rcx, rdx
    rcx = t39;

    // 0x180dbc9f6: imul r9, rcx
    r9 = t40;

    // 0x180dbc9fd: mov r10, r14
    r10 = v4201;

    // 0x180dbca11: sub r13, r9
    r13 = t41;

    // 0x180dbca22: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3858;

    // 0x180dbca26: xor rdi, rsi
    rdi = v5537;

    // 0x180dbca2d: mov rcx, rdi
    rcx = v5548;

    // 0x180dbca34: mov r8, rdi
    r8 = v5548;

    // 0x180dbca3b: shr r8, cl
    r8 = v5563;

    // 0x180dbca3e: add r13, r9
    r13 = v5497;

    // 0x180dbca52: mov rcx, r8
    rcx = v5596;

    // 0x180dbca55: sub rcx, r13
    rcx = t42;

    // 0x180dbca62: add r8, rcx
    r8 = t43;

    // 0x180dbca6f: mov rax, qword ptr [rbp - 0x130]
    rax = v3232;

    // 0x180dbca76: mov r9, rax
    r9 = v5636;

    // 0x180dbca79: xor r9, rsi
    r9 = v5634;

    // 0x180dbca80: mov rcx, r9
    rcx = v5647;

    // 0x180dbca87: mov rdi, r9
    rdi = v5647;

    // 0x180dbca8e: shr rdi, cl
    rdi = v5662;

    // 0x180dbca91: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4154;

    // 0x180dbcab3: mov r10, rax
    r10 = v5636;

    // 0x180dbcab6: mov r15, rax
    r15 = v5636;

    // 0x180dbcab9: xor r10, rsi
    r10 = v5707;

    // 0x180dbcac0: mov rcx, r10
    rcx = v5720;

    // 0x180dbcac7: mov r9, r10
    r9 = v5720;

    // 0x180dbcaf2: mov rdi, rax
    rdi = v5636;

    // 0x180dbcaf5: xor rdi, rsi
    rdi = v5776;

    // 0x180dbcafc: mov rcx, rdi
    rcx = v5787;

    // 0x180dbcb03: mov r11, rdi
    r11 = v5787;

    // 0x180dbcb24: mov rdi, r12
    rdi = v4209;

    // 0x180dbcb38: mov r11, qword ptr [rbp - 0x50]
    r11 = v2822;

    // 0x180dbcb3f: lea r14, [r8 + r13]
    r14 = v5577;

    // 0x180dbcb43: mov rdx, r8
    rdx = v5858;

    // 0x180dbcb57: sub r8, r14
    r8 = t44;

    // 0x180dbcb5a: neg r14
    r14 = t45;

    // 0x180dbcb7d: mov rax, r15
    rax = v5711;

    // 0x180dbcb80: mov r11, r15
    r11 = v5711;

    // 0x180dbcb83: xor r11, r10
    r11 = v5939;

    // 0x180dbcb8a: mov rcx, r11
    rcx = v5952;

    // 0x180dbcb91: mov r15, r11
    r15 = v5952;

    // 0x180dbcbc3: mov r15, r10
    r15 = v6015;

    // 0x180dbcbd4: mov r10, rax
    r10 = v5941;

    // 0x180dbcbd7: xor r10, rsi
    r10 = v6035;

    // 0x180dbcbde: mov rcx, r10
    rcx = v6046;

    // 0x180dbcbe5: mov r11, r10
    r11 = v6046;

    // 0x180dbcbf9: sub r11, r13
    r11 = t46;

    // 0x180dbcbfc: sub r11, rdx
    r11 = v6093;

    // 0x180dbcbff: sub r11, r8
    r11 = v6101;

    // 0x180dbcc0c: add r10, r11
    r10 = t47;

    // 0x180dbcc17: sub r14, r9
    r14 = v5898;

    // 0x180dbcc24: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3206;

    // 0x180dbcc28: mov r12, rbx
    r12 = v6143;

    // 0x180dbcc2b: xor r12, rsi
    r12 = t48;

    // 0x180dbcc2e: imul r12, rsi
    r12 = t49;

    // 0x180dbcc32: mov rcx, r12
    rcx = v6154;

    // 0x180dbcc35: shr rcx, 0x3c
    rcx = t50;

    // 0x180dbcc39: mov r15, r12
    r15 = v6154;

    // 0x180dbcc3c: shr r15, 0x20
    r15 = t51;

    // 0x180dbcc40: shr r15, cl
    r15 = t52;

    // 0x180dbcc4d: add r11, r14
    r11 = t53;

    // 0x180dbcc50: xor r15, r12
    r15 = t54;

    // 0x180dbcc53: imul r15, rsi
    r15 = t55;

    // 0x180dbcc61: mov r12, rbx
    r12 = v6143;

    // 0x180dbcc64: xor r12, rsi
    r12 = t56;

    // 0x180dbcc67: imul r12, rsi
    r12 = t57;

    // 0x180dbcc6b: mov rcx, r12
    rcx = v6215;

    // 0x180dbcc6e: shr rcx, 0x3c
    rcx = t58;

    // 0x180dbcc72: mov r14, r12
    r14 = v6215;

    // 0x180dbcc75: shr r14, 0x20
    r14 = t59;

    // 0x180dbcc79: shr r14, cl
    r14 = t60;

    // 0x180dbcc7c: xor r14, r12
    r14 = t61;

    // 0x180dbcc7f: imul r14, rsi
    r14 = t62;

    // 0x180dbcc83: xor r15, r14
    r15 = t63;

    // 0x180dbcc90: xor r12, r15
    r12 = t64;

    // 0x180dbcc9d: mov rax, rbx
    rax = v6143;

    // 0x180dbcca0: xor rax, rsi
    rax = t65;

    // 0x180dbcca3: imul rax, rsi
    rax = t66;

    // 0x180dbcca7: mov rcx, rax
    rcx = v6282;

    // 0x180dbccaa: shr rcx, 0x3c
    rcx = t67;

    // 0x180dbccae: mov r15, rax
    r15 = v6282;

    // 0x180dbccb1: shr r15, 0x20
    r15 = t68;

    // 0x180dbccb5: shr r15, cl
    r15 = t69;

    // 0x180dbccb8: xor r15, rax
    r15 = t70;

    // 0x180dbccbb: imul r15, rsi
    r15 = t71;

    // 0x180dbccbf: xor r15, r14
    r15 = t72;

    // 0x180dbcccc: xor rax, r15
    rax = t73;

    // 0x180dbccd1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2990;

    // 0x180dbcce6: or rax, r12
    rax = t74;

    // 0x180dbcce9: sete r15b
    r15 = t75;

    // 0x180dbcced: and r15b, sil
    r15 = t76;

    // 0x180dbccfa: mov rsi, rbx
    rsi = v6143;

    // 0x180dbccfd: xor rsi, rax
    rsi = t77;

    // 0x180dbcd00: imul rsi, rax
    rsi = t78;

    // 0x180dbcd04: mov rcx, rsi
    rcx = v6393;

    // 0x180dbcd07: shr rcx, 0x3c
    rcx = t79;

    // 0x180dbcd0b: mov r12, rsi
    r12 = v6393;

    // 0x180dbcd0e: shr r12, 0x20
    r12 = t80;

    // 0x180dbcd12: shr r12, cl
    r12 = t81;

    // 0x180dbcd15: xor r12, rsi
    r12 = t82;

    // 0x180dbcd18: imul r12, rax
    r12 = t83;

    // 0x180dbcd1c: xor r12, r14
    r12 = t84;

    // 0x180dbcd2e: sete dl
    rdx = t85;

    // 0x180dbcd3b: mov rsi, rbx
    rsi = v6143;

    // 0x180dbcd3e: xor rsi, rax
    rsi = t86;

    // 0x180dbcd41: imul rsi, rax
    rsi = t87;

    // 0x180dbcd45: mov rcx, rsi
    rcx = v6470;

    // 0x180dbcd48: shr rcx, 0x3c
    rcx = t88;

    // 0x180dbcd4c: mov r12, rsi
    r12 = v6470;

    // 0x180dbcd4f: shr r12, 0x20
    r12 = t89;

    // 0x180dbcd53: shr r12, cl
    r12 = t90;

    // 0x180dbcd5c: xor r12, rsi
    r12 = t91;

    // 0x180dbcd5f: imul r12, rax
    r12 = t92;

    // 0x180dbcd63: xor r12, r14
    r12 = t93;

    // 0x180dbcd6d: mov rax, r12
    rax = v6519;

    // 0x180dbcd70: sub rax, r13
    rax = t94;

    // 0x180dbcd73: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5858;

    // 0x180dbcd7a: sub rax, rsi
    rax = v6539;

    // 0x180dbcd7d: sub rax, r8
    rax = v6549;

    // 0x180dbcd80: sub rax, r10
    rax = v6557;

    // 0x180dbcd83: sub rax, r11
    rax = v6565;

    // 0x180dbcd90: add rcx, rax
    rcx = t95;

    // 0x180dbcd93: add r13, qword ptr [rbp - 0x148]
    r13 = t96;

    // 0x180dbcd9a: add r13, rsi
    r13 = v6591;

    // 0x180dbcd9d: add r13, r9
    r13 = v6599;

    // 0x180dbcda0: add r13, r11
    r13 = v6607;

    // 0x180dbcda7: mov rbx, rdx
    rbx = v6501;

    // 0x180dbcdb4: add r13, rax
    r13 = t97;

    // 0x180dbcdb7: add r13, rcx
    r13 = v6631;

    // 0x180dbcdcb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3115;

    // 0x180dbcdd2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x180dbcdd6: sub rcx, rdx
    rcx = t98;

    // 0x180dbcdd9: sub rcx, rax
    rcx = t99;

    // 0x180dbcde6: add rdi, rcx
    rdi = t100;

    // 0x180dbce0b: or rax, rbx
    rax = v6728;

    // 0x180dbce12: imul rdi, rax
    rdi = v6689;

    // 0x180dbce16: add rdx, rdi
    rdx = t101;

    // 0x180dbce23: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3141;

    // 0x180dbce2a: mov r13, qword ptr [rbp - 0x10]
    r13 = v4479;

    // 0x180dbce2e: sub r8, r13
    r8 = v6783;

    // 0x180dbce31: mov r9, qword ptr [rbp - 0x58]
    r9 = v5505;

    // 0x180dbce35: or r9, qword ptr [rbp - 0x40]
    r9 = v5906;

    // 0x180dbce39: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5678;

    // 0x180dbce40: or rdi, qword ptr [rbp - 0x50]
    rdi = v6015;

    // 0x180dbce44: or r9, rdi
    r9 = v6806;

    // 0x180dbce47: mov r10, r9
    r10 = v6813;

    // 0x180dbce4e: mov r14, qword ptr [rbp - 0x68]
    r14 = v3508;

    // 0x180dbce52: mov rax, r14
    rax = v6826;

    // 0x180dbce65: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3498;

    // 0x180dbce69: mov r11, rdx
    r11 = v6847;

    // 0x180dbce6c: sub r11, r14
    r11 = v6849;

    // 0x180dbce8e: sub r11, r13
    r11 = v6873;

    // 0x180dbce91: add r11, rdx
    r11 = v6920;

    // 0x180dbce94: sub r11, r10
    r11 = v6935;

    // 0x180dbce97: mov rdx, r8
    rdx = v6787;

    // 0x180dbce9a: sub rdx, r10
    rdx = v6951;

    // 0x180dbcea1: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6349;

    // 0x180dbceac: add rax, r11
    rax = v6965;

    // 0x180dbceaf: sub rdx, r11
    rdx = v6953;

    // 0x180dbceb6: add rdx, rax
    rdx = v6969;

    // 0x180dbcec0: mov r14, qword ptr [rbp - 0x60]
    r14 = v3206;

    // 0x180dbcec4: mov eax, r14d
    rax = t102;

    // 0x180dbcecd: and eax, r8d
    rax = t103;

    // 0x180dbced0: mov edx, r14d
    rdx = t104;

    // 0x180dbced3: and edx, 0x16be392
    rdx = t105;

    // 0x180dbced9: add edx, edx
    rdx = t106;

    // 0x180dbcedb: lea r12d, [r14 + 0x216be392]
    r12 = t107;

    // 0x180dbcee2: and r12d, r8d
    r12 = t108;

    // 0x180dbcee5: neg edx
    rdx = t109;

    // 0x180dbcee7: lea r10d, [r14 + rdx]
    r10 = t110;

    // 0x180dbceeb: add r10d, 0x216be392
    r10 = t111;

    // 0x180dbcef2: and r10d, r8d
    r10 = t112;

    // 0x180dbcef5: mov r11, r14
    r11 = v7008;

    // 0x180dbcef8: shr r11, 0x1e
    r11 = t113;

    // 0x180dbcefc: mov edx, r11d
    rdx = t114;

    // 0x180dbceff: and edx, r8d
    rdx = t115;

    // 0x180dbcf07: mov r15, r14
    r15 = v7008;

    // 0x180dbcf0a: mov r8, r14
    r8 = v7008;

    // 0x180dbcf0d: shr r15, 0x1d
    r15 = t116;

    // 0x180dbcf11: and r15d, 0x34fbcbff
    r15 = t117;

    // 0x180dbcf1e: seta r14b
    r14 = t118;

    // 0x180dbcf25: adc r11d, 0x1a7de5ff
    r11 = t119;

    // 0x180dbcf2c: mov eax, r11d
    rax = t119;

    // 0x180dbcf2f: sub eax, r15d
    rax = t120;

    // 0x180dbcf32: sub eax, r14d
    rax = t121;

    // 0x180dbcf35: mov r12d, eax
    r12 = t121;

    // 0x180dbcf38: shl rax, 0x1e
    rax = t122;

    // 0x180dbcf3c: or r10, rax
    r10 = t123;

    // 0x180dbcf3f: and r12d, esi
    r12 = t124;

    // 0x180dbcf42: mov rax, r8
    rax = v7107;

    // 0x180dbcf45: shr rax, 0x3c
    rax = t125;

    // 0x180dbcf49: and r11d, esi
    r11 = t126;

    // 0x180dbcf4f: adc al, 0
    rax = t127;

    // 0x180dbcf51: add r15d, r14d
    r15 = t128;

    // 0x180dbcf54: neg r15d
    r15 = t129;

    // 0x180dbcf5e: sete dl
    rdx = t130;

    // 0x180dbcf61: and r14b, dl
    r14 = t131;

    // 0x180dbcf67: seta dl
    rdx = t132;

    // 0x180dbcf6a: or dl, r14b
    rdx = t133;

    // 0x180dbcf6d: sub al, dl
    rax = t134;

    // 0x180dbcf6f: movzx eax, al
    rax = t135;

    // 0x180dbcf72: shl rax, 0x3c
    rax = t136;

    // 0x180dbcf80: and r10, r11
    r10 = t137;

    // 0x180dbcf83: or r10, rax
    r10 = t138;

    // 0x180dbcf86: or r9, qword ptr [rbp - 0xc8]
    r9 = v5208;

    // 0x180dbcf8d: or r9, qword ptr [rbp - 0xd8]
    r9 = t139;

    // 0x180dbcf94: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3154;

    // 0x180dbcf9b: sub r8, r10
    r8 = t140;

    // 0x180dbcf9e: imul r9, r8
    r9 = t141;

    // 0x180dbcfa2: mov r11, qword ptr [rbp - 0x68]
    r11 = v3508;

    // 0x180dbcfa6: mov rax, r11
    rax = v7349;

    // 0x180dbcfa9: sub rax, r10
    rax = t142;

    // 0x180dbcfac: lea rdx, [r9 + r10]
    rdx = t143;

    // 0x180dbcfb0: sub rax, r9
    rax = t144;

    // 0x180dbcfb3: sub r8, r9
    r8 = t145;

    // 0x180dbcfba: add rdx, rax
    rdx = v7361;

    // 0x180dbcfbd: sub r8, rax
    r8 = v7371;

    // 0x180dbcfc4: add r8, rdx
    r8 = v7383;

    // 0x180dbcfe7: add rdx, qword ptr [rbp - 0x98]
    rdx = t146;

    // 0x180dbcfee: or rcx, qword ptr [rbp - 0xa0]
    rcx = v2877;

    // 0x180dbcff5: or rcx, qword ptr [rbp - 0x40]
    rcx = v7438;

    // 0x180dbcff9: or rcx, rdi
    rcx = v7445;

    // 0x180dbd009: mov rax, r13
    rax = v6963;

    // 0x180dbd00c: or rax, rbx
    rax = v6627;

    // 0x180dbd01d: mov rdi, rcx
    rdi = v7452;

    // 0x180dbd020: or rdi, rax
    rdi = v7500;

    // 0x180dbd023: imul rdx, rdi
    rdx = v7430;

    // 0x180dbd027: add rsi, rdx
    rsi = t147;

    // 0x180dbd031: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3167;

    // 0x180dbd038: sub rsi, r11
    rsi = v7532;

    // 0x180dbd03b: imul rcx, rsi
    rcx = v7534;

    // 0x180dbd049: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2794;

    // 0x180dbd053: sub rax, r11
    rax = v7550;

    // 0x180dbd056: sub rax, rcx
    rax = t148;

    // 0x180dbd063: add rdx, rax
    rdx = t149;

    // 0x180dbd066: sub rsi, rcx
    rsi = t150;

    // 0x180dbd069: lea rax, [rcx + r11]
    rax = v7542;

    // 0x180dbd071: add rax, rdx
    rax = v7591;

    // 0x180dbd074: sub rsi, rdx
    rsi = v7583;

    // 0x180dbd07b: add rsi, rax
    rsi = v7597;

    // 0x180dbd08f: mov r13, qword ptr [rbp - 0x10]
    r13 = v4479;

    // 0x180dbd096: add rcx, rcx
    rcx = v7640;

    // 0x180dbd0a3: add rax, r13
    rax = v7655;

    // 0x180dbd0a6: mov rdx, rax
    rdx = v7657;

    // 0x180dbd0a9: sub rax, rcx
    rax = v7657;

    // 0x180dbd0ac: mov rcx, r13
    rcx = v7638;

    // 0x180dbd0bf: mov r8, r13
    r8 = v7638;

    // 0x180dbd0c6: mov r9, r13
    r9 = v7638;

    // 0x180dbd0f2: mov rax, qword ptr [rbp - 0x108]
    rax = v3180;

    // 0x180dbd0f9: sub rax, r8
    rax = t151;

    // 0x180dbd0fc: mov r11, qword ptr [rbp - 0x28]
    r11 = v6735;

    // 0x180dbd100: imul rax, r11
    rax = v7781;

    // 0x180dbd104: add rax, r8
    rax = t152;

    // 0x180dbd134: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4481;

    // 0x180dbd151: mov r9, qword ptr [rbp - 0x80]
    r9 = v4457;

    // 0x180dbd161: mov r15, r9
    r15 = v7920;

    // 0x180dbd180: mov r12, qword ptr [rbp - 0x78]
    r12 = v4626;

    // 0x180dbd1f0: add rdx, qword ptr [rbp - 0xa8]
    rdx = t153;

    // 0x180dbd1f7: imul rdx, rdi
    rdx = v8128;

    // 0x180dbd1fb: add rdx, rcx
    rdx = t154;

    // 0x180dbd205: mov rax, qword ptr [rbp - 0x60]
    rax = v3206;

    // 0x180dbd209: sub rax, r13
    rax = v8159;

    // 0x180dbd20c: imul rax, r11
    rax = v8161;

    // 0x180dbd210: add rax, r13
    rax = v8169;

    // 0x180dbd220: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3858;

    // 0x180dbd224: mov rsi, rdx
    rsi = v8209;

    // 0x180dbd234: mov rdi, rdx
    rdi = v8209;

    // 0x180dbd237: mov r9, rdx
    r9 = v8209;

    // 0x180dbd23a: xor rdi, rax
    rdi = v8220;

    // 0x180dbd241: mov rcx, rdi
    rcx = v8233;

    // 0x180dbd248: mov rdx, rdi
    rdx = v8233;

    // 0x180dbd26a: xor r9, rsi
    r9 = v8268;

    // 0x180dbd271: mov rcx, r9
    rcx = v8277;

    // 0x180dbd278: mov r8, r9
    r8 = v8277;

    // 0x180dbd2b2: mov r13, qword ptr [rbp - 0x68]
    r13 = v3508;

    // 0x180dbd31b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3594;

    // 0x180dbd321: sub r14, qword ptr [rbp - 0x140]
    r14 = t155;

    // 0x180dbd33d: mov rax, qword ptr [rbp - 0x30]
    rax = v3498;

    // 0x180dbd37e: mov r9, rcx
    r9 = v8507;

    // 0x180dbd407: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8556;

    // 0x180dbd412: mov rax, qword ptr [rbp - 0x190]
    rax = v3532;

    // 0x180dbd41c: mov r8, qword ptr [rbp - 0x80]
    r8 = v8604;

    // 0x180dbd426: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8683;

    // 0x180dbd42d: mov r11, qword ptr [rbp - 0x28]
    r11 = v8725;

    // 0x180dbd466: or rdi, rax
    rdi = v8986;

    // 0x180dbd46d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8628;

    // 0x180dbd4be: mov rax, qword ptr [rbp - 0x70]
    rax = v8507;

    // 0x180dbd4d4: mov rax, qword ptr [rbp - 0x110]
    rax = v3723;

    // 0x180dbd4f6: mov r12, qword ptr [rbp - 0x150]
    r12 = v8346;

    // 0x180dbd51b: mov rsi, rdi
    rsi = v9011;

    // 0x180dbd552: mov r8, qword ptr [rbp - 0x180]
    r8 = v4379;

    // 0x180dbd559: mov r13, qword ptr [rbp - 0x168]
    r13 = v4822;

    // 0x180dbd564: mov r10, qword ptr [rbp - 0x28]
    r10 = v8725;

    // 0x180dbd57e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8683;

    // 0x180dbd5c0: mov r9, r12
    r9 = v9208;

    // 0x180dbd5e0: mov r9, qword ptr [rbp - 0x128]
    r9 = v2673;

    // 0x180dbd5e7: mov r8, qword ptr [rbp - 0x48]
    r8 = v6639;

    // 0x180dbd5ee: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6757;

    // 0x180dbd5f9: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6989;

    // 0x180dbd604: mov r8, qword ptr [rbp - 0xf8]
    r8 = v7403;

    // 0x180dbd612: mov r8, qword ptr [rbp - 0xc8]
    r8 = v7513;

    // 0x180dbd620: mov r8, qword ptr [rbp - 0x100]
    r8 = v7617;

    // 0x180dbd62e: mov r8, qword ptr [rbp - 0x108]
    r8 = v7795;

    // 0x180dbd63c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8140;

    // 0x180dbd64a: mov r8, qword ptr [rbp - 0x60]
    r8 = v8173;

    // 0x180dbd669: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8993;

    // 0x180dbd67a: or rdx, rax
    rdx = v9734;

    // 0x180dbd68b: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3219;

    // 0x180dbd692: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8522;

    // 0x180dbd699: lea rax, [rdx + rsi]
    rax = v9754;

    // 0x180dbd69d: sub rcx, rax
    rcx = t156;

    // 0x180dbd6a0: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5678;

    // 0x180dbd6ab: add rax, rcx
    rax = v9758;

    // 0x180dbd6ae: add rcx, rdx
    rcx = v9756;

    // 0x180dbd6bb: imul rdx, rsi
    rdx = t157;

    // 0x180dbd6c9: mov r13, qword ptr [rbp - 0x170]
    r13 = v5479;

    // 0x180dbd6d0: imul rdi, r13
    rdi = t158;

    // 0x180dbd6de: add rsi, rdi
    rsi = t159;

    // 0x180dbd6e1: mov r14, qword ptr [rbp - 0x58]
    r14 = v5505;

    // 0x180dbd6e9: sub rdi, rsi
    rdi = v9800;

    // 0x180dbd6f6: lea rbx, [rdi + r8]
    rbx = t160;

    // 0x180dbd6fa: add rbx, 0xff08
    rbx = t161;

    // 0x180dbd705: sub rdi, rbx
    rdi = v9820;

    // 0x180dbd712: add r9, rdi
    r9 = t162;

    // 0x180dbd715: mov r8, qword ptr [rbp - 0x40]
    r8 = v5906;

    // 0x180dbd71d: sub rdi, r9
    rdi = v9844;

    // 0x180dbd72a: add r10, rdi
    r10 = t163;

    // 0x180dbd72d: mov r11, qword ptr [rbp - 0x50]
    r11 = v6015;

    // 0x180dbd735: or r11, r8
    r11 = v9862;

    // 0x180dbd738: sub rdx, rcx
    rdx = v9792;

    // 0x180dbd742: add rax, rcx
    rax = v9774;

    // 0x180dbd745: sub rdx, rcx
    rdx = v9899;

    // 0x180dbd748: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7471;

    // 0x180dbd753: add rdx, rax
    rdx = v9919;

    // 0x180dbd756: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x180dbd776: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3232;

    // 0x180dbd77d: sub rax, rdx
    rax = v9964;

    // 0x180dbd79f: sub rax, rcx
    rax = v9997;

    // 0x180dbd7a6: add rax, rcx
    rax = v9991;

    // 0x180dbd7b7: add rdx, rax
    rdx = v10013;

    // 0x180dbd7ba: sub rcx, rax
    rcx = v10023;

    // 0x180dbd7c4: add rdx, rax
    rdx = v10051;

    // 0x180dbd7c7: sub rcx, rax
    rcx = v10035;

    // 0x180dbd7ce: add rcx, rdx
    rcx = v10055;

    // 0x180dbd7e3: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3245;

    // 0x180dbd7ea: sub rax, rdx
    rax = t164;

    // 0x180dbd7fb: imul rcx, rdx
    rcx = t165;

    // 0x180dbd7ff: sub rcx, rax
    rcx = v10112;

    // 0x180dbd806: add rcx, rax
    rcx = v10106;

    // 0x180dbd813: imul rax, rdx
    rax = t166;

    // 0x180dbd817: add rdx, rcx
    rdx = v10096;

    // 0x180dbd81a: sub rax, rcx
    rax = v10138;

    // 0x180dbd824: add rdx, rcx
    rdx = v10142;

    // 0x180dbd827: sub rax, rcx
    rax = v10150;

    // 0x180dbd82e: add rax, rdx
    rax = v10170;

    // 0x180dbd843: mov rcx, qword ptr [rbp - 0x188]
    rcx = v5091;

    // 0x180dbd851: add rax, rcx
    rax = v10211;

    // 0x180dbd854: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5596;

    // 0x180dbd87c: sub r11, rcx
    r11 = v10259;

    // 0x180dbd884: mov rdx, qword ptr [rbp - 0x160]
    rdx = v6519;

    // 0x180dbd88b: sub rdx, rax
    rdx = t167;

    // 0x180dbd88e: sub rdx, rcx
    rdx = v10281;

    // 0x180dbd891: sub rdx, r11
    rdx = v10289;

    // 0x180dbd894: mov r14, rdx
    r14 = v10297;

    // 0x180dbd8a1: add rdx, r14
    rdx = t168;

    // 0x180dbd8ab: add rax, rcx
    rax = v10317;

    // 0x180dbd8ae: add rax, r11
    rax = v10325;

    // 0x180dbd8be: mov r11, qword ptr [rbp - 0x158]
    r11 = v6627;

    // 0x180dbd8c9: add rcx, rdx
    rcx = v10343;

    // 0x180dbd8de: imul rax, r13
    rax = t169;

    // 0x180dbd8e2: add rax, qword ptr [rbp - 0x1a0]
    rax = t170;

    // 0x180dbd8e9: sub rdi, r10
    rdi = v9868;

    // 0x180dbd8f6: add rcx, rdi
    rcx = t171;

    // 0x180dbd901: sub rdi, rcx
    rdi = v10390;

    // 0x180dbd90e: add rdx, rdi
    rdx = t172;

    // 0x180dbd915: add rsi, rax
    rsi = v10382;

    // 0x180dbd918: add rsi, rbx
    rsi = v10434;

    // 0x180dbd91b: add rsi, r9
    rsi = v10442;

    // 0x180dbd91e: add rsi, r10
    rsi = v10450;

    // 0x180dbd921: add rsi, rcx
    rsi = v10458;

    // 0x180dbd924: add rsi, rdx
    rsi = v10466;

    // 0x180dbd931: add rax, rsi
    rax = t173;

    // 0x180dbd934: add rax, qword ptr [rbp - 0x48]
    rax = t174;

    // 0x180dbd93f: pop rbp
    rbp = v2057;

    // 0x18081bf70: mov rbp, rsp
    rbp = v10513;

    // 0x18081bf73: sub rsp, 0x360
    rsp = 0x7fff001fead0;

    // 0x18081bf7a: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x18081bf7f: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x18081bf87: mov r10, qword ptr [r12 + 0x198]
    r10 = v10357;

    // 0x18081bfa6: mov rcx, rdx
    rcx = v10552;

    // 0x18081bfa9: mov rbx, rdx
    rbx = v10552;

    // 0x18081bfc6: mov r8, r11
    r8 = v10535;

    // 0x18081bfc9: xor r8, rdi
    r8 = t175;

    // 0x18081bfcc: imul r8, rdi
    r8 = t176;

    // 0x18081bfd0: mov rcx, r8
    rcx = v10593;

    // 0x18081bfd3: shr rcx, 0x3c
    rcx = t177;

    // 0x18081bfd7: mov rsi, r8
    rsi = v10593;

    // 0x18081bfda: shr rsi, 0x20
    rsi = t178;

    // 0x18081bfde: shr rsi, cl
    rsi = t179;

    // 0x18081bfe1: xor rsi, r8
    rsi = t180;

    // 0x18081bfee: mov r9, r11
    r9 = v10535;

    // 0x18081bff1: mov r15, r11
    r15 = v10535;

    // 0x18081bff4: xor r9, r8
    r9 = t181;

    // 0x18081bff7: imul r9, r8
    r9 = t182;

    // 0x18081bffb: mov rcx, r9
    rcx = v10642;

    // 0x18081bffe: shr rcx, 0x3c
    rcx = t183;

    // 0x18081c002: mov r11, r9
    r11 = v10642;

    // 0x18081c005: shr r11, 0x20
    r11 = t184;

    // 0x18081c009: shr r11, cl
    r11 = t185;

    // 0x18081c00c: imul rsi, rdi
    rsi = t186;

    // 0x18081c010: xor r11, r9
    r11 = t187;

    // 0x18081c013: imul r11, r8
    r11 = t188;

    // 0x18081c017: xor rsi, r11
    rsi = t189;

    // 0x18081c026: xor rdi, rsi
    rdi = t190;

    // 0x18081c029: setne cl
    rcx = t191;

    // 0x18081c03a: mov r8, r15
    r8 = v10633;

    // 0x18081c041: xor r8, rsi
    r8 = t192;

    // 0x18081c044: imul r8, rsi
    r8 = t193;

    // 0x18081c048: mov rcx, r8
    rcx = v10744;

    // 0x18081c04b: shr rcx, 0x3c
    rcx = t194;

    // 0x18081c04f: mov r9, r8
    r9 = v10744;

    // 0x18081c052: shr r9, 0x20
    r9 = t195;

    // 0x18081c056: shr r9, cl
    r9 = t196;

    // 0x18081c059: xor r9, r8
    r9 = t197;

    // 0x18081c05c: imul r9, rsi
    r9 = t198;

    // 0x18081c060: xor r9, r11
    r9 = t199;

    // 0x18081c076: xor rcx, r9
    rcx = t200;

    // 0x18081c079: setne sil
    rsi = t201;

    // 0x18081c083: or rcx, rdi
    rcx = t202;

    // 0x18081c086: sete sil
    rsi = t203;

    // 0x18081c094: mov r8, r15
    r8 = v10633;

    // 0x18081c097: xor r8, rdi
    r8 = t204;

    // 0x18081c09a: imul r8, rdi
    r8 = t205;

    // 0x18081c09e: mov rcx, r8
    rcx = v10858;

    // 0x18081c0a1: shr rcx, 0x3c
    rcx = t206;

    // 0x18081c0a5: mov r9, r8
    r9 = v10858;

    // 0x18081c0a8: shr r9, 0x20
    r9 = t207;

    // 0x18081c0ac: shr r9, cl
    r9 = t208;

    // 0x18081c0af: xor r9, r8
    r9 = t209;

    // 0x18081c0b2: imul r9, rdi
    r9 = t210;

    // 0x18081c0b6: xor r9, r11
    r9 = t211;

    // 0x18081c0c8: setne dil
    rdi = t212;

    // 0x18081c0d5: sete cl
    rcx = t213;

    // 0x18081c0d8: and ecx, esi
    rcx = t214;

    // 0x18081c0da: imul rdx, rcx
    rdx = t215;

    // 0x18081c0de: mov rdi, rcx
    rdi = v10940;

    // 0x18081c124: mov r9, r10
    r9 = v10539;

    // 0x18081c12a: sub rcx, rdx
    rcx = t216;

    // 0x18081c137: add rsi, rcx
    rsi = t217;

    // 0x18081c13a: mov r10, r14
    r10 = v10537;

    // 0x18081c147: add rax, rdx
    rax = t218;

    // 0x18081c14e: add rax, rsi
    rax = v11066;

    // 0x18081c15b: imul rcx, rdi
    rcx = t219;

    // 0x18081c166: add rcx, qword ptr [r12 + 0x50]
    rcx = t220;

    // 0x18081c172: mov rcx, qword ptr [r12]
    rcx = v9556;

    // 0x18081c17d: mov rcx, qword ptr [r12 + 0x38]
    rcx = v9569;

    // 0x18081c186: mov rcx, qword ptr [r12 + 0x78]
    rcx = v9582;

    // 0x18081c192: mov rcx, qword ptr [r12 + 0x80]
    rcx = v9595;

    // 0x18081c1ad: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v9608;

    // 0x18081c1b9: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v9621;

    // 0x18081c1c8: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v9634;

    // 0x18081c1d4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9647;

    // 0x18081c1f2: mov rcx, qword ptr [r12 + 0x120]
    rcx = v9660;

    // 0x18081c201: mov rcx, qword ptr [r12 + 0x138]
    rcx = v9941;

    // 0x18081c210: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10075;

    // 0x18081c21f: mov rcx, qword ptr [r12 + 0x178]
    rcx = v10190;

    // 0x18081c258: mov r14, r9
    r14 = v11017;

    // 0x18081c269: mov rdx, rbx
    rdx = v10562;

    // 0x18081c279: mov rdi, rcx
    rdi = v11319;

    // 0x18081c27c: mov r9, rcx
    r9 = v11319;

    // 0x18081c27f: xor rdi, rsi
    rdi = v11364;

    // 0x18081c286: mov rcx, rdi
    rcx = v11377;

    // 0x18081c28d: mov r8, rdi
    r8 = v11377;

    // 0x18081c2bc: mov rdi, r9
    rdi = v11368;

    // 0x18081c2bf: mov r12, r9
    r12 = v11368;

    // 0x18081c2c2: xor rdi, rsi
    rdi = v11438;

    // 0x18081c2c9: mov rcx, rdi
    rcx = v11451;

    // 0x18081c2d0: mov rdx, rdi
    rdx = v11451;

    // 0x18081c2e4: mov r9, r8
    r9 = v11434;

    // 0x18081c2f1: mov rdi, r12
    rdi = v11442;

    // 0x18081c2fb: xor rdi, rsi
    rdi = v11500;

    // 0x18081c302: mov rcx, rdi
    rcx = v11522;

    // 0x18081c309: mov r8, rdi
    r8 = v11522;

    // 0x18081c310: shr r8, cl
    r8 = v11537;

    // 0x18081c342: mov rdx, r10
    rdx = v11045;

    // 0x18081c348: mov r10, rdx
    r10 = v11602;

    // 0x18081c34d: or rsi, rcx
    rsi = v11553;

    // 0x18081c35d: mov rdi, r12
    rdi = v11442;

    // 0x18081c360: xor rdi, rsi
    rdi = v11628;

    // 0x18081c367: mov rcx, rdi
    rcx = v11639;

    // 0x18081c36e: mov r8, rdi
    r8 = v11639;

    // 0x18081c399: mov rdx, rcx
    rdx = v11700;

    // 0x18081c39f: mov r12, r10
    r12 = v11610;

    // 0x18081c3b3: mov rdi, rcx
    rdi = v11732;

    // 0x18081c3c7: mov rcx, rbx
    rcx = v10562;

    // 0x18081c3da: mov rcx, rdx
    rcx = v11707;

    // 0x18081c3dd: mov r14, rdx
    r14 = v11707;

    // 0x18081c3e7: imul rcx, r11
    rcx = v11408;

    // 0x18081c400: mov r8, rbx
    r8 = v11813;

    // 0x18081c403: xor r8, rdi
    r8 = v11815;

    // 0x18081c40a: mov rcx, r8
    rcx = v11826;

    // 0x18081c411: mov rdx, r8
    rdx = v11826;

    // 0x18081c425: mov r10, rbx
    r10 = v11813;

    // 0x18081c428: xor r10, r9
    r10 = v11855;

    // 0x18081c42f: mov rcx, r10
    rcx = v11866;

    // 0x18081c436: mov r11, r10
    r11 = v11866;

    // 0x18081c45e: mov r10, rcx
    r10 = v11926;

    // 0x18081c472: mov r8, rbx
    r8 = v11813;

    // 0x18081c475: xor r8, rdi
    r8 = v11946;

    // 0x18081c47c: mov rcx, r8
    rcx = v11957;

    // 0x18081c483: mov r9, r8
    r9 = v11957;

    // 0x18081c4be: mov r9, rbx
    r9 = v11813;

    // 0x18081c4c1: xor r9, r8
    r9 = v12040;

    // 0x18081c4c8: mov rcx, r9
    rcx = v12051;

    // 0x18081c4cf: mov r10, r9
    r10 = v12051;

    // 0x18081c503: mov r9, rdx
    r9 = v12136;

    // 0x18081c594: imul rsi, rdx
    rsi = v11774;

    // 0x18081c598: mov r12, rdx
    r12 = v12337;

    // 0x18081c5a5: mov r15, r13
    r15 = v10995;

    // 0x18081c5b3: mov r14, rcx
    r14 = v12400;

    // 0x18081c5c7: imul rax, qword ptr [rbp - 0x1f8]
    rax = t221;

    // 0x18081c5cf: mov edx, eax
    rdx = t222;

    // 0x18081c5d1: mov rcx, rax
    rcx = v12419;

    // 0x18081c5d4: shl edx, 5
    rdx = t223;

    // 0x18081c5de: mov esi, edx
    rsi = t223;

    // 0x18081c5e0: and esi, 0x3ffffe0
    rsi = t224;

    // 0x18081c5e6: mov r13, qword ptr [rbp - 8]
    r13 = v10633;

    // 0x18081c5ea: lea edi, [rdx + r13]
    rdi = t225;

    // 0x18081c5ee: and edi, r11d
    rdi = t226;

    // 0x18081c5f1: lea eax, [rdx + r13]
    rax = t227;

    // 0x18081c5f5: add eax, 9
    rax = t228;

    // 0x18081c5f8: and eax, r11d
    rax = t229;

    // 0x18081c5fb: mov r9, r13
    r9 = v12457;

    // 0x18081c5fe: shr r9, 0x1a
    r9 = t230;

    // 0x18081c602: mov r10, rcx
    r10 = v12426;

    // 0x18081c605: mov r8, rcx
    r8 = v12426;

    // 0x18081c60f: shr r10, 0x15
    r10 = t231;

    // 0x18081c613: mov edx, r10d
    rdx = t232;

    // 0x18081c616: and edx, r11d
    rdx = t233;

    // 0x18081c623: seta cl
    rcx = t234;

    // 0x18081c626: add r9d, ecx
    r9 = t235;

    // 0x18081c630: lea esi, [r9 + r10]
    rsi = t236;

    // 0x18081c638: and esi, r11d
    rsi = t237;

    // 0x18081c63b: mov ebx, esi
    rbx = t237;

    // 0x18081c63f: mov edi, r9d
    rdi = t235;

    // 0x18081c649: adc edi, r10d
    rdi = t238;

    // 0x18081c64c: mov esi, edi
    rsi = t238;

    // 0x18081c64e: shl rdi, 0x1a
    rdi = t239;

    // 0x18081c652: or rax, rdi
    rax = t240;

    // 0x18081c655: mov rdi, r13
    rdi = v12457;

    // 0x18081c658: shr rdi, 0x34
    rdi = t241;

    // 0x18081c65c: shr r8, 0x2f
    r8 = t242;

    // 0x18081c660: add r8d, edi
    r8 = t243;

    // 0x18081c66a: and esi, r11d
    rsi = t244;

    // 0x18081c674: seta dil
    rdi = t245;

    // 0x18081c681: sete dl
    rdx = t246;

    // 0x18081c684: and edx, ecx
    rdx = t247;

    // 0x18081c686: or edx, edi
    rdx = t248;

    // 0x18081c690: mov ecx, edx
    rcx = t248;

    // 0x18081c692: adc cx, r8w
    rcx = t249;

    // 0x18081c696: movzx ecx, cx
    rcx = t250;

    // 0x18081c699: shl rcx, 0x34
    rcx = t251;

    // 0x18081c6a7: and rax, rdx
    rax = t252;

    // 0x18081c6aa: or rax, rcx
    rax = t253;

    // 0x18081c6b4: sub rcx, rax
    rcx = t254;

    // 0x18081c6bb: sub rax, rdx
    rax = t255;

    // 0x18081c6be: imul rcx, r12
    rcx = v12800;

    // 0x18081c6c2: add rcx, rax
    rcx = t256;

    // 0x18081c6e2: mov r9, rcx
    r9 = v12845;

    // 0x18081c6fa: setne bl
    rbx = t257;

    // 0x18081c6ff: mov esi, ebx
    rsi = t258;

    // 0x18081c701: adc sil, 0
    rsi = t259;

    // 0x18081c70a: lea edi, [rsi + 3]
    rdi = t260;

    // 0x18081c70d: mov ecx, edi
    rcx = t260;

    // 0x18081c70f: sub cl, dl
    rcx = t261;

    // 0x18081c711: add cl, 5
    rcx = t262;

    // 0x18081c714: mov r8d, ecx
    r8 = t263;

    // 0x18081c717: shl cl, 3
    rcx = t264;

    // 0x18081c71a: or cl, al
    rcx = t265;

    // 0x18081c71c: and r8b, 7
    r8 = t266;

    // 0x18081c72c: setb bl
    rbx = t267;

    // 0x18081c72f: or bl, al
    rbx = t267;

    // 0x18081c734: seta al
    rax = t268;

    // 0x18081c73a: sete sil
    rsi = t269;

    // 0x18081c73e: and sil, dl
    rsi = t269;

    // 0x18081c741: or sil, al
    rsi = t270;

    // 0x18081c744: sub bl, sil
    rbx = t271;

    // 0x18081c747: shl bl, 6
    rbx = t272;

    // 0x18081c74a: and cl, 0x3f
    rcx = t273;

    // 0x18081c74d: or cl, bl
    rcx = t274;

    // 0x18081c754: mov rcx, rax
    rcx = v13087;

    // 0x18081c788: mov r10, r9
    r10 = v12867;

    // 0x18081c790: mov r9, rsi
    r9 = v13172;

    // 0x18081c798: mov rsi, rcx
    rsi = v13094;

    // 0x18081c7a7: mov r13, r9
    r13 = v13181;

    // 0x18081c7b4: mov r11, r10
    r11 = v13170;

    // 0x18081c7c4: mov r10, rcx
    r10 = v13094;

    // 0x18081c7ff: mov rcx, r11
    rcx = v13240;

    // 0x18081c817: mov r11, r10
    r11 = v13258;

    // 0x18081ca2d: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v13731;

    // 0x18081cce4: mov r12, qword ptr [rbp - 0x178]
    r12 = v11442;

    // 0x18081ccf5: mov r8, qword ptr [rbp - 0x270]
    r8 = v11813;

    // 0x18081cd02: mov rsi, r12
    rsi = v15425;

    // 0x18081cd19: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v12136;

    // 0x18081cd24: mov r9, rdx
    r9 = v15488;

    // 0x18081cd2d: or rcx, rsi
    rcx = v15508;

    // 0x18081cd32: mov rsi, r12
    rsi = v15425;

    // 0x18081cd5f: or rcx, rdx
    rcx = v15593;

    // 0x18081cd69: sub rax, rcx
    rax = v15616;

    // 0x18081cd73: imul rax, qword ptr [rbp - 0x128]
    rax = v15618;

    // 0x18081cd7e: mov rcx, r8
    rcx = v15438;

    // 0x18081cdb8: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v12830;

    // 0x18081cdc4: mov r12, qword ptr [rbp - 0x118]
    r12 = v12400;

    // 0x18081cf08: mov rax, qword ptr [rbp - 0x130]
    rax = v11408;

    // 0x18081cf0f: imul rax, qword ptr [rbp - 0x128]
    rax = v16321;

    // 0x18081cf33: mov rdx, rax
    rdx = v16354;

    // 0x18081cf40: mov rdi, rcx
    rdi = v16350;

    // 0x18081cf90: mov rsi, qword ptr [rbp - 8]
    rsi = v10633;

    // 0x18081cf94: mov rax, rsi
    rax = v16508;

    // 0x18081cf97: and rax, rbx
    rax = t275;

    // 0x18081cf9a: mov rcx, rsi
    rcx = v16508;

    // 0x18081cf9d: shr rcx, 0x25
    rcx = t276;

    // 0x18081cfab: lea rdi, [rsi + rdx]
    rdi = t277;

    // 0x18081cfaf: mov r15, rsi
    r15 = v16508;

    // 0x18081cfb2: and rdi, rbx
    rdi = t278;

    // 0x18081cfb8: mov esi, ecx
    rsi = t279;

    // 0x18081cfba: adc esi, -1
    rsi = t280;

    // 0x18081cfbd: shl rsi, 0x25
    rsi = t281;

    // 0x18081cfc1: or rsi, rdi
    rsi = t282;

    // 0x18081cfcb: sub rdx, rsi
    rdx = t283;

    // 0x18081cfce: mov r13, rsi
    r13 = v16568;

    // 0x18081cfd8: mov rsi, qword ptr [rbp - 0x178]
    rsi = v11442;

    // 0x18081cfdf: mov r10, rsi
    r10 = v16598;

    // 0x18081cfe6: mov rdi, rsi
    rdi = v16598;

    // 0x18081cfec: mov r8, rsi
    r8 = v16598;

    // 0x18081cff5: mov r11, r15
    r11 = v16532;

    // 0x18081cff8: sub r11, rsi
    r11 = v16635;

    // 0x18081cffb: mov r9, r11
    r9 = v16637;

    // 0x18081cffe: and r9, rbx
    r9 = t284;

    // 0x18081d004: mov eax, ecx
    rax = t285;

    // 0x18081d006: adc eax, 0
    rax = t286;

    // 0x18081d00d: adc eax, -1
    rax = t287;

    // 0x18081d010: sub eax, r10d
    rax = t287;

    // 0x18081d013: add r11, 0x1000
    r11 = t288;

    // 0x18081d01a: and r11, rbx
    r11 = t289;

    // 0x18081d020: mov r11d, eax
    r11 = t287;

    // 0x18081d023: adc r11d, 0
    r11 = t290;

    // 0x18081d027: shr r11d, 0x1a
    r11 = t291;

    // 0x18081d02b: and r11d, 1
    r11 = t292;

    // 0x18081d02f: mov r8, r15
    r8 = v16532;

    // 0x18081d032: sub rsi, r15
    rsi = t293;

    // 0x18081d03c: neg r8
    r8 = t294;

    // 0x18081d03f: and r8, rbx
    r8 = t295;

    // 0x18081d042: and rsi, rbx
    rsi = t296;

    // 0x18081d051: seta bl
    rbx = t297;

    // 0x18081d05f: adc r10d, -1
    r10 = t298;

    // 0x18081d063: sub r10d, ecx
    r10 = t299;

    // 0x18081d06d: lea ecx, [r10 + rbx]
    rcx = t300;

    // 0x18081d078: mov edi, ecx
    rdi = t300;

    // 0x18081d07a: shr edi, 0x1a
    rdi = t301;

    // 0x18081d07d: and edi, 1
    rdi = t302;

    // 0x18081d080: mov r8d, edi
    r8 = t302;

    // 0x18081d083: and r8b, r11b
    r8 = t303;

    // 0x18081d086: xor r8b, r11b
    r8 = t304;

    // 0x18081d089: shl rax, 0x25
    rax = t305;

    // 0x18081d08d: or rax, r9
    rax = t306;

    // 0x18081d09a: mov r14, rax
    r14 = v16923;

    // 0x18081d09d: xor r14, r11
    r14 = t307;

    // 0x18081d0a0: imul r14, r11
    r14 = t308;

    // 0x18081d0a4: mov rcx, r14
    rcx = v16941;

    // 0x18081d0a7: shr rcx, 0x3c
    rcx = t309;

    // 0x18081d0ab: mov r9, r14
    r9 = v16941;

    // 0x18081d0ae: shr r9, 0x20
    r9 = t310;

    // 0x18081d0b2: shr r9, cl
    r9 = t311;

    // 0x18081d0b5: xor r9, r14
    r9 = t312;

    // 0x18081d0c2: mov r12, rax
    r12 = v16923;

    // 0x18081d0c5: xor r12, r15
    r12 = t313;

    // 0x18081d0c8: imul r12, r15
    r12 = t314;

    // 0x18081d0cc: mov rcx, r12
    rcx = v16988;

    // 0x18081d0cf: shr rcx, 0x3c
    rcx = t315;

    // 0x18081d0d3: mov r14, r12
    r14 = v16988;

    // 0x18081d0d6: shr r14, 0x20
    r14 = t316;

    // 0x18081d0da: shr r14, cl
    r14 = t317;

    // 0x18081d0dd: imul r9, r11
    r9 = t318;

    // 0x18081d0e1: xor r14, r12
    r14 = t319;

    // 0x18081d0e4: imul r14, r15
    r14 = t320;

    // 0x18081d0e8: xor r14, r9
    r14 = t321;

    // 0x18081d0f5: mov r15, rax
    r15 = v16923;

    // 0x18081d0f8: xor r15, r11
    r15 = t322;

    // 0x18081d0fb: imul r15, r11
    r15 = t323;

    // 0x18081d0ff: mov rcx, r15
    rcx = v17050;

    // 0x18081d102: shr rcx, 0x3c
    rcx = t324;

    // 0x18081d106: mov r12, r15
    r12 = v17050;

    // 0x18081d109: shr r12, 0x20
    r12 = t325;

    // 0x18081d10d: shr r12, cl
    r12 = t326;

    // 0x18081d11a: xor rcx, r14
    rcx = t327;

    // 0x18081d11d: xor r12, r15
    r12 = t328;

    // 0x18081d120: imul r12, r11
    r12 = t329;

    // 0x18081d124: xor r12, r9
    r12 = t330;

    // 0x18081d131: xor r11, r12
    r11 = t331;

    // 0x18081d134: or r11, rcx
    r11 = t332;

    // 0x18081d141: xor rax, r14
    rax = t333;

    // 0x18081d144: imul rax, r14
    rax = t334;

    // 0x18081d148: mov rcx, rax
    rcx = v17131;

    // 0x18081d14b: shr rcx, 0x3c
    rcx = t335;

    // 0x18081d14f: mov r15, rax
    r15 = v17131;

    // 0x18081d152: shr r15, 0x20
    r15 = t336;

    // 0x18081d156: shr r15, cl
    r15 = t337;

    // 0x18081d159: xor r15, rax
    r15 = t338;

    // 0x18081d15c: imul r15, r14
    r15 = t339;

    // 0x18081d160: xor r15, r9
    r15 = t340;

    // 0x18081d16d: xor rax, r15
    rax = t341;

    // 0x18081d170: or rax, r11
    rax = t342;

    // 0x18081d173: not r8b
    r8 = t343;

    // 0x18081d176: setne al
    rax = t344;

    // 0x18081d179: and al, r8b
    rax = t345;

    // 0x18081d17c: and dil, al
    rdi = t346;

    // 0x18081d17f: xor dil, al
    rdi = t347;

    // 0x18081d182: movzx ebx, dil
    rbx = t348;

    // 0x18081d18a: mov rax, qword ptr [rbp - 0x1d0]
    rax = v10940;

    // 0x18081d191: or rbx, rax
    rbx = t349;

    // 0x18081d194: imul rbx, rdx
    rbx = t350;

    // 0x18081d198: mov rcx, qword ptr [rbp - 0x140]
    rcx = v10562;

    // 0x18081d19f: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v10999;

    // 0x18081d1b6: imul rdx, qword ptr [rbp - 0x128]
    rdx = v17261;

    // 0x18081d1be: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10537;

    // 0x18081d1c5: sub rcx, r13
    rcx = t351;

    // 0x18081d1c8: add rcx, rsi
    rcx = t352;

    // 0x18081d1cb: add rcx, rdx
    rcx = t353;

    // 0x18081d1ce: sub rcx, rbx
    rcx = t354;

    // 0x18081d1db: add r12, rcx
    r12 = t355;

    // 0x18081d1de: mov r11, qword ptr [rbp - 0xd0]
    r11 = v10995;

    // 0x18081d1e9: mov r14, qword ptr [rbp - 0xe0]
    r14 = v12429;

    // 0x18081d1f0: mov r13, qword ptr [rbp - 8]
    r13 = v10633;

    // 0x18081d1f4: lea ecx, [r14 + r13]
    rcx = t356;

    // 0x18081d1f8: add ecx, 0xa
    rcx = t357;

    // 0x18081d200: and ecx, eax
    rcx = t358;

    // 0x18081d207: setb dl
    rdx = t359;

    // 0x18081d20a: mov rax, qword ptr [rbp - 0x78]
    rax = v12577;

    // 0x18081d20e: add eax, edx
    rax = t360;

    // 0x18081d210: mov rdi, rax
    rdi = v17369;

    // 0x18081d213: shl rdi, 0x1a
    rdi = t361;

    // 0x18081d217: or rcx, rdi
    rcx = t362;

    // 0x18081d221: sete dil
    rdi = t363;

    // 0x18081d225: and edi, edx
    rdi = t364;

    // 0x18081d227: mov rax, qword ptr [rbp - 0xd8]
    rax = v12663;

    // 0x18081d22e: add edi, eax
    rdi = t365;

    // 0x18081d230: mov r15d, dword ptr [rbp - 0x138]
    r15 = t248;

    // 0x18081d237: add edi, r15d
    rdi = t366;

    // 0x18081d23a: shl rdi, 0x34
    rdi = t367;

    // 0x18081d248: and rcx, rsi
    rcx = t368;

    // 0x18081d24b: or rcx, rdi
    rcx = t369;

    // 0x18081d255: mov rdx, r10
    rdx = v17462;

    // 0x18081d258: sub rdx, rcx
    rdx = t370;

    // 0x18081d25f: sub rcx, rdi
    rcx = t371;

    // 0x18081d262: mov r8, qword ptr [rbp - 0x148]
    r8 = v11707;

    // 0x18081d269: imul rdx, r8
    rdx = v17466;

    // 0x18081d26d: add rdx, rcx
    rdx = t372;

    // 0x18081d270: lea ecx, [r14 + r13]
    rcx = t373;

    // 0x18081d274: add ecx, 0xb
    rcx = t374;

    // 0x18081d288: and ecx, r9d
    rcx = t375;

    // 0x18081d291: mov r14, qword ptr [rbp - 0xe8]
    r14 = v12557;

    // 0x18081d298: adc r14d, dword ptr [rbp - 0xf0]
    r14 = t376;

    // 0x18081d29f: mov edx, r14d
    rdx = t376;

    // 0x18081d2a2: shl r14, 0x1a
    r14 = t377;

    // 0x18081d2a6: or rcx, r14
    rcx = t378;

    // 0x18081d2a9: and edx, r9d
    rdx = t379;

    // 0x18081d2af: mov edx, r15d
    rdx = t248;

    // 0x18081d2b2: adc dx, ax
    rdx = t380;

    // 0x18081d2b5: movzx edx, dx
    rdx = t381;

    // 0x18081d2b8: shl rdx, 0x34
    rdx = t382;

    // 0x18081d2bc: and rcx, rsi
    rcx = t383;

    // 0x18081d2bf: or rcx, rdx
    rcx = t384;

    // 0x18081d2c2: sub r10, rcx
    r10 = t385;

    // 0x18081d2c5: sub rcx, rdi
    rcx = t386;

    // 0x18081d2c8: imul r10, r8
    r10 = v17621;

    // 0x18081d2cc: mov r9, r8
    r9 = v17484;

    // 0x18081d2cf: add r10, rcx
    r10 = t387;

    // 0x18081d2d2: mov r14, r10
    r14 = v17643;

    // 0x18081d2df: mov r10, qword ptr [rbp - 0x1d8]
    r10 = v11017;

    // 0x18081d2e9: mov r8, qword ptr [rbp - 0x140]
    r8 = v10562;

    // 0x18081d2f0: mov rdx, r8
    rdx = v17664;

    // 0x18081d303: mov rax, qword ptr [rbp - 0x80]
    rax = v11610;

    // 0x18081d317: imul rdi, r9
    rdi = v17678;

    // 0x18081d31e: mov r15, rdx
    r15 = v17710;

    // 0x18081d32e: mov rsi, r8
    rsi = v17664;

    // 0x18081d351: imul rdx, r9
    rdx = v17741;

    // 0x18081d358: mov r8, rsi
    r8 = v17771;

    // 0x18081d365: xor r13, rdi
    r13 = t388;

    // 0x18081d368: imul r13, rdi
    r13 = t389;

    // 0x18081d36c: mov rcx, r13
    rcx = v17790;

    // 0x18081d36f: shr rcx, 0x3c
    rcx = t390;

    // 0x18081d373: mov rsi, r13
    rsi = v17790;

    // 0x18081d376: shr rsi, 0x20
    rsi = t391;

    // 0x18081d37a: shr rsi, cl
    rsi = t392;

    // 0x18081d37d: xor rsi, r13
    rsi = t393;

    // 0x18081d380: imul rsi, rdi
    rsi = t394;

    // 0x18081d384: xor rsi, qword ptr [rbp - 0x1e8]
    rsi = t395;

    // 0x18081d392: mov rax, qword ptr [rbp - 0x100]
    rax = v12107;

    // 0x18081d3cb: add rdx, rsi
    rdx = t396;

    // 0x18081d3ce: imul rdx, qword ptr [rbp - 0x1d0]
    rdx = t397;

    // 0x18081d3e0: sub r8, rdx
    r8 = t398;

    // 0x18081d3e9: mov r14, r11
    r14 = v17317;

    // 0x18081d3ec: mov rsi, rcx
    rsi = v17928;

    // 0x18081d3ff: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v16488;

    // 0x18081d40a: mov rax, qword ptr [rbp - 0x130]
    rax = v16335;

    // 0x18081d415: mov rax, qword ptr [rbp - 0x250]
    rax = v16568;

    // 0x18081d41c: lea rax, [rbx + rax]
    rax = t399;

    // 0x18081d432: mov r11, r10
    r11 = v17981;

    // 0x18081d435: xor r11, r9
    r11 = v17985;

    // 0x18081d43c: mov rcx, r11
    rcx = v17996;

    // 0x18081d443: mov rax, r11
    rax = v17996;

    // 0x18081d45a: mov r15, r10
    r15 = v17981;

    // 0x18081d45d: xor r15, r11
    r15 = v18032;

    // 0x18081d464: mov rcx, r15
    rcx = v18043;

    // 0x18081d46b: mov r12, r15
    r12 = v18043;

    // 0x18081d49c: or rcx, rsi
    rcx = v17937;

    // 0x18081d4cb: mov r12, r10
    r12 = v17981;

    // 0x18081d4ce: xor r12, r15
    r12 = v18173;

    // 0x18081d4d5: mov rcx, r12
    rcx = v18184;

    // 0x18081d4dc: mov r13, r12
    r13 = v18184;

    // 0x18081d50e: mov r14, r10
    r14 = v17981;

    // 0x18081d511: xor r14, r12
    r14 = v18250;

    // 0x18081d518: mov rcx, r14
    rcx = v18261;

    // 0x18081d51f: mov r13, r14
    r13 = v18261;

    // 0x18081d55e: mov r9, r10
    r9 = v17981;

    // 0x18081d561: xor r9, rdi
    r9 = v18350;

    // 0x18081d568: mov rcx, r9
    rcx = v18361;

    // 0x18081d56f: mov rsi, r9
    rsi = v18361;

    // 0x18081d58a: add r8, rdx
    r8 = v17912;

    // 0x18081d58d: mov rcx, rsi
    rcx = v18401;

    // 0x18081d590: sub rcx, r8
    rcx = t400;

    // 0x18081d59d: add rax, rcx
    rax = t401;

    // 0x18081d5aa: mov r9, r10
    r9 = v17981;

    // 0x18081d5ad: xor r9, rdi
    r9 = v18447;

    // 0x18081d5b4: mov rcx, r9
    rcx = v18458;

    // 0x18081d5bb: mov rdx, r9
    rdx = v18458;

    // 0x18081d5cf: mov r14, r10
    r14 = v17981;

    // 0x18081d5d2: xor r14, r11
    r14 = v18487;

    // 0x18081d5d9: mov rcx, r14
    rcx = v18498;

    // 0x18081d5e0: mov r15, r14
    r15 = v18498;

    // 0x18081d608: mov rsi, rcx
    rsi = v18558;

    // 0x18081d61c: mov r11, r10
    r11 = v17981;

    // 0x18081d61f: xor r11, r9
    r11 = v18578;

    // 0x18081d626: mov rcx, r11
    rcx = v18589;

    // 0x18081d62d: mov r14, r11
    r14 = v18589;

    // 0x18081d660: mov rcx, rsi
    rcx = v18565;

    // 0x18081d674: mov r15, r10
    r15 = v17981;

    // 0x18081d677: xor r15, r14
    r15 = v18682;

    // 0x18081d67e: mov rcx, r15
    rcx = v18693;

    // 0x18081d685: mov r13, r15
    r13 = v18693;

    // 0x18081d696: mov r11, qword ptr [rbp - 0xd0]
    r11 = v10995;

    // 0x18081d6c1: mov r13, rsi
    r13 = v18766;

    // 0x18081d6ce: mov r14, r10
    r14 = v17981;

    // 0x18081d6d1: xor r14, r9
    r14 = v18775;

    // 0x18081d6d8: mov rcx, r14
    rcx = v18786;

    // 0x18081d6df: mov r15, r14
    r15 = v18786;

    // 0x18081d6f3: sub r15, r8
    r15 = t402;

    // 0x18081d6f6: sub r15, rax
    r15 = v18833;

    // 0x18081d703: add rdx, r15
    rdx = t403;

    // 0x18081d706: mov rdi, qword ptr [rbp - 0x148]
    rdi = v11707;

    // 0x18081d71a: mov r14, qword ptr [rbp - 0x178]
    r14 = v11442;

    // 0x18081d721: xor r14, r9
    r14 = v18868;

    // 0x18081d728: mov rcx, r14
    rcx = v18879;

    // 0x18081d72f: mov rsi, r14
    rsi = v18879;

    // 0x18081d759: mov rcx, rsi
    rcx = v18919;

    // 0x18081d75c: sub rcx, r8
    rcx = t404;

    // 0x18081d75f: sub rcx, rax
    rcx = v18954;

    // 0x18081d762: sub rcx, rdx
    rcx = v18962;

    // 0x18081d76f: add r9, rcx
    r9 = t405;

    // 0x18081d772: add r8, qword ptr [rbp - 0x2c8]
    r8 = t406;

    // 0x18081d779: add r8, rax
    r8 = v18988;

    // 0x18081d77c: add r8, rdx
    r8 = v18996;

    // 0x18081d789: add rax, r8
    rax = t407;

    // 0x18081d78c: mov rdx, rax
    rdx = v19014;

    // 0x18081d79a: mov rax, qword ptr [rbp - 0x1d8]
    rax = v11017;

    // 0x18081d7a9: mov r14, r10
    r14 = v17981;

    // 0x18081d7b3: mov rax, r10
    rax = v17981;

    // 0x18081d7b9: mov r11, qword ptr [rbp - 8]
    r11 = v10633;

    // 0x18081d7bd: mov r8, r11
    r8 = v19080;

    // 0x18081d7c0: shr r8, cl
    r8 = t408;

    // 0x18081d7c3: add rdx, r9
    rdx = v19022;

    // 0x18081d7cd: sub r8, rax
    r8 = v19084;

    // 0x18081d7d0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v17221;

    // 0x18081d7d4: imul r8, rcx
    r8 = t409;

    // 0x18081d7d8: add r8, rax
    r8 = v19120;

    // 0x18081d7db: mov rsi, qword ptr [rbp - 0x130]
    rsi = v18125;

    // 0x18081d7e2: or rsi, rdi
    rsi = v18861;

    // 0x18081d7e5: or rsi, r13
    rsi = v18773;

    // 0x18081d7e8: or rsi, rbx
    rsi = v18343;

    // 0x18081d7eb: mov r10, rsi
    r10 = v19148;

    // 0x18081d7ee: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v10940;

    // 0x18081d7f5: or r10, rdi
    r10 = v19157;

    // 0x18081d7f8: mov rax, r11
    rax = v19080;

    // 0x18081d7fb: sub rax, r8
    rax = t410;

    // 0x18081d7fe: imul rax, r10
    rax = t411;

    // 0x18081d802: add rax, r8
    rax = t412;

    // 0x18081d815: mov rdx, r9
    rdx = v19199;

    // 0x18081d818: or rdx, r15
    rdx = v19201;

    // 0x18081d81e: add rdx, r9
    rdx = v19212;

    // 0x18081d828: add r9, r15
    r9 = v19201;

    // 0x18081d84d: or rdx, r14
    rdx = v19277;

    // 0x18081d850: mov r14d, r11d
    r14 = t413;

    // 0x18081d853: mov r9, r14
    r9 = v19301;

    // 0x18081d856: or r9, r15
    r9 = t414;

    // 0x18081d859: add r15, r14
    r15 = t415;

    // 0x18081d85c: neg r9
    r9 = t416;

    // 0x18081d85f: add r9, r14
    r9 = t417;

    // 0x18081d862: add r9, 0x1ff
    r9 = t418;

    // 0x18081d86f: seta r13b
    r13 = t419;

    // 0x18081d876: sbb r13d, 0
    r13 = t420;

    // 0x18081d87a: shl r13, 0x25
    r13 = t421;

    // 0x18081d87e: and r9, rbx
    r9 = t422;

    // 0x18081d881: or r9, r13
    r9 = t423;

    // 0x18081d884: sub r9, rdx
    r9 = v19392;

    // 0x18081d887: imul r9, rcx
    r9 = t424;

    // 0x18081d88b: add r9, rdx
    r9 = v19407;

    // 0x18081d898: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11135;

    // 0x18081d89c: imul rax, rdx
    rax = t425;

    // 0x18081d8a7: sub rdx, r9
    rdx = t426;

    // 0x18081d8aa: imul rdx, rdi
    rdx = t427;

    // 0x18081d8ae: sub rax, r9
    rax = t428;

    // 0x18081d8b1: add r9, rdx
    r9 = t429;

    // 0x18081d8b4: sub rax, rdx
    rax = t430;

    // 0x18081d8bb: add rax, r9
    rax = v19458;

    // 0x18081d8c5: mov rax, qword ptr [rbp - 0x2b8]
    rax = v11252;

    // 0x18081d8cc: mov r14, rax
    r14 = v19497;

    // 0x18081d8cf: mov r15, qword ptr [rbp - 0x120]
    r15 = v11200;

    // 0x18081d8d6: and r14, r15
    r14 = t431;

    // 0x18081d8d9: add r14, r14
    r14 = t432;

    // 0x18081d8dc: lea rdx, [rax + r15]
    rdx = t433;

    // 0x18081d8e0: mov r9, rdx
    r9 = v19518;

    // 0x18081d8e3: sub rdx, r14
    rdx = t434;

    // 0x18081d8e6: mov r14, rax
    r14 = v19497;

    // 0x18081d8e9: shr r14, 0x24
    r14 = t435;

    // 0x18081d8ed: mov rcx, r15
    rcx = v19501;

    // 0x18081d8f0: mov r13, r15
    r13 = v19501;

    // 0x18081d8f3: shr r15, 0x24
    r15 = t436;

    // 0x18081d8f7: and r14d, r15d
    r14 = t437;

    // 0x18081d8fa: and rcx, rbx
    rcx = t438;

    // 0x18081d8fd: and r9, rbx
    r9 = t439;

    // 0x18081d900: shr r13, 0x25
    r13 = t440;

    // 0x18081d904: shr rax, 0x25
    rax = t441;

    // 0x18081d90b: adc eax, r13d
    rax = t442;

    // 0x18081d90e: and rdx, rbx
    rdx = t443;

    // 0x18081d914: sbb eax, r14d
    rax = t444;

    // 0x18081d917: shl rax, 0x25
    rax = t445;

    // 0x18081d91b: or rax, rdx
    rax = t446;

    // 0x18081d91e: mov rdx, qword ptr [rbp - 0x268]
    rdx = v11148;

    // 0x18081d925: sub rdx, rax
    rdx = t447;

    // 0x18081d928: imul rdx, r10
    rdx = t448;

    // 0x18081d92c: add rdx, rax
    rdx = t449;

    // 0x18081d936: mov rax, qword ptr [rbp - 0x248]
    rax = v16751;

    // 0x18081d93d: add rax, 0x27
    rax = t450;

    // 0x18081d941: and rax, rbx
    rax = t451;

    // 0x18081d948: mov rcx, qword ptr [rbp - 0x238]
    rcx = v16849;

    // 0x18081d94f: adc ecx, dword ptr [rbp - 0x240]
    rcx = t452;

    // 0x18081d955: shl rcx, 0x25
    rcx = t453;

    // 0x18081d959: or rcx, rax
    rcx = t454;

    // 0x18081d95c: mov rax, qword ptr [rbp - 0x1c8]
    rax = v16869;

    // 0x18081d963: shl rax, 0x25
    rax = t455;

    // 0x18081d967: add rax, qword ptr [rbp - 0x118]
    rax = t456;

    // 0x18081d975: sub rax, rcx
    rax = t457;

    // 0x18081d978: imul rax, qword ptr [rbp - 0x38]
    rax = t458;

    // 0x18081d97d: add rax, rcx
    rax = t459;

    // 0x18081d980: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v11161;

    // 0x18081d987: sub r9, rax
    r9 = t460;

    // 0x18081d98a: mov rcx, rdi
    rcx = v19157;

    // 0x18081d98d: imul r9, rdi
    r9 = t461;

    // 0x18081d991: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v12426;

    // 0x18081d998: sub rdx, rax
    rdx = t462;

    // 0x18081d99b: sub rdx, r9
    rdx = t463;

    // 0x18081d99e: add r9, rax
    r9 = t464;

    // 0x18081d9a5: add r9, rdx
    r9 = v19806;

    // 0x18081d9b9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11174;

    // 0x18081d9c5: add rax, rdx
    rax = v19839;

    // 0x18081d9d6: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11187;

    // 0x18081d9da: mov rdi, qword ptr [rbp - 0x178]
    rdi = v11442;

    // 0x18081d9e1: sub rdi, rsi
    rdi = t465;

    // 0x18081d9f7: mov r10, qword ptr [rbp - 0x140]
    r10 = v18343;

    // 0x18081da01: mov r11, qword ptr [rbp - 0x148]
    r11 = v18861;

    // 0x18081da12: mov rax, rdi
    rax = v19879;

    // 0x18081da19: add rax, rsi
    rax = v19875;

    // 0x18081da2d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11213;

    // 0x18081da31: imul rax, rdx
    rax = t466;

    // 0x18081da3f: imul r9, rdx
    r9 = t467;

    // 0x18081da43: sub rdx, r8
    rdx = t468;

    // 0x18081da46: imul rdx, rcx
    rdx = t469;

    // 0x18081da4a: sub rax, r8
    rax = t470;

    // 0x18081da4d: sub r9, r8
    r9 = t471;

    // 0x18081da50: lea rcx, [r8 + rdx]
    rcx = t472;

    // 0x18081da54: sub rax, rdx
    rax = t473;

    // 0x18081da57: sub r9, rdx
    r9 = t474;

    // 0x18081da5a: mov rdx, rax
    rdx = v20003;

    // 0x18081da5d: mov rsi, qword ptr [rbp - 0x130]
    rsi = v18125;

    // 0x18081da68: add rcx, rdx
    rcx = v20001;

    // 0x18081da6b: sub r9, rdx
    r9 = v20011;

    // 0x18081da6e: sub rax, rdx
    rax = v20003;

    // 0x18081da71: mov rdx, r9
    rdx = v20035;

    // 0x18081da78: add rcx, rdx
    rcx = v20027;

    // 0x18081da7b: sub rax, rdx
    rax = v20043;

    // 0x18081da7e: sub r9, rdx
    r9 = v20035;

    // 0x18081da81: mov rdx, qword ptr [rbp - 0x128]
    rdx = v18773;

    // 0x18081da8c: add rcx, rax
    rcx = v20057;

    // 0x18081da8f: sub r9, rax
    r9 = v20073;

    // 0x18081da96: add r9, rcx
    r9 = v20087;

    // 0x18081daa0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10709;

    // 0x18081daa4: or rcx, qword ptr [rbp - 0x18]
    rcx = t475;

    // 0x18081daa8: mov r8, qword ptr [rbp - 0x58]
    r8 = v10922;

    // 0x18081daac: or r8, rcx
    r8 = t476;

    // 0x18081daaf: or r8, r11
    r8 = v20137;

    // 0x18081dab2: or r8, rsi
    r8 = v20144;

    // 0x18081dab5: mov r9, rsi
    r9 = v20021;

    // 0x18081dab8: or r8, rdx
    r8 = v20151;

    // 0x18081dabb: or r8, r10
    r8 = v20160;

    // 0x18081dac8: imul rax, r8
    rax = t477;

    // 0x18081dad6: mov r8, qword ptr [rbp - 0x100]
    r8 = v17981;

    // 0x18081dadd: mov rsi, r8
    rsi = v20182;

    // 0x18081dae0: xor rsi, rdx
    rsi = v20180;

    // 0x18081dae7: mov rcx, rsi
    rcx = v20193;

    // 0x18081daee: mov rdi, rsi
    rdi = v20193;

    // 0x18081db02: add rcx, rax
    rcx = t478;

    // 0x18081db05: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t479;

    // 0x18081db2c: mov rsi, r8
    rsi = v20182;

    // 0x18081db2f: xor rsi, rax
    rsi = v20269;

    // 0x18081db36: mov rcx, rsi
    rcx = v20280;

    // 0x18081db3d: mov rdx, rsi
    rdx = v20280;

    // 0x18081db4e: mov rsi, rdx
    rsi = v20316;

    // 0x18081db84: mov rax, qword ptr [rbp - 0x1b8]
    rax = v19423;

    // 0x18081db8b: sub rax, qword ptr [rbp - 0x200]
    rax = t480;

    // 0x18081dbd3: seta r15b
    r15 = t481;

    // 0x18081dc16: lea eax, [r15 + r10]
    rax = t482;

    // 0x18081dc1c: sete al
    rax = t483;

    // 0x18081dc1f: and al, r15b
    rax = t484;

    // 0x18081dc22: or al, r9b
    rax = t484;

    // 0x18081dc5e: mov rax, qword ptr [rbp - 0x1d8]
    rax = v11017;

    // 0x18081dc6d: mov r9, qword ptr [rbp - 0xd0]
    r9 = v20322;

    // 0x18081dc82: mov r8, rsi
    r8 = v20789;

    // 0x18081dc91: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v20254;

    // 0x18081dca4: mov rdx, r9
    rdx = v20770;

    // 0x18081dcd1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v12869;

    // 0x18081ddff: mov rdx, qword ptr [rbp - 0x170]
    rdx = v13240;

    // 0x18081de0c: mov rcx, rdx
    rcx = v21362;

    // 0x18081de15: mov r10, rsi
    r10 = v21366;

    // 0x18081de24: mov rax, rcx
    rax = v21413;

    // 0x18081de4a: mov r15, qword ptr [rbp - 0xc0]
    r15 = v13181;

    // 0x18081de7b: mov rax, r10
    rax = v21400;

    // 0x18081df5f: mov rax, qword ptr [rbp - 0x10]
    rax = v20963;

    // 0x18081df7a: mov rax, qword ptr [rbp - 0xd0]
    rax = v20322;

    // 0x18081dfe6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v20854;

    // 0x18081dff2: mov r8, rcx
    r8 = v22172;

    // 0x18081e05f: mov rax, qword ptr [rbp - 0x48]
    rax = v21931;

    // 0x18081e071: mov rax, qword ptr [rbp - 0xd0]
    rax = v20322;

    // 0x18081e080: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v11017;

    // 0x18081e0cb: mov r11, rdi
    r11 = v22511;

    // 0x18081e143: shr r14d, 5
    r14 = 0x0;

    // 0x18081e16f: mov r12, qword ptr [rbp - 0x18]
    r12 = v22361;

    // 0x18081e1cf: mov rdx, qword ptr [rbp - 0x60]
    rdx = v21961;

    // 0x18081e1d6: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v22054;

    // 0x18081e2d2: mov rax, qword ptr [rbp - 0x58]
    rax = v22608;

    // 0x18081e2ff: mov rax, qword ptr [rbp - 0xd0]
    rax = v20322;

    // 0x18081e321: add r12d, eax
    r12 = 0x19de2b;

    // 0x18081e36d: mov r9, rax
    r9 = v23547;

    // 0x18081e377: mov rax, qword ptr [rbp - 0x48]
    rax = v22883;

    // 0x18081e3ab: mov rax, qword ptr [rbp - 0x10]
    rax = v22750;

    // 0x18081e3e2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v22659;

    // 0x18081e405: add r9d, eax
    r9 = 0x1c80;

    // 0x18081e449: mov rcx, qword ptr [rbp - 8]
    rcx = v23214;

    // 0x18081e489: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v23295;

    // 0x18081e4a8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v23269;

    // 0x18081e4af: and ebx, eax
    rbx = 0x0;

    // 0x18081e4bd: mov rax, qword ptr [rbp - 0x78]
    rax = v22075;

    // 0x18081e4c4: mov r8, qword ptr [rbp - 0x190]
    r8 = v22315;

    // 0x18081e4cf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v22361;

    // 0x18081e4df: mov r11, qword ptr [rbp - 0x138]
    r11 = v23126;

    // 0x18081e4e9: shr edi, 9
    rdi = 0x3;

    // 0x18081e4ec: shr r13d, 0x16
    r13 = 0x0;

    // 0x18081e502: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v22054;

    // 0x18081e509: mov r10d, dword ptr [rbp - 0x288]
    r10 = 0x1;

    // 0x18081e521: or ecx, eax
    rcx = 0x1;

    // 0x18081e529: seta dl
    rdx = 0x1;

    // 0x18081e532: mov r15d, dword ptr [rbp - 0x14c]
    r15 = 0x0;

    // 0x18081e53c: neg esi
    rsi = 0xfffffcd7;

    // 0x18081e54c: or eax, edx
    rax = 0x1;

    // 0x1803c5d7c: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x1803c5d81;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t485;
    *(uint8_t*)0x7fff001fee4e = t486;
    *(uint8_t*)0x7fff001fee4d = t487;
    *(uint8_t*)0x7fff001fee4c = t488;
    *(uint8_t*)0x7fff001fee4b = t489;
    *(uint8_t*)0x7fff001fee4a = t490;
    *(uint8_t*)0x7fff001fee49 = t491;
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
    *(uint8_t*)0x7fff001fee7f = t492;
    *(uint8_t*)0x7fff001fee7e = t493;
    *(uint8_t*)0x7fff001fee7d = t494;
    *(uint8_t*)0x7fff001fee7c = t495;
    *(uint8_t*)0x7fff001fee7b = t496;
    *(uint8_t*)0x7fff001fee7a = t497;
    *(uint8_t*)0x7fff001fee79 = t498;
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
    *(uint8_t*)0x7fff001fee27 = t499;
    *(uint8_t*)0x7fff001fee26 = t500;
    *(uint8_t*)0x7fff001fee25 = t501;
    *(uint8_t*)0x7fff001fee24 = t502;
    *(uint8_t*)0x7fff001fee23 = t503;
    *(uint8_t*)0x7fff001fee22 = t504;
    *(uint8_t*)0x7fff001fee21 = t505;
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
    *(uint8_t*)0x7fff001feebf = t506;
    *(uint8_t*)0x7fff001feebe = t507;
    *(uint8_t*)0x7fff001feebd = t508;
    *(uint8_t*)0x7fff001feebc = t509;
    *(uint8_t*)0x7fff001feebb = t510;
    *(uint8_t*)0x7fff001feeba = t511;
    *(uint8_t*)0x7fff001feeb9 = t512;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t513;
    *(uint8_t*)0x7fff001feec6 = t514;
    *(uint8_t*)0x7fff001feec5 = t515;
    *(uint8_t*)0x7fff001feec4 = t516;
    *(uint8_t*)0x7fff001feec3 = t517;
    *(uint8_t*)0x7fff001feec2 = t518;
    *(uint8_t*)0x7fff001feec1 = t519;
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
    *(uint8_t*)0x7fff001feee7 = t520;
    *(uint8_t*)0x7fff001feee6 = t521;
    *(uint8_t*)0x7fff001feee5 = t522;
    *(uint8_t*)0x7fff001feee4 = t523;
    *(uint8_t*)0x7fff001feee3 = t524;
    *(uint8_t*)0x7fff001feee2 = t525;
    *(uint8_t*)0x7fff001feee1 = t526;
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
    *(uint8_t*)0x7fff001feeff = t527;
    *(uint8_t*)0x7fff001feefe = t528;
    *(uint8_t*)0x7fff001feefd = t529;
    *(uint8_t*)0x7fff001feefc = t530;
    *(uint8_t*)0x7fff001feefb = t531;
    *(uint8_t*)0x7fff001feefa = t532;
    *(uint8_t*)0x7fff001feef9 = t533;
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
    *(uint8_t*)0x7fff001fef0f = t534;
    *(uint8_t*)0x7fff001fef0e = t535;
    *(uint8_t*)0x7fff001fef0d = t536;
    *(uint8_t*)0x7fff001fef0c = t537;
    *(uint8_t*)0x7fff001fef0b = t538;
    *(uint8_t*)0x7fff001fef0a = t539;
    *(uint8_t*)0x7fff001fef09 = t540;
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
    *(uint8_t*)0x7fff001fef37 = t541;
    *(uint8_t*)0x7fff001fef36 = t542;
    *(uint8_t*)0x7fff001fef35 = t543;
    *(uint8_t*)0x7fff001fef34 = t544;
    *(uint8_t*)0x7fff001fef33 = t545;
    *(uint8_t*)0x7fff001fef32 = t546;
    *(uint8_t*)0x7fff001fef31 = t547;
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
    *(uint8_t*)0x7fff001fef67 = t548;
    *(uint8_t*)0x7fff001fef66 = t549;
    *(uint8_t*)0x7fff001fef65 = t550;
    *(uint8_t*)0x7fff001fef64 = t551;
    *(uint8_t*)0x7fff001fef63 = t552;
    *(uint8_t*)0x7fff001fef62 = t553;
    *(uint8_t*)0x7fff001fef61 = t554;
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
    *(uint8_t*)0x7fff001fef7f = t555;
    *(uint8_t*)0x7fff001fef7e = t556;
    *(uint8_t*)0x7fff001fef7d = t557;
    *(uint8_t*)0x7fff001fef7c = t558;
    *(uint8_t*)0x7fff001fef7b = t559;
    *(uint8_t*)0x7fff001fef7a = t560;
    *(uint8_t*)0x7fff001fef79 = t561;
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
    *(uint8_t*)0x7fff001fefbf = t562;
    *(uint8_t*)0x7fff001fefbe = t563;
    *(uint8_t*)0x7fff001fefbd = t564;
    *(uint8_t*)0x7fff001fefbc = t565;
    *(uint8_t*)0x7fff001fefbb = t566;
    *(uint8_t*)0x7fff001fefba = t567;
    *(uint8_t*)0x7fff001fefb9 = t568;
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

    // 0x1803c5d8b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18014ab58: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18014ab69: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180dbc145: push rbp
    *(uint8_t*)0x7fff001fee37 = t562;
    *(uint8_t*)0x7fff001fee36 = t563;
    *(uint8_t*)0x7fff001fee35 = t564;
    *(uint8_t*)0x7fff001fee34 = t565;
    *(uint8_t*)0x7fff001fee33 = t566;
    *(uint8_t*)0x7fff001fee32 = t567;
    *(uint8_t*)0x7fff001fee31 = t568;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180dbc179: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb6fb8940d686f4cc;

    // 0x180dbc180: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2822;

    // 0x180dbc191: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xed073d3dca427a0c;

    // 0x180dbc198: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2852;

    // 0x180dbc1a6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xed073d3dca427a0b;

    // 0x180dbc1b1: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v2877;

    // 0x180dbc1ce: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2901;

    // 0x180dbc1ec: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2897;

    // 0x180dbc1fa: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xa3b5c4befa1c95cd;

    // 0x180dbc20d: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xa3b5c4befa1c95ce;

    // 0x180dbc23d: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3043;

    // 0x180dbc248: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2990;

    // 0x180dbc25d: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x180dbc26c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t569;
    *(uint8_t*)0x7fff001fed9e = t570;
    *(uint8_t*)0x7fff001fed9d = t571;
    *(uint8_t*)0x7fff001fed9c = t572;
    *(uint8_t*)0x7fff001fed9b = t573;
    *(uint8_t*)0x7fff001fed9a = t574;
    *(uint8_t*)0x7fff001fed99 = t575;
    *(uint64_t*)0x7fff001fed98 = v3096;

    // 0x180dbc278: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t576;
    *(uint8_t*)0x7fff001feda6 = t577;
    *(uint8_t*)0x7fff001feda5 = t578;
    *(uint8_t*)0x7fff001feda4 = t579;
    *(uint8_t*)0x7fff001feda3 = t580;
    *(uint8_t*)0x7fff001feda2 = t581;
    *(uint8_t*)0x7fff001feda1 = t582;
    *(uint64_t*)0x7fff001feda0 = v3115;

    // 0x180dbc284: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v3128;

    // 0x180dbc290: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t583;
    *(uint8_t*)0x7fff001fed46 = t584;
    *(uint8_t*)0x7fff001fed45 = t585;
    *(uint8_t*)0x7fff001fed44 = t586;
    *(uint8_t*)0x7fff001fed43 = t587;
    *(uint8_t*)0x7fff001fed42 = t588;
    *(uint8_t*)0x7fff001fed41 = t589;
    *(uint64_t*)0x7fff001fed40 = v3141;

    // 0x180dbc29f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t590;
    *(uint8_t*)0x7fff001fed3e = t591;
    *(uint8_t*)0x7fff001fed3d = t592;
    *(uint8_t*)0x7fff001fed3c = t593;
    *(uint8_t*)0x7fff001fed3b = t594;
    *(uint8_t*)0x7fff001fed3a = t595;
    *(uint8_t*)0x7fff001fed39 = t596;
    *(uint64_t*)0x7fff001fed38 = v3154;

    // 0x180dbc2ae: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t597;
    *(uint8_t*)0x7fff001fed36 = t598;
    *(uint8_t*)0x7fff001fed35 = t599;
    *(uint8_t*)0x7fff001fed34 = t600;
    *(uint8_t*)0x7fff001fed33 = t601;
    *(uint8_t*)0x7fff001fed32 = t602;
    *(uint8_t*)0x7fff001fed31 = t603;
    *(uint64_t*)0x7fff001fed30 = v3167;

    // 0x180dbc2bd: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t604;
    *(uint8_t*)0x7fff001fed2e = t605;
    *(uint8_t*)0x7fff001fed2d = t606;
    *(uint8_t*)0x7fff001fed2c = t607;
    *(uint8_t*)0x7fff001fed2b = t608;
    *(uint8_t*)0x7fff001fed2a = t609;
    *(uint8_t*)0x7fff001fed29 = t610;
    *(uint64_t*)0x7fff001fed28 = v3180;

    // 0x180dbc2cc: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t611;
    *(uint8_t*)0x7fff001fed8e = t612;
    *(uint8_t*)0x7fff001fed8d = t613;
    *(uint8_t*)0x7fff001fed8c = t614;
    *(uint8_t*)0x7fff001fed8b = t615;
    *(uint8_t*)0x7fff001fed8a = t616;
    *(uint8_t*)0x7fff001fed89 = t617;
    *(uint64_t*)0x7fff001fed88 = v3193;

    // 0x180dbc2db: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t618;
    *(uint8_t*)0x7fff001fedd6 = t619;
    *(uint8_t*)0x7fff001fedd5 = t620;
    *(uint8_t*)0x7fff001fedd4 = t621;
    *(uint8_t*)0x7fff001fedd3 = t622;
    *(uint8_t*)0x7fff001fedd2 = t623;
    *(uint8_t*)0x7fff001fedd1 = t624;
    *(uint64_t*)0x7fff001fedd0 = v3206;

    // 0x180dbc2e7: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t625;
    *(uint8_t*)0x7fff001fecf6 = t626;
    *(uint8_t*)0x7fff001fecf5 = t627;
    *(uint8_t*)0x7fff001fecf4 = t628;
    *(uint8_t*)0x7fff001fecf3 = t629;
    *(uint8_t*)0x7fff001fecf2 = t630;
    *(uint8_t*)0x7fff001fecf1 = t631;
    *(uint64_t*)0x7fff001fecf0 = v3219;

    // 0x180dbc2f6: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3232;

    // 0x180dbc305: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t632;
    *(uint8_t*)0x7fff001fecfe = t633;
    *(uint8_t*)0x7fff001fecfd = t634;
    *(uint8_t*)0x7fff001fecfc = t635;
    *(uint8_t*)0x7fff001fecfb = t636;
    *(uint8_t*)0x7fff001fecfa = t637;
    *(uint8_t*)0x7fff001fecf9 = t638;
    *(uint64_t*)0x7fff001fecf8 = v3245;

    // 0x180dbc35e: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x180dbc387: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x180dbc3ae: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3415;

    // 0x180dbc3f9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3498;

    // 0x180dbc406: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v3532;

    // 0x180dbc422: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v3508;

    // 0x180dbc436: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc43d: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc44f: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3594;

    // 0x180dbc473: mov qword ptr [rbp - 0x198], r11
    *(uint64_t*)0x7fff001fec98 = v3703;

    // 0x180dbc47e: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v3723;

    // 0x180dbc48f: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc496: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc4a6: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc54b: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3858;

    // 0x180dbc5be: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc5ea: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4154;

    // 0x180dbc69b: mov qword ptr [rbp - 0x180], rdi
    *(uint64_t*)0x7fff001fecb0 = v4379;

    // 0x180dbc6d5: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4457;

    // 0x180dbc6e3: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4481;

    // 0x180dbc6f5: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc6fd: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc734: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v4606;

    // 0x180dbc742: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4626;

    // 0x180dbc74a: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc757: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc765: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc772: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc7c4: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccb = 0xd7;
    *(uint8_t*)0x7fff001fecca = 0x4a;
    *(uint8_t*)0x7fff001fecc9 = 0x18;
    *(uint64_t*)0x7fff001fecc8 = v4822;

    // 0x180dbc8af: mov qword ptr [rbp - 0x188], rbx
    *(uint64_t*)0x7fff001feca8 = v5091;

    // 0x180dbc904: cmp r11, rcx
    *(bytes<0>*)<sym> = t639;

    // 0x180dbc90f: and ecx, ebx
    *(bytes<0>*)<sym> = t640;

    // 0x180dbc914: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t641;
    *(uint8_t*)0x7fff001fed6e = t642;
    *(uint8_t*)0x7fff001fed6d = t643;
    *(uint8_t*)0x7fff001fed6c = t644;
    *(uint8_t*)0x7fff001fed6b = t645;
    *(uint8_t*)0x7fff001fed6a = t646;
    *(uint8_t*)0x7fff001fed69 = t647;
    *(uint64_t*)0x7fff001fed68 = v5208;

    // 0x180dbc964: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4479;

    // 0x180dbc9d8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbc9e5: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5461;

    // 0x180dbc9ef: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t648;
    *(uint8_t*)0x7fff001fecc6 = t649;
    *(uint8_t*)0x7fff001fecc5 = t650;
    *(uint8_t*)0x7fff001fecc4 = t651;
    *(uint8_t*)0x7fff001fecc3 = t652;
    *(uint8_t*)0x7fff001fecc2 = t653;
    *(uint8_t*)0x7fff001fecc1 = t654;
    *(uint64_t*)0x7fff001fecc0 = v5479;

    // 0x180dbca03: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5505;

    // 0x180dbca4b: mov qword ptr [rbp - 0x178], r8
    *(uint64_t*)0x7fff001fecb8 = v5596;

    // 0x180dbca9b: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v5678;

    // 0x180dbcb46: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v5858;

    // 0x180dbcb61: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5906;

    // 0x180dbcbaf: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbba9c035c399986a;

    // 0x180dbcbc6: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6015;

    // 0x180dbccdb: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v6349;

    // 0x180dbcd2b: cmp r12, rax
    *(bytes<0>*)<sym> = t655;

    // 0x180dbcd66: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = t656;
    *(uint8_t*)0x7fff001fecd6 = t657;
    *(uint8_t*)0x7fff001fecd5 = t658;
    *(uint8_t*)0x7fff001fecd4 = t659;
    *(uint8_t*)0x7fff001fecd3 = t660;
    *(uint8_t*)0x7fff001fecd2 = t661;
    *(uint8_t*)0x7fff001fecd1 = t662;
    *(uint64_t*)0x7fff001fecd0 = v6519;

    // 0x180dbcdba: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t663;
    *(uint8_t*)0x7fff001fedee = t664;
    *(uint8_t*)0x7fff001feded = t665;
    *(uint8_t*)0x7fff001fedec = t666;
    *(uint8_t*)0x7fff001fedeb = t667;
    *(uint8_t*)0x7fff001fedea = t668;
    *(uint8_t*)0x7fff001fede9 = t669;
    *(uint64_t*)0x7fff001fede8 = v6639;

    // 0x180dbce0e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6735;

    // 0x180dbce19: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t670;
    *(uint8_t*)0x7fff001fed66 = t671;
    *(uint8_t*)0x7fff001fed65 = t672;
    *(uint8_t*)0x7fff001fed64 = t673;
    *(uint8_t*)0x7fff001fed63 = t674;
    *(uint8_t*)0x7fff001fed62 = t675;
    *(uint8_t*)0x7fff001fed61 = t676;
    *(uint64_t*)0x7fff001fed60 = v6757;

    // 0x180dbce7a: cmp r11, rax
    *(bytes<0>*)<sym> = v6873;

    // 0x180dbce80: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180dbceb9: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v6989;

    // 0x180dbcec4: mov eax, r14d
    *(bytes<0>*)<sym> = t677;

    // 0x180dbcecd: and eax, r8d
    *(bytes<0>*)<sym> = t678;

    // 0x180dbced0: mov edx, r14d
    *(bytes<0>*)<sym> = t677;

    // 0x180dbced3: and edx, 0x16be392
    *(bytes<0>*)<sym> = t679;

    // 0x180dbced9: add edx, edx
    *(bytes<0>*)<sym> = t680;

    // 0x180dbcedb: lea r12d, [r14 + 0x216be392]
    *(bytes<0>*)<sym> = t681;

    // 0x180dbcee2: and r12d, r8d
    *(bytes<0>*)<sym> = t682;

    // 0x180dbcee5: neg edx
    *(bytes<0>*)<sym> = t683;

    // 0x180dbcee7: lea r10d, [r14 + rdx]
    *(bytes<0>*)<sym> = t684;

    // 0x180dbceeb: add r10d, 0x216be392
    *(bytes<0>*)<sym> = t685;

    // 0x180dbcef2: and r10d, r8d
    *(bytes<0>*)<sym> = t686;

    // 0x180dbcefc: mov edx, r11d
    *(bytes<0>*)<sym> = t687;

    // 0x180dbceff: and edx, r8d
    *(bytes<0>*)<sym> = t688;

    // 0x180dbcf11: and r15d, 0x34fbcbff
    *(bytes<0>*)<sym> = t689;

    // 0x180dbcf1b: cmp r10d, r12d
    *(bytes<0>*)<sym> = t690;

    // 0x180dbcf22: cmp r12d, eax
    *(bytes<0>*)<sym> = t691;

    // 0x180dbcf25: adc r11d, 0x1a7de5ff
    *(bytes<0>*)<sym> = t692;

    // 0x180dbcf2f: sub eax, r15d
    *(bytes<0>*)<sym> = t693;

    // 0x180dbcf32: sub eax, r14d
    *(bytes<0>*)<sym> = t694;

    // 0x180dbcf3f: and r12d, esi
    *(bytes<0>*)<sym> = t695;

    // 0x180dbcf49: and r11d, esi
    *(bytes<0>*)<sym> = t696;

    // 0x180dbcf4c: cmp r11d, edx
    *(bytes<0>*)<sym> = t697;

    // 0x180dbcf51: add r15d, r14d
    *(bytes<0>*)<sym> = t698;

    // 0x180dbcf54: neg r15d
    *(bytes<0>*)<sym> = t699;

    // 0x180dbcf57: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t700;

    // 0x180dbcf64: cmp r12d, r11d
    *(bytes<0>*)<sym> = t701;

    // 0x180dbcf6f: movzx eax, al
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x180dbcfc7: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t704;
    *(uint8_t*)0x7fff001fed3e = t705;
    *(uint8_t*)0x7fff001fed3d = t706;
    *(uint8_t*)0x7fff001fed3c = t707;
    *(uint8_t*)0x7fff001fed3b = t708;
    *(uint8_t*)0x7fff001fed3a = t709;
    *(uint8_t*)0x7fff001fed39 = t710;
    *(uint64_t*)0x7fff001fed38 = v7403;

    // 0x180dbd00f: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v7471;

    // 0x180dbd016: mov qword ptr [rbp - 0x158], rbx
    *(uint64_t*)0x7fff001fecd8 = v6627;

    // 0x180dbd02a: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t711;
    *(uint8_t*)0x7fff001fed6e = t712;
    *(uint8_t*)0x7fff001fed6d = t713;
    *(uint8_t*)0x7fff001fed6c = t714;
    *(uint8_t*)0x7fff001fed6b = t715;
    *(uint8_t*)0x7fff001fed6a = t716;
    *(uint8_t*)0x7fff001fed69 = t717;
    *(uint64_t*)0x7fff001fed68 = v7513;

    // 0x180dbd07e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t718;
    *(uint8_t*)0x7fff001fed36 = t719;
    *(uint8_t*)0x7fff001fed35 = t720;
    *(uint8_t*)0x7fff001fed34 = t721;
    *(uint8_t*)0x7fff001fed33 = t722;
    *(uint8_t*)0x7fff001fed32 = t723;
    *(uint8_t*)0x7fff001fed31 = t724;
    *(uint64_t*)0x7fff001fed30 = v7617;

    // 0x180dbd0d4: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7686;

    // 0x180dbd0de: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd107: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t725;
    *(uint8_t*)0x7fff001fed2e = t726;
    *(uint8_t*)0x7fff001fed2d = t727;
    *(uint8_t*)0x7fff001fed2c = t728;
    *(uint8_t*)0x7fff001fed2b = t729;
    *(uint8_t*)0x7fff001fed2a = t730;
    *(uint8_t*)0x7fff001fed29 = t731;
    *(uint64_t*)0x7fff001fed28 = v7795;

    // 0x180dbd144: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd14c: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd188: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd195: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd19e: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd1fe: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t732;
    *(uint8_t*)0x7fff001fed56 = t733;
    *(uint8_t*)0x7fff001fed55 = t734;
    *(uint8_t*)0x7fff001fed54 = t735;
    *(uint8_t*)0x7fff001fed53 = t736;
    *(uint8_t*)0x7fff001fed52 = t737;
    *(uint8_t*)0x7fff001fed51 = t738;
    *(uint64_t*)0x7fff001fed50 = v8140;

    // 0x180dbd213: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t739;
    *(uint8_t*)0x7fff001fedd6 = t740;
    *(uint8_t*)0x7fff001fedd5 = t741;
    *(uint8_t*)0x7fff001fedd4 = t742;
    *(uint8_t*)0x7fff001fedd3 = t743;
    *(uint8_t*)0x7fff001fedd2 = t744;
    *(uint8_t*)0x7fff001fedd1 = t745;
    *(uint64_t*)0x7fff001fedd0 = v8173;

    // 0x180dbd2c6: mov qword ptr [rbp - 0x150], r12
    *(uint64_t*)0x7fff001fece0 = v8346;

    // 0x180dbd32d: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v8522;

    // 0x180dbd347: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8556;

    // 0x180dbd355: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v8358;

    // 0x180dbd369: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8604;

    // 0x180dbd36d: mov dword ptr [rbp - 0x11c], r10d
    *(uint32_t*)0x7fff001fed14 = 0x7fff;

    // 0x180dbd37a: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8628;

    // 0x180dbd381: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v8507;

    // 0x180dbd39b: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8683;

    // 0x180dbd3b6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8725;

    // 0x180dbd3eb: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd3fc: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd40b: cmp dword ptr [rbp - 0x1c], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd449: mov dword ptr [rbp - 0x114], r10d
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x180dbd453: mov dword ptr [rbp - 0x118], r15d
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x180dbd469: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v8993;

    // 0x180dbd49e: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd4a9: cmp dword ptr [rbp - 0x120], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd4c6: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9141;

    // 0x180dbd4e2: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v9171;

    // 0x180dbd4f3: mov dword ptr [rbp - 4], eax
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x180dbd50d: shr dword ptr [rbp - 0x10], 0xf
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180dbd511: shr dword ptr [rbp - 0xa8], 0xf
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180dbd528: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd542: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd560: mov qword ptr [rsi + r8], r13
    *(uint64_t*)0x7fff001fec80 = v9344;

    // 0x180dbd577: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd5a1: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd5aa: cmp r9d, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd5dc: cmp r11d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dbd5eb: mov qword ptr [r9], r8
    *(uint8_t*)0x7fff001fee47 = t746;
    *(uint8_t*)0x7fff001fee46 = t747;
    *(uint8_t*)0x7fff001fee45 = t748;
    *(uint8_t*)0x7fff001fee44 = t749;
    *(uint8_t*)0x7fff001fee43 = t750;
    *(uint8_t*)0x7fff001fee42 = t751;
    *(uint8_t*)0x7fff001fee41 = t752;
    *(uint64_t*)0x7fff001fee40 = v9556;

    // 0x180dbd5f5: mov qword ptr [r9 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t753;
    *(uint8_t*)0x7fff001fee7e = t754;
    *(uint8_t*)0x7fff001fee7d = t755;
    *(uint8_t*)0x7fff001fee7c = t756;
    *(uint8_t*)0x7fff001fee7b = t757;
    *(uint8_t*)0x7fff001fee7a = t758;
    *(uint8_t*)0x7fff001fee79 = t759;
    *(uint64_t*)0x7fff001fee78 = v9569;

    // 0x180dbd600: mov qword ptr [r9 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9582;

    // 0x180dbd60b: mov qword ptr [r9 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t760;
    *(uint8_t*)0x7fff001feec6 = t761;
    *(uint8_t*)0x7fff001feec5 = t762;
    *(uint8_t*)0x7fff001feec4 = t763;
    *(uint8_t*)0x7fff001feec3 = t764;
    *(uint8_t*)0x7fff001feec2 = t765;
    *(uint8_t*)0x7fff001feec1 = t766;
    *(uint64_t*)0x7fff001feec0 = v9595;

    // 0x180dbd619: mov qword ptr [r9 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t767;
    *(uint8_t*)0x7fff001feee6 = t768;
    *(uint8_t*)0x7fff001feee5 = t769;
    *(uint8_t*)0x7fff001feee4 = t770;
    *(uint8_t*)0x7fff001feee3 = t771;
    *(uint8_t*)0x7fff001feee2 = t772;
    *(uint8_t*)0x7fff001feee1 = t773;
    *(uint64_t*)0x7fff001feee0 = v9608;

    // 0x180dbd627: mov qword ptr [r9 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t774;
    *(uint8_t*)0x7fff001feefe = t775;
    *(uint8_t*)0x7fff001feefd = t776;
    *(uint8_t*)0x7fff001feefc = t777;
    *(uint8_t*)0x7fff001feefb = t778;
    *(uint8_t*)0x7fff001feefa = t779;
    *(uint8_t*)0x7fff001feef9 = t780;
    *(uint64_t*)0x7fff001feef8 = v9621;

    // 0x180dbd635: mov qword ptr [r9 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t781;
    *(uint8_t*)0x7fff001fef0e = t782;
    *(uint8_t*)0x7fff001fef0d = t783;
    *(uint8_t*)0x7fff001fef0c = t784;
    *(uint8_t*)0x7fff001fef0b = t785;
    *(uint8_t*)0x7fff001fef0a = t786;
    *(uint8_t*)0x7fff001fef09 = t787;
    *(uint64_t*)0x7fff001fef08 = v9634;

    // 0x180dbd643: mov qword ptr [r9 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t788;
    *(uint8_t*)0x7fff001fef36 = t789;
    *(uint8_t*)0x7fff001fef35 = t790;
    *(uint8_t*)0x7fff001fef34 = t791;
    *(uint8_t*)0x7fff001fef33 = t792;
    *(uint8_t*)0x7fff001fef32 = t793;
    *(uint8_t*)0x7fff001fef31 = t794;
    *(uint64_t*)0x7fff001fef30 = v9647;

    // 0x180dbd64e: mov qword ptr [r9 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t795;
    *(uint8_t*)0x7fff001fef66 = t796;
    *(uint8_t*)0x7fff001fef65 = t797;
    *(uint8_t*)0x7fff001fef64 = t798;
    *(uint8_t*)0x7fff001fef63 = t799;
    *(uint8_t*)0x7fff001fef62 = t800;
    *(uint8_t*)0x7fff001fef61 = t801;
    *(uint64_t*)0x7fff001fef60 = v9660;

    // 0x180dbd75d: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t802;
    *(uint8_t*)0x7fff001fef7e = t803;
    *(uint8_t*)0x7fff001fef7d = t804;
    *(uint8_t*)0x7fff001fef7c = t805;
    *(uint8_t*)0x7fff001fef7b = t806;
    *(uint8_t*)0x7fff001fef7a = t807;
    *(uint8_t*)0x7fff001fef79 = t808;
    *(uint64_t*)0x7fff001fef78 = v9941;

    // 0x180dbd7d1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10075;

    // 0x180dbd831: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t809;
    *(uint8_t*)0x7fff001fefbe = t810;
    *(uint8_t*)0x7fff001fefbd = t811;
    *(uint8_t*)0x7fff001fefbc = t812;
    *(uint8_t*)0x7fff001fefbb = t813;
    *(uint8_t*)0x7fff001fefba = t814;
    *(uint8_t*)0x7fff001fefb9 = t815;
    *(uint64_t*)0x7fff001fefb8 = v10190;

    // 0x180dbd8cc: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x6f;
    *(uint8_t*)0x7fff001fefde = 0xa6;
    *(uint8_t*)0x7fff001fefdd = 0x72;
    *(uint8_t*)0x7fff001fefdc = 0x2;
    *(uint8_t*)0x7fff001fefdb = 0xf9;
    *(uint8_t*)0x7fff001fefda = 0xbd;
    *(uint8_t*)0x7fff001fefd9 = 0xf5;
    *(uint64_t*)0x7fff001fefd8 = v10357;

    // 0x18081bf6f: push rbp
    *(uint8_t*)0x7fff001fee37 = t816;
    *(uint8_t*)0x7fff001fee36 = t817;
    *(uint8_t*)0x7fff001fee35 = t818;
    *(uint8_t*)0x7fff001fee34 = t819;
    *(uint8_t*)0x7fff001fee33 = t820;
    *(uint8_t*)0x7fff001fee32 = t821;
    *(uint8_t*)0x7fff001fee31 = t822;
    *(uint64_t*)0x7fff001fee30 = v10508;

    // 0x18081c02c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10709;

    // 0x18081c03d: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t823;
    *(uint8_t*)0x7fff001fee2e = t824;
    *(uint8_t*)0x7fff001fee2d = t825;
    *(uint8_t*)0x7fff001fee2c = t826;
    *(uint8_t*)0x7fff001fee2b = t827;
    *(uint8_t*)0x7fff001fee2a = t828;
    *(uint8_t*)0x7fff001fee29 = t829;
    *(uint64_t*)0x7fff001fee28 = v10633;

    // 0x18081c063: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = t830;
    *(uint8_t*)0x7fff001fec4e = t831;
    *(uint8_t*)0x7fff001fec4d = t832;
    *(uint8_t*)0x7fff001fec4c = t833;
    *(uint8_t*)0x7fff001fec4b = t834;
    *(uint8_t*)0x7fff001fec4a = t835;
    *(uint8_t*)0x7fff001fec49 = t836;
    *(uint64_t*)0x7fff001fec48 = v10682;

    // 0x18081c07d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10818;

    // 0x18081c0c5: cmp r9, rcx
    *(bytes<0>*)<sym> = t837;

    // 0x18081c0cc: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v10922;

    // 0x18081c0d8: and ecx, esi
    *(bytes<0>*)<sym> = t838;

    // 0x18081c0e1: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t839;
    *(uint8_t*)0x7fff001fec66 = t840;
    *(uint8_t*)0x7fff001fec65 = t841;
    *(uint8_t*)0x7fff001fec64 = t842;
    *(uint8_t*)0x7fff001fec63 = t843;
    *(uint8_t*)0x7fff001fec62 = t844;
    *(uint8_t*)0x7fff001fec61 = t845;
    *(uint64_t*)0x7fff001fec60 = v10940;

    // 0x18081c0f2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9e8e06fd4c4cb2f5;

    // 0x18081c109: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9e8e06fd4c4cb2f6;

    // 0x18081c11d: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v10999;

    // 0x18081c13d: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v10537;

    // 0x18081c15f: mov qword ptr [rbp - 0x348], r12
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x7f;
    *(uint8_t*)0x7fff001feaec = 0xff;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x1f;
    *(uint8_t*)0x7fff001feae9 = 0xee;
    *(uint64_t*)0x7fff001feae8 = v9949;

    // 0x18081c16b: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = t846;
    *(uint8_t*)0x7fff001fead6 = t847;
    *(uint8_t*)0x7fff001fead5 = t848;
    *(uint8_t*)0x7fff001fead4 = t849;
    *(uint8_t*)0x7fff001fead3 = t850;
    *(uint8_t*)0x7fff001fead2 = t851;
    *(uint8_t*)0x7fff001fead1 = t852;
    *(uint64_t*)0x7fff001fead0 = v11103;

    // 0x18081c176: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = t853;
    *(uint8_t*)0x7fff001feb6e = t854;
    *(uint8_t*)0x7fff001feb6d = t855;
    *(uint8_t*)0x7fff001feb6c = t856;
    *(uint8_t*)0x7fff001feb6b = t857;
    *(uint8_t*)0x7fff001feb6a = t858;
    *(uint8_t*)0x7fff001feb69 = t859;
    *(uint64_t*)0x7fff001feb68 = v11122;

    // 0x18081c182: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t860;
    *(uint8_t*)0x7fff001fedce = t861;
    *(uint8_t*)0x7fff001fedcd = t862;
    *(uint8_t*)0x7fff001fedcc = t863;
    *(uint8_t*)0x7fff001fedcb = t864;
    *(uint8_t*)0x7fff001fedca = t865;
    *(uint8_t*)0x7fff001fedc9 = t866;
    *(uint64_t*)0x7fff001fedc8 = v11135;

    // 0x18081c18b: mov qword ptr [rbp - 0x268], rcx
    *(uint64_t*)0x7fff001febc8 = v11148;

    // 0x18081c19a: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t867;
    *(uint8_t*)0x7fff001fec3e = t868;
    *(uint8_t*)0x7fff001fec3d = t869;
    *(uint8_t*)0x7fff001fec3c = t870;
    *(uint8_t*)0x7fff001fec3b = t871;
    *(uint8_t*)0x7fff001fec3a = t872;
    *(uint8_t*)0x7fff001fec39 = t873;
    *(uint64_t*)0x7fff001fec38 = v11161;

    // 0x18081c1a9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11174;

    // 0x18081c1b5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t874;
    *(uint8_t*)0x7fff001fedd6 = t875;
    *(uint8_t*)0x7fff001fedd5 = t876;
    *(uint8_t*)0x7fff001fedd4 = t877;
    *(uint8_t*)0x7fff001fedd3 = t878;
    *(uint8_t*)0x7fff001fedd2 = t879;
    *(uint8_t*)0x7fff001fedd1 = t880;
    *(uint64_t*)0x7fff001fedd0 = v11187;

    // 0x18081c1c1: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t881;
    *(uint8_t*)0x7fff001fed16 = t882;
    *(uint8_t*)0x7fff001fed15 = t883;
    *(uint8_t*)0x7fff001fed14 = t884;
    *(uint8_t*)0x7fff001fed13 = t885;
    *(uint8_t*)0x7fff001fed12 = t886;
    *(uint8_t*)0x7fff001fed11 = t887;
    *(uint64_t*)0x7fff001fed10 = v11200;

    // 0x18081c1d0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t888;
    *(uint8_t*)0x7fff001fee26 = t889;
    *(uint8_t*)0x7fff001fee25 = t890;
    *(uint8_t*)0x7fff001fee24 = t891;
    *(uint8_t*)0x7fff001fee23 = t892;
    *(uint8_t*)0x7fff001fee22 = t893;
    *(uint8_t*)0x7fff001fee21 = t894;
    *(uint64_t*)0x7fff001fee20 = v11213;

    // 0x18081c1dc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t895;
    *(uint8_t*)0x7fff001fed6e = t896;
    *(uint8_t*)0x7fff001fed6d = t897;
    *(uint8_t*)0x7fff001fed6c = t898;
    *(uint8_t*)0x7fff001fed6b = t899;
    *(uint8_t*)0x7fff001fed6a = t900;
    *(uint8_t*)0x7fff001fed69 = t901;
    *(uint64_t*)0x7fff001fed68 = v11226;

    // 0x18081c1eb: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x60;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x4;
    *(uint64_t*)0x7fff001fec30 = v11239;

    // 0x18081c1fa: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = t902;
    *(uint8_t*)0x7fff001feb7e = t903;
    *(uint8_t*)0x7fff001feb7d = t904;
    *(uint8_t*)0x7fff001feb7c = t905;
    *(uint8_t*)0x7fff001feb7b = t906;
    *(uint8_t*)0x7fff001feb7a = t907;
    *(uint8_t*)0x7fff001feb79 = t908;
    *(uint64_t*)0x7fff001feb78 = v11252;

    // 0x18081c209: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t909;
    *(uint8_t*)0x7fff001fec2e = t910;
    *(uint8_t*)0x7fff001fec2d = t911;
    *(uint8_t*)0x7fff001fec2c = t912;
    *(uint8_t*)0x7fff001fec2b = t913;
    *(uint8_t*)0x7fff001fec2a = t914;
    *(uint8_t*)0x7fff001fec29 = t915;
    *(uint64_t*)0x7fff001fec28 = v11265;

    // 0x18081c218: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v11278;

    // 0x18081c227: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = t916;
    *(uint8_t*)0x7fff001feae6 = t917;
    *(uint8_t*)0x7fff001feae5 = t918;
    *(uint8_t*)0x7fff001feae4 = t919;
    *(uint8_t*)0x7fff001feae3 = t920;
    *(uint8_t*)0x7fff001feae2 = t921;
    *(uint8_t*)0x7fff001feae1 = t922;
    *(uint64_t*)0x7fff001feae0 = v11291;

    // 0x18081c236: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v11304;

    // 0x18081c25b: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0x6f;
    *(uint8_t*)0x7fff001fec5e = 0xa6;
    *(uint8_t*)0x7fff001fec5d = 0x72;
    *(uint8_t*)0x7fff001fec5c = 0x2;
    *(uint8_t*)0x7fff001fec5b = 0xf9;
    *(uint8_t*)0x7fff001fec5a = 0xbd;
    *(uint8_t*)0x7fff001fec59 = 0xf5;
    *(uint64_t*)0x7fff001fec58 = v11017;

    // 0x18081c262: mov qword ptr [rbp - 0x140], rbx
    *(uint64_t*)0x7fff001fecf0 = v10562;

    // 0x18081c2a4: mov qword ptr [rbp - 0x130], r11
    *(uint64_t*)0x7fff001fed00 = v11408;

    // 0x18081c2f4: mov qword ptr [rbp - 0x178], r12
    *(uint64_t*)0x7fff001fecb8 = v11442;

    // 0x18081c32a: mov qword ptr [rbp - 0x1b8], r9
    *(uint64_t*)0x7fff001fec78 = v11498;

    // 0x18081c38c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c3a2: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11610;

    // 0x18081c3b6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v11732;

    // 0x18081c3e0: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v11707;

    // 0x18081c461: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v11926;

    // 0x18081c4a4: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v12006;

    // 0x18081c4f2: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v12107;

    // 0x18081c506: mov qword ptr [rbp - 0x1c8], rdx
    *(uint64_t*)0x7fff001fec68 = v12136;

    // 0x18081c50f: mov qword ptr [rbp - 0x270], rbx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v11813;

    // 0x18081c51a: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c53b: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c548: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c575: mov dword ptr [rbp - 0xb8], r9d
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18081c59b: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v12337;

    // 0x18081c5a8: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v10995;

    // 0x18081c5b6: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v12400;

    // 0x18081c5cf: mov edx, eax
    *(bytes<0>*)<sym> = t923;

    // 0x18081c5d4: shl edx, 5
    *(bytes<0>*)<sym> = t924;

    // 0x18081c5d7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t925;
    *(uint8_t*)0x7fff001fed56 = t926;
    *(uint8_t*)0x7fff001fed55 = t927;
    *(uint8_t*)0x7fff001fed54 = t928;
    *(uint8_t*)0x7fff001fed53 = t929;
    *(uint8_t*)0x7fff001fed52 = t930;
    *(uint8_t*)0x7fff001fed51 = t931;
    *(uint64_t*)0x7fff001fed50 = v12429;

    // 0x18081c5e0: and esi, 0x3ffffe0
    *(bytes<0>*)<sym> = t932;

    // 0x18081c5ea: lea edi, [rdx + r13]
    *(bytes<0>*)<sym> = t933;

    // 0x18081c5ee: and edi, r11d
    *(bytes<0>*)<sym> = t934;

    // 0x18081c5f1: lea eax, [rdx + r13]
    *(bytes<0>*)<sym> = t933;

    // 0x18081c5f5: add eax, 9
    *(bytes<0>*)<sym> = t935;

    // 0x18081c5f8: and eax, r11d
    *(bytes<0>*)<sym> = t936;

    // 0x18081c608: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t937;
    *(uint8_t*)0x7fff001feb76 = t938;
    *(uint8_t*)0x7fff001feb75 = t939;
    *(uint8_t*)0x7fff001feb74 = t940;
    *(uint8_t*)0x7fff001feb73 = t941;
    *(uint8_t*)0x7fff001feb72 = t942;
    *(uint8_t*)0x7fff001feb71 = t943;
    *(uint64_t*)0x7fff001feb70 = v12426;

    // 0x18081c613: mov edx, r10d
    *(bytes<0>*)<sym> = t944;

    // 0x18081c616: and edx, r11d
    *(bytes<0>*)<sym> = t945;

    // 0x18081c61b: mov dword ptr [rbp - 0xf8], edi
    *(uint8_t*)0x7fff001fed3b = t946;
    *(uint8_t*)0x7fff001fed3a = t947;
    *(uint8_t*)0x7fff001fed39 = t948;
    *(uint32_t*)0x7fff001fed38 = v12462;

    // 0x18081c621: cmp esi, edi
    *(bytes<0>*)<sym> = t949;

    // 0x18081c626: add r9d, ecx
    *(bytes<0>*)<sym> = t950;

    // 0x18081c629: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t951;
    *(uint8_t*)0x7fff001fed46 = t952;
    *(uint8_t*)0x7fff001fed45 = t953;
    *(uint8_t*)0x7fff001fed44 = t954;
    *(uint8_t*)0x7fff001fed43 = t955;
    *(uint8_t*)0x7fff001fed42 = t956;
    *(uint8_t*)0x7fff001fed41 = t957;
    *(uint64_t*)0x7fff001fed40 = v12514;

    // 0x18081c630: lea esi, [r9 + r10]
    *(bytes<0>*)<sym> = t958;

    // 0x18081c634: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t959;
    *(uint8_t*)0x7fff001fedbe = t960;
    *(uint8_t*)0x7fff001fedbd = t961;
    *(uint8_t*)0x7fff001fedbc = t962;
    *(uint8_t*)0x7fff001fedbb = t963;
    *(uint8_t*)0x7fff001fedba = t964;
    *(uint8_t*)0x7fff001fedb9 = t965;
    *(uint64_t*)0x7fff001fedb8 = v12577;

    // 0x18081c638: and esi, r11d
    *(bytes<0>*)<sym> = t966;

    // 0x18081c63d: cmp eax, edi
    *(bytes<0>*)<sym> = t967;

    // 0x18081c642: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t968;
    *(uint8_t*)0x7fff001fed4e = t969;
    *(uint8_t*)0x7fff001fed4d = t970;
    *(uint8_t*)0x7fff001fed4c = t971;
    *(uint8_t*)0x7fff001fed4b = t972;
    *(uint8_t*)0x7fff001fed4a = t973;
    *(uint8_t*)0x7fff001fed49 = t974;
    *(uint64_t*)0x7fff001fed48 = v12557;

    // 0x18081c649: adc edi, r10d
    *(bytes<0>*)<sym> = t975;

    // 0x18081c660: add r8d, edi
    *(bytes<0>*)<sym> = t976;

    // 0x18081c663: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t977;
    *(uint8_t*)0x7fff001fed5e = t978;
    *(uint8_t*)0x7fff001fed5d = t979;
    *(uint8_t*)0x7fff001fed5c = t980;
    *(uint8_t*)0x7fff001fed5b = t981;
    *(uint8_t*)0x7fff001fed5a = t982;
    *(uint8_t*)0x7fff001fed59 = t983;
    *(uint64_t*)0x7fff001fed58 = v12663;

    // 0x18081c66a: and esi, r11d
    *(bytes<0>*)<sym> = t984;

    // 0x18081c66f: mov dword ptr [rbp - 0x1c], ebx
    *(uint8_t*)0x7fff001fee17 = t985;
    *(uint8_t*)0x7fff001fee16 = t986;
    *(uint8_t*)0x7fff001fee15 = t987;
    *(uint8_t*)0x7fff001fee14 = t988;
    *(uint32_t*)0x7fff001fee14 = v12590;

    // 0x18081c672: cmp edx, ebx
    *(bytes<0>*)<sym> = t989;

    // 0x18081c67a: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t990;

    // 0x18081c684: and edx, ecx
    *(bytes<0>*)<sym> = t991;

    // 0x18081c686: or edx, edi
    *(bytes<0>*)<sym> = t992;

    // 0x18081c688: mov dword ptr [rbp - 0x138], edx
    *(uint8_t*)0x7fff001fecfb = t993;
    *(uint8_t*)0x7fff001fecfa = t994;
    *(uint8_t*)0x7fff001fecf9 = t995;
    *(uint32_t*)0x7fff001fecf8 = v12738;

    // 0x18081c68e: cmp esi, ebx
    *(bytes<0>*)<sym> = t996;

    // 0x18081c696: movzx ecx, cx
    *(bytes<0>*)<sym> = t997;
    *(bytes<0>*)<sym> = t998;

    // 0x18081c6c9: mov qword ptr [rbp - 0x1f0], rcx
    *(uint64_t*)0x7fff001fec40 = v12830;

    // 0x18081c6dd: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18081c6e8: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12869;

    // 0x18081c6f7: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfe;

    // 0x18081c6fd: cmp al, dl
    *(bytes<0>*)<sym> = 0x6;

    // 0x18081c6ff: mov esi, ebx
    *(bytes<0>*)<sym> = t999;

    // 0x18081c705: cmp al, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x18081c70a: lea edi, [rsi + 3]
    *(bytes<0>*)<sym> = t1000;

    // 0x18081c714: mov r8d, ecx
    *(bytes<0>*)<sym> = t1001;

    // 0x18081c720: test sil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x18081c728: cmp dil, 3
    *(bytes<0>*)<sym> = t1002;

    // 0x18081c731: cmp r8b, dil
    *(bytes<0>*)<sym> = t1003;

    // 0x18081c737: cmp dl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x18081c760: mov dword ptr [rbp - 0x2ac], r8d
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x18081c76c: mov qword ptr [rbp - 0x340], rsi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v13122;

    // 0x18081c7aa: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v13181;

    // 0x18081c7cf: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c7da: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c802: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v13240;

    // 0x18081c81a: mov qword ptr [rbp - 0x338], r10
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v13258;

    // 0x18081c82c: mov dword ptr [rbp - 0x90], r14d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18081c83f: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c84d: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c85f: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c86f: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c8cd: mov dword ptr [rbp - 0x260], ecx
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x18081c8e3: mov dword ptr [rbp - 0x258], ecx
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x18081c904: mov qword ptr [rbp - 0x1b0], r14
    *(uint64_t*)0x7fff001fec80 = v13731;

    // 0x18081c915: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c981: cmp dword ptr [rbp - 0x260], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c98a: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c996: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c9aa: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081c9e8: cmp ax, cx
    *(bytes<0>*)<sym> = 0xc9;

    // 0x18081c9f9: cmp ax, 0x4a
    *(bytes<0>*)<sym> = 0xffb7;

    // 0x18081ca21: cmp r14w, di
    *(bytes<0>*)<sym> = 0x49;

    // 0x18081ca4f: cmp si, cx
    *(bytes<0>*)<sym> = 0xf9da;

    // 0x18081ca66: cmp cx, di
    *(bytes<0>*)<sym> = 0x4d7;

    // 0x18081ca74: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x4d7;

    // 0x18081cae8: cmp bx, si
    *(bytes<0>*)<sym> = 0x2;

    // 0x18081caf4: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081cb05: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081cb0d: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081cb4b: mov dword ptr [rbp - 0x1b0], ecx
    *(uint32_t*)0x7fff001fec80 = 0x2e01b82;

    // 0x18081cba7: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0xfe6f;

    // 0x18081cbf9: cmp dword ptr [rbp - 0x1b0], r14d
    *(bytes<0>*)<sym> = 0x2874000;

    // 0x18081cc03: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0xffdd4000;

    // 0x18081cc0f: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0xfa10;

    // 0x18081cc65: cmp r9w, cx
    *(bytes<0>*)<sym> = 0xfbc0;

    // 0x18081cc7d: cmp bx, si
    *(bytes<0>*)<sym> = 0x1f;

    // 0x18081ccae: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x4cf;

    // 0x18081ccc6: cmp di, dx
    *(bytes<0>*)<sym> = 0xffe6;

    // 0x18081cd14: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081cd3b: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081cd42: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081cda1: cmp bl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081cda8: cmp bl, dl
    *(bytes<0>*)<sym> = 0x3;

    // 0x18081ce0c: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081ce17: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081ce48: cmp r9b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081ce52: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081ce60: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081ce6c: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081ce9b: mov qword ptr [rbp - 0x328], r15
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v15747;

    // 0x18081ceca: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081ced6: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081ceea: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081cef1: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081cf23: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v16335;

    // 0x18081cf36: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x2;
    *(uint8_t*)0x7fff001fec81 = 0x34;
    *(uint64_t*)0x7fff001fec80 = v16354;

    // 0x18081cf43: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x11;
    *(uint8_t*)0x7fff001febd2 = 0xa6;
    *(uint8_t*)0x7fff001febd1 = 0x7c;
    *(uint64_t*)0x7fff001febd0 = v16350;

    // 0x18081cf61: mov dword ptr [rbp - 0x164], edi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x46;
    *(uint32_t*)0x7fff001feccc = 0x46;

    // 0x18081cf69: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x4cf;

    // 0x18081cf7f: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x11;
    *(uint8_t*)0x7fff001fec42 = 0xa6;
    *(uint8_t*)0x7fff001fec41 = 0x7c;
    *(uint64_t*)0x7fff001fec40 = v16488;

    // 0x18081cfb5: cmp rdi, rdx
    *(bytes<0>*)<sym> = t1004;

    // 0x18081cfb8: mov esi, ecx
    *(bytes<0>*)<sym> = t1005;

    // 0x18081cfba: adc esi, -1
    *(bytes<0>*)<sym> = t1006;

    // 0x18081cfd1: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = t1007;
    *(uint8_t*)0x7fff001febe6 = t1008;
    *(uint8_t*)0x7fff001febe5 = t1009;
    *(uint8_t*)0x7fff001febe4 = t1010;
    *(uint8_t*)0x7fff001febe3 = t1011;
    *(uint8_t*)0x7fff001febe2 = t1012;
    *(uint8_t*)0x7fff001febe1 = t1013;
    *(uint64_t*)0x7fff001febe0 = v16568;

    // 0x18081d001: cmp r9, rax
    *(bytes<0>*)<sym> = t1014;

    // 0x18081d004: mov eax, ecx
    *(bytes<0>*)<sym> = t1005;

    // 0x18081d006: adc eax, 0
    *(bytes<0>*)<sym> = t1015;

    // 0x18081d009: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18081d00d: adc eax, -1
    *(bytes<0>*)<sym> = t1016;

    // 0x18081d01d: cmp r11, r9
    *(bytes<0>*)<sym> = t1017;

    // 0x18081d023: adc r11d, 0
    *(bytes<0>*)<sym> = t1018;

    // 0x18081d027: shr r11d, 0x1a
    *(bytes<0>*)<sym> = t1019;

    // 0x18081d02b: and r11d, 1
    *(bytes<0>*)<sym> = t1020;

    // 0x18081d035: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = t1021;
    *(uint8_t*)0x7fff001febee = t1022;
    *(uint8_t*)0x7fff001febed = t1023;
    *(uint8_t*)0x7fff001febec = t1024;
    *(uint8_t*)0x7fff001febeb = t1025;
    *(uint8_t*)0x7fff001febea = t1026;
    *(uint8_t*)0x7fff001febe9 = t1027;
    *(uint64_t*)0x7fff001febe8 = v16751;

    // 0x18081d045: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t1028;
    *(uint8_t*)0x7fff001fed1e = t1029;
    *(uint8_t*)0x7fff001fed1d = t1030;
    *(uint8_t*)0x7fff001fed1c = t1031;
    *(uint8_t*)0x7fff001fed1b = t1032;
    *(uint8_t*)0x7fff001fed1a = t1033;
    *(uint8_t*)0x7fff001fed19 = t1034;
    *(uint64_t*)0x7fff001fed18 = v16785;

    // 0x18081d04e: cmp rdi, rsi
    *(bytes<0>*)<sym> = t1035;

    // 0x18081d054: mov qword ptr [rbp - 0x240], rbx
    *(uint64_t*)0x7fff001febf0 = v16818;

    // 0x18081d05b: cmp r8, 1
    *(bytes<0>*)<sym> = t1036;

    // 0x18081d05f: adc r10d, -1
    *(bytes<0>*)<sym> = t1037;

    // 0x18081d063: sub r10d, ecx
    *(bytes<0>*)<sym> = t1038;

    // 0x18081d066: mov qword ptr [rbp - 0x238], r10
    *(uint8_t*)0x7fff001febff = t1039;
    *(uint8_t*)0x7fff001febfe = t1040;
    *(uint8_t*)0x7fff001febfd = t1041;
    *(uint8_t*)0x7fff001febfc = t1042;
    *(uint8_t*)0x7fff001febfb = t1043;
    *(uint8_t*)0x7fff001febfa = t1044;
    *(uint8_t*)0x7fff001febf9 = t1045;
    *(uint64_t*)0x7fff001febf8 = v16849;

    // 0x18081d06d: lea ecx, [r10 + rbx]
    *(bytes<0>*)<sym> = t1046;

    // 0x18081d071: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t1047;
    *(uint8_t*)0x7fff001fec6e = t1048;
    *(uint8_t*)0x7fff001fec6d = t1049;
    *(uint8_t*)0x7fff001fec6c = t1050;
    *(uint8_t*)0x7fff001fec6b = t1051;
    *(uint8_t*)0x7fff001fec6a = t1052;
    *(uint8_t*)0x7fff001fec69 = t1053;
    *(uint64_t*)0x7fff001fec68 = v16869;

    // 0x18081d07a: shr edi, 0x1a
    *(bytes<0>*)<sym> = t1054;

    // 0x18081d07d: and edi, 1
    *(bytes<0>*)<sym> = t1055;

    // 0x18081d182: movzx ebx, dil
    *(bytes<0>*)<sym> = t1056;
    *(bytes<0>*)<sym> = t1057;

    // 0x18081d186: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t1058;
    *(uint8_t*)0x7fff001fedfe = t1059;
    *(uint8_t*)0x7fff001fedfd = t1060;
    *(uint8_t*)0x7fff001fedfc = t1061;
    *(uint8_t*)0x7fff001fedfb = t1062;
    *(uint8_t*)0x7fff001fedfa = t1063;
    *(uint8_t*)0x7fff001fedf9 = t1064;
    *(uint64_t*)0x7fff001fedf8 = v17221;

    // 0x18081d1f4: lea ecx, [r14 + r13]
    *(bytes<0>*)<sym> = t1065;

    // 0x18081d1f8: add ecx, 0xa
    *(bytes<0>*)<sym> = t1066;

    // 0x18081d200: and ecx, eax
    *(bytes<0>*)<sym> = t1067;

    // 0x18081d204: cmp ecx, 0xa
    *(bytes<0>*)<sym> = t1068;

    // 0x18081d20e: add eax, edx
    *(bytes<0>*)<sym> = t1069;

    // 0x18081d21c: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t1070;

    // 0x18081d225: and edi, edx
    *(bytes<0>*)<sym> = t1071;

    // 0x18081d22e: add edi, eax
    *(bytes<0>*)<sym> = t1072;

    // 0x18081d237: add edi, r15d
    *(bytes<0>*)<sym> = t1073;

    // 0x18081d270: lea ecx, [r14 + r13]
    *(bytes<0>*)<sym> = t1065;

    // 0x18081d274: add ecx, 0xb
    *(bytes<0>*)<sym> = t1074;

    // 0x18081d27b: mov qword ptr [rbp - 0x320], rdx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v17510;

    // 0x18081d288: and ecx, r9d
    *(bytes<0>*)<sym> = t1075;

    // 0x18081d28b: cmp ecx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t1076;

    // 0x18081d298: adc r14d, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t1077;

    // 0x18081d2a9: and edx, r9d
    *(bytes<0>*)<sym> = t1078;

    // 0x18081d2ac: cmp edx, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t1079;

    // 0x18081d2b5: movzx edx, dx
    *(bytes<0>*)<sym> = t1080;
    *(bytes<0>*)<sym> = t1081;

    // 0x18081d38b: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = t1082;
    *(uint8_t*)0x7fff001febde = t1083;
    *(uint8_t*)0x7fff001febdd = t1084;
    *(uint8_t*)0x7fff001febdc = t1085;
    *(uint8_t*)0x7fff001febdb = t1086;
    *(uint8_t*)0x7fff001febda = t1087;
    *(uint8_t*)0x7fff001febd9 = t1088;
    *(uint64_t*)0x7fff001febd8 = v17830;

    // 0x18081d3a4: mov qword ptr [rbp - 0x310], r14
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v17857;

    // 0x18081d3af: mov qword ptr [rbp - 0x308], r15
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v17872;

    // 0x18081d3ba: mov qword ptr [rbp - 0x330], r8
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v17887;

    // 0x18081d3ef: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v17928;

    // 0x18081d411: mov dword ptr [rax + r9], ecx
    *(uint8_t*)0x7fff001fede7 = 0x11;
    *(uint8_t*)0x7fff001fede6 = 0xa6;
    *(uint8_t*)0x7fff001fede5 = 0x7c;
    *(uint8_t*)0x7fff001fede4 = 0x4e;
    *(uint32_t*)0x7fff001fede4 = 0x11a67c4e;

    // 0x18081d495: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v18107;

    // 0x18081d49f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v18125;

    // 0x18081d4ba: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081d4fd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081d53d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081d583: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x3e;
    *(uint8_t*)0x7fff001febe6 = 0xa6;
    *(uint8_t*)0x7fff001febe5 = 0xad;
    *(uint8_t*)0x7fff001febe4 = 0xdb;
    *(uint8_t*)0x7fff001febe3 = 0x25;
    *(uint8_t*)0x7fff001febe2 = 0x6e;
    *(uint8_t*)0x7fff001febe1 = 0xec;
    *(uint64_t*)0x7fff001febe0 = v18401;

    // 0x18081d60b: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v18558;

    // 0x18081d64e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xfd;
    *(uint8_t*)0x7fff001fed2e = 0xc8;
    *(uint8_t*)0x7fff001fed2d = 0xd3;
    *(uint8_t*)0x7fff001fed2c = 0x49;
    *(uint64_t*)0x7fff001fed28 = v18638;

    // 0x18081d659: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v18343;

    // 0x18081d747: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001feb1f = 0x62;
    *(uint8_t*)0x7fff001feb1e = 0x56;
    *(uint8_t*)0x7fff001feb1d = 0xc3;
    *(uint8_t*)0x7fff001feb1c = 0x73;
    *(uint8_t*)0x7fff001feb1b = 0x49;
    *(uint8_t*)0x7fff001feb1a = 0x1f;
    *(uint8_t*)0x7fff001feb19 = 0xed;
    *(uint64_t*)0x7fff001feb18 = v18919;

    // 0x18081d74e: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v18773;

    // 0x18081d78f: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v18861;

    // 0x18081d7ac: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v17981;

    // 0x18081d7c6: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = t1089;
    *(uint8_t*)0x7fff001feb36 = t1090;
    *(uint8_t*)0x7fff001feb35 = t1091;
    *(uint8_t*)0x7fff001feb34 = t1092;
    *(uint8_t*)0x7fff001feb33 = t1093;
    *(uint8_t*)0x7fff001feb32 = t1094;
    *(uint8_t*)0x7fff001feb31 = t1095;
    *(uint64_t*)0x7fff001feb30 = v19091;

    // 0x18081d805: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = t1096;
    *(uint8_t*)0x7fff001feb3e = t1097;
    *(uint8_t*)0x7fff001feb3d = t1098;
    *(uint8_t*)0x7fff001feb3c = t1099;
    *(uint8_t*)0x7fff001feb3b = t1100;
    *(uint8_t*)0x7fff001feb3a = t1101;
    *(uint8_t*)0x7fff001feb39 = t1102;
    *(uint64_t*)0x7fff001feb38 = v19180;

    // 0x18081d82e: cmp r9, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081d835: cmp r9, rdx
    *(bytes<0>*)<sym> = v19236;

    // 0x18081d850: mov r14d, r11d
    *(bytes<0>*)<sym> = t1103;

    // 0x18081d86c: cmp r14, r15
    *(bytes<0>*)<sym> = t1104;

    // 0x18081d873: cmp r15, r9
    *(bytes<0>*)<sym> = t1105;

    // 0x18081d876: sbb r13d, 0
    *(bytes<0>*)<sym> = t1106;

    // 0x18081d8a0: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t1107;
    *(uint8_t*)0x7fff001fec7e = t1108;
    *(uint8_t*)0x7fff001fec7d = t1109;
    *(uint8_t*)0x7fff001fec7c = t1110;
    *(uint8_t*)0x7fff001fec7b = t1111;
    *(uint8_t*)0x7fff001fec7a = t1112;
    *(uint8_t*)0x7fff001fec79 = t1113;
    *(uint64_t*)0x7fff001fec78 = v19423;

    // 0x18081d8be: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = t1114;
    *(uint8_t*)0x7fff001feb46 = t1115;
    *(uint8_t*)0x7fff001feb45 = t1116;
    *(uint8_t*)0x7fff001feb44 = t1117;
    *(uint8_t*)0x7fff001feb43 = t1118;
    *(uint8_t*)0x7fff001feb42 = t1119;
    *(uint8_t*)0x7fff001feb41 = t1120;
    *(uint64_t*)0x7fff001feb40 = v19478;

    // 0x18081d8f7: and r14d, r15d
    *(bytes<0>*)<sym> = t1121;

    // 0x18081d908: cmp r9, rcx
    *(bytes<0>*)<sym> = t1122;

    // 0x18081d90b: adc eax, r13d
    *(bytes<0>*)<sym> = t1123;

    // 0x18081d911: cmp r9, rdx
    *(bytes<0>*)<sym> = t1124;

    // 0x18081d914: sbb eax, r14d
    *(bytes<0>*)<sym> = t1125;

    // 0x18081d92f: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = t1126;
    *(uint8_t*)0x7fff001febce = t1127;
    *(uint8_t*)0x7fff001febcd = t1128;
    *(uint8_t*)0x7fff001febcc = t1129;
    *(uint8_t*)0x7fff001febcb = t1130;
    *(uint8_t*)0x7fff001febca = t1131;
    *(uint8_t*)0x7fff001febc9 = t1132;
    *(uint64_t*)0x7fff001febc8 = v19655;

    // 0x18081d944: cmp rax, 0x27
    *(bytes<0>*)<sym> = t1133;

    // 0x18081d94f: adc ecx, dword ptr [rbp - 0x240]
    *(bytes<0>*)<sym> = t1134;

    // 0x18081d96e: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t1135;
    *(uint8_t*)0x7fff001fec6e = t1136;
    *(uint8_t*)0x7fff001fec6d = t1137;
    *(uint8_t*)0x7fff001fec6c = t1138;
    *(uint8_t*)0x7fff001fec6b = t1139;
    *(uint8_t*)0x7fff001fec6a = t1140;
    *(uint8_t*)0x7fff001fec69 = t1141;
    *(uint64_t*)0x7fff001fec68 = v19733;

    // 0x18081d9a8: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = t1142;
    *(uint8_t*)0x7fff001fec3e = t1143;
    *(uint8_t*)0x7fff001fec3d = t1144;
    *(uint8_t*)0x7fff001fec3c = t1145;
    *(uint8_t*)0x7fff001fec3b = t1146;
    *(uint8_t*)0x7fff001fec3a = t1147;
    *(uint8_t*)0x7fff001fec39 = t1148;
    *(uint64_t*)0x7fff001fec38 = v19818;

    // 0x18081d9c8: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v19849;

    // 0x18081da0b: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v19916;

    // 0x18081da1c: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t1149;
    *(uint8_t*)0x7fff001fecbe = t1150;
    *(uint8_t*)0x7fff001fecbd = t1151;
    *(uint8_t*)0x7fff001fecbc = t1152;
    *(uint8_t*)0x7fff001fecbb = t1153;
    *(uint8_t*)0x7fff001fecba = t1154;
    *(uint8_t*)0x7fff001fecb9 = t1155;
    *(uint64_t*)0x7fff001fecb8 = v19940;

    // 0x18081da99: mov qword ptr [rbp - 0x240], r9
    *(uint8_t*)0x7fff001febf7 = t1156;
    *(uint8_t*)0x7fff001febf6 = t1157;
    *(uint8_t*)0x7fff001febf5 = t1158;
    *(uint8_t*)0x7fff001febf4 = t1159;
    *(uint8_t*)0x7fff001febf3 = t1160;
    *(uint8_t*)0x7fff001febf2 = t1161;
    *(uint8_t*)0x7fff001febf1 = t1162;
    *(uint64_t*)0x7fff001febf0 = v20107;

    // 0x18081db0d: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t1163;
    *(uint8_t*)0x7fff001febfe = t1164;
    *(uint8_t*)0x7fff001febfd = t1165;
    *(uint8_t*)0x7fff001febfc = t1166;
    *(uint8_t*)0x7fff001febfb = t1167;
    *(uint8_t*)0x7fff001febfa = t1168;
    *(uint8_t*)0x7fff001febf9 = t1169;
    *(uint64_t*)0x7fff001febf8 = v20232;

    // 0x18081db1b: mov qword ptr [rbp - 0x1c0], rdi
    *(uint64_t*)0x7fff001fec70 = v20254;

    // 0x18081db54: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xa6;
    *(uint8_t*)0x7fff001fed66 = 0xa4;
    *(uint8_t*)0x7fff001fed65 = 0x75;
    *(uint8_t*)0x7fff001fed64 = 0x98;
    *(uint8_t*)0x7fff001fed63 = 0xb9;
    *(uint8_t*)0x7fff001fed62 = 0x4e;
    *(uint8_t*)0x7fff001fed61 = 0xa5;
    *(uint64_t*)0x7fff001fed60 = v20322;

    // 0x18081db96: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v20407;

    // 0x18081dbd0: cmp r11b, bl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x18081dbdb: cmp r8b, bl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x18081dc0f: cmp r9b, r12b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x18081dc16: lea eax, [r15 + r10]
    *(bytes<0>*)<sym> = t1170;

    // 0x18081dc1a: test al, 7
    *(bytes<0>*)<sym> = t1171;

    // 0x18081dc25: cmp r13b, r12b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x18081dc32: test dil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x18081dc57: mov dword ptr [rbp - 0x2a4], r14d
    *(uint8_t*)0x7fff001feb8f = 0xb9;
    *(uint8_t*)0x7fff001feb8e = 0x4e;
    *(uint8_t*)0x7fff001feb8d = 0xa5;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0xb94ea500;

    // 0x18081dc8b: mov dword ptr [rbp - 0x160], edi
    *(uint8_t*)0x7fff001fecd3 = 0x14;
    *(uint8_t*)0x7fff001fecd2 = 0x72;
    *(uint8_t*)0x7fff001fecd1 = 0x7f;
    *(uint32_t*)0x7fff001fecd0 = 0x14727f8e;

    // 0x18081dce5: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0xb9;
    *(uint8_t*)0x7fff001fec72 = 0x4e;
    *(uint8_t*)0x7fff001fec71 = 0xa5;
    *(uint64_t*)0x7fff001fec70 = v20815;

    // 0x18081dcf3: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0xdf;
    *(uint8_t*)0x7fff001fec9a = 0xa;
    *(uint8_t*)0x7fff001fec99 = 0xea;
    *(uint64_t*)0x7fff001fec98 = v20900;

    // 0x18081dcfa: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x63;
    *(uint8_t*)0x7fff001fec92 = 0x4e;
    *(uint8_t*)0x7fff001fec91 = 0x7d;
    *(uint64_t*)0x7fff001fec90 = v20835;

    // 0x18081dd0b: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x3;
    *(uint8_t*)0x7fff001fed6a = 0x4e;
    *(uint8_t*)0x7fff001fed69 = 0x60;
    *(uint32_t*)0x7fff001fed68 = 0x34e6000;

    // 0x18081dd19: mov dword ptr [rbp - 0x120], r9d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x1d;
    *(uint32_t*)0x7fff001fed10 = 0x1d87;

    // 0x18081dd26: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v20963;

    // 0x18081dd31: mov dword ptr [rbp - 0x58], r15d
    *(uint32_t*)0x7fff001fedd8 = 0xcefdb737;

    // 0x18081dd3e: mov dword ptr [rbp - 0x18], r15d
    *(uint32_t*)0x7fff001fee18 = 0x737;

    // 0x18081dd42: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v20854;

    // 0x18081dd5d: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v20793;

    // 0x18081dd6b: cmp sil, bl
    *(bytes<0>*)<sym> = 0xfa;

    // 0x18081dd72: cmp byte ptr [rbp - 0x28], r12b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18081dd8f: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x1;

    // 0x18081ddac: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081ddb6: cmp byte ptr [rbp - 0x60], r14b
    *(bytes<0>*)<sym> = 0xff;

    // 0x18081ddc1: test r9b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x18081ddd7: cmp al, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x18081dddd: test r10b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18081de1c: mov dword ptr [rbp - 0x2a8], edx
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x18081de27: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v21413;

    // 0x18081de56: cmp word ptr [rbp - 0x48], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081de5f: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081de7e: mov qword ptr [rbp - 0x2d8], r10
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v21400;

    // 0x18081dea8: cmp word ptr [rbp - 0x40], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081deb7: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081deca: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081ded8: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081df21: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18081df6a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v21931;

    // 0x18081dfa0: cmp word ptr [rbp - 0x18], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081dfa5: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v21961;

    // 0x18081dfb0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x19;
    *(uint8_t*)0x7fff001fed79 = 0xdf;
    *(uint64_t*)0x7fff001fed78 = v22054;

    // 0x18081dfbc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x7;
    *(uint64_t*)0x7fff001fedb8 = v22075;

    // 0x18081dfd0: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081dfd9: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081e01d: cmp dword ptr [rbp - 0x28], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081e02f: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081e03e: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x3;
    *(uint64_t*)0x7fff001feca0 = v22315;

    // 0x18081e05b: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v22361;

    // 0x18081e098: mov dword ptr [rbp - 0x38], r8d
    *(uint8_t*)0x7fff001fedfb = 0x60;
    *(uint8_t*)0x7fff001fedfa = 0xd5;
    *(uint8_t*)0x7fff001fedf9 = 0x5c;
    *(uint32_t*)0x7fff001fedf8 = 0x60d55cd3;

    // 0x18081e0a5: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x18081e0e1: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x18081e0fa: mov dword ptr [rbp - 0xc0], esi
    *(uint32_t*)0x7fff001fed70 = 0xcef158ec;

    // 0x18081e102: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v22608;

    // 0x18081e109: mov dword ptr [rbp - 0x80], r8d
    *(uint8_t*)0x7fff001fedb3 = 0xa6;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0xa6000000;

    // 0x18081e116: mov dword ptr [rbp - 0xf8], r9d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0xc;

    // 0x18081e120: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v22659;

    // 0x18081e129: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x18081e12f: mov dword ptr [rbp - 0xf0], r12d
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x7;

    // 0x18081e13c: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v22692;

    // 0x18081e150: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v22730;

    // 0x18081e15d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v22750;

    // 0x18081e166: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22767;

    // 0x18081e181: mov dword ptr [rbp - 8], r13d
    *(uint32_t*)0x7fff001fee28 = 0x712;

    // 0x18081e1a0: mov dword ptr [rbp - 0xe8], r8d
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18081e1ae: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v22883;

    // 0x18081e1bf: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081e1c9: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x18081e1ea: mov dword ptr [rbp - 0x220], r15d
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x3;
    *(uint8_t*)0x7fff001fec10 = 0x29;
    *(uint32_t*)0x7fff001fec10 = 0x329;

    // 0x18081e207: mov dword ptr [rbp - 0x218], eax
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x1;
    *(uint8_t*)0x7fff001fec18 = 0x9d;
    *(uint32_t*)0x7fff001fec18 = 0x19d;

    // 0x18081e215: cmp r11w, si
    *(bytes<0>*)<sym> = 0xc9;

    // 0x18081e21d: mov dword ptr [rbp - 0x288], edi
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x1;
    *(uint32_t*)0x7fff001feba8 = 0x1;

    // 0x18081e225: cmp r13w, si
    *(bytes<0>*)<sym> = 0xf9da;

    // 0x18081e22c: mov dword ptr [rbp - 0x14c], eax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x18081e23f: mov dword ptr [rbp - 0x280], esi
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x1;
    *(uint8_t*)0x7fff001febb0 = 0x54;
    *(uint32_t*)0x7fff001febb0 = 0x154;

    // 0x18081e250: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x6;
    *(uint64_t*)0x7fff001fecf8 = v23126;

    // 0x18081e25b: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x33;
    *(uint8_t*)0x7fff001fed91 = 0xbc;
    *(uint32_t*)0x7fff001fed90 = 0x33bc56;

    // 0x18081e266: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x16;
    *(uint32_t*)0x7fff001fee14 = 0x16;

    // 0x18081e27d: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081e286: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x18081e292: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v23214;

    // 0x18081e2a4: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x2;

    // 0x18081e2b7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23269;

    // 0x18081e2bf: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v23295;

    // 0x18081e2d8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0xce;
    *(uint8_t*)0x7fff001fedda = 0xf1;
    *(uint8_t*)0x7fff001fedd9 = 0x58;
    *(uint64_t*)0x7fff001fedd8 = v23348;

    // 0x18081e2e9: mov dword ptr [rbp - 0x27c], edx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x0;

    // 0x18081e2f8: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v23395;

    // 0x18081e30a: mov byte ptr [rbp - 0xa4], al
    *(uint8_t*)0x7fff001fed8c = 0x1b;

    // 0x18081e314: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081e31b: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x18081e326: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081e32c: mov dword ptr [rbp - 0x290], eax
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x18081e34c: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v23519;

    // 0x18081e353: mov dword ptr [rbp - 0x9c], r8d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x18081e370: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v23547;

    // 0x18081e37e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v23566;

    // 0x18081e388: mov dword ptr [rbp - 0x29c], ecx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x13;
    *(uint32_t*)0x7fff001feb94 = 0x13;

    // 0x18081e391: mov dword ptr [rbp - 0x2a0], esi
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0xe4;
    *(uint32_t*)0x7fff001feb90 = 0xe4;

    // 0x18081e39c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x1c;
    *(uint64_t*)0x7fff001fedd0 = v23618;

    // 0x18081e3b2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23650;

    // 0x18081e3bc: mov dword ptr [rbp - 0x294], ecx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x18081e3c5: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v23681;

    // 0x18081e3d6: mov dword ptr [rbp - 0x284], eax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x18081e3f6: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081e3fc: mov dword ptr [rbp - 0x15c], eax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x18081e40a: mov dword ptr [rbp - 0x88], edi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18081e41e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v23814;

    // 0x18081e433: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v23833;

    // 0x18081e43c: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081e442: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v23863;

    // 0x18081e450: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23878;

    // 0x18081e458: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v23896;

    // 0x18081e465: mov dword ptr [rbp - 0x298], ecx
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x18081e46e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v23927;

    // 0x18081e479: mov dword ptr [rbp - 0x28c], r8d
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x18081e486: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x18081e49d: cmp word ptr [rbp - 0x70], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081e4a5: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18081e4b3: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18081e4ba: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18081e4db: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v24068;

    // 0x18081e4f8: cmp word ptr [rbp - 0x218], si
    *(bytes<0>*)<sym> = 0x49;

    // 0x18081e515: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x7b7;

    // 0x18081e525: cmp r11w, si
    *(bytes<0>*)<sym> = 0x4d7;

    // 0x18081e540: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x4d7;
```

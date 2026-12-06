# Devirtualized pseudocode — chain driver_14039f77a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039f77a` |
| seed | `0x70cf6123c8cb6fa9` |
| insns_emulated | `4517` |
| expected_insns | `2047` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25898` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1925 |
| raw mem_writes | 6725 |
| stmts after lifting | 3988 |
| constant-only writes before fold | 2147 |
| constant-only writes after fold  | 2147 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1506 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2589a
```

## CSE common sub-expressions

```
    t1 = (v3346 ^ v2403)
    t2 = (v4681 ^ v4677)
    t3 = (v4683 * v4677)
    t4 = (v4694 >> 0x3c)
    t5 = (v4703 >> 0x20)
    t6 = (v4705 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
    t7 = (v4712 ^ v4690)
    t8 = (v4727 * v4677)
    t9 = (v4740 ^ v4738)
   t10 = (v4742 * v4738)
   t11 = (v4753 >> 0x3c)
   t12 = (v4762 >> 0x20)
   t13 = (v4764 >> (zext<64>(extract<7:0>(v4755)) & 0x3f))
   t14 = (v4771 ^ v4749)
   t15 = (v4778 * v4738)
   t16 = (v4734 ^ v4785)
   t17 = (v4796 ^ v4789)
   t18 = (v4807 ^ v4805)
   t19 = (v4811 * v4805)
   t20 = (v4822 >> 0x3c)
   t21 = (v4831 >> 0x20)
   t22 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t23 = (v4840 ^ v4818)
   t24 = (v4847 * v4805)
   t25 = (v4854 ^ v4785)
   t26 = (v4865 ^ v4858)
   t27 = (v4867 | v4798)
   t28 = concat(extract<63:8>(v4798), ((v4930 == 1) ? 0x1 : 0x0))
   t29 = (v4976 ^ v4974)
   t30 = (v4980 * v4974)
   t31 = (v4991 >> 0x3c)
   t32 = (v5000 >> 0x20)
   t33 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
   t34 = (v5009 ^ v4987)
   t35 = (v5058 * v4974)
   t36 = concat(0x0, (0x1 & ((v4930 == 1) ? 0x1 : 0x0)))
   t37 = (v5065 ^ v4785)
   t38 = concat(0x0, ((v5091 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5098)
   t40 = zext<?>(v5101)
   t41 = (v4978 ^ v5122)
   t42 = (v5124 * v5122)
   t43 = (v5135 >> 0x3c)
   t44 = (v5144 >> 0x20)
   t45 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t46 = (v5153 ^ v5131)
   t47 = (v5160 * v5122)
   t48 = (v5167 ^ v4785)
   t49 = (v5189 - v4719)
   t50 = (v5191 - v5199)
   t51 = (v5209 + v5201)
   t52 = (v5211 * v5109)
   t53 = (v5199 + v5288)
   t54 = (v4900 - v5303)
   t55 = (v5340 - v5288)
   t56 = (v5348 - v5326)
   t57 = (v5364 + v5356)
   t58 = (v5758 - v5288)
   t59 = (v5766 - v5326)
   t60 = (v5774 - v5644)
   t61 = (v5790 + v5782)
   t62 = (v5802 + v5303)
   t63 = (v5810 + v5326)
   t64 = (v5818 + v5644)
   t65 = (v5834 + v5826)
   t66 = (v6145 - v6128)
   t67 = (v6155 + v6147)
   t68 = (v6305 | v6307)
   t69 = (v6456 - v6448)
   t70 = (v6458 * v6309)
   t71 = (v6448 + v6466)
   t72 = -(v6444)
   t73 = (v6503 - v6466)
   t74 = (v6466 + v6444)
   t75 = (v6436 - v6519)
   t76 = (v6409 | v6303)
   t77 = (v6527 - v6554)
   t78 = (v6189 | v6547)
   t79 = (v6539 * v6581)
   t80 = (v6745 * v6581)
   t81 = (v6776 - v6655)
   t82 = (v6786 + v6778)
   t83 = (v6788 * v6581)
   t84 = (v6802 + v6796)
   t85 = (v6829 * v6831)
   t86 = (v6831 - v6837)
   t87 = (v6547 | v6847)
   t88 = (v6839 * v6849)
   t89 = (v6833 - v6837)
   t90 = (v6837 + v6856)
   t91 = (v6860 - v6856)
   t92 = (v6470 + v6554)
   t93 = (v7024 + v7016)
   t94 = (v7093 + v7101)
   t95 = (v7103 * v6849)
   t96 = (v7109 * v7101)
   t97 = (v7111 + v7093)
   t98 = (v7115 - v7105)
   t99 = (v7105 + v7091)
  t100 = (v7139 + v7131)
  t101 = (v7172 - v7174)
  t102 = (v7176 - v7184)
  t103 = (v7196 + v7194)
  t104 = (v7198 * v7206)
  t105 = (v7184 + v7208)
  t106 = (v7212 + v6329)
  t107 = (v7222 - v7214)
  t108 = (v7214 + v7232)
  t109 = (v7244 - v7236)
  t110 = (v7268 - v7232)
  t111 = (v7276 - v7208)
  t112 = (v7284 - v7264)
  t113 = (v7304 + v7302)
  t114 = (v7334 + v7208)
  t115 = (v7342 + v7232)
  t116 = (v7350 + v7300)
  t117 = (v7366 + v7358)
  t118 = (v7488 * v7206)
  t119 = (v7478 - v7496)
  t120 = (v7517 + v7509)
  t121 = (v7509 - v7527)
  t122 = (v7539 + v7531)
  t123 = (v7569 + v7496)
  t124 = (v7577 + v7527)
  t125 = (v7601 + v7593)
  t126 = (v7603 + v5861)
  t127 = zext<?>(v7680)
  t128 = (v7721 * v7681)
  t129 = (v7829 - v7723)
  t130 = (v7845 + v7723)
  t131 = (v7853 + v7870)
  t132 = (v8372 * v8363)
  t133 = (v8374 - v8382)
  t134 = (v8400 + v8382)
  t135 = (v8408 + v8396)
  t136 = (v8529 * v8386)
  t137 = (v8559 + v8569)
  t138 = (v8708 * v8567)
  t139 = (v8749 + v8757)
  t140 = (v8902 * v8567)
  t141 = (v8932 + v8940)
  t142 = (v9146 ^ v9142)
  t143 = (v9148 * v9142)
  t144 = (v9159 >> 0x3c)
  t145 = (v9168 >> 0x20)
  t146 = (v9170 >> (zext<64>(extract<7:0>(v9161)) & 0x3f))
  t147 = (v9177 ^ v9155)
  t148 = (v9209 * v9142)
  t149 = (v9222 ^ v9220)
  t150 = (v9224 * v9220)
  t151 = (v9235 >> 0x3c)
  t152 = (v9244 >> 0x20)
  t153 = (v9246 >> (zext<64>(extract<7:0>(v9237)) & 0x3f))
  t154 = (v9253 ^ v9231)
  t155 = (v9260 * v9220)
  t156 = (v9267 ^ v9216)
  t157 = (v9280 ^ v9278)
  t158 = (v9282 * v9278)
  t159 = (v9293 >> 0x3c)
  t160 = (v9302 >> 0x20)
  t161 = (v9304 >> (zext<64>(extract<7:0>(v9295)) & 0x3f))
  t162 = (v9318 + v9271)
  t163 = (v9311 ^ v9289)
  t164 = (v9328 * v9278)
  t165 = (v9335 ^ v9216)
  t166 = (v9348 ^ v9346)
  t167 = (v9350 * v9346)
  t168 = (v9361 >> 0x3c)
  t169 = (v9370 >> 0x20)
  t170 = (v9372 >> (zext<64>(extract<7:0>(v9363)) & 0x3f))
  t171 = (v9386 ^ v9339)
  t172 = (v9379 ^ v9357)
  t173 = (v9395 * v9346)
  t174 = (v9402 ^ v9216)
  t175 = (v9413 ^ v9406)
  t176 = (v9415 | v9388)
  t177 = concat(0x0, ((v9459 == 1) ? 0x1 : 0x0))
  t178 = (v9465 ^ v9463)
  t179 = (v9467 * v9463)
  t180 = (v9478 >> 0x3c)
  t181 = (v9487 >> 0x20)
  t182 = (v9489 >> (zext<64>(extract<7:0>(v9480)) & 0x3f))
  t183 = (v9496 ^ v9474)
  t184 = (v9503 * v9463)
  t185 = (v9510 ^ v9216)
  t186 = concat(0x0, ((v9536 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v9540)
  t188 = (v9541 * v9320)
  t189 = (v9835 - v9548)
  t190 = (v9845 + v9548)
  t191 = (v9991 - v9983)
  t192 = (v10001 + v9993)
  t193 = (v10387 - v10337)
  t194 = (v10403 - v10401)
  t195 = (v10425 - v10417)
  t196 = (v10439 ^ v10435)
  t197 = (v10441 * v10435)
  t198 = (v10452 >> 0x3c)
  t199 = (v10461 >> 0x20)
  t200 = (v10463 >> (zext<64>(extract<7:0>(v10454)) & 0x3f))
  t201 = (v10470 ^ v10448)
  t202 = (v10486 ^ v10484)
  t203 = (v10488 * v10484)
  t204 = (v10499 >> 0x3c)
  t205 = (v10508 >> 0x20)
  t206 = (v10510 >> (zext<64>(extract<7:0>(v10501)) & 0x3f))
  t207 = (v10477 * v10435)
  t208 = (v10517 ^ v10495)
  t209 = (v10528 * v10484)
  t210 = (v10524 ^ v10535)
  t211 = (v10548 ^ v10546)
  t212 = (v10550 * v10546)
  t213 = (v10561 >> 0x3c)
  t214 = (v10570 >> 0x20)
  t215 = (v10572 >> (zext<64>(extract<7:0>(v10563)) & 0x3f))
  t216 = (v10586 ^ v10539)
  t217 = (v10579 ^ v10557)
  t218 = (v10595 * v10546)
  t219 = (v10602 ^ v10535)
  t220 = (v10613 ^ v10606)
  t221 = (v10615 | v10588)
  t222 = concat(extract<63:8>(v10661), ((v10666 == 1) ? 0x1 : 0x0))
  t223 = concat(extract<63:8>(v10661), 0x0)
  t224 = (v10679 ^ v10677)
  t225 = (v10681 * v10677)
  t226 = (v10692 >> 0x3c)
  t227 = (v10701 >> 0x20)
  t228 = (v10703 >> (zext<64>(extract<7:0>(v10694)) & 0x3f))
  t229 = (v10710 ^ v10688)
  t230 = (v10717 * v10677)
  t231 = (v10724 ^ v10535)
  t232 = concat(0x0, ((v10750 == 1) ? 0x1 : 0x0))
  t233 = (v10437 ^ v10754)
  t234 = (v10756 * v10754)
  t235 = (v10767 >> 0x3c)
  t236 = (v10776 >> 0x20)
  t237 = (v10778 >> (zext<64>(extract<7:0>(v10769)) & 0x3f))
  t238 = (v10785 ^ v10763)
  t239 = (v10801 * v10754)
  t240 = (v10808 ^ v10535)
  t241 = (v10830 - v10337)
  t242 = (v10864 + v10856)
  t243 = (v10337 + v7882)
  t244 = (v10906 + v10898)
  t245 = concat(extract<63:8>(v10920), 0x0)
  t246 = concat(extract<63:8>(v10920), 0x2)
  t247 = (v11211 - v11213)
  t248 = (v11340 - v11331)
  t249 = (v11352 & v11350)
  t250 = (v11361 & v11350)
  t251 = (v11370 >> 0x26)
  t252 = zext<?>(v11390)
  t253 = zext<?>(v11406)
  t254 = (v11350 & v11342)
  t255 = zext<?>(v11430)
  t256 = (v11431 << 0x26)
  t257 = (v11439 | v11415)
  t258 = (v11455 - v11446)
  t259 = (v11338 & v11477)
  t260 = (v11495 >> 0x25)
  t261 = zext<?>(v11515)
  t262 = zext<?>(v11531)
  t263 = (v11342 & v11477)
  t264 = zext<?>(v11555)
  t265 = (v11556 << 0x25)
  t266 = (v11540 - v11469)
  t267 = (v11571 + v11564)
  t268 = (v11612 * v11453)
  t269 = zext<?>(v11622)
  t270 = zext<?>(v11630)
  t271 = (v11614 - v11599)
  t272 = zext<?>(v11690)
  t273 = (v11707 >> 0x15)
  t274 = zext<?>(v11734)
  t275 = zext<?>(v11737)
  t276 = concat(0x0, (((~(v11754) & ~(v11758)) == 1) ? 0x1 : 0x0))
  t277 = concat(0x0, (((~(v11771) & ~(v11775)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v11779)
  t279 = zext<?>(v11788)
  t280 = zext<?>(v11793)
  t281 = zext<?>(v11802)
  t282 = (v11803 << 0x15)
  t283 = zext<?>(v11829)
  t284 = zext<?>(v11837)
  t285 = (v11847 >> 0x2a)
  t286 = zext<?>(v11892)
  t287 = zext<?>(v11895)
  t288 = concat(0x0, (((~(v11912) & ~(v11916)) == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v11929)
  t290 = concat(0x0, ((v11950 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v11954)
  t292 = zext<?>(v11957)
  t293 = zext<?>(v11965)
  t294 = concat(0x0, (((~(v11982) & ~(v11986)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v11997)
  t296 = zext<?>(v12006)
  t297 = concat(0x0, ((v12027 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v12031)
  t299 = zext<?>(v12034)
  t300 = zext<?>(v12042)
  t301 = zext<?>(v12050)
  t302 = zext<?>(v12061)
  t303 = zext<?>(v12070)
  t304 = (v12071 << 0x2a)
  t305 = (v11820 & v12088)
  t306 = (v12090 | v12081)
  t307 = (v11633 >> 0x3f)
  t308 = zext<?>(v12118)
  t309 = concat(extract<63:8>(v12119), extract<7:0>(v12104))
  t310 = concat(extract<63:8>(v12128), (extract<7:0>(v12128) ^ extract<7:0>(v12104)))
  t311 = zext<?>(v12144)
  t312 = zext<?>(v12152)
  t313 = concat(0x0, (((v11950 == 1) ? 0x1 : 0x0) & v11926))
  t314 = concat(0x0, ((((~(v11912) & ~(v11916)) == 1) ? 0x1 : 0x0) | (((v11950 == 1) ? 0x1 : 0x0) & v11926)))
  t315 = zext<?>(v12203)
  t316 = concat(extract<63:8>(v12204), ((v12217 == 1) ? 0x1 : 0x0))
  t317 = concat(extract<63:8>(v12204), (((v12217 == 1) ? 0x1 : 0x0) & ((((~(v11912) & ~(v11916)) == 1) ? 0x1 : 0x0) | (((v11950 == 1) ? 0x1 : 0x0) & v11926))))
  t318 = concat(extract<63:8>(v12204), ((((v12217 == 1) ? 0x1 : 0x0) & ((((~(v11912) & ~(v11916)) == 1) ? 0x1 : 0x0) | (((v11950 == 1) ? 0x1 : 0x0) & v11926))) | (((~(v12162) & ~(v12166)) == 1) ? 0x1 : 0x0)))
  t319 = concat(extract<63:8>(v12204), (((((v12217 == 1) ? 0x1 : 0x0) & ((((~(v11912) & ~(v11916)) == 1) ? 0x1 : 0x0) | (((v11950 == 1) ? 0x1 : 0x0) & v11926))) | (((~(v12162) & ~(v12166)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v12128) ^ extract<7:0>(v12104))))
  t320 = concat(0x7fff001ff0, (((~(v12244) & ~(v12248)) == 1) ? 0x1 : 0x0))
  t321 = concat(0x0, (((v12027 == 1) ? 0x1 : 0x0) & v11994))
  t322 = concat(0x0, ((((~(v11982) & ~(v11986)) == 1) ? 0x1 : 0x0) | (((v12027 == 1) ? 0x1 : 0x0) & v11994)))
  t323 = zext<?>(v12266)
  t324 = zext<?>(v12275)
  t325 = concat(0x0, ((v12289 == 1) ? 0x1 : 0x0))
  t326 = concat(0x0, (((v12289 == 1) ? 0x1 : 0x0) & ((((~(v11982) & ~(v11986)) == 1) ? 0x1 : 0x0) | (((v12027 == 1) ? 0x1 : 0x0) & v11994))))
  t327 = concat(0x0, ((((v12289 == 1) ? 0x1 : 0x0) & ((((~(v11982) & ~(v11986)) == 1) ? 0x1 : 0x0) | (((v12027 == 1) ? 0x1 : 0x0) & v11994))) | (((~(v12244) & ~(v12248)) == 1) ? 0x1 : 0x0)))
  t328 = concat(0x0, (((((v12289 == 1) ? 0x1 : 0x0) & ((((~(v11982) & ~(v11986)) == 1) ? 0x1 : 0x0) | (((v12027 == 1) ? 0x1 : 0x0) & v11994))) | (((~(v12244) & ~(v12248)) == 1) ? 0x1 : 0x0)) ^ (((((v12217 == 1) ? 0x1 : 0x0) & ((((~(v11912) & ~(v11916)) == 1) ? 0x1 : 0x0) | (((v11950 == 1) ? 0x1 : 0x0) & v11926))) | (((~(v12162) & ~(v12166)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v12128) ^ extract<7:0>(v12104)))))
  t329 = zext<?>(v12315)
  t330 = (v12316 << 0x3f)
  t331 = ((extract<0:0>((v12097 >> 0x3f)) == 0) ? v12097 : (v12097 & (v12097 - 0x8000000000000000)))
  t332 = (v12326 - v12328)
  t333 = (v12330 + v12318)
  t334 = (v12426 * v12428)
  t335 = (v12459 - v12461)
  t336 = (v12480 + v12461)
  t337 = (v12541 - v12484)
  t338 = (v12566 * v12457)
  t339 = (v12568 - v12484)
  t340 = zext<?>(v12639)
  t341 = zext<?>(v12642)
  t342 = (v12637 >> 0x15)
  t343 = concat(0x0, (((~(v12684) & ~(v12688)) == 1) ? 0x1 : 0x0))
  t344 = zext<?>(v12692)
  t345 = (v12701 << 0x15)
  t346 = (v12643 | v12711)
  t347 = zext<?>(v12725)
  t348 = (v12751 >> 0x2a)
  t349 = concat(0x0, (((~(v12769) & ~(v12773)) == 1) ? 0x1 : 0x0))
  t350 = concat(0x0, ((v12789 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v12793)
  t352 = zext<?>(v12796)
  t353 = zext<?>(v12804)
  t354 = zext<?>(v12812)
  t355 = (v12718 & v12821)
  t356 = zext<?>(v12838)
  t357 = (v12830 << 0x2a)
  t358 = (v12823 | v12846)
  t359 = (v12860 >> 0x3f)
  t360 = zext<?>(v12876)
  t361 = concat(extract<63:8>(v12957), (((~(v12886) & ~(v12890)) == 1) ? 0x1 : 0x0))
  t362 = concat(0x0, (((v12789 == 1) ? 0x1 : 0x0) & (((~(v12684) & ~(v12688)) == 1) ? 0x1 : 0x0)))
  t363 = concat(0x0, ((((~(v12769) & ~(v12773)) == 1) ? 0x1 : 0x0) | (((v12789 == 1) ? 0x1 : 0x0) & (((~(v12684) & ~(v12688)) == 1) ? 0x1 : 0x0))))
  t364 = concat(0x0, ((v12991 == 1) ? 0x1 : 0x0))
  t365 = concat(0x0, (((v12991 == 1) ? 0x1 : 0x0) & ((((~(v12769) & ~(v12773)) == 1) ? 0x1 : 0x0) | (((v12789 == 1) ? 0x1 : 0x0) & (((~(v12684) & ~(v12688)) == 1) ? 0x1 : 0x0)))))
  t366 = concat(0x0, ((((v12991 == 1) ? 0x1 : 0x0) & ((((~(v12769) & ~(v12773)) == 1) ? 0x1 : 0x0) | (((v12789 == 1) ? 0x1 : 0x0) & (((~(v12684) & ~(v12688)) == 1) ? 0x1 : 0x0)))) | (((~(v12886) & ~(v12890)) == 1) ? 0x1 : 0x0)))
  t367 = concat(0x0, (((((v12991 == 1) ? 0x1 : 0x0) & ((((~(v12769) & ~(v12773)) == 1) ? 0x1 : 0x0) | (((v12789 == 1) ? 0x1 : 0x0) & (((~(v12684) & ~(v12688)) == 1) ? 0x1 : 0x0)))) | (((~(v12886) & ~(v12890)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v12862)))
  t368 = ((extract<0:0>((v12853 >> 0x3f)) == 0) ? v12853 : (v12853 & (v12853 - 0x8000000000000000)))
  t369 = (v13017 - v12484)
  t370 = zext<?>(v13028)
  t371 = (v13029 << 0x3f)
  t372 = (v13019 + v13031)
  t373 = (v13205 - v13189)
  t374 = (v13225 + v13223)
  t375 = (v13189 + v7882)
  t376 = (v13251 + v13243)
  t377 = (v13440 + v12894)
  t378 = (v13456 + v13448)
  t379 = (v13632 * v13630)
  t380 = (v13638 >> 0x20)
  t381 = (v13647 >> 0x3c)
  t382 = (v13640 >> (zext<64>(extract<7:0>(v13649)) & 0x3f))
  t383 = (v13656 ^ v13634)
  t384 = (v13665 * v13630)
  t385 = (v13672 ^ v13626)
  t386 = (v13697 * v13676)
  t387 = -(v13699)
  t388 = (v13715 * v13676)
  t389 = (v13721 ^ v13626)
  t390 = (v13723 ^ v13717)
  t391 = (v13737 * v13676)
  t392 = (v13743 - v13739)
  t393 = extract<63:56>(v2048)
  t394 = extract<55:48>(v2048)
  t395 = extract<47:40>(v2048)
  t396 = extract<39:32>(v2048)
  t397 = extract<31:24>(v2048)
  t398 = extract<23:16>(v2048)
  t399 = extract<15:8>(v2048)
  t400 = extract<63:56>(v2050)
  t401 = extract<55:48>(v2050)
  t402 = extract<47:40>(v2050)
  t403 = extract<39:32>(v2050)
  t404 = extract<31:24>(v2050)
  t405 = extract<23:16>(v2050)
  t406 = extract<15:8>(v2050)
  t407 = extract<63:56>(v2054)
  t408 = extract<55:48>(v2054)
  t409 = extract<47:40>(v2054)
  t410 = extract<39:32>(v2054)
  t411 = extract<31:24>(v2054)
  t412 = extract<23:16>(v2054)
  t413 = extract<15:8>(v2054)
  t414 = extract<63:56>(v2058)
  t415 = extract<55:48>(v2058)
  t416 = extract<47:40>(v2058)
  t417 = extract<39:32>(v2058)
  t418 = extract<31:24>(v2058)
  t419 = extract<23:16>(v2058)
  t420 = extract<15:8>(v2058)
  t421 = extract<63:56>(v2056)
  t422 = extract<55:48>(v2056)
  t423 = extract<47:40>(v2056)
  t424 = extract<39:32>(v2056)
  t425 = extract<31:24>(v2056)
  t426 = extract<23:16>(v2056)
  t427 = extract<15:8>(v2056)
  t428 = extract<63:56>(v2051)
  t429 = extract<55:48>(v2051)
  t430 = extract<47:40>(v2051)
  t431 = extract<39:32>(v2051)
  t432 = extract<31:24>(v2051)
  t433 = extract<23:16>(v2051)
  t434 = extract<15:8>(v2051)
  t435 = extract<63:56>(v2053)
  t436 = extract<55:48>(v2053)
  t437 = extract<47:40>(v2053)
  t438 = extract<39:32>(v2053)
  t439 = extract<31:24>(v2053)
  t440 = extract<23:16>(v2053)
  t441 = extract<15:8>(v2053)
  t442 = extract<63:56>(v2055)
  t443 = extract<55:48>(v2055)
  t444 = extract<47:40>(v2055)
  t445 = extract<39:32>(v2055)
  t446 = extract<31:24>(v2055)
  t447 = extract<23:16>(v2055)
  t448 = extract<15:8>(v2055)
  t449 = extract<63:56>(v2057)
  t450 = extract<55:48>(v2057)
  t451 = extract<47:40>(v2057)
  t452 = extract<39:32>(v2057)
  t453 = extract<31:24>(v2057)
  t454 = extract<23:16>(v2057)
  t455 = extract<15:8>(v2057)
  t456 = extract<63:56>(v2403)
  t457 = extract<55:48>(v2403)
  t458 = extract<47:40>(v2403)
  t459 = extract<39:32>(v2403)
  t460 = extract<31:24>(v2403)
  t461 = extract<23:16>(v2403)
  t462 = extract<15:8>(v2403)
  t463 = extract<63:56>(v2059)
  t464 = extract<55:48>(v2059)
  t465 = extract<47:40>(v2059)
  t466 = extract<39:32>(v2059)
  t467 = extract<31:24>(v2059)
  t468 = extract<23:16>(v2059)
  t469 = extract<15:8>(v2059)
  t470 = extract<63:56>(v2049)
  t471 = extract<55:48>(v2049)
  t472 = extract<47:40>(v2049)
  t473 = extract<39:32>(v2049)
  t474 = extract<31:24>(v2049)
  t475 = extract<23:16>(v2049)
  t476 = extract<15:8>(v2049)
  t477 = extract<63:56>(v3354)
  t478 = extract<55:48>(v3354)
  t479 = extract<47:40>(v3354)
  t480 = extract<39:32>(v3354)
  t481 = extract<31:24>(v3354)
  t482 = extract<23:16>(v3354)
  t483 = extract<15:8>(v3354)
  t484 = extract<63:56>(v3387)
  t485 = extract<55:48>(v3387)
  t486 = extract<47:40>(v3387)
  t487 = extract<39:32>(v3387)
  t488 = extract<31:24>(v3387)
  t489 = extract<23:16>(v3387)
  t490 = extract<15:8>(v3387)
  t491 = extract<63:56>(v3400)
  t492 = extract<55:48>(v3400)
  t493 = extract<47:40>(v3400)
  t494 = extract<39:32>(v3400)
  t495 = extract<31:24>(v3400)
  t496 = extract<23:16>(v3400)
  t497 = extract<15:8>(v3400)
  t498 = extract<63:56>(v3426)
  t499 = extract<55:48>(v3426)
  t500 = extract<47:40>(v3426)
  t501 = extract<39:32>(v3426)
  t502 = extract<31:24>(v3426)
  t503 = extract<23:16>(v3426)
  t504 = extract<15:8>(v3426)
  t505 = extract<63:56>(v3439)
  t506 = extract<55:48>(v3439)
  t507 = extract<47:40>(v3439)
  t508 = extract<39:32>(v3439)
  t509 = extract<31:24>(v3439)
  t510 = extract<23:16>(v3439)
  t511 = extract<15:8>(v3439)
  t512 = extract<63:56>(v3452)
  t513 = extract<55:48>(v3452)
  t514 = extract<47:40>(v3452)
  t515 = extract<39:32>(v3452)
  t516 = extract<31:24>(v3452)
  t517 = extract<23:16>(v3452)
  t518 = extract<15:8>(v3452)
  t519 = extract<63:56>(v3465)
  t520 = extract<55:48>(v3465)
  t521 = extract<47:40>(v3465)
  t522 = extract<39:32>(v3465)
  t523 = extract<31:24>(v3465)
  t524 = extract<23:16>(v3465)
  t525 = extract<15:8>(v3465)
  t526 = extract<63:56>(v3491)
  t527 = extract<55:48>(v3491)
  t528 = extract<47:40>(v3491)
  t529 = extract<39:32>(v3491)
  t530 = extract<31:24>(v3491)
  t531 = extract<23:16>(v3491)
  t532 = extract<15:8>(v3491)
  t533 = (v5076 - v5083)
  t534 = (0x1 & ((v4930 == 1) ? 0x1 : 0x0))
  t535 = zext<?>(v5097)
  t536 = (extract<31:0>(v5095) & v5098)
  t537 = extract<63:56>(v5102)
  t538 = extract<55:48>(v5102)
  t539 = extract<47:40>(v5102)
  t540 = extract<39:32>(v5102)
  t541 = extract<31:24>(v5101)
  t542 = extract<23:16>(v5101)
  t543 = extract<15:8>(v5101)
  t544 = extract<63:56>(v5171)
  t545 = extract<55:48>(v5171)
  t546 = extract<47:40>(v5171)
  t547 = extract<39:32>(v5171)
  t548 = extract<31:24>(v5171)
  t549 = extract<23:16>(v5171)
  t550 = extract<15:8>(v5171)
  t551 = extract<63:56>(v5861)
  t552 = extract<55:48>(v5861)
  t553 = extract<47:40>(v5861)
  t554 = extract<39:32>(v5861)
  t555 = extract<31:24>(v5861)
  t556 = extract<23:16>(v5861)
  t557 = extract<15:8>(v5861)
  t558 = extract<63:56>(v6203)
  t559 = extract<55:48>(v6203)
  t560 = extract<47:40>(v6203)
  t561 = extract<39:32>(v6203)
  t562 = extract<31:24>(v6203)
  t563 = extract<23:16>(v6203)
  t564 = extract<15:8>(v6203)
  t565 = extract<63:56>(v6566)
  t566 = extract<55:48>(v6566)
  t567 = extract<47:40>(v6566)
  t568 = extract<39:32>(v6566)
  t569 = extract<31:24>(v6566)
  t570 = extract<23:16>(v6566)
  t571 = extract<15:8>(v6566)
  t572 = extract<63:56>(v6602)
  t573 = extract<55:48>(v6602)
  t574 = extract<47:40>(v6602)
  t575 = extract<39:32>(v6602)
  t576 = extract<31:24>(v6602)
  t577 = extract<23:16>(v6602)
  t578 = extract<15:8>(v6602)
  t579 = extract<63:56>(v6592)
  t580 = extract<55:48>(v6592)
  t581 = extract<47:40>(v6592)
  t582 = extract<39:32>(v6592)
  t583 = extract<31:24>(v6592)
  t584 = extract<23:16>(v6592)
  t585 = extract<15:8>(v6592)
  t586 = extract<63:56>(v6757)
  t587 = extract<55:48>(v6757)
  t588 = extract<47:40>(v6757)
  t589 = extract<39:32>(v6757)
  t590 = extract<31:24>(v6757)
  t591 = extract<23:16>(v6757)
  t592 = extract<15:8>(v6757)
  t593 = extract<63:56>(v6810)
  t594 = extract<55:48>(v6810)
  t595 = extract<47:40>(v6810)
  t596 = extract<39:32>(v6810)
  t597 = extract<31:24>(v6810)
  t598 = extract<23:16>(v6810)
  t599 = extract<15:8>(v6810)
  t600 = extract<63:56>(v6890)
  t601 = extract<55:48>(v6890)
  t602 = extract<47:40>(v6890)
  t603 = extract<39:32>(v6890)
  t604 = extract<31:24>(v6890)
  t605 = extract<23:16>(v6890)
  t606 = extract<15:8>(v6890)
  t607 = extract<63:56>(v7026)
  t608 = extract<55:48>(v7026)
  t609 = extract<47:40>(v7026)
  t610 = extract<39:32>(v7026)
  t611 = extract<31:24>(v7026)
  t612 = extract<23:16>(v7026)
  t613 = extract<15:8>(v7026)
  t614 = extract<63:56>(v7045)
  t615 = extract<55:48>(v7045)
  t616 = extract<47:40>(v7045)
  t617 = extract<39:32>(v7045)
  t618 = extract<31:24>(v7045)
  t619 = extract<23:16>(v7045)
  t620 = extract<15:8>(v7045)
  t621 = extract<63:56>(v7153)
  t622 = extract<55:48>(v7153)
  t623 = extract<47:40>(v7153)
  t624 = extract<39:32>(v7153)
  t625 = extract<31:24>(v7153)
  t626 = extract<23:16>(v7153)
  t627 = extract<15:8>(v7153)
  t628 = extract<63:56>(v7380)
  t629 = extract<55:48>(v7380)
  t630 = extract<47:40>(v7380)
  t631 = extract<39:32>(v7380)
  t632 = extract<31:24>(v7380)
  t633 = extract<23:16>(v7380)
  t634 = extract<15:8>(v7380)
  t635 = extract<63:56>(v7627)
  t636 = extract<55:48>(v7627)
  t637 = extract<47:40>(v7627)
  t638 = extract<39:32>(v7627)
  t639 = extract<31:24>(v7627)
  t640 = extract<23:16>(v7627)
  t641 = extract<15:8>(v7627)
  t642 = extract<63:56>(v7656)
  t643 = extract<55:48>(v7656)
  t644 = extract<47:40>(v7656)
  t645 = extract<39:32>(v7656)
  t646 = extract<31:24>(v7656)
  t647 = extract<23:16>(v7656)
  t648 = extract<15:8>(v7656)
  t649 = (extract<31:0>(v7656) >> 0x1f)
  t650 = extract<63:56>(v7882)
  t651 = extract<55:48>(v7882)
  t652 = extract<47:40>(v7882)
  t653 = extract<39:32>(v7882)
  t654 = extract<31:24>(v7882)
  t655 = extract<23:16>(v7882)
  t656 = extract<15:8>(v7882)
  t657 = extract<63:56>(v7895)
  t658 = extract<55:48>(v7895)
  t659 = extract<47:40>(v7895)
  t660 = extract<39:32>(v7895)
  t661 = extract<31:24>(v7895)
  t662 = extract<23:16>(v7895)
  t663 = extract<15:8>(v7895)
  t664 = extract<63:56>(v7908)
  t665 = extract<55:48>(v7908)
  t666 = extract<47:40>(v7908)
  t667 = extract<39:32>(v7908)
  t668 = extract<31:24>(v7908)
  t669 = extract<23:16>(v7908)
  t670 = extract<15:8>(v7908)
  t671 = extract<63:56>(v7921)
  t672 = extract<55:48>(v7921)
  t673 = extract<47:40>(v7921)
  t674 = extract<39:32>(v7921)
  t675 = extract<31:24>(v7921)
  t676 = extract<23:16>(v7921)
  t677 = extract<15:8>(v7921)
  t678 = extract<63:56>(v7947)
  t679 = extract<55:48>(v7947)
  t680 = extract<47:40>(v7947)
  t681 = extract<39:32>(v7947)
  t682 = extract<31:24>(v7947)
  t683 = extract<23:16>(v7947)
  t684 = extract<15:8>(v7947)
  t685 = extract<63:56>(v7973)
  t686 = extract<55:48>(v7973)
  t687 = extract<47:40>(v7973)
  t688 = extract<39:32>(v7973)
  t689 = extract<31:24>(v7973)
  t690 = extract<23:16>(v7973)
  t691 = extract<15:8>(v7973)
  t692 = extract<63:56>(v7999)
  t693 = extract<55:48>(v7999)
  t694 = extract<47:40>(v7999)
  t695 = extract<39:32>(v7999)
  t696 = extract<31:24>(v7999)
  t697 = extract<23:16>(v7999)
  t698 = extract<15:8>(v7999)
  t699 = extract<63:56>(v8012)
  t700 = extract<55:48>(v8012)
  t701 = extract<47:40>(v8012)
  t702 = extract<39:32>(v8012)
  t703 = extract<31:24>(v8012)
  t704 = extract<23:16>(v8012)
  t705 = extract<15:8>(v8012)
  t706 = extract<63:56>(v8025)
  t707 = extract<55:48>(v8025)
  t708 = extract<47:40>(v8025)
  t709 = extract<39:32>(v8025)
  t710 = extract<31:24>(v8025)
  t711 = extract<23:16>(v8025)
  t712 = extract<15:8>(v8025)
  t713 = extract<63:56>(v8038)
  t714 = extract<55:48>(v8038)
  t715 = extract<47:40>(v8038)
  t716 = extract<39:32>(v8038)
  t717 = extract<31:24>(v8038)
  t718 = extract<23:16>(v8038)
  t719 = extract<15:8>(v8038)
  t720 = extract<63:56>(v8567)
  t721 = extract<55:48>(v8567)
  t722 = extract<47:40>(v8567)
  t723 = extract<39:32>(v8567)
  t724 = extract<31:24>(v7680)
  t725 = extract<23:16>(v7680)
  t726 = extract<15:8>(v7680)
  t727 = (v9514 - v9521)
  t728 = (extract<31:0>(v9538) & extract<31:0>(v9461))
  t729 = (v10728 - v10735)
  t730 = extract<63:56>(v10812)
  t731 = extract<55:48>(v10812)
  t732 = extract<47:40>(v10812)
  t733 = extract<39:32>(v10812)
  t734 = extract<31:24>(v10812)
  t735 = extract<23:16>(v10812)
  t736 = extract<15:8>(v10812)
  t737 = extract<63:56>(v10920)
  t738 = extract<55:48>(v10920)
  t739 = extract<47:40>(v10920)
  t740 = extract<39:32>(v10920)
  t741 = extract<31:24>(v10920)
  t742 = extract<23:16>(v10920)
  t743 = extract<15:8>(v10920)
  t744 = extract<63:56>(v11308)
  t745 = extract<55:48>(v11308)
  t746 = extract<47:40>(v11308)
  t747 = extract<39:32>(v11308)
  t748 = extract<31:24>(v11308)
  t749 = extract<23:16>(v11308)
  t750 = extract<15:8>(v11308)
  t751 = extract<31:0>(v11372)
  t752 = (v11363 - v11354)
  t753 = (extract<31:0>(v11372) + zext<?>(v11400))
  t754 = (v11363 - v11415)
  t755 = (v11406 - (v11390 + zext<?>(v11424)))
  t756 = extract<31:0>(v11497)
  t757 = (extract<31:0>(v11497) + zext<?>(v11525))
  t758 = (v11488 - v11540)
  t759 = (v11531 - (v11515 + zext<?>(v11549)))
  t760 = extract<63:56>(v11591)
  t761 = extract<55:48>(v11591)
  t762 = extract<47:40>(v11591)
  t763 = extract<39:32>(v11591)
  t764 = extract<31:24>(v11591)
  t765 = extract<23:16>(v11591)
  t766 = extract<15:8>(v11591)
  t767 = extract<31:0>(v11329)
  t768 = extract<63:56>(v11645)
  t769 = extract<55:48>(v11645)
  t770 = extract<47:40>(v11645)
  t771 = extract<39:32>(v11645)
  t772 = extract<31:24>(v11645)
  t773 = extract<23:16>(v11645)
  t774 = extract<15:8>(v11645)
  t775 = (v11630 & 0x1fffff)
  t776 = extract<31:0>(v11709)
  t777 = -(v11690)
  t778 = (v11734 + extract<31:0>(v11760))
  t779 = extract<31:0>(v11760)
  t780 = (v11779 - v11737)
  t781 = (v11793 - extract<31:0>(v11777))
  t782 = (v11779 & 0x1fffff)
  t783 = (v11802 & 0x1fffff)
  t784 = extract<63:56>(v11849)
  t785 = extract<55:48>(v11849)
  t786 = extract<47:40>(v11849)
  t787 = extract<39:32>(v11849)
  t788 = extract<31:24>(v11849)
  t789 = extract<23:16>(v11849)
  t790 = extract<15:8>(v11849)
  t791 = extract<31:0>(v11849)
  t792 = -(v11829)
  t793 = (extract<31:0>(v11709) + v11788)
  t794 = (v11929 & 0x1fffff)
  t795 = extract<31:0>(v11952)
  t796 = (v11954 & v11788)
  t797 = (v11957 | extract<31:0>(v11918))
  t798 = (v11837 - v11829)
  t799 = extract<31:0>(v11777)
  t800 = (v11737 + extract<31:0>(v11777))
  t801 = -(v11997)
  t802 = (v12006 & 0x1fffff)
  t803 = extract<31:0>(v12029)
  t804 = (v12031 & extract<31:0>(v11777))
  t805 = (v12034 | extract<31:0>(v11988))
  t806 = (v11892 + v11965)
  t807 = (v12050 - v11895)
  t808 = (v12061 - v12042)
  t809 = extract<31:0>(v12104)
  t810 = (v12050 & 0x1fffff)
  t811 = (v12070 & 0x1fffff)
  t812 = -(v12144)
  t813 = (v11965 + extract<31:0>(v11849))
  t814 = (v12203 & 0x1fffff)
  t815 = (v12152 - v12144)
  t816 = (v12042 + v11895)
  t817 = -(v12266)
  t818 = (v12275 & 0x1fffff)
  t819 = (((((v12289 == 1) ? 0x1 : 0x0) & ((((~(v11982) & ~(v11986)) == 1) ? 0x1 : 0x0) | (((v12027 == 1) ? 0x1 : 0x0) & v11994))) | (((~(v12244) & ~(v12248)) == 1) ? 0x1 : 0x0)) ^ (((((v12217 == 1) ? 0x1 : 0x0) & ((((~(v11912) & ~(v11916)) == 1) ? 0x1 : 0x0) | (((v11950 == 1) ? 0x1 : 0x0) & v11926))) | (((~(v12162) & ~(v12166)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v12128) ^ extract<7:0>(v12104))))
  t820 = zext<?>(v12314)
  t821 = extract<63:56>(v12396)
  t822 = extract<55:48>(v12396)
  t823 = extract<47:40>(v12396)
  t824 = extract<39:32>(v12396)
  t825 = extract<31:24>(v12396)
  t826 = extract<23:16>(v12396)
  t827 = extract<15:8>(v12396)
  t828 = extract<63:56>(v12438)
  t829 = extract<55:48>(v12438)
  t830 = extract<47:40>(v12438)
  t831 = extract<39:32>(v12438)
  t832 = extract<31:24>(v12438)
  t833 = extract<23:16>(v12438)
  t834 = extract<15:8>(v12438)
  t835 = extract<63:56>(v12607)
  t836 = extract<55:48>(v12607)
  t837 = extract<47:40>(v12607)
  t838 = extract<39:32>(v12607)
  t839 = extract<31:24>(v12607)
  t840 = extract<23:16>(v12607)
  t841 = extract<15:8>(v12607)
  t842 = extract<31:0>(v12457)
  t843 = (v12639 & 0x1fffff)
  t844 = -(v12642)
  t845 = (extract<31:0>(v12668) + extract<31:0>(v12690))
  t846 = (v12692 & 0x1fffff)
  t847 = -(v12725)
  t848 = extract<31:0>(v12791)
  t849 = (v12793 & extract<31:0>(v12690))
  t850 = (v12796 | extract<31:0>(v12775))
  t851 = (v12804 + extract<31:0>(v12753))
  t852 = (0x1fffff & v12812)
  t853 = extract<31:0>(v12862)
  t854 = -(v12838)
  t855 = extract<63:56>(v12894)
  t856 = extract<55:48>(v12894)
  t857 = extract<47:40>(v12894)
  t858 = extract<39:32>(v12894)
  t859 = extract<31:24>(v12894)
  t860 = extract<23:16>(v12894)
  t861 = extract<15:8>(v12894)
  t862 = extract<63:56>(v12920)
  t863 = extract<55:48>(v12920)
  t864 = extract<47:40>(v12920)
  t865 = extract<39:32>(v12920)
  t866 = extract<31:24>(v12920)
  t867 = extract<23:16>(v12920)
  t868 = extract<15:8>(v12920)
  t869 = extract<63:56>(v12933)
  t870 = extract<55:48>(v12933)
  t871 = extract<47:40>(v12933)
  t872 = extract<39:32>(v12933)
  t873 = extract<31:24>(v12933)
  t874 = extract<23:16>(v12933)
  t875 = extract<15:8>(v12933)
  t876 = extract<63:56>(v12957)
  t877 = extract<55:48>(v12957)
  t878 = extract<47:40>(v12957)
  t879 = extract<39:32>(v12957)
  t880 = extract<31:24>(v12957)
  t881 = extract<23:16>(v12957)
  t882 = extract<15:8>(v12957)
  t883 = (v12812 & 0x1fffff)
  t884 = (((((v12991 == 1) ? 0x1 : 0x0) & ((((~(v12769) & ~(v12773)) == 1) ? 0x1 : 0x0) | (((v12789 == 1) ? 0x1 : 0x0) & (((~(v12684) & ~(v12688)) == 1) ? 0x1 : 0x0)))) | (((~(v12886) & ~(v12890)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v12862))
  t885 = zext<?>(v13027)
  t886 = extract<63:56>(v13102)
  t887 = extract<55:48>(v13102)
  t888 = extract<47:40>(v13102)
  t889 = extract<39:32>(v13102)
  t890 = extract<31:24>(v13102)
  t891 = extract<23:16>(v13102)
  t892 = extract<15:8>(v13102)
  t893 = extract<63:56>(v13265)
  t894 = extract<55:48>(v13265)
  t895 = extract<47:40>(v13265)
  t896 = extract<39:32>(v13265)
  t897 = extract<31:24>(v13265)
  t898 = extract<23:16>(v13265)
  t899 = extract<15:8>(v13265)
  t900 = extract<63:56>(v13504)
  t901 = extract<55:48>(v13504)
  t902 = extract<47:40>(v13504)
  t903 = extract<39:32>(v13504)
  t904 = extract<31:24>(v13504)
  t905 = extract<23:16>(v13504)
  t906 = extract<15:8>(v13504)
  t907 = extract<63:56>(v13512)
  t908 = extract<55:48>(v13512)
  t909 = extract<47:40>(v13512)
  t910 = extract<39:32>(v13512)
  t911 = extract<31:24>(v13512)
  t912 = extract<23:16>(v13512)
  t913 = extract<15:8>(v13512)
  t914 = extract<63:56>(v13544)
  t915 = extract<55:48>(v13544)
  t916 = extract<47:40>(v13544)
  t917 = extract<39:32>(v13544)
  t918 = extract<31:24>(v13544)
  t919 = extract<23:16>(v13544)
  t920 = extract<15:8>(v13544)
  t921 = extract<63:56>(v13542)
  t922 = extract<55:48>(v13542)
  t923 = extract<47:40>(v13542)
  t924 = extract<39:32>(v13542)
  t925 = extract<31:24>(v13542)
  t926 = extract<23:16>(v13542)
  t927 = extract<15:8>(v13542)
  t928 = extract<7:0>(v13690)
  t929 = (0x2 * extract<7:0>(v13690))
  t930 = (0x3 * extract<7:0>(v13690))
  t931 = (0x4 * extract<7:0>(v13690))
  t932 = (0x5 * extract<7:0>(v13690))
  t933 = (0x6 * extract<7:0>(v13690))
  t934 = (0x7 * extract<7:0>(v13690))
  t935 = (0x8 * extract<7:0>(v13690))
  t936 = (0x9 * extract<7:0>(v13690))
  t937 = (0xa * extract<7:0>(v13690))
  t938 = (0xb * extract<7:0>(v13690))
  t939 = (0xc * extract<7:0>(v13690))
  t940 = (0xd * extract<7:0>(v13690))
  t941 = (0xe * extract<7:0>(v13690))
  t942 = (0xf * extract<7:0>(v13690))
  t943 = (0x10 * extract<7:0>(v13690))
  t944 = (0x11 * extract<7:0>(v13690))
  t945 = (0x12 * extract<7:0>(v13690))
  t946 = (0x13 * extract<7:0>(v13690))
  t947 = (0x14 * extract<7:0>(v13690))
  t948 = (0x15 * extract<7:0>(v13690))
  t949 = (0x16 * extract<7:0>(v13690))
  t950 = (0x17 * extract<7:0>(v13690))
  t951 = (0x18 * extract<7:0>(v13690))
  t952 = (0x19 * extract<7:0>(v13690))
  t953 = (0x1a * extract<7:0>(v13690))
  t954 = (0x1b * extract<7:0>(v13690))
  t955 = (0x1c * extract<7:0>(v13690))
  t956 = (0x1d * extract<7:0>(v13690))
  t957 = (0x1e * extract<7:0>(v13690))
  t958 = (0x1f * extract<7:0>(v13690))
  t959 = (0x20 * extract<7:0>(v13690))
  t960 = (0x21 * extract<7:0>(v13690))
  t961 = (0x22 * extract<7:0>(v13690))
  t962 = (0x23 * extract<7:0>(v13690))
  t963 = (0x24 * extract<7:0>(v13690))
  t964 = (0x25 * extract<7:0>(v13690))
  t965 = (0x26 * extract<7:0>(v13690))
  t966 = (0x27 * extract<7:0>(v13690))
  t967 = (0x28 * extract<7:0>(v13690))
  t968 = (0x29 * extract<7:0>(v13690))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a62eed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a059e2: mov rbp, rsp
    rbp = v2770;

    // 0x140a059ec: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140a059f4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140a059fc: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140a05a32: mov r10, rcx
    r10 = v2794;

    // 0x140a05a35: mov rbx, rcx
    rbx = v2794;

    // 0x140a05a38: xor r10, r8
    r10 = v2827;

    // 0x140a05a3f: mov rcx, r10
    rcx = v2840;

    // 0x140a05a46: mov r9, r10
    r9 = v2840;

    // 0x140a05a5d: mov r11, rbx
    r11 = v2831;

    // 0x140a05a60: mov r15, rbx
    r15 = v2831;

    // 0x140a05a63: xor r11, r10
    r11 = v2876;

    // 0x140a05a6a: mov rcx, r11
    rcx = v2889;

    // 0x140a05a71: mov rbx, r11
    rbx = v2889;

    // 0x140a05aa9: mov r11, r15
    r11 = v2880;

    // 0x140a05aac: xor r11, r10
    r11 = v2969;

    // 0x140a05ab3: mov rcx, r11
    rcx = v2980;

    // 0x140a05aba: mov rbx, r11
    rbx = v2980;

    // 0x140a05aeb: or rcx, r8
    rcx = v2949;

    // 0x140a05afb: mov r10, r15
    r10 = v2880;

    // 0x140a05b05: xor r10, r8
    r10 = v3072;

    // 0x140a05b0c: mov rcx, r10
    rcx = v3094;

    // 0x140a05b13: mov r11, r10
    r11 = v3094;

    // 0x140a05b54: imul r10, rcx
    r10 = v3193;

    // 0x140a05b96: imul rdi, r11
    rdi = v3259;

    // 0x140a05baa: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x140a05be3: xor r11, qword ptr [r12 + 0x150]
    r11 = t1;

    // 0x140a05bfb: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x140a05c06: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140a05c12: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140a05c27: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140a05c33: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140a05c42: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140a05c4e: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140a05c69: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140a05cd5: imul rsi, rcx
    rsi = v3596;

    // 0x140a05cf0: mov rcx, r13
    rcx = v2809;

    // 0x140a05d11: mov rsi, rax
    rsi = v3673;

    // 0x140a05d14: xor rsi, r11
    rsi = v3675;

    // 0x140a05d1b: mov rcx, rsi
    rcx = v3686;

    // 0x140a05d22: mov r10, rsi
    r10 = v3686;

    // 0x140a05d40: mov r12, rax
    r12 = v3673;

    // 0x140a05d43: xor r12, rbx
    r12 = v3722;

    // 0x140a05d4a: mov rcx, r12
    rcx = v3744;

    // 0x140a05d51: mov r15, r12
    r15 = v3744;

    // 0x140a05d73: mov rbx, rax
    rbx = v3673;

    // 0x140a05d7a: xor rbx, r11
    rbx = v3795;

    // 0x140a05d81: mov rcx, rbx
    rcx = v3817;

    // 0x140a05d88: mov r12, rbx
    r12 = v3817;

    // 0x140a05dc2: or r10, rcx
    r10 = v3848;

    // 0x140a05dd2: xor rax, r10
    rax = v3908;

    // 0x140a05dd9: mov rcx, rax
    rcx = v3917;

    // 0x140a05de0: mov r12, rax
    r12 = v3917;

    // 0x140a05e1b: imul r8, rcx
    r8 = v3665;

    // 0x140a05e1f: mov rsi, rcx
    rsi = v3978;

    // 0x140a05e25: mov r11, rax
    r11 = v4009;

    // 0x140a05e39: mov rdi, r13
    rdi = v2809;

    // 0x140a05e60: imul r8, rsi
    r8 = v4051;

    // 0x140a05e98: imul r8, rsi
    r8 = v4130;

    // 0x140a05ea6: mov r14, qword ptr [rbp - 8]
    r14 = v3413;

    // 0x140a05eaa: mov r10, r14
    r10 = v4162;

    // 0x140a05eb4: mov rcx, r10
    rcx = v4173;

    // 0x140a05ebb: mov rdi, r10
    rdi = v4173;

    // 0x140a05ed9: mov r8, r14
    r8 = v4162;

    // 0x140a05edc: mov rdx, r14
    rdx = v4162;

    // 0x140a05ee6: mov rcx, r8
    rcx = v4234;

    // 0x140a05eed: mov r14, r8
    r14 = v4234;

    // 0x140a05f04: mov r12, rdx
    r12 = v4225;

    // 0x140a05f0e: mov rcx, r12
    rcx = v4281;

    // 0x140a05f15: mov r8, r12
    r8 = v4281;

    // 0x140a05f33: mov r12, rdx
    r12 = v4225;

    // 0x140a05f3d: mov rcx, r12
    rcx = v4339;

    // 0x140a05f44: mov r13, r12
    r13 = v4339;

    // 0x140a05f72: mov r8, qword ptr [rbp - 0x20]
    r8 = v3573;

    // 0x140a05f76: imul r11, r8
    r11 = v4017;

    // 0x140a05f7e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4092;

    // 0x140a05f82: imul rsi, r8
    rsi = v4421;

    // 0x140a05f8a: imul rbx, r8
    rbx = v4202;

    // 0x140a05fbd: mov r14, rdx
    r14 = v4225;

    // 0x140a05fc7: mov rcx, r14
    rcx = v4501;

    // 0x140a05fce: mov r12, r14
    r12 = v4501;

    // 0x140a05ffa: mov r10, rcx
    r10 = v4562;

    // 0x140a06004: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2880;

    // 0x140a0600b: xor rdi, rax
    rdi = v4221;

    // 0x140a06012: mov rcx, rdi
    rcx = v4591;

    // 0x140a06019: mov r8, rdi
    r8 = v4591;

    // 0x140a06035: mov rax, r8
    rax = v4631;

    // 0x140a06038: sub rax, r13
    rax = v4653;

    // 0x140a06048: imul r9, qword ptr [rbp - 0x38]
    r9 = v4665;

    // 0x140a06057: mov r14, qword ptr [rbp - 0x40]
    r14 = v3452;

    // 0x140a0605b: mov r10, r14
    r10 = v4679;

    // 0x140a0605e: xor r10, rdi
    r10 = t2;

    // 0x140a06061: imul r10, rdi
    r10 = t3;

    // 0x140a06065: mov rcx, r10
    rcx = v4690;

    // 0x140a06068: shr rcx, 0x3c
    rcx = t4;

    // 0x140a0606c: mov rax, r10
    rax = v4690;

    // 0x140a0606f: shr rax, 0x20
    rax = t5;

    // 0x140a06073: shr rax, cl
    rax = t6;

    // 0x140a06076: add r9, r13
    r9 = v4673;

    // 0x140a06079: xor rax, r10
    rax = t7;

    // 0x140a0607c: imul rax, rdi
    rax = t8;

    // 0x140a0608a: mov r10, r14
    r10 = v4679;

    // 0x140a0608d: xor r10, rdi
    r10 = t9;

    // 0x140a06090: imul r10, rdi
    r10 = t10;

    // 0x140a06094: mov rcx, r10
    rcx = v4749;

    // 0x140a06097: shr rcx, 0x3c
    rcx = t11;

    // 0x140a0609b: mov r13, r10
    r13 = v4749;

    // 0x140a0609e: shr r13, 0x20
    r13 = t12;

    // 0x140a060a2: shr r13, cl
    r13 = t13;

    // 0x140a060a5: xor r13, r10
    r13 = t14;

    // 0x140a060a8: imul r13, rdi
    r13 = t15;

    // 0x140a060ac: xor rax, r13
    rax = t16;

    // 0x140a060b9: xor r10, rax
    r10 = t17;

    // 0x140a060c6: mov rdi, r14
    rdi = v4679;

    // 0x140a060c9: mov r12, r14
    r12 = v4679;

    // 0x140a060cc: xor rdi, rax
    rdi = t18;

    // 0x140a060cf: imul rdi, rax
    rdi = t19;

    // 0x140a060d3: mov rcx, rdi
    rcx = v4818;

    // 0x140a060d6: shr rcx, 0x3c
    rcx = t20;

    // 0x140a060da: mov r14, rdi
    r14 = v4818;

    // 0x140a060dd: shr r14, 0x20
    r14 = t21;

    // 0x140a060e1: shr r14, cl
    r14 = t22;

    // 0x140a060e4: xor r14, rdi
    r14 = t23;

    // 0x140a060e7: imul r14, rax
    r14 = t24;

    // 0x140a060eb: xor r14, r13
    r14 = t25;

    // 0x140a060f8: xor rcx, r14
    rcx = t26;

    // 0x140a060fb: mov r8, qword ptr [rbp - 0x70]
    r8 = v2796;

    // 0x140a06102: mov r11, qword ptr [rbp - 0x30]
    r11 = v3228;

    // 0x140a0611d: mov rdx, rdi
    rdx = v4900;

    // 0x140a06120: imul rdx, rax
    rdx = v4908;

    // 0x140a06128: or rcx, r10
    rcx = t27;

    // 0x140a06135: mov rax, qword ptr [rbp - 0x28]
    rax = v3625;

    // 0x140a06139: mov rcx, qword ptr [rcx + rax]
    rcx = v3327;

    // 0x140a0614b: mov rax, qword ptr [rbp - 0x60]
    rax = v4406;

    // 0x140a06153: sete r10b
    r10 = t28;

    // 0x140a06161: mov r14, r12
    r14 = v4809;

    // 0x140a06164: mov rax, r12
    rax = v4809;

    // 0x140a06167: xor r14, rdx
    r14 = t29;

    // 0x140a0616a: imul r14, rdx
    r14 = t30;

    // 0x140a0616e: mov rcx, r14
    rcx = v4987;

    // 0x140a06171: shr rcx, 0x3c
    rcx = t31;

    // 0x140a06175: mov r12, r14
    r12 = v4987;

    // 0x140a06178: shr r12, 0x20
    r12 = t32;

    // 0x140a0617c: shr r12, cl
    r12 = t33;

    // 0x140a0617f: mov rcx, rsi
    rcx = v4949;

    // 0x140a06182: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4423;

    // 0x140a0618e: xor r12, r14
    r12 = t34;

    // 0x140a06191: imul r12, rdx
    r12 = t35;

    // 0x140a06195: and r11b, r10b
    r11 = t36;

    // 0x140a06198: xor r12, r13
    r12 = t37;

    // 0x140a061ad: sete dl
    rdx = t38;

    // 0x140a061b0: movzx ecx, r11b
    rcx = t39;

    // 0x140a061b4: and edx, ecx
    rdx = t40;

    // 0x140a061b6: mov rbx, rdx
    rbx = v5102;

    // 0x140a061c7: xor rax, rdx
    rax = t41;

    // 0x140a061ca: imul rax, rdx
    rax = t42;

    // 0x140a061ce: mov rcx, rax
    rcx = v5131;

    // 0x140a061d1: shr rcx, 0x3c
    rcx = t43;

    // 0x140a061d5: mov r11, rax
    r11 = v5131;

    // 0x140a061d8: shr r11, 0x20
    r11 = t44;

    // 0x140a061dc: shr r11, cl
    r11 = t45;

    // 0x140a061df: xor r11, rax
    r11 = t46;

    // 0x140a061e2: imul r11, rdx
    r11 = t47;

    // 0x140a061e6: xor r11, r13
    r11 = t48;

    // 0x140a061ed: mov rcx, r11
    rcx = v5171;

    // 0x140a061f0: sub rcx, r9
    rcx = t49;

    // 0x140a061f3: mov r11, qword ptr [rbp - 0x18]
    r11 = v4910;

    // 0x140a061f7: sub rcx, r11
    rcx = t50;

    // 0x140a06204: add r13, rcx
    r13 = t51;

    // 0x140a06211: mov rax, qword ptr [rbp - 0x58]
    rax = v3673;

    // 0x140a06215: xor rax, rdx
    rax = v5219;

    // 0x140a0621c: mov rcx, rax
    rcx = v5230;

    // 0x140a06223: mov r10, rax
    r10 = v5230;

    // 0x140a0623b: imul r13, rbx
    r13 = t52;

    // 0x140a06242: mov r8, qword ptr [rbp - 0x20]
    r8 = v3573;

    // 0x140a06249: lea rsi, [r11 + r13]
    rsi = t53;

    // 0x140a0624d: sub rdi, rsi
    rdi = t54;

    // 0x140a06257: imul rdi, rax
    rdi = v5305;

    // 0x140a0625b: mov rcx, r10
    rcx = v5270;

    // 0x140a06264: sub rcx, r13
    rcx = t55;

    // 0x140a06267: sub rcx, rdi
    rcx = t56;

    // 0x140a06274: add r15, rcx
    r15 = t57;

    // 0x140a06281: mov rax, qword ptr [rbp - 8]
    rax = v3413;

    // 0x140a06285: mov r11, rax
    r11 = v5376;

    // 0x140a0628f: mov rcx, r11
    rcx = v5387;

    // 0x140a06296: mov rdx, r11
    rdx = v5387;

    // 0x140a062aa: mov r14, rax
    r14 = v5376;

    // 0x140a062b4: mov rcx, r14
    rcx = v5427;

    // 0x140a062bb: mov r12, r14
    r12 = v5427;

    // 0x140a062ed: mov rbx, rax
    rbx = v5376;

    // 0x140a062f7: mov rcx, rbx
    rcx = v5505;

    // 0x140a062fe: mov r14, rbx
    r14 = v5505;

    // 0x140a06329: mov r14, rax
    r14 = v5376;

    // 0x140a06333: mov rcx, r14
    rcx = v5572;

    // 0x140a0633a: mov r12, r14
    r12 = v5572;

    // 0x140a0635e: mov r10, qword ptr [rbp - 0x78]
    r10 = v4007;

    // 0x140a06365: imul r15, r10
    r15 = v5366;

    // 0x140a06369: mov r14, r10
    r14 = v5637;

    // 0x140a0637e: mov rbx, rcx
    rbx = v5672;

    // 0x140a06392: mov rcx, rax
    rcx = v5690;

    // 0x140a06399: mov r11, rax
    r11 = v5690;

    // 0x140a063b1: mov rcx, r11
    rcx = v5730;

    // 0x140a063bb: sub rcx, r13
    rcx = t58;

    // 0x140a063be: sub rcx, rdi
    rcx = t59;

    // 0x140a063c1: sub rcx, r15
    rcx = t60;

    // 0x140a063ce: add rdx, rcx
    rdx = t61;

    // 0x140a063d1: mov r12, qword ptr [rbp - 0x90]
    r12 = v3374;

    // 0x140a063db: add r9, rsi
    r9 = t62;

    // 0x140a063de: add r9, rdi
    r9 = t63;

    // 0x140a063e1: add r9, r15
    r9 = t64;

    // 0x140a063ee: add rax, r9
    rax = t65;

    // 0x140a063f5: mov r8, rbx
    r8 = v5679;

    // 0x140a063ff: add rax, rdx
    rax = v5836;

    // 0x140a06406: mov r11, qword ptr [rbp - 0x88]
    r11 = v2880;

    // 0x140a0641d: mov rdi, rsi
    rdi = v5902;

    // 0x140a0642c: or rax, rdi
    rax = v5912;

    // 0x140a0643d: mov r15, r11
    r15 = v5880;

    // 0x140a0645d: mov r11, qword ptr [rbp - 0x70]
    r11 = v2796;

    // 0x140a0649c: or rcx, rsi
    rcx = v6099;

    // 0x140a064ad: mov rdx, r11
    rdx = v6001;

    // 0x140a064c0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3465;

    // 0x140a064c4: sub rcx, rax
    rcx = t66;

    // 0x140a064d1: add rax, rcx
    rax = t67;

    // 0x140a064de: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3543;

    // 0x140a064e2: or rdx, rcx
    rdx = v6171;

    // 0x140a064e5: mov r13, r14
    r13 = v5648;

    // 0x140a064e8: or r13, r8
    r13 = v6187;

    // 0x140a064eb: or rdx, r13
    rdx = v6189;

    // 0x140a064ee: imul rdx, rax
    rdx = v6157;

    // 0x140a064f6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4446;

    // 0x140a064fd: mov rax, qword ptr [rbp - 0x50]
    rax = v4631;

    // 0x140a06511: mov rax, qword ptr [rbp - 0x38]
    rax = v3175;

    // 0x140a06515: imul rcx, rax
    rcx = v6232;

    // 0x140a06519: mov r8, rcx
    r8 = v6242;

    // 0x140a0652a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4562;

    // 0x140a0653f: add rcx, r14
    rcx = v6267;

    // 0x140a06542: imul rcx, rax
    rcx = v6269;

    // 0x140a06546: mov r9, rcx
    r9 = v6277;

    // 0x140a0654d: mov rcx, rax
    rcx = v6240;

    // 0x140a06550: or rcx, rsi
    rcx = v6294;

    // 0x140a06553: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5102;

    // 0x140a06557: mov r11, rbx
    r11 = v6303;

    // 0x140a0655a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4880;

    // 0x140a06561: or r11, r10
    r11 = t68;

    // 0x140a06584: imul rax, r10
    rax = v6344;

    // 0x140a0659f: imul rax, r10
    rax = v6377;

    // 0x140a065a7: mov r12, qword ptr [rbp - 0x30]
    r12 = v5313;

    // 0x140a065ab: or r10, r12
    r10 = v6307;

    // 0x140a065bf: mov rdx, r15
    rdx = v5948;

    // 0x140a065c6: add r8, rdi
    r8 = v6137;

    // 0x140a065c9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3452;

    // 0x140a065cd: sub rsi, r15
    rsi = v6434;

    // 0x140a065d0: imul rcx, rsi
    rcx = v6436;

    // 0x140a065d4: add r15, rcx
    r15 = v6444;

    // 0x140a065d7: mov rax, qword ptr [rbp - 0xc8]
    rax = v4936;

    // 0x140a065de: sub rax, r15
    rax = t69;

    // 0x140a065e1: imul rax, r11
    rax = t70;

    // 0x140a065e5: add r15, rax
    r15 = t71;

    // 0x140a065ec: sub rdi, rdx
    rdi = v6137;

    // 0x140a065ef: sub rdi, rcx
    rdi = t72;

    // 0x140a065f2: sub rdi, rax
    rdi = t73;

    // 0x140a065f5: add rax, rcx
    rax = t74;

    // 0x140a065f8: sub rsi, rax
    rsi = t75;

    // 0x140a065fb: mov rax, qword ptr [rbp - 0xd8]
    rax = v3387;

    // 0x140a06602: mov rcx, qword ptr [rbp - 8]
    rcx = v6106;

    // 0x140a06606: sub rax, rcx
    rax = v6535;

    // 0x140a06609: or r10, rbx
    r10 = t76;

    // 0x140a0660c: imul rdi, r12
    rdi = v6511;

    // 0x140a06610: sub rsi, rdi
    rsi = t77;

    // 0x140a06613: imul rsi, r13
    rsi = v6558;

    // 0x140a0661b: or r13, r10
    r13 = t78;

    // 0x140a0661e: imul rax, r13
    rax = t79;

    // 0x140a06622: add rax, rcx
    rax = v6588;

    // 0x140a06625: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x140a0662c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5861;

    // 0x140a06639: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3158;

    // 0x140a06640: or rsi, qword ptr [rbp - 0x118]
    rsi = v3043;

    // 0x140a06647: mov rax, qword ptr [rbp - 0x80]
    rax = v2956;

    // 0x140a0664b: or rax, rsi
    rax = v6628;

    // 0x140a0664e: or rax, r11
    rax = v6309;

    // 0x140a0665b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2796;

    // 0x140a06693: mov rsi, rax
    rsi = v6705;

    // 0x140a066af: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3400;

    // 0x140a066b6: sub rcx, rdx
    rcx = v6743;

    // 0x140a066b9: imul rcx, r13
    rcx = t80;

    // 0x140a066bd: add rcx, rdx
    rcx = v6753;

    // 0x140a066c5: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3426;

    // 0x140a066cc: sub rdx, r11
    rdx = t81;

    // 0x140a066d9: add rcx, rdx
    rcx = t82;

    // 0x140a066dc: imul rcx, r13
    rcx = t83;

    // 0x140a066ed: add rdx, rcx
    rdx = t84;

    // 0x140a066ff: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3439;

    // 0x140a06706: imul rcx, rdx
    rcx = t85;

    // 0x140a0670a: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3354;

    // 0x140a06711: sub rdx, r11
    rdx = t86;

    // 0x140a06714: mov r13, qword ptr [rbp - 0x78]
    r13 = v5637;

    // 0x140a06718: or r10, r13
    r10 = t87;

    // 0x140a0671b: imul rdx, r10
    rdx = t88;

    // 0x140a0671f: sub rcx, r11
    rcx = t89;

    // 0x140a06722: add r11, rdx
    r11 = t90;

    // 0x140a06725: sub rcx, rdx
    rcx = t91;

    // 0x140a06728: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5679;

    // 0x140a06733: add rcx, r11
    rcx = v6868;

    // 0x140a0673e: add rsi, rbx
    rsi = v6701;

    // 0x140a06741: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6705;

    // 0x140a06753: add r8, rcx
    r8 = v6921;

    // 0x140a06756: mov r11, qword ptr [rbp - 0x30]
    r11 = v5313;

    // 0x140a0675e: add rsi, r8
    rsi = v6935;

    // 0x140a06761: sub rcx, r8
    rcx = v6921;

    // 0x140a06764: add r9, rcx
    r9 = v6947;

    // 0x140a06767: add rax, rcx
    rax = v6947;

    // 0x140a0676e: add rsi, r9
    rsi = v6971;

    // 0x140a06771: sub rax, r9
    rax = v6963;

    // 0x140a06774: mov r9, rdx
    r9 = v6884;

    // 0x140a0677b: add rax, rsi
    rax = v6975;

    // 0x140a06786: add r15, rdi
    r15 = t92;

    // 0x140a06789: mov rax, qword ptr [rbp - 0x40]
    rax = v6566;

    // 0x140a0678d: add rax, r15
    rax = t93;

    // 0x140a06798: mov rax, qword ptr [rbp - 0x48]
    rax = v6203;

    // 0x140a067ae: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3478;

    // 0x140a067bd: add rax, rdx
    rax = v7060;

    // 0x140a067d2: mov r8, qword ptr [rbp - 8]
    r8 = v6664;

    // 0x140a067d9: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3491;

    // 0x140a067e0: lea rcx, [rax + rsi]
    rcx = t94;

    // 0x140a067e4: imul rcx, r10
    rcx = t95;

    // 0x140a067f2: imul rdx, rsi
    rdx = t96;

    // 0x140a067f6: add rdx, rax
    rdx = t97;

    // 0x140a067f9: sub rdx, rcx
    rdx = t98;

    // 0x140a067fc: add rcx, r8
    rcx = t99;

    // 0x140a06809: add rax, rcx
    rax = t100;

    // 0x140a06810: add rax, rdx
    rax = v7141;

    // 0x140a0681b: mov rax, qword ptr [rbp - 0x60]
    rax = v5171;

    // 0x140a0681f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6316;

    // 0x140a06826: sub rax, r8
    rax = t101;

    // 0x140a06829: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6352;

    // 0x140a06830: sub rax, r15
    rax = t102;

    // 0x140a06833: mov rcx, rax
    rcx = v7186;

    // 0x140a06840: add rax, rcx
    rax = t103;

    // 0x140a06843: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5102;

    // 0x140a06847: imul rax, rbx
    rax = t104;

    // 0x140a0684b: lea rcx, [r15 + rax]
    rcx = t105;

    // 0x140a0684f: add rcx, qword ptr [rbp - 0x50]
    rcx = t106;

    // 0x140a0685d: sub rdx, rcx
    rdx = t107;

    // 0x140a06860: imul rdx, r11
    rdx = v7224;

    // 0x140a06864: add rcx, rdx
    rcx = t108;

    // 0x140a06871: sub rsi, rcx
    rsi = t109;

    // 0x140a06874: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5730;

    // 0x140a0687b: imul rsi, r13
    rsi = v7246;

    // 0x140a06882: sub rcx, rdx
    rcx = t110;

    // 0x140a06885: sub rcx, rax
    rcx = t111;

    // 0x140a06888: sub rcx, rsi
    rcx = t112;

    // 0x140a0688b: mov r10, rsi
    r10 = v7264;

    // 0x140a0688e: mov rsi, rcx
    rsi = v7292;

    // 0x140a0689b: add rcx, rsi
    rcx = t113;

    // 0x140a0689e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3374;

    // 0x140a068a5: mov r8, qword ptr [rbp - 0x98]
    r8 = v4446;

    // 0x140a068b6: add r8, rax
    r8 = t114;

    // 0x140a068b9: add r8, rdx
    r8 = t115;

    // 0x140a068bc: add r8, r10
    r8 = t116;

    // 0x140a068c9: add rax, r8
    rax = t117;

    // 0x140a068d0: add rax, rcx
    rax = v7368;

    // 0x140a068e5: imul rax, r11
    rax = v7399;

    // 0x140a06904: imul rax, r11
    rax = v7423;

    // 0x140a06918: imul rcx, r13
    rcx = v7415;

    // 0x140a06939: mov r10, qword ptr [rbp - 0x38]
    r10 = v6385;

    // 0x140a0694d: imul rcx, rbx
    rcx = t118;

    // 0x140a06951: mov rdx, r13
    rdx = v6847;

    // 0x140a06957: sub r14, rcx
    r14 = t119;

    // 0x140a06964: add rsi, r14
    rsi = t120;

    // 0x140a06967: imul rsi, rdx
    rsi = v7519;

    // 0x140a0696b: sub r14, rsi
    r14 = t121;

    // 0x140a06978: add rdx, r14
    rdx = t122;

    // 0x140a0697f: add rax, qword ptr [rbp - 0x120]
    rax = v3304;

    // 0x140a0698d: add rax, rcx
    rax = t123;

    // 0x140a06990: add rax, rsi
    rax = t124;

    // 0x140a06993: add rax, rdx
    rax = v7585;

    // 0x140a069a0: add rcx, rax
    rcx = t125;

    // 0x140a069a3: add rcx, qword ptr [rbp - 0x10]
    rcx = t126;

    // 0x140a069ae: pop rbp
    rbp = v2057;

    // 0x1405c12fb: mov rbp, rsp
    rbp = v7632;

    // 0x1405c1305: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1405c130d: mov r10, qword ptr [r12 + 0x100]
    r10 = v7045;

    // 0x1405c1319: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v7451;

    // 0x1405c132e: shr r10d, 0x1f
    r10 = t127;

    // 0x1405c1339: mov rdx, r9
    rdx = v7688;

    // 0x1405c1357: imul rdi, r10
    rdi = t128;

    // 0x1405c1382: mov r14, rsi
    r14 = v7758;

    // 0x1405c13c3: sub rcx, rdi
    rcx = t129;

    // 0x1405c13c9: add rax, rdi
    rax = t130;

    // 0x1405c13d2: imul rcx, rdi
    rcx = v7837;

    // 0x1405c13d6: add rax, rcx
    rax = t131;

    // 0x1405c13d9: mov rcx, qword ptr [r12]
    rcx = v6602;

    // 0x1405c13e4: mov rcx, qword ptr [r12 + 8]
    rcx = v6592;

    // 0x1405c13ed: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6757;

    // 0x1405c13f9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6810;

    // 0x1405c1402: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1405c1411: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v6890;

    // 0x1405c141d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6997;

    // 0x1405c142c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7026;

    // 0x1405c144a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1405c1459: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1405c1465: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7153;

    // 0x1405c1474: mov rcx, qword ptr [r12 + 0x198]
    rcx = v7380;

    // 0x1405c148d: mov rdx, qword ptr [rcx + rax]
    rdx = v3327;

    // 0x1405c149b: mov r14, rdx
    r14 = v8053;

    // 0x1405c14a5: mov rcx, r14
    rcx = v8066;

    // 0x1405c14ac: mov rax, r14
    rax = v8066;

    // 0x1405c14c7: mov r14, rdx
    r14 = v8053;

    // 0x1405c14d1: mov rcx, r14
    rcx = v8117;

    // 0x1405c14df: mov r12, r14
    r12 = v8117;

    // 0x1405c150a: mov r14, rdx
    r14 = v8053;

    // 0x1405c1514: mov rcx, r14
    rcx = v8195;

    // 0x1405c151b: mov r13, r14
    r13 = v8195;

    // 0x1405c156f: mov rcx, rdx
    rcx = v8295;

    // 0x1405c1576: mov r15, rdx
    r15 = v8295;

    // 0x1405c15a1: or ecx, r10d
    rcx = t127;

    // 0x1405c15a4: mov r15, qword ptr [rbp - 0x88]
    r15 = v7692;

    // 0x1405c15b2: imul rax, rcx
    rax = t132;

    // 0x1405c15b6: mov r12, rcx
    r12 = v8363;

    // 0x1405c15b9: sub r13, rax
    r13 = t133;

    // 0x1405c15bc: imul r13, rdi
    r13 = v8388;

    // 0x1405c15c3: add r14, rax
    r14 = t134;

    // 0x1405c15c6: add r14, r13
    r14 = t135;

    // 0x1405c15ec: mov rsi, rcx
    rsi = v8455;

    // 0x1405c15fc: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7934;

    // 0x1405c1603: mov rcx, rdx
    rcx = v8468;

    // 0x1405c1630: mov rdx, r9
    rdx = v8509;

    // 0x1405c1643: imul r10, rsi
    r10 = v8492;

    // 0x1405c165a: mov r13, r12
    r13 = v8386;

    // 0x1405c165d: imul r8, r12
    r8 = t136;

    // 0x1405c1661: add rdx, r8
    rdx = t137;

    // 0x1405c167b: mov r12, qword ptr [rbp - 0x18]
    r12 = v7790;

    // 0x1405c1683: add rax, rdx
    rax = v8606;

    // 0x1405c168a: sub r8, rdx
    r8 = v8598;

    // 0x1405c16dc: imul r10, rsi
    r10 = v8681;

    // 0x1405c16f3: imul r8, r13
    r8 = t138;

    // 0x1405c16fb: add r9, r8
    r9 = t139;

    // 0x1405c1719: add rax, r9
    rax = v8805;

    // 0x1405c1720: sub rdx, r9
    rdx = v8797;

    // 0x1405c176d: imul rcx, rsi
    rcx = v8875;

    // 0x1405c1784: imul r8, r13
    r8 = t140;

    // 0x1405c1788: add r9, r8
    r9 = t141;

    // 0x1405c17a5: add rdi, r9
    rdi = v8969;

    // 0x1405c17af: sub rdx, r9
    rdx = v8977;

    // 0x1405c17bf: mov r13, rcx
    r13 = v9018;

    // 0x1405c1807: sub rdx, r9
    rdx = v9088;

    // 0x1405c181e: add rcx, r9
    rcx = v9114;

    // 0x1405c182e: mov r15, rdx
    r15 = v9132;

    // 0x1405c183b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8012;

    // 0x1405c183f: mov rbx, rdi
    rbx = v9144;

    // 0x1405c1842: xor rbx, r9
    rbx = t142;

    // 0x1405c1845: imul rbx, r9
    rbx = t143;

    // 0x1405c1849: mov rcx, rbx
    rcx = v9155;

    // 0x1405c184c: shr rcx, 0x3c
    rcx = t144;

    // 0x1405c1850: mov rdx, rbx
    rdx = v9155;

    // 0x1405c1853: shr rdx, 0x20
    rdx = t145;

    // 0x1405c1857: shr rdx, cl
    rdx = t146;

    // 0x1405c185a: mov rax, qword ptr [rbp - 0x10]
    rax = v7758;

    // 0x1405c1862: add r15, r8
    r15 = v9140;

    // 0x1405c186c: xor rdx, rbx
    rdx = t147;

    // 0x1405c186f: imul rdx, r9
    rdx = t148;

    // 0x1405c187d: mov r9, rdi
    r9 = v9144;

    // 0x1405c1880: xor r9, r8
    r9 = t149;

    // 0x1405c1883: imul r9, r8
    r9 = t150;

    // 0x1405c1887: mov rcx, r9
    rcx = v9231;

    // 0x1405c188a: shr rcx, 0x3c
    rcx = t151;

    // 0x1405c188e: mov rbx, r9
    rbx = v9231;

    // 0x1405c1891: shr rbx, 0x20
    rbx = t152;

    // 0x1405c1895: shr rbx, cl
    rbx = t153;

    // 0x1405c1898: xor rbx, r9
    rbx = t154;

    // 0x1405c189b: imul rbx, r8
    rbx = t155;

    // 0x1405c189f: xor rbx, rdx
    rbx = t156;

    // 0x1405c18ac: mov r12, rdi
    r12 = v9144;

    // 0x1405c18af: xor r12, r15
    r12 = t157;

    // 0x1405c18b2: imul r12, r15
    r12 = t158;

    // 0x1405c18b6: mov rcx, r12
    rcx = v9289;

    // 0x1405c18b9: shr rcx, 0x3c
    rcx = t159;

    // 0x1405c18bd: mov r9, r12
    r9 = v9289;

    // 0x1405c18c0: shr r9, 0x20
    r9 = t160;

    // 0x1405c18c4: shr r9, cl
    r9 = t161;

    // 0x1405c18d1: add r8, rbx
    r8 = t162;

    // 0x1405c18d4: xor r9, r12
    r9 = t163;

    // 0x1405c18d7: imul r9, r15
    r9 = t164;

    // 0x1405c18db: xor r9, rdx
    r9 = t165;

    // 0x1405c18e8: mov r15, rdi
    r15 = v9144;

    // 0x1405c18eb: xor r15, rbx
    r15 = t166;

    // 0x1405c18ee: imul r15, rbx
    r15 = t167;

    // 0x1405c18f2: mov rcx, r15
    rcx = v9357;

    // 0x1405c18f5: shr rcx, 0x3c
    rcx = t168;

    // 0x1405c18f9: mov r12, r15
    r12 = v9357;

    // 0x1405c18fc: shr r12, 0x20
    r12 = t169;

    // 0x1405c1900: shr r12, cl
    r12 = t170;

    // 0x1405c190d: xor rcx, r9
    rcx = t171;

    // 0x1405c1910: xor r12, r15
    r12 = t172;

    // 0x1405c1913: imul r12, rbx
    r12 = t173;

    // 0x1405c1917: xor r12, rdx
    r12 = t174;

    // 0x1405c1924: xor rbx, r12
    rbx = t175;

    // 0x1405c1927: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8643;

    // 0x1405c1941: or rbx, rcx
    rbx = t176;

    // 0x1405c1944: sete r9b
    r9 = t177;

    // 0x1405c1952: mov rax, rdi
    rax = v9144;

    // 0x1405c1955: xor rax, rbx
    rax = t178;

    // 0x1405c1958: imul rax, rbx
    rax = t179;

    // 0x1405c195c: mov rcx, rax
    rcx = v9474;

    // 0x1405c195f: shr rcx, 0x3c
    rcx = t180;

    // 0x1405c1963: mov r15, rax
    r15 = v9474;

    // 0x1405c1966: shr r15, 0x20
    r15 = t181;

    // 0x1405c196a: shr r15, cl
    r15 = t182;

    // 0x1405c196d: xor r15, rax
    r15 = t183;

    // 0x1405c1970: imul r15, rbx
    r15 = t184;

    // 0x1405c1974: xor r15, rdx
    r15 = t185;

    // 0x1405c1986: sete dl
    rdx = t186;

    // 0x1405c1989: and edx, r9d
    rdx = t187;

    // 0x1405c198c: imul rdx, r8
    rdx = t188;

    // 0x1405c199a: mov r12, qword ptr [rbp - 0xc8]
    r12 = v7960;

    // 0x1405c19a1: mov r9, r12
    r9 = v9554;

    // 0x1405c19a4: xor r9, r8
    r9 = v9552;

    // 0x1405c19ab: mov rcx, r9
    rcx = v9565;

    // 0x1405c19b2: mov rdi, r9
    rdi = v9565;

    // 0x1405c19c9: mov r15, r12
    r15 = v9554;

    // 0x1405c19cc: xor r15, rbx
    r15 = v9601;

    // 0x1405c19d3: mov rcx, r15
    rcx = v9612;

    // 0x1405c19da: mov r9, r15
    r9 = v9612;

    // 0x1405c19fc: mov rbx, r12
    rbx = v9554;

    // 0x1405c19ff: xor rbx, r8
    rbx = v9663;

    // 0x1405c1a06: mov rcx, rbx
    rcx = v9674;

    // 0x1405c1a0d: mov r15, rbx
    r15 = v9674;

    // 0x1405c1a48: mov rbx, r12
    rbx = v9554;

    // 0x1405c1a4b: xor rbx, r9
    rbx = v9746;

    // 0x1405c1a52: mov rcx, rbx
    rcx = v9757;

    // 0x1405c1a59: mov r15, rbx
    r15 = v9757;

    // 0x1405c1a60: shr r15, cl
    r15 = v9772;

    // 0x1405c1a7d: mov r11, qword ptr [rbp - 0x50]
    r11 = v8457;

    // 0x1405c1a92: sub r9, rdx
    r9 = t189;

    // 0x1405c1a95: imul r9, rbx
    r9 = v9837;

    // 0x1405c1aa6: mov rcx, qword ptr [rcx + r14]
    rcx = v3327;

    // 0x1405c1aae: mov rax, qword ptr [rbp - 0x48]
    rax = v8614;

    // 0x1405c1abd: mov rax, qword ptr [rbp - 0x38]
    rax = v8811;

    // 0x1405c1ad0: mov r15, rax
    r15 = v9894;

    // 0x1405c1ae1: mov rsi, r12
    rsi = v9554;

    // 0x1405c1ae4: xor rsi, rax
    rsi = v9914;

    // 0x1405c1aeb: mov rcx, rsi
    rcx = v9925;

    // 0x1405c1af2: mov r8, rsi
    r8 = v9925;

    // 0x1405c1b0d: add r9, rdx
    r9 = t190;

    // 0x1405c1b10: mov rax, r8
    rax = v9965;

    // 0x1405c1b13: sub rax, r9
    rax = t191;

    // 0x1405c1b20: add rdx, rax
    rdx = t192;

    // 0x1405c1b2d: mov rax, rbx
    rax = v9888;

    // 0x1405c1b30: xor rax, r8
    rax = v10011;

    // 0x1405c1b37: mov rcx, rax
    rcx = v10022;

    // 0x1405c1b3e: mov rdi, rax
    rdi = v10022;

    // 0x1405c1b55: mov r10, rbx
    r10 = v9888;

    // 0x1405c1b58: xor r10, rsi
    r10 = v10058;

    // 0x1405c1b5f: mov rcx, r10
    rcx = v10069;

    // 0x1405c1b66: mov rax, r10
    rax = v10069;

    // 0x1405c1b88: mov r10, rbx
    r10 = v9888;

    // 0x1405c1b8b: mov rsi, rbx
    rsi = v9888;

    // 0x1405c1b95: xor r10, r8
    r10 = v10120;

    // 0x1405c1b9c: mov rcx, r10
    rcx = v10144;

    // 0x1405c1ba3: mov r14, r10
    r14 = v10144;

    // 0x1405c1bba: mov r11, rcx
    r11 = v10175;

    // 0x1405c1bd8: mov rbx, rcx
    rbx = v10215;

    // 0x1405c1be9: mov r8, rsi
    r8 = v10124;

    // 0x1405c1bec: xor r8, rdi
    r8 = v10235;

    // 0x1405c1bf3: mov rcx, r8
    rcx = v10246;

    // 0x1405c1bfa: mov r10, r8
    r10 = v10246;

    // 0x1405c1c23: mov rax, rbx
    rax = v10222;

    // 0x1405c1c34: add rdx, r9
    rdx = v9983;

    // 0x1405c1c37: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7790;

    // 0x1405c1c3d: mov rcx, rax
    rcx = v10347;

    // 0x1405c1c44: mov rax, qword ptr [rbp - 0x20]
    rax = v8567;

    // 0x1405c1c58: sub rsi, rdx
    rsi = t193;

    // 0x1405c1c5f: lea rcx, [rdx + rsi]
    rcx = v10337;

    // 0x1405c1c6d: sub r13, rcx
    r13 = t194;

    // 0x1405c1c74: add rcx, r13
    rcx = v10401;

    // 0x1405c1c81: sub r11, rcx
    r11 = t195;

    // 0x1405c1c8e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7656;

    // 0x1405c1c92: mov r9, rdi
    r9 = v10437;

    // 0x1405c1c95: xor r9, r14
    r9 = t196;

    // 0x1405c1c98: imul r9, r14
    r9 = t197;

    // 0x1405c1c9c: mov rcx, r9
    rcx = v10448;

    // 0x1405c1c9f: shr rcx, 0x3c
    rcx = t198;

    // 0x1405c1ca3: mov r8, r9
    r8 = v10448;

    // 0x1405c1ca6: shr r8, 0x20
    r8 = t199;

    // 0x1405c1caa: shr r8, cl
    r8 = t200;

    // 0x1405c1cad: xor r8, r9
    r8 = t201;

    // 0x1405c1cba: mov r12, rdi
    r12 = v10437;

    // 0x1405c1cbd: xor r12, r15
    r12 = t202;

    // 0x1405c1cc0: imul r12, r15
    r12 = t203;

    // 0x1405c1cc4: mov rcx, r12
    rcx = v10495;

    // 0x1405c1cc7: shr rcx, 0x3c
    rcx = t204;

    // 0x1405c1ccb: mov r9, r12
    r9 = v10495;

    // 0x1405c1cce: shr r9, 0x20
    r9 = t205;

    // 0x1405c1cd2: shr r9, cl
    r9 = t206;

    // 0x1405c1cd5: imul r8, r14
    r8 = t207;

    // 0x1405c1cd9: xor r9, r12
    r9 = t208;

    // 0x1405c1cdc: imul r9, r15
    r9 = t209;

    // 0x1405c1ce0: xor r8, r9
    r8 = t210;

    // 0x1405c1ced: mov r15, rdi
    r15 = v10437;

    // 0x1405c1cf0: xor r15, r14
    r15 = t211;

    // 0x1405c1cf3: imul r15, r14
    r15 = t212;

    // 0x1405c1cf7: mov rcx, r15
    rcx = v10557;

    // 0x1405c1cfa: shr rcx, 0x3c
    rcx = t213;

    // 0x1405c1cfe: mov r12, r15
    r12 = v10557;

    // 0x1405c1d01: shr r12, 0x20
    r12 = t214;

    // 0x1405c1d05: shr r12, cl
    r12 = t215;

    // 0x1405c1d12: xor rcx, r8
    rcx = t216;

    // 0x1405c1d15: xor r12, r15
    r12 = t217;

    // 0x1405c1d18: imul r12, r14
    r12 = t218;

    // 0x1405c1d1c: xor r12, r9
    r12 = t219;

    // 0x1405c1d29: xor r8, r12
    r8 = t220;

    // 0x1405c1d2c: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7669;

    // 0x1405c1d3d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7758;

    // 0x1405c1d50: or r8, rcx
    r8 = t221;

    // 0x1405c1d53: sete r8b
    r8 = t222;

    // 0x1405c1d57: and r8b, bl
    r8 = t223;

    // 0x1405c1d64: mov rax, rdi
    rax = v10437;

    // 0x1405c1d67: xor rax, r15
    rax = t224;

    // 0x1405c1d6a: imul rax, r15
    rax = t225;

    // 0x1405c1d6e: mov rcx, rax
    rcx = v10688;

    // 0x1405c1d71: shr rcx, 0x3c
    rcx = t226;

    // 0x1405c1d75: mov r12, rax
    r12 = v10688;

    // 0x1405c1d78: shr r12, 0x20
    r12 = t227;

    // 0x1405c1d7c: shr r12, cl
    r12 = t228;

    // 0x1405c1d7f: xor r12, rax
    r12 = t229;

    // 0x1405c1d82: imul r12, r15
    r12 = t230;

    // 0x1405c1d86: xor r12, r9
    r12 = t231;

    // 0x1405c1d98: sete bl
    rbx = t232;

    // 0x1405c1da5: xor rdi, rax
    rdi = t233;

    // 0x1405c1da8: imul rdi, rax
    rdi = t234;

    // 0x1405c1dac: mov rcx, rdi
    rcx = v10763;

    // 0x1405c1daf: shr rcx, 0x3c
    rcx = t235;

    // 0x1405c1db3: mov r12, rdi
    r12 = v10763;

    // 0x1405c1db6: shr r12, 0x20
    r12 = t236;

    // 0x1405c1dba: shr r12, cl
    r12 = t237;

    // 0x1405c1dc3: xor r12, rdi
    r12 = t238;

    // 0x1405c1dc6: imul r12, rax
    r12 = t239;

    // 0x1405c1dca: xor r12, r9
    r12 = t240;

    // 0x1405c1dd4: mov rax, r12
    rax = v10812;

    // 0x1405c1dd7: sub rax, rdx
    rax = t241;

    // 0x1405c1dda: sub rax, rsi
    rax = v10832;

    // 0x1405c1ddd: sub rax, r13
    rax = v10840;

    // 0x1405c1de0: sub rax, r11
    rax = v10848;

    // 0x1405c1ded: add rcx, rax
    rcx = t242;

    // 0x1405c1df0: add rdx, qword ptr [rbp - 0xd0]
    rdx = t243;

    // 0x1405c1df7: add rdx, rsi
    rdx = v10874;

    // 0x1405c1dfa: add rdx, r13
    rdx = v10882;

    // 0x1405c1dfd: add rdx, r11
    rdx = v10890;

    // 0x1405c1e0a: add rax, rdx
    rax = t244;

    // 0x1405c1e11: add rax, rcx
    rax = v10908;

    // 0x1405c1e24: mov r15, qword ptr [rbp - 0xe0]
    r15 = v9873;

    // 0x1405c1e2b: mov rdx, r15
    rdx = v10956;

    // 0x1405c1e31: mov r8, qword ptr [rbp - 0x80]
    r8 = v7895;

    // 0x1405c1e35: sub r8, rdx
    r8 = v10967;

    // 0x1405c1e38: mov al, byte ptr [rbp - 4]
    rax = t245;

    // 0x1405c1e3b: or al, r14b
    rax = t246;

    // 0x1405c1e44: or rax, qword ptr [rbp - 0x48]
    rax = v9894;

    // 0x1405c1e48: mov rsi, r8
    rsi = v10969;

    // 0x1405c1e53: mov rdi, r15
    rdi = v10956;

    // 0x1405c1e59: add rdx, rsi
    rdx = v11004;

    // 0x1405c1e5c: sub rdi, rdx
    rdi = v11012;

    // 0x1405c1e5f: mov r13, qword ptr [rbp - 0x38]
    r13 = v10347;

    // 0x1405c1e67: add rsi, rdi
    rsi = v11037;

    // 0x1405c1e6a: sub r8, rsi
    r8 = v10969;

    // 0x1405c1e75: mov rsi, r15
    rsi = v10956;

    // 0x1405c1e7e: mov r9, qword ptr [rbp - 0x20]
    r9 = v10369;

    // 0x1405c1e82: mov rcx, r9
    rcx = v11083;

    // 0x1405c1e89: sub rsi, rdx
    rsi = v11076;

    // 0x1405c1e8c: sub rsi, rcx
    rsi = v11091;

    // 0x1405c1e8f: sub rsi, rdi
    rsi = v11099;

    // 0x1405c1e92: add rdi, rdx
    rdi = v11019;

    // 0x1405c1e95: mov rdx, r8
    rdx = v11049;

    // 0x1405c1e98: sub rdx, rcx
    rdx = v11123;

    // 0x1405c1e9b: add rdi, rcx
    rdi = v11087;

    // 0x1405c1ea3: sub rdx, rsi
    rdx = v11125;

    // 0x1405c1ea6: add rdi, rsi
    rdi = v11141;

    // 0x1405c1eb1: add rdi, rdx
    rdi = v11172;

    // 0x1405c1eb8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10295;

    // 0x1405c1ec7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7908;

    // 0x1405c1ece: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7999;

    // 0x1405c1ed5: sub rdx, rsi
    rdx = t247;

    // 0x1405c1f05: mov rcx, rdx
    rcx = v11215;

    // 0x1405c1f0c: add rcx, rsi
    rcx = v11213;

    // 0x1405c1f16: mov rdx, r15
    rdx = v10956;

    // 0x1405c1f19: mov r12, qword ptr [rbp - 0x28]
    r12 = v7921;

    // 0x1405c1f1d: or rdx, r12
    rdx = v11329;

    // 0x1405c1f20: lea rcx, [r15 + r12]
    rcx = v11329;

    // 0x1405c1f24: mov r14, rcx
    r14 = v11338;

    // 0x1405c1f27: sub r14, rdx
    r14 = t248;

    // 0x1405c1f34: mov rsi, r12
    rsi = v11329;

    // 0x1405c1f37: and rsi, rdx
    rsi = t249;

    // 0x1405c1f3a: mov rdi, rcx
    rdi = v11338;

    // 0x1405c1f3d: and rdi, rdx
    rdi = t250;

    // 0x1405c1f40: mov r8, r12
    r8 = v11329;

    // 0x1405c1f43: shr r8, 0x26
    r8 = t251;

    // 0x1405c1f47: mov r9, r15
    r9 = v10956;

    // 0x1405c1f51: or ebx, r8d
    rbx = t252;

    // 0x1405c1f57: adc r9d, r8d
    r9 = t253;

    // 0x1405c1f5a: and rdx, r14
    rdx = t254;

    // 0x1405c1f60: sbb r9d, ebx
    r9 = t255;

    // 0x1405c1f63: shl r9, 0x26
    r9 = t256;

    // 0x1405c1f67: or r9, rdx
    r9 = t257;

    // 0x1405c1f6a: mov r10, qword ptr [rbp - 0x30]
    r10 = v7947;

    // 0x1405c1f6e: mov rdx, r10
    rdx = v11453;

    // 0x1405c1f71: sub rdx, r9
    rdx = t258;

    // 0x1405c1f78: add rdx, r9
    rdx = v11446;

    // 0x1405c1f85: mov rsi, r15
    rsi = v10956;

    // 0x1405c1f8b: and rcx, rax
    rcx = t259;

    // 0x1405c1f8e: mov rdi, r12
    rdi = v11329;

    // 0x1405c1f91: shr rdi, 0x25
    rdi = t260;

    // 0x1405c1f95: mov r8, r15
    r8 = v10956;

    // 0x1405c1f9f: or ebx, edi
    rbx = t261;

    // 0x1405c1fa4: adc r8d, edi
    r8 = t262;

    // 0x1405c1fa7: and r14, rax
    r14 = t263;

    // 0x1405c1fad: sbb r8d, ebx
    r8 = t264;

    // 0x1405c1fb0: shl r8, 0x25
    r8 = t265;

    // 0x1405c1fb4: sub r14, rdx
    r14 = t266;

    // 0x1405c1fb7: add r14, r8
    r14 = t267;

    // 0x1405c1fbe: add r14, rdx
    r14 = v11469;

    // 0x1405c1fc1: mov rdi, r14
    rdi = v11591;

    // 0x1405c1fd2: imul rsi, r10
    rsi = t268;

    // 0x1405c1fd6: mov r13, r15
    r13 = v10956;

    // 0x1405c1fdc: or edx, r12d
    rdx = t269;

    // 0x1405c1fdf: lea ecx, [r15 + r12]
    rcx = t270;

    // 0x1405c1fe3: mov r14, r12
    r14 = v11329;

    // 0x1405c1fe6: mov eax, ecx
    rax = t270;

    // 0x1405c1fea: sub rsi, rdi
    rsi = t271;

    // 0x1405c2007: and eax, edx
    rax = t272;

    // 0x1405c2010: mov rdx, r12
    rdx = v11329;

    // 0x1405c2013: shr rdx, 0x15
    rdx = t273;

    // 0x1405c2017: mov r12, r15
    r12 = v10956;

    // 0x1405c2024: lea r8d, [r12 + rdx]
    r8 = t274;

    // 0x1405c2028: or r12d, edx
    r12 = t275;

    // 0x1405c202f: seta bl
    rbx = t276;

    // 0x1405c2037: seta r15b
    r15 = t277;

    // 0x1405c203b: add r8d, ebx
    r8 = t278;

    // 0x1405c203e: mov edi, ebx
    rdi = t279;

    // 0x1405c2040: mov esi, r8d
    rsi = t278;

    // 0x1405c2043: sub r8d, r12d
    r8 = t280;

    // 0x1405c2046: sub r8d, r15d
    r8 = t281;

    // 0x1405c2049: mov ebx, r8d
    rbx = t281;

    // 0x1405c204c: shl r8, 0x15
    r8 = t282;

    // 0x1405c2050: or rcx, r8
    rcx = v11813;

    // 0x1405c2058: and esi, eax
    rsi = t283;

    // 0x1405c205a: and ebx, eax
    rbx = t284;

    // 0x1405c2062: mov r9, r14
    r9 = v11633;

    // 0x1405c2065: shr r9, 0x2a
    r9 = t285;

    // 0x1405c2070: mov r8, r13
    r8 = v11618;

    // 0x1405c2080: lea eax, [r8 + r9]
    rax = t286;

    // 0x1405c2084: or r8d, r9d
    r8 = t287;

    // 0x1405c208d: seta r11b
    r11 = t288;

    // 0x1405c2091: mov r10d, edi
    r10 = t279;

    // 0x1405c2097: add edx, edi
    rdx = t289;

    // 0x1405c20a1: sete dil
    rdi = t290;

    // 0x1405c20a5: mov edx, edi
    rdx = t291;

    // 0x1405c20a7: and edx, r10d
    rdx = t292;

    // 0x1405c20aa: or edx, r11d
    rdx = t293;

    // 0x1405c20b2: seta r10b
    r10 = t294;

    // 0x1405c20ba: add r12d, r15d
    r12 = t295;

    // 0x1405c20bd: neg r12d
    r12 = t296;

    // 0x1405c20c9: sete bl
    rbx = t297;

    // 0x1405c20cc: mov r12d, ebx
    r12 = t298;

    // 0x1405c20cf: and r12d, r15d
    r12 = t299;

    // 0x1405c20d2: or r12d, r10d
    r12 = t300;

    // 0x1405c20d5: add eax, edx
    rax = t301;

    // 0x1405c20d7: mov r9d, eax
    r9 = t301;

    // 0x1405c20da: sub eax, r8d
    rax = t302;

    // 0x1405c20dd: sub eax, r12d
    rax = t303;

    // 0x1405c20e0: mov esi, eax
    rsi = t303;

    // 0x1405c20e2: shl rax, 0x2a
    rax = t304;

    // 0x1405c20f0: and rcx, r15
    rcx = t305;

    // 0x1405c20f3: or rcx, rax
    rcx = t306;

    // 0x1405c20f6: shr r14, 0x3f
    r14 = t307;

    // 0x1405c20fe: mov eax, r14d
    rax = t308;

    // 0x1405c2101: xor al, r13b
    rax = t309;

    // 0x1405c2104: or r14b, r13b
    r14 = v12104;

    // 0x1405c2107: xor r14b, al
    r14 = t310;

    // 0x1405c210f: and r9d, eax
    r9 = t311;

    // 0x1405c2112: and esi, eax
    rsi = t312;

    // 0x1405c211c: mov rax, qword ptr [rbp - 0x88]
    rax = v8989;

    // 0x1405c2123: mov r13, qword ptr [rbp - 0x108]
    r13 = v9190;

    // 0x1405c212a: mov r15, qword ptr [rbp - 0xf8]
    r15 = v9432;

    // 0x1405c2135: and dil, byte ptr [rbp - 0x70]
    rdi = t313;

    // 0x1405c2139: or r11b, dil
    r11 = t314;

    // 0x1405c213c: add edx, dword ptr [rbp - 0x90]
    rdx = t315;

    // 0x1405c2148: sete dl
    rdx = t316;

    // 0x1405c214b: and dl, r11b
    rdx = t317;

    // 0x1405c214e: or dl, byte ptr [rbp - 0x28]
    rdx = t318;

    // 0x1405c2151: xor dl, r14b
    rdx = t319;

    // 0x1405c2157: seta al
    rax = t320;

    // 0x1405c215a: and bl, byte ptr [rbp - 0x78]
    rbx = t321;

    // 0x1405c215d: or r10b, bl
    r10 = t322;

    // 0x1405c2160: add r12d, r8d
    r12 = t323;

    // 0x1405c2163: neg r12d
    r12 = t324;

    // 0x1405c216d: sete bl
    rbx = t325;

    // 0x1405c2170: and bl, r10b
    rbx = t326;

    // 0x1405c2173: or bl, al
    rbx = t327;

    // 0x1405c2175: xor bl, dl
    rbx = t328;

    // 0x1405c2177: movzx eax, bl
    rax = t329;

    // 0x1405c217a: shl rax, 0x3f
    rax = t330;

    // 0x1405c217e: btr rcx, 0x3f
    rcx = t331;

    // 0x1405c2183: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11591;

    // 0x1405c2187: sub rcx, rsi
    rcx = t332;

    // 0x1405c218a: add rcx, rax
    rcx = t333;

    // 0x1405c218d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11664;

    // 0x1405c2194: lea rax, [rsi + rdx]
    rax = v12328;

    // 0x1405c2198: sub rcx, rdx
    rcx = v12338;

    // 0x1405c219b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11645;

    // 0x1405c219f: sub rsi, rdx
    rsi = v12358;

    // 0x1405c21a2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10644;

    // 0x1405c21aa: add rax, rcx
    rax = v12348;

    // 0x1405c21ad: sub rsi, rcx
    rsi = v12360;

    // 0x1405c21b0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10794;

    // 0x1405c21b8: add rsi, rax
    rsi = v12374;

    // 0x1405c21bf: mov rax, rcx
    rax = v12390;

    // 0x1405c21c2: mov rdi, rcx
    rdi = v12390;

    // 0x1405c21c5: or rax, rdx
    rax = v12368;

    // 0x1405c21d2: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7973;

    // 0x1405c21d9: imul rdx, rcx
    rdx = t334;

    // 0x1405c21e1: add rdx, rcx
    rdx = v12428;

    // 0x1405c21eb: mov r10, qword ptr [rbp - 0x60]
    r10 = v7656;

    // 0x1405c21ef: mov rax, r10
    rax = v12457;

    // 0x1405c21f2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8038;

    // 0x1405c21f9: sub rax, rcx
    rax = t335;

    // 0x1405c21fc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9894;

    // 0x1405c2200: or rsi, qword ptr [rbp - 0x58]
    rsi = v9817;

    // 0x1405c2204: imul rsi, rax
    rsi = v12463;

    // 0x1405c2208: add rsi, rcx
    rsi = t336;

    // 0x1405c220b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10369;

    // 0x1405c220f: mov rax, qword ptr [rbp - 0x10]
    rax = v11259;

    // 0x1405c2226: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7960;

    // 0x1405c2235: add r8, rdx
    r8 = v12523;

    // 0x1405c2238: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9858;

    // 0x1405c223c: sub rcx, rsi
    rcx = t337;

    // 0x1405c2252: imul rax, r10
    rax = t338;

    // 0x1405c2256: sub rax, rsi
    rax = t339;

    // 0x1405c2259: sub rax, rcx
    rax = v12572;

    // 0x1405c225c: mov r11, rax
    r11 = v12580;

    // 0x1405c2267: lea rdi, [rsi + rcx]
    rdi = v12484;

    // 0x1405c226b: add rdi, r11
    rdi = v12605;

    // 0x1405c2280: mov r14, r10
    r14 = v12457;

    // 0x1405c2283: lea r13d, [r10 + rdx]
    r13 = t340;

    // 0x1405c2287: and r13d, edi
    r13 = t341;

    // 0x1405c228a: mov r11, rdx
    r11 = v12523;

    // 0x1405c2297: shr r14, 0x15
    r14 = t342;

    // 0x1405c22a0: seta bl
    rbx = t343;

    // 0x1405c22a3: add r14d, ebx
    r14 = t344;

    // 0x1405c22a6: add r11d, r14d
    r11 = t344;

    // 0x1405c22a9: mov r12d, r11d
    r12 = t344;

    // 0x1405c22ac: shl r11, 0x15
    r11 = t345;

    // 0x1405c22b0: or r13, r11
    r13 = t346;

    // 0x1405c22b3: and r12d, edi
    r12 = t347;

    // 0x1405c22b6: mov r15, rdx
    r15 = v12523;

    // 0x1405c22c3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7656;

    // 0x1405c22c7: shr rcx, 0x2a
    rcx = t348;

    // 0x1405c22d1: seta r9b
    r9 = t349;

    // 0x1405c22df: sete r10b
    r10 = t350;

    // 0x1405c22e3: mov r14d, r10d
    r14 = t351;

    // 0x1405c22e6: and r14d, ebx
    r14 = t352;

    // 0x1405c22e9: or r14d, r9d
    r14 = t353;

    // 0x1405c22ec: add r14d, ecx
    r14 = t354;

    // 0x1405c22f9: and r13, rcx
    r13 = t355;

    // 0x1405c22fc: add r15d, r14d
    r15 = t354;

    // 0x1405c22ff: and edi, r15d
    rdi = t356;

    // 0x1405c2302: shl r15, 0x2a
    r15 = t357;

    // 0x1405c2306: or r13, r15
    r13 = t358;

    // 0x1405c2309: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7656;

    // 0x1405c230d: shr rcx, 0x3f
    rcx = t359;

    // 0x1405c2315: xor edx, ecx
    rdx = t360;

    // 0x1405c231a: mov r12, qword ptr [rbp - 0x118]
    r12 = v6600;

    // 0x1405c2321: mov r11, qword ptr [rbp - 0xe8]
    r11 = v10920;

    // 0x1405c232c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11176;

    // 0x1405c2335: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11308;

    // 0x1405c2341: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12396;

    // 0x1405c2355: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12438;

    // 0x1405c2364: seta cl
    rcx = t361;

    // 0x1405c2367: and r10b, bl
    r10 = t362;

    // 0x1405c236a: or r9b, r10b
    r9 = t363;

    // 0x1405c2374: sete bl
    rbx = t364;

    // 0x1405c2377: and bl, r9b
    rbx = t365;

    // 0x1405c237a: or bl, cl
    rbx = t366;

    // 0x1405c237c: xor bl, dl
    rbx = t367;

    // 0x1405c237e: btr r13, 0x3f
    r13 = t368;

    // 0x1405c2383: sub r13, rsi
    r13 = t369;

    // 0x1405c2386: movzx ecx, bl
    rcx = t370;

    // 0x1405c2389: shl rcx, 0x3f
    rcx = t371;

    // 0x1405c238d: add r13, rcx
    r13 = t372;

    // 0x1405c2390: sub r13, qword ptr [rbp - 0x40]
    r13 = v13038;

    // 0x1405c2394: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12590;

    // 0x1405c2398: sub r13, rcx
    r13 = v13046;

    // 0x1405c239b: sub rax, rcx
    rax = v12580;

    // 0x1405c239e: mov r10, qword ptr [rbp - 0x18]
    r10 = v10644;

    // 0x1405c23a6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12607;

    // 0x1405c23ad: add rcx, r13
    rcx = v13078;

    // 0x1405c23b0: sub rax, r13
    rax = v13064;

    // 0x1405c23b3: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10794;

    // 0x1405c23bb: add rax, rcx
    rax = v13080;

    // 0x1405c23d0: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7986;

    // 0x1405c23e0: add rax, rcx
    rax = v13123;

    // 0x1405c23eb: mov rax, qword ptr [rbp - 0x128]
    rax = v8025;

    // 0x1405c23f2: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9888;

    // 0x1405c23f9: sub rax, rcx
    rax = v13152;

    // 0x1405c2404: add rax, rcx
    rax = v13154;

    // 0x1405c2419: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9965;

    // 0x1405c2423: mov r8, qword ptr [rbp - 0x20]
    r8 = v10369;

    // 0x1405c242b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10812;

    // 0x1405c2432: sub rcx, rdx
    rcx = t373;

    // 0x1405c2435: sub rcx, rax
    rcx = v13207;

    // 0x1405c2438: mov rsi, rcx
    rsi = v13215;

    // 0x1405c2445: add rcx, rsi
    rcx = t374;

    // 0x1405c2448: add rdx, qword ptr [rbp - 0xd0]
    rdx = t375;

    // 0x1405c244f: add rdx, rax
    rdx = v13235;

    // 0x1405c245c: add rax, rdx
    rax = t376;

    // 0x1405c2463: add rax, rcx
    rax = v13253;

    // 0x1405c2478: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9817;

    // 0x1405c247c: imul rax, rcx
    rax = v13284;

    // 0x1405c2491: imul r9, rcx
    r9 = v13294;

    // 0x1405c24a7: sub r9, rcx
    r9 = v13302;

    // 0x1405c24bc: sub r9, rdx
    r9 = v13320;

    // 0x1405c24d1: sub r9, rdi
    r9 = v13342;

    // 0x1405c24e5: sub r9, r8
    r9 = v13358;

    // 0x1405c24f6: add rax, rcx
    rax = v13400;

    // 0x1405c24f9: add rax, rdx
    rax = v13408;

    // 0x1405c24fc: add rax, rdi
    rax = v13416;

    // 0x1405c24ff: add rax, r8
    rax = v13424;

    // 0x1405c2502: add rax, r9
    rax = v13432;

    // 0x1405c2505: add rax, r11
    rax = t377;

    // 0x1405c2512: add rcx, rax
    rcx = t378;

    // 0x1405c251c: pop rbp
    rbp = v7627;

    // 0x1403c191d: mov rsp, r12
    rsp = v12892;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12907;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12920;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6810;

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
    r9 = v12933;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12533;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12957;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13102;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13133;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7070;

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
    rdx = v13168;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13498;

    // 0x14014ff7b: mov rax, rcx
    rax = v13492;

    // 0x14014ff88: mov r10, rsi
    r10 = v13626;

    // 0x14014ff8b: imul r10, r8
    r10 = t379;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13634;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t380;

    // 0x14014ff96: mov rcx, r10
    rcx = v13634;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t381;

    // 0x14014ff9d: shr rbx, cl
    rbx = t382;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13548;

    // 0x14014ffa3: xor rbx, r10
    rbx = t383;

    // 0x14014ffa6: imul rbx, r8
    rbx = t384;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t385;

    // 0x14014ffb1: or rax, r9
    rax = v13522;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t386;

    // 0x14014ffc9: neg rcx
    rcx = t387;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t388;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t389;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t390;

    // 0x14014fff8: imul rdx, rbx
    rdx = t391;

    // 0x140150003: sub r9, rdx
    r9 = t392;

    // 0x140150006: mov rdx, rax
    rdx = v13690;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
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
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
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
    *(uint8_t*)0x7fff001fee97 = t407;
    *(uint8_t*)0x7fff001fee96 = t408;
    *(uint8_t*)0x7fff001fee95 = t409;
    *(uint8_t*)0x7fff001fee94 = t410;
    *(uint8_t*)0x7fff001fee93 = t411;
    *(uint8_t*)0x7fff001fee92 = t412;
    *(uint8_t*)0x7fff001fee91 = t413;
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
    *(uint8_t*)0x7fff001feecf = t414;
    *(uint8_t*)0x7fff001feece = t415;
    *(uint8_t*)0x7fff001feecd = t416;
    *(uint8_t*)0x7fff001feecc = t417;
    *(uint8_t*)0x7fff001feecb = t418;
    *(uint8_t*)0x7fff001feeca = t419;
    *(uint8_t*)0x7fff001feec9 = t420;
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
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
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
    *(uint8_t*)0x7fff001fef2f = t428;
    *(uint8_t*)0x7fff001fef2e = t429;
    *(uint8_t*)0x7fff001fef2d = t430;
    *(uint8_t*)0x7fff001fef2c = t431;
    *(uint8_t*)0x7fff001fef2b = t432;
    *(uint8_t*)0x7fff001fef2a = t433;
    *(uint8_t*)0x7fff001fef29 = t434;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t435;
    *(uint8_t*)0x7fff001fef3e = t436;
    *(uint8_t*)0x7fff001fef3d = t437;
    *(uint8_t*)0x7fff001fef3c = t438;
    *(uint8_t*)0x7fff001fef3b = t439;
    *(uint8_t*)0x7fff001fef3a = t440;
    *(uint8_t*)0x7fff001fef39 = t441;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t442;
    *(uint8_t*)0x7fff001fef46 = t443;
    *(uint8_t*)0x7fff001fef45 = t444;
    *(uint8_t*)0x7fff001fef44 = t445;
    *(uint8_t*)0x7fff001fef43 = t446;
    *(uint8_t*)0x7fff001fef42 = t447;
    *(uint8_t*)0x7fff001fef41 = t448;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t456;
    *(uint8_t*)0x7fff001fef96 = t457;
    *(uint8_t*)0x7fff001fef95 = t458;
    *(uint8_t*)0x7fff001fef94 = t459;
    *(uint8_t*)0x7fff001fef93 = t460;
    *(uint8_t*)0x7fff001fef92 = t461;
    *(uint8_t*)0x7fff001fef91 = t462;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t463;
    *(uint8_t*)0x7fff001fef9e = t464;
    *(uint8_t*)0x7fff001fef9d = t465;
    *(uint8_t*)0x7fff001fef9c = t466;
    *(uint8_t*)0x7fff001fef9b = t467;
    *(uint8_t*)0x7fff001fef9a = t468;
    *(uint8_t*)0x7fff001fef99 = t469;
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
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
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

    // 0x14039f791: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a62efe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a62f0f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a059e1: push rbp
    *(uint8_t*)0x7fff001fee37 = t449;
    *(uint8_t*)0x7fff001fee36 = t450;
    *(uint8_t*)0x7fff001fee35 = t451;
    *(uint8_t*)0x7fff001fee34 = t452;
    *(uint8_t*)0x7fff001fee33 = t453;
    *(uint8_t*)0x7fff001fee32 = t454;
    *(uint8_t*)0x7fff001fee31 = t455;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a05a9b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2956;

    // 0x140a05ae2: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v3043;

    // 0x140a05afe: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v2880;

    // 0x140a05b34: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a05b3b: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v3158;

    // 0x140a05b4c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3175;

    // 0x140a05b62: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc6270cfa38e3ecad;

    // 0x140a05b75: cmp r14, r8
    *(bytes<0>*)<sym> = 0xc6270cfa38e3ecae;

    // 0x140a05b7c: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3228;

    // 0x140a05bb2: mov qword ptr [rbp - 0x120], r11
    *(uint64_t*)0x7fff001fed10 = v3304;

    // 0x140a05beb: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t477;
    *(uint8_t*)0x7fff001fed3e = t478;
    *(uint8_t*)0x7fff001fed3d = t479;
    *(uint8_t*)0x7fff001fed3c = t480;
    *(uint8_t*)0x7fff001fed3b = t481;
    *(uint8_t*)0x7fff001fed3a = t482;
    *(uint8_t*)0x7fff001fed39 = t483;
    *(uint64_t*)0x7fff001fed38 = v3354;

    // 0x140a05bff: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3374;

    // 0x140a05c0b: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t484;
    *(uint8_t*)0x7fff001fed5e = t485;
    *(uint8_t*)0x7fff001fed5d = t486;
    *(uint8_t*)0x7fff001fed5c = t487;
    *(uint8_t*)0x7fff001fed5b = t488;
    *(uint8_t*)0x7fff001fed5a = t489;
    *(uint8_t*)0x7fff001fed59 = t490;
    *(uint64_t*)0x7fff001fed58 = v3387;

    // 0x140a05c17: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t491;
    *(uint8_t*)0x7fff001fed56 = t492;
    *(uint8_t*)0x7fff001fed55 = t493;
    *(uint8_t*)0x7fff001fed54 = t494;
    *(uint8_t*)0x7fff001fed53 = t495;
    *(uint8_t*)0x7fff001fed52 = t496;
    *(uint8_t*)0x7fff001fed51 = t497;
    *(uint64_t*)0x7fff001fed50 = v3400;

    // 0x140a05c23: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3413;

    // 0x140a05c2c: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t498;
    *(uint8_t*)0x7fff001fed4e = t499;
    *(uint8_t*)0x7fff001fed4d = t500;
    *(uint8_t*)0x7fff001fed4c = t501;
    *(uint8_t*)0x7fff001fed4b = t502;
    *(uint8_t*)0x7fff001fed4a = t503;
    *(uint8_t*)0x7fff001fed49 = t504;
    *(uint64_t*)0x7fff001fed48 = v3426;

    // 0x140a05c3b: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t505;
    *(uint8_t*)0x7fff001fed46 = t506;
    *(uint8_t*)0x7fff001fed45 = t507;
    *(uint8_t*)0x7fff001fed44 = t508;
    *(uint8_t*)0x7fff001fed43 = t509;
    *(uint8_t*)0x7fff001fed42 = t510;
    *(uint8_t*)0x7fff001fed41 = t511;
    *(uint64_t*)0x7fff001fed40 = v3439;

    // 0x140a05c4a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t512;
    *(uint8_t*)0x7fff001fedf6 = t513;
    *(uint8_t*)0x7fff001fedf5 = t514;
    *(uint8_t*)0x7fff001fedf4 = t515;
    *(uint8_t*)0x7fff001fedf3 = t516;
    *(uint8_t*)0x7fff001fedf2 = t517;
    *(uint8_t*)0x7fff001fedf1 = t518;
    *(uint64_t*)0x7fff001fedf0 = v3452;

    // 0x140a05c56: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t519;
    *(uint8_t*)0x7fff001fedce = t520;
    *(uint8_t*)0x7fff001fedcd = t521;
    *(uint8_t*)0x7fff001fedcc = t522;
    *(uint8_t*)0x7fff001fedcb = t523;
    *(uint8_t*)0x7fff001fedca = t524;
    *(uint8_t*)0x7fff001fedc9 = t525;
    *(uint64_t*)0x7fff001fedc8 = v3465;

    // 0x140a05c62: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v3478;

    // 0x140a05c71: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t526;
    *(uint8_t*)0x7fff001fed26 = t527;
    *(uint8_t*)0x7fff001fed25 = t528;
    *(uint8_t*)0x7fff001fed24 = t529;
    *(uint8_t*)0x7fff001fed23 = t530;
    *(uint8_t*)0x7fff001fed22 = t531;
    *(uint8_t*)0x7fff001fed21 = t532;
    *(uint64_t*)0x7fff001fed20 = v3491;

    // 0x140a05c82: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x7fff001fed07 = 0x26;
    *(uint8_t*)0x7fff001fed06 = 0xa3;
    *(uint8_t*)0x7fff001fed05 = 0xf8;
    *(uint8_t*)0x7fff001fed04 = 0x52;
    *(uint8_t*)0x7fff001fed03 = 0x28;
    *(uint8_t*)0x7fff001fed02 = 0xa7;
    *(uint8_t*)0x7fff001fed01 = 0xb7;
    *(uint64_t*)0x7fff001fed00 = v3327;

    // 0x140a05c9f: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x421c79f35cd4f40f;

    // 0x140a05ca6: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3543;

    // 0x140a05cb6: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x421c79f35cd4f410;

    // 0x140a05cbc: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3573;

    // 0x140a05cdf: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3625;

    // 0x140a05d39: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140a05d76: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3673;

    // 0x140a05dfe: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a05e32: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x140a05e5c: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4007;

    // 0x140a05e67: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4092;

    // 0x140a05f7a: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4406;

    // 0x140a05f86: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4423;

    // 0x140a05f95: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v4446;

    // 0x140a05fec: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x50bfd50fdb5eb887;

    // 0x140a05ffd: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4562;

    // 0x140a0602d: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4631;

    // 0x140a06109: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4880;

    // 0x140a06124: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4910;

    // 0x140a0613d: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4936;

    // 0x140a0618a: movups xmmword ptr [rbx + rcx], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x140a061a5: cmp r12, rcx
    *(bytes<0>*)<sym> = t533;

    // 0x140a061b0: movzx ecx, r11b
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x140a061b4: and edx, ecx
    *(bytes<0>*)<sym> = t536;

    // 0x140a061b9: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t537;
    *(uint8_t*)0x7fff001fee0e = t538;
    *(uint8_t*)0x7fff001fee0d = t539;
    *(uint8_t*)0x7fff001fee0c = t540;
    *(uint8_t*)0x7fff001fee0b = t541;
    *(uint8_t*)0x7fff001fee0a = t542;
    *(uint8_t*)0x7fff001fee09 = t543;
    *(uint64_t*)0x7fff001fee08 = v5102;

    // 0x140a061e9: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t544;
    *(uint8_t*)0x7fff001fedd6 = t545;
    *(uint8_t*)0x7fff001fedd5 = t546;
    *(uint8_t*)0x7fff001fedd4 = t547;
    *(uint8_t*)0x7fff001fedd3 = t548;
    *(uint8_t*)0x7fff001fedd2 = t549;
    *(uint8_t*)0x7fff001fedd1 = t550;
    *(uint64_t*)0x7fff001fedd0 = v5171;

    // 0x140a06237: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v5270;

    // 0x140a06253: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5313;

    // 0x140a0636c: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v5637;

    // 0x140a063ad: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5730;

    // 0x140a063f8: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v5679;

    // 0x140a06402: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t551;
    *(uint8_t*)0x7fff001fee26 = t552;
    *(uint8_t*)0x7fff001fee25 = t553;
    *(uint8_t*)0x7fff001fee24 = t554;
    *(uint8_t*)0x7fff001fee23 = t555;
    *(uint8_t*)0x7fff001fee22 = t556;
    *(uint8_t*)0x7fff001fee21 = t557;
    *(uint64_t*)0x7fff001fee20 = v5861;

    // 0x140a06446: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x140a06457: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xfffffff1;

    // 0x140a06473: cmp edx, 0x849d5c
    *(bytes<0>*)<sym> = 0xff83f089;

    // 0x140a06483: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xf;

    // 0x140a0649f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6106;

    // 0x140a064f2: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t558;
    *(uint8_t*)0x7fff001fedee = t559;
    *(uint8_t*)0x7fff001feded = t560;
    *(uint8_t*)0x7fff001fedec = t561;
    *(uint8_t*)0x7fff001fedeb = t562;
    *(uint8_t*)0x7fff001fedea = t563;
    *(uint8_t*)0x7fff001fede9 = t564;
    *(uint64_t*)0x7fff001fede8 = v6203;

    // 0x140a0651c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6242;

    // 0x140a06549: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6277;

    // 0x140a06568: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6316;

    // 0x140a06573: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6329;

    // 0x140a06588: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v6352;

    // 0x140a065a3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6385;

    // 0x140a065e8: add qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t558;
    *(uint8_t*)0x7fff001fedee = t559;
    *(uint8_t*)0x7fff001feded = t560;
    *(uint8_t*)0x7fff001fedec = t561;
    *(uint8_t*)0x7fff001fedeb = t562;
    *(uint8_t*)0x7fff001fedea = t563;
    *(uint8_t*)0x7fff001fede9 = t564;
    *(uint64_t*)0x7fff001fede8 = v6203;

    // 0x140a06617: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t565;
    *(uint8_t*)0x7fff001fedf6 = t566;
    *(uint8_t*)0x7fff001fedf5 = t567;
    *(uint8_t*)0x7fff001fedf4 = t568;
    *(uint8_t*)0x7fff001fedf3 = t569;
    *(uint8_t*)0x7fff001fedf2 = t570;
    *(uint8_t*)0x7fff001fedf1 = t571;
    *(uint64_t*)0x7fff001fedf0 = v6566;

    // 0x140a06630: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t572;
    *(uint8_t*)0x7fff001fee46 = t573;
    *(uint8_t*)0x7fff001fee45 = t574;
    *(uint8_t*)0x7fff001fee44 = t575;
    *(uint8_t*)0x7fff001fee43 = t576;
    *(uint8_t*)0x7fff001fee42 = t577;
    *(uint8_t*)0x7fff001fee41 = t578;
    *(uint64_t*)0x7fff001fee40 = v6602;

    // 0x140a06634: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t579;
    *(uint8_t*)0x7fff001fee4e = t580;
    *(uint8_t*)0x7fff001fee4d = t581;
    *(uint8_t*)0x7fff001fee4c = t582;
    *(uint8_t*)0x7fff001fee4b = t583;
    *(uint8_t*)0x7fff001fee4a = t584;
    *(uint8_t*)0x7fff001fee49 = t585;
    *(uint64_t*)0x7fff001fee48 = v6592;

    // 0x140a0666f: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2b = 0x5a;
    *(uint8_t*)0x7fff001fee2a = 0xe9;
    *(uint8_t*)0x7fff001fee29 = 0xe2;
    *(uint64_t*)0x7fff001fee28 = v6664;

    // 0x140a0668f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6705;

    // 0x140a066c0: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t586;
    *(uint8_t*)0x7fff001fee76 = t587;
    *(uint8_t*)0x7fff001fee75 = t588;
    *(uint8_t*)0x7fff001fee74 = t589;
    *(uint8_t*)0x7fff001fee73 = t590;
    *(uint8_t*)0x7fff001fee72 = t591;
    *(uint8_t*)0x7fff001fee71 = t592;
    *(uint64_t*)0x7fff001fee70 = v6757;

    // 0x140a066f0: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t593;
    *(uint8_t*)0x7fff001fee96 = t594;
    *(uint8_t*)0x7fff001fee95 = t595;
    *(uint8_t*)0x7fff001fee94 = t596;
    *(uint8_t*)0x7fff001fee93 = t597;
    *(uint8_t*)0x7fff001fee92 = t598;
    *(uint8_t*)0x7fff001fee91 = t599;
    *(uint64_t*)0x7fff001fee90 = v6810;

    // 0x140a06736: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t600;
    *(uint8_t*)0x7fff001fef2e = t601;
    *(uint8_t*)0x7fff001fef2d = t602;
    *(uint8_t*)0x7fff001fef2c = t603;
    *(uint8_t*)0x7fff001fef2b = t604;
    *(uint8_t*)0x7fff001fef2a = t605;
    *(uint8_t*)0x7fff001fef29 = t606;
    *(uint64_t*)0x7fff001fef28 = v6890;

    // 0x140a0677e: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6997;

    // 0x140a06790: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t607;
    *(uint8_t*)0x7fff001fef3e = t608;
    *(uint8_t*)0x7fff001fef3d = t609;
    *(uint8_t*)0x7fff001fef3c = t610;
    *(uint8_t*)0x7fff001fef3b = t611;
    *(uint8_t*)0x7fff001fef3a = t612;
    *(uint8_t*)0x7fff001fef39 = t613;
    *(uint64_t*)0x7fff001fef38 = v7026;

    // 0x140a0679c: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t614;
    *(uint8_t*)0x7fff001fef46 = t615;
    *(uint8_t*)0x7fff001fef45 = t616;
    *(uint8_t*)0x7fff001fef44 = t617;
    *(uint8_t*)0x7fff001fef43 = t618;
    *(uint8_t*)0x7fff001fef42 = t619;
    *(uint8_t*)0x7fff001fef41 = t620;
    *(uint64_t*)0x7fff001fef40 = v7045;

    // 0x140a067c0: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7070;

    // 0x140a06813: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t621;
    *(uint8_t*)0x7fff001fefb6 = t622;
    *(uint8_t*)0x7fff001fefb5 = t623;
    *(uint8_t*)0x7fff001fefb4 = t624;
    *(uint8_t*)0x7fff001fefb3 = t625;
    *(uint8_t*)0x7fff001fefb2 = t626;
    *(uint8_t*)0x7fff001fefb1 = t627;
    *(uint64_t*)0x7fff001fefb0 = v7153;

    // 0x140a068d3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t628;
    *(uint8_t*)0x7fff001fefde = t629;
    *(uint8_t*)0x7fff001fefdd = t630;
    *(uint8_t*)0x7fff001fefdc = t631;
    *(uint8_t*)0x7fff001fefdb = t632;
    *(uint8_t*)0x7fff001fefda = t633;
    *(uint8_t*)0x7fff001fefd9 = t634;
    *(uint64_t*)0x7fff001fefd8 = v7380;

    // 0x140a0691f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7451;

    // 0x1405c12fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t635;
    *(uint8_t*)0x7fff001fee36 = t636;
    *(uint8_t*)0x7fff001fee35 = t637;
    *(uint8_t*)0x7fff001fee34 = t638;
    *(uint8_t*)0x7fff001fee33 = t639;
    *(uint8_t*)0x7fff001fee32 = t640;
    *(uint8_t*)0x7fff001fee31 = t641;
    *(uint64_t*)0x7fff001fee30 = v7627;

    // 0x1405c1315: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t642;
    *(uint8_t*)0x7fff001fedd6 = t643;
    *(uint8_t*)0x7fff001fedd5 = t644;
    *(uint8_t*)0x7fff001fedd4 = t645;
    *(uint8_t*)0x7fff001fedd3 = t646;
    *(uint8_t*)0x7fff001fedd2 = t647;
    *(uint8_t*)0x7fff001fedd1 = t648;
    *(uint64_t*)0x7fff001fedd0 = v7656;

    // 0x1405c132e: shr r10d, 0x1f
    *(bytes<0>*)<sym> = t649;

    // 0x1405c133f: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7692;

    // 0x1405c1365: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xb3ad3b3f3d55f0c3;

    // 0x1405c137b: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xb3ad3b3f3d55f0c4;

    // 0x1405c1385: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7758;

    // 0x1405c1395: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xe0933c73322918a0;

    // 0x1405c139c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7790;

    // 0x1405c13aa: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xe0933c733229189f;

    // 0x1405c13dd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t650;
    *(uint8_t*)0x7fff001fed66 = t651;
    *(uint8_t*)0x7fff001fed65 = t652;
    *(uint8_t*)0x7fff001fed64 = t653;
    *(uint8_t*)0x7fff001fed63 = t654;
    *(uint8_t*)0x7fff001fed62 = t655;
    *(uint8_t*)0x7fff001fed61 = t656;
    *(uint64_t*)0x7fff001fed60 = v7882;

    // 0x1405c13e9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t657;
    *(uint8_t*)0x7fff001fedb6 = t658;
    *(uint8_t*)0x7fff001fedb5 = t659;
    *(uint8_t*)0x7fff001fedb4 = t660;
    *(uint8_t*)0x7fff001fedb3 = t661;
    *(uint8_t*)0x7fff001fedb2 = t662;
    *(uint8_t*)0x7fff001fedb1 = t663;
    *(uint64_t*)0x7fff001fedb0 = v7895;

    // 0x1405c13f2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t664;
    *(uint8_t*)0x7fff001fed7e = t665;
    *(uint8_t*)0x7fff001fed7d = t666;
    *(uint8_t*)0x7fff001fed7c = t667;
    *(uint8_t*)0x7fff001fed7b = t668;
    *(uint8_t*)0x7fff001fed7a = t669;
    *(uint8_t*)0x7fff001fed79 = t670;
    *(uint64_t*)0x7fff001fed78 = v7908;

    // 0x1405c13fe: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t671;
    *(uint8_t*)0x7fff001fee0e = t672;
    *(uint8_t*)0x7fff001fee0d = t673;
    *(uint8_t*)0x7fff001fee0c = t674;
    *(uint8_t*)0x7fff001fee0b = t675;
    *(uint8_t*)0x7fff001fee0a = t676;
    *(uint8_t*)0x7fff001fee09 = t677;
    *(uint64_t*)0x7fff001fee08 = v7921;

    // 0x1405c140a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v7934;

    // 0x1405c1419: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t678;
    *(uint8_t*)0x7fff001fee06 = t679;
    *(uint8_t*)0x7fff001fee05 = t680;
    *(uint8_t*)0x7fff001fee04 = t681;
    *(uint8_t*)0x7fff001fee03 = t682;
    *(uint8_t*)0x7fff001fee02 = t683;
    *(uint8_t*)0x7fff001fee01 = t684;
    *(uint64_t*)0x7fff001fee00 = v7947;

    // 0x1405c1425: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7960;

    // 0x1405c1434: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t685;
    *(uint8_t*)0x7fff001fed8e = t686;
    *(uint8_t*)0x7fff001fed8d = t687;
    *(uint8_t*)0x7fff001fed8c = t688;
    *(uint8_t*)0x7fff001fed8b = t689;
    *(uint8_t*)0x7fff001fed8a = t690;
    *(uint8_t*)0x7fff001fed89 = t691;
    *(uint64_t*)0x7fff001fed88 = v7973;

    // 0x1405c1443: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7986;

    // 0x1405c1452: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t692;
    *(uint8_t*)0x7fff001feda6 = t693;
    *(uint8_t*)0x7fff001feda5 = t694;
    *(uint8_t*)0x7fff001feda4 = t695;
    *(uint8_t*)0x7fff001feda3 = t696;
    *(uint8_t*)0x7fff001feda2 = t697;
    *(uint8_t*)0x7fff001feda1 = t698;
    *(uint64_t*)0x7fff001feda0 = v7999;

    // 0x1405c1461: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t699;
    *(uint8_t*)0x7fff001fedf6 = t700;
    *(uint8_t*)0x7fff001fedf5 = t701;
    *(uint8_t*)0x7fff001fedf4 = t702;
    *(uint8_t*)0x7fff001fedf3 = t703;
    *(uint8_t*)0x7fff001fedf2 = t704;
    *(uint8_t*)0x7fff001fedf1 = t705;
    *(uint64_t*)0x7fff001fedf0 = v8012;

    // 0x1405c146d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t706;
    *(uint8_t*)0x7fff001fed0e = t707;
    *(uint8_t*)0x7fff001fed0d = t708;
    *(uint8_t*)0x7fff001fed0c = t709;
    *(uint8_t*)0x7fff001fed0b = t710;
    *(uint8_t*)0x7fff001fed0a = t711;
    *(uint8_t*)0x7fff001fed09 = t712;
    *(uint64_t*)0x7fff001fed08 = v8025;

    // 0x1405c147c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t713;
    *(uint8_t*)0x7fff001fed86 = t714;
    *(uint8_t*)0x7fff001fed85 = t715;
    *(uint8_t*)0x7fff001fed84 = t716;
    *(uint8_t*)0x7fff001fed83 = t717;
    *(uint8_t*)0x7fff001fed82 = t718;
    *(uint8_t*)0x7fff001fed81 = t719;
    *(uint64_t*)0x7fff001fed80 = v8038;

    // 0x1405c14d8: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v6600;

    // 0x1405c1594: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3b122b74e00dba35;

    // 0x1405c15d3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x25f15199131a59a7;

    // 0x1405c15e6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x25f15199131a59a8;

    // 0x1405c1686: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8614;

    // 0x1405c169a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8643;

    // 0x1405c16d8: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v8457;

    // 0x1405c16f7: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t720;
    *(uint8_t*)0x7fff001fee16 = t721;
    *(uint8_t*)0x7fff001fee15 = t722;
    *(uint8_t*)0x7fff001fee14 = t723;
    *(uint8_t*)0x7fff001fee13 = t724;
    *(uint8_t*)0x7fff001fee12 = t725;
    *(uint8_t*)0x7fff001fee11 = t726;
    *(uint64_t*)0x7fff001fee10 = v8567;

    // 0x1405c171c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8811;

    // 0x1405c17a8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v8989;

    // 0x1405c17fd: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x5d;
    *(uint8_t*)0x7fff001fed5e = 0xcd;
    *(uint8_t*)0x7fff001fed5d = 0xa4;
    *(uint8_t*)0x7fff001fed5c = 0xa7;
    *(uint8_t*)0x7fff001fed5b = 0xb7;
    *(uint8_t*)0x7fff001fed5a = 0xd1;
    *(uint8_t*)0x7fff001fed59 = 0x61;
    *(uint64_t*)0x7fff001fed58 = v7669;

    // 0x1405c1865: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v9190;

    // 0x1405c1937: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9432;

    // 0x1405c1983: cmp r15, rcx
    *(bytes<0>*)<sym> = t727;

    // 0x1405c1989: and edx, r9d
    *(bytes<0>*)<sym> = t728;

    // 0x1405c1a84: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9817;

    // 0x1405c1aaa: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9858;

    // 0x1405c1ab6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9873;

    // 0x1405c1ad3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9894;

    // 0x1405c1b06: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xdf;
    *(uint8_t*)0x7fff001fed26 = 0xd1;
    *(uint8_t*)0x7fff001fed25 = 0x43;
    *(uint8_t*)0x7fff001fed24 = 0xf1;
    *(uint8_t*)0x7fff001fed23 = 0x31;
    *(uint8_t*)0x7fff001fed22 = 0x16;
    *(uint8_t*)0x7fff001fed21 = 0x6b;
    *(uint64_t*)0x7fff001fed20 = v9965;

    // 0x1405c1b8e: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9888;

    // 0x1405c1bbd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x78;
    *(uint8_t*)0x7fff001fedbe = 0x62;
    *(uint8_t*)0x7fff001fedbd = 0x9e;
    *(uint8_t*)0x7fff001fedbc = 0x67;
    *(uint64_t*)0x7fff001fedb8 = v10175;

    // 0x1405c1bdb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x4;
    *(uint8_t*)0x7fff001fedc6 = 0x76;
    *(uint8_t*)0x7fff001fedc5 = 0xd5;
    *(uint8_t*)0x7fff001fedc4 = 0x30;
    *(uint64_t*)0x7fff001fedc0 = v10215;

    // 0x1405c1c1b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v10295;

    // 0x1405c1c40: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10347;

    // 0x1405c1c4a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10369;

    // 0x1405c1d48: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10644;

    // 0x1405c1d95: cmp r12, rax
    *(bytes<0>*)<sym> = t729;

    // 0x1405c1dcd: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t730;
    *(uint8_t*)0x7fff001fed46 = t731;
    *(uint8_t*)0x7fff001fed45 = t732;
    *(uint8_t*)0x7fff001fed44 = t733;
    *(uint8_t*)0x7fff001fed43 = t734;
    *(uint8_t*)0x7fff001fed42 = t735;
    *(uint8_t*)0x7fff001fed41 = t736;
    *(uint64_t*)0x7fff001fed40 = v10812;

    // 0x1405c1e14: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t737;
    *(uint8_t*)0x7fff001fed4e = t738;
    *(uint8_t*)0x7fff001fed4d = t739;
    *(uint8_t*)0x7fff001fed4c = t740;
    *(uint8_t*)0x7fff001fed4b = t741;
    *(uint8_t*)0x7fff001fed4a = t742;
    *(uint8_t*)0x7fff001fed49 = t743;
    *(uint64_t*)0x7fff001fed48 = v10920;

    // 0x1405c1ea9: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10794;

    // 0x1405c1eb4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11176;

    // 0x1405c1ef6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11259;

    // 0x1405c1efe: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11284;

    // 0x1405c1f0f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t744;
    *(uint8_t*)0x7fff001fed7e = t745;
    *(uint8_t*)0x7fff001fed7d = t746;
    *(uint8_t*)0x7fff001fed7c = t747;
    *(uint8_t*)0x7fff001fed7b = t748;
    *(uint8_t*)0x7fff001fed7a = t749;
    *(uint8_t*)0x7fff001fed79 = t750;
    *(uint64_t*)0x7fff001fed78 = v11308;

    // 0x1405c1f51: or ebx, r8d
    *(bytes<0>*)<sym> = t751;

    // 0x1405c1f54: cmp rdi, rsi
    *(bytes<0>*)<sym> = t752;

    // 0x1405c1f57: adc r9d, r8d
    *(bytes<0>*)<sym> = t753;

    // 0x1405c1f5d: cmp rdi, rdx
    *(bytes<0>*)<sym> = t754;

    // 0x1405c1f60: sbb r9d, ebx
    *(bytes<0>*)<sym> = t755;

    // 0x1405c1f9f: or ebx, edi
    *(bytes<0>*)<sym> = t756;

    // 0x1405c1fa1: cmp rcx, rsi
    *(bytes<0>*)<sym> = v11488;

    // 0x1405c1fa4: adc r8d, edi
    *(bytes<0>*)<sym> = t757;

    // 0x1405c1faa: cmp rcx, r14
    *(bytes<0>*)<sym> = t758;

    // 0x1405c1fad: sbb r8d, ebx
    *(bytes<0>*)<sym> = t759;

    // 0x1405c1fc4: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t760;
    *(uint8_t*)0x7fff001fedce = t761;
    *(uint8_t*)0x7fff001fedcd = t762;
    *(uint8_t*)0x7fff001fedcc = t763;
    *(uint8_t*)0x7fff001fedcb = t764;
    *(uint8_t*)0x7fff001fedca = t765;
    *(uint8_t*)0x7fff001fedc9 = t766;
    *(uint64_t*)0x7fff001fedc8 = v11591;

    // 0x1405c1fdc: or edx, r12d
    *(bytes<0>*)<sym> = t767;

    // 0x1405c1fdf: lea ecx, [r15 + r12]
    *(bytes<0>*)<sym> = t767;

    // 0x1405c1fed: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t768;
    *(uint8_t*)0x7fff001fee06 = t769;
    *(uint8_t*)0x7fff001fee05 = t770;
    *(uint8_t*)0x7fff001fee04 = t771;
    *(uint8_t*)0x7fff001fee03 = t772;
    *(uint8_t*)0x7fff001fee02 = t773;
    *(uint8_t*)0x7fff001fee01 = t774;
    *(uint64_t*)0x7fff001fee00 = v11645;

    // 0x1405c1ff6: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11664;

    // 0x1405c2007: and eax, edx
    *(bytes<0>*)<sym> = t775;

    // 0x1405c2024: lea r8d, [r12 + rdx]
    *(bytes<0>*)<sym> = t776;

    // 0x1405c2028: or r12d, edx
    *(bytes<0>*)<sym> = t776;

    // 0x1405c202d: cmp edi, eax
    *(bytes<0>*)<sym> = t777;

    // 0x1405c2035: cmp ecx, eax
    *(bytes<0>*)<sym> = t777;

    // 0x1405c203b: add r8d, ebx
    *(bytes<0>*)<sym> = t778;

    // 0x1405c203e: mov edi, ebx
    *(bytes<0>*)<sym> = t779;

    // 0x1405c2043: sub r8d, r12d
    *(bytes<0>*)<sym> = t780;

    // 0x1405c2046: sub r8d, r15d
    *(bytes<0>*)<sym> = t781;

    // 0x1405c2058: and esi, eax
    *(bytes<0>*)<sym> = t782;

    // 0x1405c205a: and ebx, eax
    *(bytes<0>*)<sym> = t783;

    // 0x1405c2069: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t784;
    *(uint8_t*)0x7fff001feda6 = t785;
    *(uint8_t*)0x7fff001feda5 = t786;
    *(uint8_t*)0x7fff001feda4 = t787;
    *(uint8_t*)0x7fff001feda3 = t788;
    *(uint8_t*)0x7fff001feda2 = t789;
    *(uint8_t*)0x7fff001feda1 = t790;
    *(uint64_t*)0x7fff001feda0 = v11849;

    // 0x1405c207d: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1405c2080: lea eax, [r8 + r9]
    *(bytes<0>*)<sym> = t791;

    // 0x1405c2084: or r8d, r9d
    *(bytes<0>*)<sym> = t791;

    // 0x1405c208a: cmp r10d, esi
    *(bytes<0>*)<sym> = t792;

    // 0x1405c2094: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = v11788;

    // 0x1405c2097: add edx, edi
    *(bytes<0>*)<sym> = t793;

    // 0x1405c209b: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t794;

    // 0x1405c20a5: mov edx, edi
    *(bytes<0>*)<sym> = t795;

    // 0x1405c20a7: and edx, r10d
    *(bytes<0>*)<sym> = t796;

    // 0x1405c20aa: or edx, r11d
    *(bytes<0>*)<sym> = t797;

    // 0x1405c20b0: cmp ebx, esi
    *(bytes<0>*)<sym> = t798;

    // 0x1405c20b6: mov dword ptr [rbp - 0x78], r15d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t799;

    // 0x1405c20ba: add r12d, r15d
    *(bytes<0>*)<sym> = t800;

    // 0x1405c20bd: neg r12d
    *(bytes<0>*)<sym> = t801;

    // 0x1405c20c2: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t802;

    // 0x1405c20cc: mov r12d, ebx
    *(bytes<0>*)<sym> = t803;

    // 0x1405c20cf: and r12d, r15d
    *(bytes<0>*)<sym> = t804;

    // 0x1405c20d2: or r12d, r10d
    *(bytes<0>*)<sym> = t805;

    // 0x1405c20d5: add eax, edx
    *(bytes<0>*)<sym> = t806;

    // 0x1405c20da: sub eax, r8d
    *(bytes<0>*)<sym> = t807;

    // 0x1405c20dd: sub eax, r12d
    *(bytes<0>*)<sym> = t808;

    // 0x1405c20fe: mov eax, r14d
    *(bytes<0>*)<sym> = t809;

    // 0x1405c210f: and r9d, eax
    *(bytes<0>*)<sym> = t810;

    // 0x1405c2112: and esi, eax
    *(bytes<0>*)<sym> = t811;

    // 0x1405c2114: cmp dword ptr [rbp - 4], r9d
    *(bytes<0>*)<sym> = t812;

    // 0x1405c2131: mov qword ptr [r15 + rax], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12174;

    // 0x1405c213c: add edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t813;

    // 0x1405c2142: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t814;

    // 0x1405c2154: cmp esi, r9d
    *(bytes<0>*)<sym> = t815;

    // 0x1405c2160: add r12d, r8d
    *(bytes<0>*)<sym> = t816;

    // 0x1405c2163: neg r12d
    *(bytes<0>*)<sym> = t817;

    // 0x1405c2166: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t818;

    // 0x1405c2177: movzx eax, bl
    *(bytes<0>*)<sym> = t819;
    *(bytes<0>*)<sym> = t820;

    // 0x1405c21bb: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t821;
    *(uint8_t*)0x7fff001fee06 = t822;
    *(uint8_t*)0x7fff001fee05 = t823;
    *(uint8_t*)0x7fff001fee04 = t824;
    *(uint8_t*)0x7fff001fee03 = t825;
    *(uint8_t*)0x7fff001fee02 = t826;
    *(uint8_t*)0x7fff001fee01 = t827;
    *(uint64_t*)0x7fff001fee00 = v12396;

    // 0x1405c21e4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t828;
    *(uint8_t*)0x7fff001fed8e = t829;
    *(uint8_t*)0x7fff001fed8d = t830;
    *(uint8_t*)0x7fff001fed8c = t831;
    *(uint8_t*)0x7fff001fed8b = t832;
    *(uint8_t*)0x7fff001fed8a = t833;
    *(uint8_t*)0x7fff001fed89 = t834;
    *(uint64_t*)0x7fff001fed88 = v12438;

    // 0x1405c2218: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12503;

    // 0x1405c2244: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12551;

    // 0x1405c2263: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12590;

    // 0x1405c226e: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t835;
    *(uint8_t*)0x7fff001fed86 = t836;
    *(uint8_t*)0x7fff001fed85 = t837;
    *(uint8_t*)0x7fff001fed84 = t838;
    *(uint8_t*)0x7fff001fed83 = t839;
    *(uint8_t*)0x7fff001fed82 = t840;
    *(uint8_t*)0x7fff001fed81 = t841;
    *(uint64_t*)0x7fff001fed80 = v12607;

    // 0x1405c2283: lea r13d, [r10 + rdx]
    *(bytes<0>*)<sym> = t842;

    // 0x1405c2287: and r13d, edi
    *(bytes<0>*)<sym> = t843;

    // 0x1405c229d: cmp r9d, r13d
    *(bytes<0>*)<sym> = t844;

    // 0x1405c22a3: add r14d, ebx
    *(bytes<0>*)<sym> = t845;

    // 0x1405c22b3: and r12d, edi
    *(bytes<0>*)<sym> = t846;

    // 0x1405c22ce: cmp r10d, r12d
    *(bytes<0>*)<sym> = t847;

    // 0x1405c22d8: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t846;

    // 0x1405c22e3: mov r14d, r10d
    *(bytes<0>*)<sym> = t848;

    // 0x1405c22e6: and r14d, ebx
    *(bytes<0>*)<sym> = t849;

    // 0x1405c22e9: or r14d, r9d
    *(bytes<0>*)<sym> = t850;

    // 0x1405c22ec: add r14d, ecx
    *(bytes<0>*)<sym> = t851;

    // 0x1405c22ff: and edi, r15d
    *(bytes<0>*)<sym> = t852;

    // 0x1405c2315: xor edx, ecx
    *(bytes<0>*)<sym> = t853;

    // 0x1405c2317: cmp r11d, edi
    *(bytes<0>*)<sym> = t854;

    // 0x1405c2328: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t855;
    *(uint8_t*)0x7fff001fee46 = t856;
    *(uint8_t*)0x7fff001fee45 = t857;
    *(uint8_t*)0x7fff001fee44 = t858;
    *(uint8_t*)0x7fff001fee43 = t859;
    *(uint8_t*)0x7fff001fee42 = t860;
    *(uint8_t*)0x7fff001fee41 = t861;
    *(uint64_t*)0x7fff001fee40 = v12894;

    // 0x1405c2330: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12907;

    // 0x1405c233c: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t862;
    *(uint8_t*)0x7fff001fee76 = t863;
    *(uint8_t*)0x7fff001fee75 = t864;
    *(uint8_t*)0x7fff001fee74 = t865;
    *(uint8_t*)0x7fff001fee73 = t866;
    *(uint8_t*)0x7fff001fee72 = t867;
    *(uint8_t*)0x7fff001fee71 = t868;
    *(uint64_t*)0x7fff001fee70 = v12920;

    // 0x1405c2345: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t869;
    *(uint8_t*)0x7fff001fef2e = t870;
    *(uint8_t*)0x7fff001fef2d = t871;
    *(uint8_t*)0x7fff001fef2c = t872;
    *(uint8_t*)0x7fff001fef2b = t873;
    *(uint8_t*)0x7fff001fef2a = t874;
    *(uint8_t*)0x7fff001fef29 = t875;
    *(uint64_t*)0x7fff001fef28 = v12933;

    // 0x1405c234d: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12533;

    // 0x1405c235c: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t876;
    *(uint8_t*)0x7fff001fef3e = t877;
    *(uint8_t*)0x7fff001fef3d = t878;
    *(uint8_t*)0x7fff001fef3c = t879;
    *(uint8_t*)0x7fff001fef3b = t880;
    *(uint8_t*)0x7fff001fef3a = t881;
    *(uint8_t*)0x7fff001fef39 = t882;
    *(uint64_t*)0x7fff001fef38 = v12957;

    // 0x1405c236d: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t883;

    // 0x1405c2386: movzx ecx, bl
    *(bytes<0>*)<sym> = t884;
    *(bytes<0>*)<sym> = t885;

    // 0x1405c23be: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t886;
    *(uint8_t*)0x7fff001fef46 = t887;
    *(uint8_t*)0x7fff001fef45 = t888;
    *(uint8_t*)0x7fff001fef44 = t889;
    *(uint8_t*)0x7fff001fef43 = t890;
    *(uint8_t*)0x7fff001fef42 = t891;
    *(uint8_t*)0x7fff001fef41 = t892;
    *(uint64_t*)0x7fff001fef40 = v13102;

    // 0x1405c23e3: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13133;

    // 0x1405c2407: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13168;

    // 0x1405c2466: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t893;
    *(uint8_t*)0x7fff001fefde = t894;
    *(uint8_t*)0x7fff001fefdd = t895;
    *(uint8_t*)0x7fff001fefdc = t896;
    *(uint8_t*)0x7fff001fefdb = t897;
    *(uint8_t*)0x7fff001fefda = t898;
    *(uint8_t*)0x7fff001fefd9 = t899;
    *(uint64_t*)0x7fff001fefd8 = v13265;

    // 0x1403c1920: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x1403c1925;

    // 0x1403c192d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x1403c1931;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t900;
    *(uint8_t*)0x7fff001feff6 = t901;
    *(uint8_t*)0x7fff001feff5 = t902;
    *(uint8_t*)0x7fff001feff4 = t903;
    *(uint8_t*)0x7fff001feff3 = t904;
    *(uint8_t*)0x7fff001feff2 = t905;
    *(uint8_t*)0x7fff001feff1 = t906;
    *(uint64_t*)0x7fff001feff0 = v13504;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t907;
    *(uint8_t*)0x7fff001fefee = t908;
    *(uint8_t*)0x7fff001fefed = t909;
    *(uint8_t*)0x7fff001fefec = t910;
    *(uint8_t*)0x7fff001fefeb = t911;
    *(uint8_t*)0x7fff001fefea = t912;
    *(uint8_t*)0x7fff001fefe9 = t913;
    *(uint64_t*)0x7fff001fefe8 = v13512;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t914;
    *(uint8_t*)0x7fff001fefe6 = t915;
    *(uint8_t*)0x7fff001fefe5 = t916;
    *(uint8_t*)0x7fff001fefe4 = t917;
    *(uint8_t*)0x7fff001fefe3 = t918;
    *(uint8_t*)0x7fff001fefe2 = t919;
    *(uint8_t*)0x7fff001fefe1 = t920;
    *(uint64_t*)0x7fff001fefe0 = v13544;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t921;
    *(uint8_t*)0x7fff001fefde = t922;
    *(uint8_t*)0x7fff001fefdd = t923;
    *(uint8_t*)0x7fff001fefdc = t924;
    *(uint8_t*)0x7fff001fefdb = t925;
    *(uint8_t*)0x7fff001fefda = t926;
    *(uint8_t*)0x7fff001fefd9 = t927;
    *(uint64_t*)0x7fff001fefd8 = v13542;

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
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;
```

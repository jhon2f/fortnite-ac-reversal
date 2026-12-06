# Devirtualized pseudocode — chain bdll_1803fb47d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fb47d` |
| seed | `0xc9f0e97255e85ec4` |
| insns_emulated | `1670` |
| expected_insns | `966` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180407f83` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1448 |
| raw mem_writes | 1982 |
| stmts after lifting | 3430 |
| constant-only writes before fold | 1646 |
| constant-only writes after fold  | 1646 |
| byte-stores coalesced | 194 |
| stmts killed by DCE | 1078 |
| CSE duplicate RHS avoided | 39 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff0a0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3664 ^ v3660)
    t2 = (v3666 * v3660)
    t3 = (v3677 >> 0x3c)
    t4 = (v3686 >> 0x20)
    t5 = (v3688 >> (zext<64>(extract<7:0>(v3679)) & 0x3f))
    t6 = (v3695 ^ v3673)
    t7 = (v3711 ^ v3709)
    t8 = (v3713 * v3709)
    t9 = (v3724 >> 0x3c)
   t10 = (v3733 >> 0x20)
   t11 = (v3735 >> (zext<64>(extract<7:0>(v3726)) & 0x3f))
   t12 = (v3702 * v3660)
   t13 = (v3742 ^ v3720)
   t14 = (v3753 * v3709)
   t15 = (v3766 ^ v3764)
   t16 = (v3770 * v3764)
   t17 = (v3781 >> 0x3c)
   t18 = (v3790 >> 0x20)
   t19 = (v3792 >> (zext<64>(extract<7:0>(v3783)) & 0x3f))
   t20 = (v3799 ^ v3777)
   t21 = (v3806 * v3764)
   t22 = (v3760 ^ v3749)
   t23 = (v3885 + v3867)
   t24 = (v3813 ^ v3749)
   t25 = concat(0x0, ((v3917 == 1) ? 0x1 : 0x0))
   t26 = (v3934 ^ v3932)
   t27 = (v3947 * v3932)
   t28 = (v3958 >> 0x3c)
   t29 = (v3967 >> 0x20)
   t30 = (v3969 >> (zext<64>(extract<7:0>(v3960)) & 0x3f))
   t31 = (v3976 ^ v3954)
   t32 = (v4004 * v3932)
   t33 = (v4011 ^ v3749)
   t34 = concat(extract<63:8>(v4015), ((v4030 == 1) ? 0x1 : 0x0))
   t35 = (v4040 ^ v4038)
   t36 = (v4042 * v4038)
   t37 = (v4053 >> 0x3c)
   t38 = (v4062 >> 0x20)
   t39 = (v4064 >> (zext<64>(extract<7:0>(v4055)) & 0x3f))
   t40 = (v4071 ^ v4049)
   t41 = (v4078 * v4038)
   t42 = (v4085 ^ v3749)
   t43 = zext<?>(v4096)
   t44 = concat(extract<63:8>(v4097), (((v4030 == 1) ? 0x1 : 0x0) & ((v3917 == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((v4121 == 1) ? 0x1 : 0x0))
   t46 = (v4134 ^ v4132)
   t47 = (v4136 * v4132)
   t48 = (v4147 >> 0x3c)
   t49 = (v4156 >> 0x20)
   t50 = (v4158 >> (zext<64>(extract<7:0>(v4149)) & 0x3f))
   t51 = (v4165 ^ v4143)
   t52 = (v4181 * v4132)
   t53 = (v4194 ^ v4192)
   t54 = (v4196 * v4192)
   t55 = (v4207 >> 0x3c)
   t56 = (v4216 >> 0x20)
   t57 = (v4218 >> (zext<64>(extract<7:0>(v4209)) & 0x3f))
   t58 = (v4225 ^ v4203)
   t59 = (v4232 * v4192)
   t60 = zext<?>(v4244)
   t61 = zext<?>(v4247)
   t62 = (v3887 * v4248)
   t63 = (v4290 - v4266)
   t64 = (v4239 ^ v4188)
   t65 = concat(0x0, ((v4339 == 1) ? 0x1 : 0x0))
   t66 = (v4352 ^ v4350)
   t67 = (v4354 * v4350)
   t68 = (v4365 >> 0x3c)
   t69 = (v4374 >> 0x20)
   t70 = (v4376 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
   t71 = (v4383 ^ v4361)
   t72 = (v4390 * v4350)
   t73 = (v4397 ^ v4188)
   t74 = concat(0x0, ((v4423 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4427)
   t76 = (v4439 ^ v4437)
   t77 = (v4441 * v4437)
   t78 = (v4452 >> 0x3c)
   t79 = (v4461 >> 0x20)
   t80 = (v4463 >> (zext<64>(extract<7:0>(v4454)) & 0x3f))
   t81 = (v4470 ^ v4448)
   t82 = (v4477 * v4437)
   t83 = zext<?>(v4488)
   t84 = concat(extract<63:8>(v4489), (((v4339 == 1) ? 0x1 : 0x0) & ((v4423 == 1) ? 0x1 : 0x0)))
   t85 = concat(extract<63:8>(v4489), ((((v4339 == 1) ? 0x1 : 0x0) & ((v4423 == 1) ? 0x1 : 0x0)) & 0x1))
   t86 = (v4484 ^ v4188)
   t87 = concat(0x0, ((v4527 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4531)
   t89 = (v2986 ^ v4541)
   t90 = (v4543 * v4541)
   t91 = (v4554 >> 0x3c)
   t92 = (v4563 >> 0x20)
   t93 = (v4565 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
   t94 = (v4572 ^ v4550)
   t95 = (v4579 * v4541)
   t96 = (v4586 ^ v4188)
   t97 = (v4313 + v4266)
   t98 = (v4616 - v4608)
   t99 = (v4626 + v4618)
  t100 = zext<?>(v4741)
  t101 = zext<?>(v4744)
  t102 = (v4628 * v4745)
  t103 = (v4763 + v4608)
  t104 = (v5088 - v5080)
  t105 = (v5098 + v5090)
  t106 = (v5157 ^ v5153)
  t107 = (v5159 * v5153)
  t108 = (v5170 >> 0x3c)
  t109 = (v5179 >> 0x20)
  t110 = (v5181 >> (zext<64>(extract<7:0>(v5172)) & 0x3f))
  t111 = (v5188 ^ v5166)
  t112 = (v5204 ^ v5202)
  t113 = (v5206 * v5202)
  t114 = (v5217 >> 0x3c)
  t115 = (v5226 >> 0x20)
  t116 = (v5228 >> (zext<64>(extract<7:0>(v5219)) & 0x3f))
  t117 = (v5195 * v5153)
  t118 = (v5235 ^ v5213)
  t119 = (v5246 * v5202)
  t120 = (v5242 ^ v5253)
  t121 = (v5266 ^ v5264)
  t122 = (v5268 * v5264)
  t123 = (v5279 >> 0x3c)
  t124 = (v5288 >> 0x20)
  t125 = (v5290 >> (zext<64>(extract<7:0>(v5281)) & 0x3f))
  t126 = (v5304 ^ v5257)
  t127 = (v5297 ^ v5275)
  t128 = (v5313 * v5264)
  t129 = (v5320 ^ v5253)
  t130 = (v5331 ^ v5324)
  t131 = (v5333 | v5306)
  t132 = (v5349 ^ v5347)
  t133 = (v5351 * v5347)
  t134 = (v5362 >> 0x3c)
  t135 = (v5371 >> 0x20)
  t136 = (v5373 >> (zext<64>(extract<7:0>(v5364)) & 0x3f))
  t137 = (v5380 ^ v5358)
  t138 = (v5387 * v5347)
  t139 = (v5394 ^ v5253)
  t140 = (v5405 ^ v5398)
  t141 = (v5128 + v5080)
  t142 = (v5447 - v5445)
  t143 = (v5407 | v5340)
  t144 = concat(0x0, ((v5473 == 1) ? 0x1 : 0x0))
  t145 = (v5479 ^ v5477)
  t146 = (v5481 * v5477)
  t147 = (v5492 >> 0x3c)
  t148 = (v5501 >> 0x20)
  t149 = (v5503 >> (zext<64>(extract<7:0>(v5494)) & 0x3f))
  t150 = (v5510 ^ v5488)
  t151 = (v5530 * v5477)
  t152 = (v5537 ^ v5253)
  t153 = (v5541 - v5080)
  t154 = (v5559 - v5128)
  t155 = (v5583 + v5575)
  t156 = (v5445 + v2792)
  t157 = (v5661 - v5663)
  t158 = (v5665 - v5654)
  t159 = (v5683 + v5681)
  t160 = (v5755 | v5775)
  t161 = (v5685 * v5777)
  t162 = (v5727 + v5784)
  t163 = (v5820 - v5822)
  t164 = (v5832 | v4248)
  t165 = (v5834 | v5746)
  t166 = (v5848 | v5775)
  t167 = (v5824 * v5855)
  t168 = (v5862 + v5822)
  t169 = (v5902 * v5788)
  t170 = zext<?>(v5924)
  t171 = zext<?>(v5927)
  t172 = zext<?>(v5935)
  t173 = zext<?>(v5944)
  t174 = zext<?>(v5949)
  t175 = zext<?>(v5957)
  t176 = zext<?>(v5966)
  t177 = zext<?>(v5969)
  t178 = zext<?>(v5978)
  t179 = (v5986 >> 0x1b)
  t180 = (v5995 >> 0x1a)
  t181 = zext<?>(v6004)
  t182 = concat(0x0, ((v6021 == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, (((~(v6038) & ~(v6042)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v6046)
  t185 = zext<?>(v6057)
  t186 = zext<?>(v6068)
  t187 = zext<?>(v6076)
  t188 = zext<?>(v6085)
  t189 = zext<?>(v6094)
  t190 = (v6086 << 0x1b)
  t191 = (v5979 | v6102)
  t192 = (v6116 >> 0x36)
  t193 = (v5822 >> 0x35)
  t194 = zext<?>(v6132)
  t195 = concat(0x0, ((v6152 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v6156)
  t197 = concat(0x0, ((v6175 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6183)
  t199 = zext<?>(v6198)
  t200 = concat(0x0, ((v6204 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6208)
  t202 = concat(0x0, (((~(v6225) & ~(v6229)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6233)
  t204 = zext<?>(v6241)
  t205 = zext<?>(v6250)
  t206 = zext<?>(v6259)
  t207 = (v6268 & v6109)
  t208 = zext<?>(v6277)
  t209 = (v6278 << 0x36)
  t210 = (v6270 | v6286)
  t211 = (v6300 - v6293)
  t212 = (v6310 * v6312)
  t213 = -(v6293)
  t214 = (v6293 + v6314)
  t215 = (v6421 - v6314)
  t216 = (v6302 - v6314)
  t217 = (v6429 + v6455)
  t218 = (v6445 - v6455)
  t219 = (v6475 | v5110)
  t220 = (v6467 * v6484)
  t221 = (v6491 + v6459)
  t222 = (v6507 & v6503)
  t223 = (v6509 + v6509)
  t224 = (v6503 + v6505)
  t225 = (v6524 - v6516)
  t226 = (v6542 & v6405)
  t227 = (v6532 & v6405)
  t228 = (v6534 & v6405)
  t229 = (v6565 >> 0x28)
  t230 = (v6505 >> 0x27)
  t231 = zext<?>(v6581)
  t232 = concat(0x0, (((~(v6600) & ~(v6604)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v6608)
  t234 = (0x505a8 + (v6624 + v6626))
  t235 = zext<?>(v6689)
  t236 = zext<?>(v6709)
  t237 = zext<?>(v6718)
  t238 = (v6719 << 0x28)
  t239 = (v6727 | v6558)
  t240 = (v6741 - v6734)
  t241 = (v6743 * v5777)
  t242 = (v6751 + v6734)
  t243 = (v6776 - v6774)
  t244 = (v6778 * v5855)
  t245 = (v6786 + v6774)
  t246 = (v6831 * v6823)
  t247 = (v6811 + v6833)
  t248 = -(v6837)
  t249 = (v6845 + v6821)
  t250 = (v6979 - v6837)
  t251 = (v6833 + v6991)
  t252 = (v6983 - v6991)
  t253 = (v6823 - v6997)
  t254 = (v7021 * v7023)
  t255 = (v7005 - v7025)
  t256 = (v7037 + v7029)
  t257 = (v6997 + v3201)
  t258 = (v7013 - v7025)
  t259 = (v7047 + v7025)
  t260 = (v7055 - v7073)
  t261 = (v7063 + v7073)
  t262 = zext<?>(v7147)
  t263 = concat(extract<63:8>(v7148), (((v4121 == 1) ? 0x1 : 0x0) & ((v4030 == 1) ? 0x1 : 0x0)))
  t264 = zext<?>(v7158)
  t265 = zext<?>(v7163)
  t266 = zext<?>(v7191)
  t267 = zext<?>(v7226)
  t268 = zext<?>(v7229)
  t269 = zext<?>(v7237)
  t270 = zext<?>(v7240)
  t271 = zext<?>(v7248)
  t272 = zext<?>(v7256)
  t273 = zext<?>(v7277)
  t274 = (v7278 * v7131)
  t275 = extract<127:64>((zext<?>(v7278) * 0x35f790f971925ae4))
  t276 = (v7289 + v3373)
  t277 = ((v7294 + v3392) + zext<?>(v7304))
  t278 = (v7355 - v7353)
  t279 = (v7365 + v7357)
  t280 = (v7367 * v7023)
  t281 = (v7353 + v7388)
  t282 = (v7377 - v7390)
  t283 = (v7390 + v7384)
  t284 = (v7398 - v7384)
  t285 = (v7422 - v7406)
  t286 = (v7414 - v7432)
  t287 = (v7444 + v7436)
  t288 = (v7432 + v7406)
  t289 = (v7462 + v7454)
  t290 = (v6624 * v7495)
  t291 = (v7497 + v7501)
  t292 = (v7513 + v5541)
  t293 = (v7551 + v7543)
  t294 = (v7614 * v7495)
  t295 = (v7620 + v7616)
  t296 = (v7616 - v7630)
  t297 = (v7642 + v7634)
  t298 = (v7644 * v7023)
  t299 = (v7634 - v7652)
  t300 = (v7664 + v7656)
  t301 = (v7656 - v7674)
  t302 = (v7686 + v7678)
  t303 = (v7503 + v7630)
  t304 = (v7700 + v7652)
  t305 = (v7708 + v7674)
  t306 = (v7732 + v7724)
  t307 = (v7734 + v6628)
  t308 = (v7925 ^ v7923)
  t309 = (v7927 * v7923)
  t310 = (v7938 >> 0x3c)
  t311 = (v7947 >> 0x20)
  t312 = (v7949 >> (zext<64>(extract<7:0>(v7940)) & 0x3f))
  t313 = (v7958 ^ v7934)
  t314 = (v7973 * v7923)
  t315 = (v7986 ^ v7984)
  t316 = (v7988 * v7984)
  t317 = (v7999 >> 0x3c)
  t318 = (v8008 >> 0x20)
  t319 = (v8010 >> (zext<64>(extract<7:0>(v8001)) & 0x3f))
  t320 = (v8017 ^ v7995)
  t321 = (v8024 * v7984)
  t322 = (v7980 ^ v8031)
  t323 = (v8042 + v8035)
  t324 = (v8054 ^ v8052)
  t325 = (v8056 * v8052)
  t326 = (v8067 >> 0x3c)
  t327 = (v8076 >> 0x20)
  t328 = (v8078 >> (zext<64>(extract<7:0>(v8069)) & 0x3f))
  t329 = (v8085 ^ v8063)
  t330 = (v8092 * v8052)
  t331 = (v8099 ^ v8031)
  t332 = (v8112 ^ v8110)
  t333 = (v8125 * v8110)
  t334 = (v8136 >> 0x3c)
  t335 = (v8145 >> 0x20)
  t336 = (v8147 >> (zext<64>(extract<7:0>(v8138)) & 0x3f))
  t337 = (v8161 ^ v8103)
  t338 = (v8154 ^ v8132)
  t339 = (v8170 * v8110)
  t340 = (v8177 ^ v8031)
  t341 = (v8188 ^ v8181)
  t342 = (v8190 | v8163)
  t343 = concat(0x0, ((v8232 == 1) ? 0x1 : 0x0))
  t344 = (v7789 ^ v8236)
  t345 = (v8238 * v8236)
  t346 = (v8249 >> 0x3c)
  t347 = (v8258 >> 0x20)
  t348 = (v8260 >> (zext<64>(extract<7:0>(v8251)) & 0x3f))
  t349 = (v8267 ^ v8245)
  t350 = (v8341 * v8236)
  t351 = (v8348 ^ v8031)
  t352 = concat(0x0, ((v8374 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v8378)
  t354 = (v8379 * v8044)
  t355 = (v8588 - v8386)
  t356 = (v8759 - v8386)
  t357 = (v8776 - v8598)
  t358 = (v8792 + v8784)
  t359 = (v8386 + v8802)
  t360 = (v8804 + v8598)
  t361 = (v8820 + v8812)
  t362 = -(v8842)
  t363 = (v8859 + v8842)
  t364 = (v8313 - v8893)
  t365 = (v8903 + v8893)
  t366 = (v8926 * v8928)
  t367 = (v8934 + v8928)
  t368 = (v9004 + v9002)
  t369 = (v9014 + v9006)
  t370 = (v8834 + v9002)
  t371 = (v9059 + v9049)
  t372 = zext<?>(v9143)
  t373 = zext<?>(v9174)
  t374 = zext<?>(v9295)
  t375 = zext<?>(v9326)
  t376 = zext<?>(v9417)
  t377 = zext<?>(v9508)
  t378 = zext<?>(v9539)
  t379 = zext<?>(v9570)
  t380 = zext<?>(v9631)
  t381 = zext<?>(v9662)
  t382 = zext<?>(v9783)
  t383 = zext<?>(v9874)
  t384 = (v9927 + v9925)
  t385 = (v9948 + v9925)
  t386 = (v9929 + 0x17fffb669)
  t387 = (v9977 + v9969)
  t388 = concat(0x0, (((~(v10028) & ~(v10032)) == 1) ? 0x1 : 0x0))
  t389 = (v10036 ^ v10015)
  t390 = (v10038 + v10058)
  t391 = (v10074 + v10066)
  t392 = (v10084 ^ v10015)
  t393 = (v10093 + v10086)
  t394 = (v10103 ^ v10015)
  t395 = (v10105 + v10058)
  t396 = (v10120 + v10112)
  t397 = (v10130 ^ v10015)
  t398 = (v10132 + v10058)
  t399 = (v10180 + v10139)
  t400 = (v10076 * v10034)
  t401 = (v10122 * v10034)
  t402 = (v10189 * v10034)
  t403 = (v10619 ^ v10617)
  t404 = (v10621 * v10617)
  t405 = (v10632 >> 0x3c)
  t406 = (v10641 >> 0x20)
  t407 = (v10643 >> (zext<64>(extract<7:0>(v10634)) & 0x3f))
  t408 = (v10659 ^ v10657)
  t409 = (v10661 * v10657)
  t410 = (v10672 >> 0x3c)
  t411 = (v10681 >> 0x20)
  t412 = (v10683 >> (zext<64>(extract<7:0>(v10674)) & 0x3f))
  t413 = (v10650 ^ v10628)
  t414 = (v10697 * v10617)
  t415 = (v10690 ^ v10668)
  t416 = (v10708 * v10657)
  t417 = (v10704 ^ v10715)
  t418 = (v10726 ^ v10719)
  t419 = (v10737 ^ v10735)
  t420 = (v10739 * v10735)
  t421 = (v10750 >> 0x3c)
  t422 = (v10759 >> 0x20)
  t423 = (v10761 >> (zext<64>(extract<7:0>(v10752)) & 0x3f))
  t424 = (v10768 ^ v10746)
  t425 = (v10775 * v10735)
  t426 = (v10782 ^ v10715)
  t427 = (v10793 ^ v10786)
  t428 = zext<?>(v10804)
  t429 = (v10814 * v10805)
  t430 = (v10795 | v10728)
  t431 = concat(extract<63:8>(v10826), ((v10831 == 1) ? 0x1 : 0x0))
  t432 = (v10837 ^ v10835)
  t433 = (v10839 * v10835)
  t434 = (v10850 >> 0x3c)
  t435 = (v10859 >> 0x20)
  t436 = (v10861 >> (zext<64>(extract<7:0>(v10852)) & 0x3f))
  t437 = (v10868 ^ v10846)
  t438 = (v10875 * v10835)
  t439 = concat(0x0, ((((~(v10028) & ~(v10032)) == 1) ? 0x1 : 0x0) & ((v10831 == 1) ? 0x1 : 0x0)))
  t440 = (v10882 ^ v10715)
  t441 = concat(0x0, ((v10915 == 1) ? 0x1 : 0x0))
  t442 = (v10925 ^ v10923)
  t443 = (v10927 * v10923)
  t444 = (v10938 >> 0x3c)
  t445 = (v10947 >> 0x20)
  t446 = (v10949 >> (zext<64>(extract<7:0>(v10940)) & 0x3f))
  t447 = zext<?>(v10964)
  t448 = zext<?>(v10967)
  t449 = (v10956 ^ v10934)
  t450 = (v10975 * v10923)
  t451 = (v10982 ^ v10715)
  t452 = (v10993 + v10986)
  t453 = (v11003 - v10822)
  t454 = (v11019 + v11011)
  t455 = (v11031 + v10822)
  t456 = (v11047 + v11039)
  t457 = (v11021 * v10968)
  t458 = (v11049 + v11057)
  t459 = (v10613 - v11069)
  t460 = (v10805 | v10968)
  t461 = (v11071 * v11079)
  t462 = (v11086 + v11069)
  t463 = (v11122 * v11079)
  t464 = (v11153 * v11155)
  t465 = (v11157 * v11079)
  t466 = (v11161 + v11155)
  t467 = (v11195 ^ v10015)
  t468 = (v11204 + v11197)
  t469 = (v10995 * v10968)
  t470 = (v11231 + v11229)
  t471 = (v11241 + v11233)
  t472 = (v11243 + v11225)
  t473 = (v11270 * v11079)
  t474 = (v11061 + v11229)
  t475 = (v11284 + v11272)
  t476 = (v11286 + v11276)
  t477 = extract<63:56>(v2059)
  t478 = extract<55:48>(v2059)
  t479 = extract<47:40>(v2059)
  t480 = extract<39:32>(v2059)
  t481 = extract<31:24>(v2059)
  t482 = extract<23:16>(v2059)
  t483 = extract<15:8>(v2059)
  t484 = extract<63:56>(v2050)
  t485 = extract<55:48>(v2050)
  t486 = extract<47:40>(v2050)
  t487 = extract<39:32>(v2050)
  t488 = extract<31:24>(v2050)
  t489 = extract<23:16>(v2050)
  t490 = extract<15:8>(v2050)
  t491 = extract<63:56>(v2056)
  t492 = extract<55:48>(v2056)
  t493 = extract<47:40>(v2056)
  t494 = extract<39:32>(v2056)
  t495 = extract<31:24>(v2056)
  t496 = extract<23:16>(v2056)
  t497 = extract<15:8>(v2056)
  t498 = extract<63:56>(v2048)
  t499 = extract<55:48>(v2048)
  t500 = extract<47:40>(v2048)
  t501 = extract<39:32>(v2048)
  t502 = extract<31:24>(v2048)
  t503 = extract<23:16>(v2048)
  t504 = extract<15:8>(v2048)
  t505 = extract<63:56>(v2049)
  t506 = extract<55:48>(v2049)
  t507 = extract<47:40>(v2049)
  t508 = extract<39:32>(v2049)
  t509 = extract<31:24>(v2049)
  t510 = extract<23:16>(v2049)
  t511 = extract<15:8>(v2049)
  t512 = extract<63:56>(v2055)
  t513 = extract<55:48>(v2055)
  t514 = extract<47:40>(v2055)
  t515 = extract<39:32>(v2055)
  t516 = extract<31:24>(v2055)
  t517 = extract<23:16>(v2055)
  t518 = extract<15:8>(v2055)
  t519 = extract<63:56>(v2054)
  t520 = extract<55:48>(v2054)
  t521 = extract<47:40>(v2054)
  t522 = extract<39:32>(v2054)
  t523 = extract<31:24>(v2054)
  t524 = extract<23:16>(v2054)
  t525 = extract<15:8>(v2054)
  t526 = extract<63:56>(v2051)
  t527 = extract<55:48>(v2051)
  t528 = extract<47:40>(v2051)
  t529 = extract<39:32>(v2051)
  t530 = extract<31:24>(v2051)
  t531 = extract<23:16>(v2051)
  t532 = extract<15:8>(v2051)
  t533 = extract<63:56>(v2247)
  t534 = extract<55:48>(v2247)
  t535 = extract<47:40>(v2247)
  t536 = extract<39:32>(v2247)
  t537 = extract<31:24>(v2247)
  t538 = extract<23:16>(v2247)
  t539 = extract<15:8>(v2247)
  t540 = extract<63:56>(v2058)
  t541 = extract<55:48>(v2058)
  t542 = extract<47:40>(v2058)
  t543 = extract<39:32>(v2058)
  t544 = extract<31:24>(v2058)
  t545 = extract<23:16>(v2058)
  t546 = extract<15:8>(v2058)
  t547 = extract<63:56>(v2053)
  t548 = extract<55:48>(v2053)
  t549 = extract<47:40>(v2053)
  t550 = extract<39:32>(v2053)
  t551 = extract<31:24>(v2053)
  t552 = extract<23:16>(v2053)
  t553 = extract<15:8>(v2053)
  t554 = extract<63:56>(v2057)
  t555 = extract<55:48>(v2057)
  t556 = extract<47:40>(v2057)
  t557 = extract<39:32>(v2057)
  t558 = extract<31:24>(v2057)
  t559 = extract<23:16>(v2057)
  t560 = extract<15:8>(v2057)
  t561 = extract<63:56>(v2805)
  t562 = extract<55:48>(v2805)
  t563 = extract<47:40>(v2805)
  t564 = extract<39:32>(v2805)
  t565 = extract<31:24>(v2805)
  t566 = extract<23:16>(v2805)
  t567 = extract<15:8>(v2805)
  t568 = extract<63:56>(v2818)
  t569 = extract<55:48>(v2818)
  t570 = extract<47:40>(v2818)
  t571 = extract<39:32>(v2818)
  t572 = extract<31:24>(v2818)
  t573 = extract<23:16>(v2818)
  t574 = extract<15:8>(v2818)
  t575 = extract<63:56>(v2960)
  t576 = extract<55:48>(v2960)
  t577 = extract<47:40>(v2960)
  t578 = extract<39:32>(v2960)
  t579 = extract<31:24>(v2960)
  t580 = extract<23:16>(v2960)
  t581 = extract<15:8>(v2960)
  t582 = extract<63:56>(v2988)
  t583 = extract<55:48>(v2988)
  t584 = extract<47:40>(v2988)
  t585 = extract<39:32>(v2988)
  t586 = extract<31:24>(v2988)
  t587 = extract<23:16>(v2988)
  t588 = extract<15:8>(v2988)
  t589 = extract<63:56>(v3001)
  t590 = extract<55:48>(v3001)
  t591 = extract<47:40>(v3001)
  t592 = extract<39:32>(v3001)
  t593 = extract<31:24>(v3001)
  t594 = extract<23:16>(v3001)
  t595 = extract<15:8>(v3001)
  t596 = extract<63:56>(v3867)
  t597 = extract<55:48>(v3867)
  t598 = extract<47:40>(v3867)
  t599 = extract<39:32>(v3867)
  t600 = extract<31:24>(v3867)
  t601 = extract<23:16>(v3867)
  t602 = extract<15:8>(v3867)
  t603 = (v3895 - v3902)
  t604 = extract<63:56>(v3768)
  t605 = extract<55:48>(v3768)
  t606 = extract<47:40>(v3768)
  t607 = extract<39:32>(v3768)
  t608 = extract<31:24>(v3768)
  t609 = extract<23:16>(v3768)
  t610 = extract<15:8>(v3768)
  t611 = (v4015 - v4022)
  t612 = ((v4030 == 1) ? 0x1 : 0x0)
  t613 = extract<31:0>(v4032)
  t614 = (v4089 - v4106)
  t615 = ((v4121 == 1) ? 0x1 : 0x0)
  t616 = extract<31:0>(v4123)
  t617 = (((v4030 == 1) ? 0x1 : 0x0) & ((v3917 == 1) ? 0x1 : 0x0))
  t618 = zext<?>(v4243)
  t619 = (v4244 & extract<31:0>(v4123))
  t620 = extract<63:56>(v4248)
  t621 = extract<55:48>(v4248)
  t622 = extract<47:40>(v4248)
  t623 = extract<39:32>(v4248)
  t624 = extract<31:24>(v4247)
  t625 = extract<23:16>(v4247)
  t626 = extract<15:8>(v4247)
  t627 = (v4317 - v4324)
  t628 = ((v4339 == 1) ? 0x1 : 0x0)
  t629 = extract<31:0>(v4341)
  t630 = (v4401 - v4408)
  t631 = extract<31:0>(v4425)
  t632 = ((v4423 == 1) ? 0x1 : 0x0)
  t633 = (v4505 - v4512)
  t634 = extract<31:0>(v4529)
  t635 = ((v4527 == 1) ? 0x1 : 0x0)
  t636 = extract<63:56>(v4590)
  t637 = extract<55:48>(v4590)
  t638 = extract<47:40>(v4590)
  t639 = extract<39:32>(v4590)
  t640 = extract<31:24>(v4590)
  t641 = extract<23:16>(v4590)
  t642 = extract<15:8>(v4590)
  t643 = ((((v4339 == 1) ? 0x1 : 0x0) & ((v4423 == 1) ? 0x1 : 0x0)) & 0x1)
  t644 = zext<?>(v4740)
  t645 = (v4741 & v4531)
  t646 = extract<63:56>(v4745)
  t647 = extract<55:48>(v4745)
  t648 = extract<47:40>(v4745)
  t649 = extract<39:32>(v4745)
  t650 = extract<31:24>(v4744)
  t651 = extract<23:16>(v4744)
  t652 = extract<15:8>(v4744)
  t653 = extract<63:56>(v5541)
  t654 = extract<55:48>(v5541)
  t655 = extract<47:40>(v5541)
  t656 = extract<39:32>(v5541)
  t657 = extract<31:24>(v5541)
  t658 = extract<23:16>(v5541)
  t659 = extract<15:8>(v5541)
  t660 = extract<63:56>(v5631)
  t661 = extract<55:48>(v5631)
  t662 = extract<47:40>(v5631)
  t663 = extract<39:32>(v5631)
  t664 = extract<31:24>(v5631)
  t665 = extract<23:16>(v5631)
  t666 = extract<15:8>(v5631)
  t667 = extract<63:56>(v5777)
  t668 = extract<55:48>(v5777)
  t669 = extract<47:40>(v5777)
  t670 = extract<39:32>(v5777)
  t671 = extract<31:24>(v5777)
  t672 = extract<23:16>(v5777)
  t673 = extract<15:8>(v5777)
  t674 = extract<63:56>(v5801)
  t675 = extract<55:48>(v5801)
  t676 = extract<47:40>(v5801)
  t677 = extract<39:32>(v5801)
  t678 = extract<31:24>(v5801)
  t679 = extract<23:16>(v5801)
  t680 = extract<15:8>(v5801)
  t681 = extract<31:0>(v5822)
  t682 = (v5924 & 0x2889a5a)
  t683 = (v5927 + v5927)
  t684 = extract<31:0>((v5822 + v5922))
  t685 = (v5944 & 0x7ffffff)
  t686 = -(v5935)
  t687 = extract<31:0>((v5822 + v5958))
  t688 = (v5966 + 0x2889a5a)
  t689 = (v5969 & 0x7ffffff)
  t690 = (extract<31:0>(v5997) & 0x13567d6)
  t691 = (v5949 - 0x2889a5a)
  t692 = (v5978 - v5949)
  t693 = (extract<31:0>(v5988) + extract<31:0>(v6027))
  t694 = (0x49ab3eb + v6046)
  t695 = (v6057 & 0x7ffffff)
  t696 = (v6057 - v6004)
  t697 = (v6076 - extract<31:0>(v6044))
  t698 = (0x7ffffff & v6085)
  t699 = (extract<31:0>(v6125) & 0x223)
  t700 = (v6046 & 0x7ffffff)
  t701 = (extract<31:0>(v6154) & extract<31:0>(v6027))
  t702 = (v6068 - 0x49ab3eb)
  t703 = (extract<31:0>(v6181) | v6156)
  t704 = (v6004 | extract<31:0>(v6044))
  t705 = (extract<31:0>(v6206) & extract<31:0>(v6044))
  t706 = (v6094 - v6068)
  t707 = (extract<31:0>(v6231) | v6208)
  t708 = (v6233 + v6132)
  t709 = (v6183 + extract<31:0>(v6118))
  t710 = (v6250 - v6241)
  t711 = (v6259 + 0x311)
  t712 = (extract<31:0>(v6574) & 0xb8ce54)
  t713 = (v6558 - v6551)
  t714 = (extract<31:0>(v6606) | v6581)
  t715 = (v6551 - v6544)
  t716 = extract<63:56>(v6628)
  t717 = extract<55:48>(v6628)
  t718 = extract<47:40>(v6628)
  t719 = extract<39:32>(v6628)
  t720 = extract<31:24>(v6628)
  t721 = extract<23:16>(v6628)
  t722 = extract<15:8>(v6628)
  t723 = extract<63:56>(v5892)
  t724 = extract<55:48>(v5892)
  t725 = extract<47:40>(v5892)
  t726 = extract<39:32>(v5892)
  t727 = extract<31:24>(v5892)
  t728 = extract<23:16>(v5892)
  t729 = extract<15:8>(v5892)
  t730 = extract<63:56>(v6665)
  t731 = extract<55:48>(v6665)
  t732 = extract<47:40>(v6665)
  t733 = extract<39:32>(v6665)
  t734 = extract<31:24>(v6665)
  t735 = extract<23:16>(v6665)
  t736 = extract<15:8>(v6665)
  t737 = extract<63:56>(v5914)
  t738 = extract<55:48>(v5914)
  t739 = extract<47:40>(v5914)
  t740 = extract<39:32>(v5914)
  t741 = extract<31:24>(v5914)
  t742 = extract<23:16>(v5914)
  t743 = extract<15:8>(v5914)
  t744 = (extract<31:0>(v6567) + zext<?>(v6618))
  t745 = extract<63:56>(v6495)
  t746 = extract<55:48>(v6495)
  t747 = extract<47:40>(v6495)
  t748 = extract<39:32>(v6495)
  t749 = extract<31:24>(v6495)
  t750 = extract<23:16>(v6495)
  t751 = extract<15:8>(v6495)
  t752 = (v6689 - v6608)
  t753 = (v6709 + 0xffdc672a)
  t754 = extract<63:56>(v6755)
  t755 = extract<55:48>(v6755)
  t756 = extract<47:40>(v6755)
  t757 = extract<39:32>(v6755)
  t758 = extract<31:24>(v6755)
  t759 = extract<23:16>(v6755)
  t760 = extract<15:8>(v6755)
  t761 = extract<63:56>(v6790)
  t762 = extract<55:48>(v6790)
  t763 = extract<47:40>(v6790)
  t764 = extract<39:32>(v6790)
  t765 = extract<31:24>(v6790)
  t766 = extract<23:16>(v6790)
  t767 = extract<15:8>(v6790)
  t768 = (((v4121 == 1) ? 0x1 : 0x0) & ((v4030 == 1) ? 0x1 : 0x0))
  t769 = zext<?>(v7157)
  t770 = (extract<31:0>(v7161) & v7158)
  t771 = (v7163 | 0x1)
  t772 = (v7226 & 0x1)
  t773 = (v7237 & extract<31:0>(v4529))
  t774 = (v7240 & v7229)
  t775 = (v7248 | 0x1)
  t776 = (v7191 | v7256)
  t777 = extract<63:56>(v7099)
  t778 = extract<55:48>(v7099)
  t779 = extract<47:40>(v7099)
  t780 = extract<39:32>(v7099)
  t781 = extract<31:24>(v7099)
  t782 = extract<23:16>(v7099)
  t783 = extract<15:8>(v7099)
  t784 = extract<63:56>(v7302)
  t785 = extract<55:48>(v7302)
  t786 = extract<47:40>(v7302)
  t787 = extract<39:32>(v7302)
  t788 = extract<31:24>(v7302)
  t789 = extract<23:16>(v7302)
  t790 = extract<15:8>(v7302)
  t791 = extract<63:56>(v7310)
  t792 = extract<55:48>(v7310)
  t793 = extract<47:40>(v7310)
  t794 = extract<39:32>(v7310)
  t795 = extract<31:24>(v7310)
  t796 = extract<23:16>(v7310)
  t797 = extract<15:8>(v7310)
  t798 = extract<63:56>(v7476)
  t799 = extract<55:48>(v7476)
  t800 = extract<47:40>(v7476)
  t801 = extract<39:32>(v7476)
  t802 = extract<31:24>(v7476)
  t803 = extract<23:16>(v7476)
  t804 = extract<15:8>(v7476)
  t805 = extract<63:56>(v7760)
  t806 = extract<55:48>(v7760)
  t807 = extract<47:40>(v7760)
  t808 = extract<39:32>(v7760)
  t809 = extract<31:24>(v7760)
  t810 = extract<23:16>(v7760)
  t811 = extract<15:8>(v7760)
  t812 = extract<63:56>(v7789)
  t813 = extract<55:48>(v7789)
  t814 = extract<47:40>(v7789)
  t815 = extract<39:32>(v7789)
  t816 = extract<31:24>(v7789)
  t817 = extract<23:16>(v7789)
  t818 = extract<15:8>(v7789)
  t819 = extract<63:56>(v8274)
  t820 = extract<55:48>(v8274)
  t821 = extract<47:40>(v8274)
  t822 = extract<39:32>(v8274)
  t823 = extract<31:24>(v8274)
  t824 = extract<23:16>(v8274)
  t825 = extract<15:8>(v8274)
  t826 = extract<63:56>(v8287)
  t827 = extract<55:48>(v8287)
  t828 = extract<47:40>(v8287)
  t829 = extract<39:32>(v8287)
  t830 = extract<31:24>(v8287)
  t831 = extract<23:16>(v8287)
  t832 = extract<15:8>(v8287)
  t833 = extract<63:56>(v8315)
  t834 = extract<55:48>(v8315)
  t835 = extract<47:40>(v8315)
  t836 = extract<39:32>(v8315)
  t837 = extract<31:24>(v8315)
  t838 = extract<23:16>(v8315)
  t839 = extract<15:8>(v8315)
  t840 = (v8352 - v8359)
  t841 = (extract<31:0>(v8376) & extract<31:0>(v8234))
  t842 = extract<63:56>(v8834)
  t843 = extract<55:48>(v8834)
  t844 = extract<47:40>(v8834)
  t845 = extract<39:32>(v8834)
  t846 = extract<31:24>(v8834)
  t847 = extract<23:16>(v8834)
  t848 = extract<15:8>(v8834)
  t849 = extract<63:56>(v8863)
  t850 = extract<55:48>(v8863)
  t851 = extract<47:40>(v8863)
  t852 = extract<39:32>(v8863)
  t853 = extract<31:24>(v8863)
  t854 = extract<23:16>(v8863)
  t855 = extract<15:8>(v8863)
  t856 = extract<63:56>(v8907)
  t857 = extract<55:48>(v8907)
  t858 = extract<47:40>(v8907)
  t859 = extract<39:32>(v8907)
  t860 = extract<31:24>(v8907)
  t861 = extract<23:16>(v8907)
  t862 = extract<15:8>(v8907)
  t863 = extract<63:56>(v8938)
  t864 = extract<55:48>(v8938)
  t865 = extract<47:40>(v8938)
  t866 = extract<39:32>(v8938)
  t867 = extract<31:24>(v8938)
  t868 = extract<23:16>(v8938)
  t869 = extract<15:8>(v8938)
  t870 = extract<63:56>(v9024)
  t871 = extract<55:48>(v9024)
  t872 = extract<47:40>(v9024)
  t873 = extract<39:32>(v9024)
  t874 = extract<31:24>(v9024)
  t875 = extract<23:16>(v9024)
  t876 = extract<15:8>(v9024)
  t877 = concat(v7343, v7344, v7345, v7346, v7347, v7348, v7349, v7350, v7332, v7333, v7334, v7335, v7336, v7337, v7338, v7339)
  t878 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v8947, v8948, v8949, v8950, v8951, v8952, v8953, v8954)
  t879 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t880 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v8916, v8917, v8918, v8919, v8920, v8921, v8922, v8923)
  t881 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t882 = concat(v6764, v6765, v6766, v6767, v6768, v6769, v6770, v6771, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t883 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t884 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t885 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6699, v6700, v6701, v6702, v6703, v6704, v6705, v6706)
  t886 = concat(v6679, v6680, v6681, v6682, v6683, v6684, v6685, v6686, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t887 = concat(v6668, v6669, v6670, v6671, v6672, v6673, v6674, v6675, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t888 = concat(v8883, v8884, v8885, v8886, v8887, v8888, v8889, v8890, v8872, v8873, v8874, v8875, v8876, v8877, v8878, v8879)
  t889 = extract<63:56>(v9929)
  t890 = extract<55:48>(v9929)
  t891 = extract<47:40>(v9929)
  t892 = extract<39:32>(v9929)
  t893 = extract<31:24>(v9929)
  t894 = extract<23:16>(v9929)
  t895 = extract<15:8>(v9929)
  t896 = extract<63:56>(v9950)
  t897 = extract<55:48>(v9950)
  t898 = extract<47:40>(v9950)
  t899 = extract<39:32>(v9950)
  t900 = extract<31:24>(v9950)
  t901 = extract<23:16>(v9950)
  t902 = extract<15:8>(v9950)
  t903 = extract<63:56>(v9083)
  t904 = extract<55:48>(v9083)
  t905 = extract<47:40>(v9083)
  t906 = extract<39:32>(v9083)
  t907 = extract<31:24>(v9083)
  t908 = extract<23:16>(v9083)
  t909 = extract<15:8>(v9083)
  t910 = (v10015 - v10017)
  t911 = extract<63:56>(v10015)
  t912 = extract<55:48>(v10015)
  t913 = extract<47:40>(v10015)
  t914 = extract<39:32>(v10015)
  t915 = extract<31:24>(v10015)
  t916 = extract<23:16>(v10015)
  t917 = extract<15:8>(v10015)
  t918 = extract<63:56>(v10429)
  t919 = extract<55:48>(v10429)
  t920 = extract<47:40>(v10429)
  t921 = extract<39:32>(v10429)
  t922 = extract<31:24>(v10429)
  t923 = extract<23:16>(v10429)
  t924 = extract<15:8>(v10429)
  t925 = extract<63:56>(v10498)
  t926 = extract<55:48>(v10498)
  t927 = extract<47:40>(v10498)
  t928 = extract<39:32>(v10498)
  t929 = extract<31:24>(v10498)
  t930 = extract<23:16>(v10498)
  t931 = extract<15:8>(v10498)
  t932 = extract<63:56>(v10511)
  t933 = extract<55:48>(v10511)
  t934 = extract<47:40>(v10511)
  t935 = extract<39:32>(v10511)
  t936 = extract<31:24>(v10511)
  t937 = extract<23:16>(v10511)
  t938 = extract<15:8>(v10511)
  t939 = extract<63:56>(v10539)
  t940 = extract<55:48>(v10539)
  t941 = extract<47:40>(v10539)
  t942 = extract<39:32>(v10539)
  t943 = extract<31:24>(v10539)
  t944 = extract<23:16>(v10539)
  t945 = extract<15:8>(v10539)
  t946 = extract<63:56>(v10095)
  t947 = extract<55:48>(v10095)
  t948 = extract<47:40>(v10095)
  t949 = extract<39:32>(v10095)
  t950 = extract<31:24>(v10095)
  t951 = extract<23:16>(v10095)
  t952 = extract<15:8>(v10095)
  t953 = (extract<31:0>(v10802) & extract<31:0>(v10034))
  t954 = (v10893 - v10900)
  t955 = ((((~(v10028) & ~(v10032)) == 1) ? 0x1 : 0x0) & ((v10831 == 1) ? 0x1 : 0x0))
  t956 = zext<?>(v10963)
  t957 = (extract<31:0>(v10921) & v10964)
  t958 = extract<63:56>(v11061)
  t959 = extract<55:48>(v11061)
  t960 = extract<47:40>(v11061)
  t961 = extract<39:32>(v11061)
  t962 = extract<31:24>(v11061)
  t963 = extract<23:16>(v11061)
  t964 = extract<15:8>(v11061)
  t965 = extract<63:56>(v11090)
  t966 = extract<55:48>(v11090)
  t967 = extract<47:40>(v11090)
  t968 = extract<39:32>(v11090)
  t969 = extract<31:24>(v11090)
  t970 = extract<23:16>(v11090)
  t971 = extract<15:8>(v11090)
  t972 = extract<63:56>(v11134)
  t973 = extract<55:48>(v11134)
  t974 = extract<47:40>(v11134)
  t975 = extract<39:32>(v11134)
  t976 = extract<31:24>(v11134)
  t977 = extract<23:16>(v11134)
  t978 = extract<15:8>(v11134)
  t979 = extract<63:56>(v11165)
  t980 = extract<55:48>(v11165)
  t981 = extract<47:40>(v11165)
  t982 = extract<39:32>(v11165)
  t983 = extract<31:24>(v11165)
  t984 = extract<23:16>(v11165)
  t985 = extract<15:8>(v11165)
  t986 = extract<63:56>(v10919)
  t987 = extract<55:48>(v10919)
  t988 = extract<47:40>(v10919)
  t989 = extract<39:32>(v10919)
  t990 = extract<31:24>(v10919)
  t991 = extract<23:16>(v10919)
  t992 = extract<15:8>(v10919)
  t993 = extract<63:56>(v11206)
  t994 = extract<55:48>(v11206)
  t995 = extract<47:40>(v11206)
  t996 = extract<39:32>(v11206)
  t997 = extract<31:24>(v11206)
  t998 = extract<23:16>(v11206)
  t999 = extract<15:8>(v11206)
  t1000 = extract<63:56>(v11251)
  t1001 = extract<55:48>(v11251)
  t1002 = extract<47:40>(v11251)
  t1003 = extract<39:32>(v11251)
  t1004 = extract<31:24>(v11251)
  t1005 = extract<23:16>(v11251)
  t1006 = extract<15:8>(v11251)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18161a6dc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807f0163: mov rbp, rsp
    rbp = v2770;

    // 0x1807f016d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807f0178: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1807f0181: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1807f018a: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1807f0192: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1807f01cf: mov r10, rdx
    r10 = v2891;

    // 0x1807f01d9: mov rcx, rax
    rcx = v2895;

    // 0x1807f01df: mov rdx, rcx
    rdx = v2899;

    // 0x1807f01f2: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x1807f01fe: imul rdi, r10
    rdi = v2919;

    // 0x1807f0208: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1807f021b: mov r15, qword ptr [r12 + 0x80]
    r15 = v2049;

    // 0x1807f0223: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1807f022b: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x1807f023a: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1807f0249: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1807f028e: mov rdi, rcx
    rdi = v2899;

    // 0x1807f02a1: imul r8, r10
    r8 = v3087;

    // 0x1807f02e0: mov rsi, rcx
    rsi = v2899;

    // 0x1807f02fd: imul rsi, r10
    rsi = v3187;

    // 0x1807f0312: mov r11, r8
    r11 = v3201;

    // 0x1807f033c: imul rdi, r10
    rdi = v3260;

    // 0x1807f0340: mov r8, r10
    r8 = v2893;

    // 0x1807f0361: mov rsi, rcx
    rsi = v2899;

    // 0x1807f0374: imul rdi, r10
    rdi = v3316;

    // 0x1807f03dd: mov rax, rcx
    rax = v2899;

    // 0x1807f03f0: mov rdi, r8
    rdi = v3272;

    // 0x1807f03f3: imul rsi, r8
    rsi = v3459;

    // 0x1807f040a: mov rax, rcx
    rax = v2899;

    // 0x1807f041d: imul rsi, rdi
    rsi = v3510;

    // 0x1807f0421: mov r9, rdi
    r9 = v3467;

    // 0x1807f0437: mov rax, rcx
    rax = v2899;

    // 0x1807f044a: imul rdi, r9
    rdi = v3561;

    // 0x1807f0475: imul rdi, r9
    rdi = v3619;

    // 0x1807f0479: mov r13, r9
    r13 = v3522;

    // 0x1807f0490: mov rax, r15
    rax = v2984;

    // 0x1807f0493: mov r9, r15
    r9 = v2984;

    // 0x1807f0496: xor r9, rdi
    r9 = t1;

    // 0x1807f0499: imul r9, rdi
    r9 = t2;

    // 0x1807f049d: mov rcx, r9
    rcx = v3673;

    // 0x1807f04a0: shr rcx, 0x3c
    rcx = t3;

    // 0x1807f04a4: mov r11, r9
    r11 = v3673;

    // 0x1807f04a7: shr r11, 0x20
    r11 = t4;

    // 0x1807f04ab: shr r11, cl
    r11 = t5;

    // 0x1807f04ae: xor r11, r9
    r11 = t6;

    // 0x1807f04bb: mov rbx, r15
    rbx = v2984;

    // 0x1807f04be: xor rbx, r9
    rbx = t7;

    // 0x1807f04c1: imul rbx, r9
    rbx = t8;

    // 0x1807f04c5: mov rcx, rbx
    rcx = v3720;

    // 0x1807f04c8: shr rcx, 0x3c
    rcx = t9;

    // 0x1807f04cc: mov r15, rbx
    r15 = v3720;

    // 0x1807f04cf: shr r15, 0x20
    r15 = t10;

    // 0x1807f04d3: shr r15, cl
    r15 = t11;

    // 0x1807f04d6: imul r11, rdi
    r11 = t12;

    // 0x1807f04da: xor r15, rbx
    r15 = t13;

    // 0x1807f04dd: imul r15, r9
    r15 = t14;

    // 0x1807f04eb: mov r9, rax
    r9 = v3662;

    // 0x1807f04ee: mov rsi, rax
    rsi = v3662;

    // 0x1807f04f1: xor r9, rdi
    r9 = t15;

    // 0x1807f04f4: imul r9, rdi
    r9 = t16;

    // 0x1807f04f8: mov rcx, r9
    rcx = v3777;

    // 0x1807f04fb: shr rcx, 0x3c
    rcx = t17;

    // 0x1807f04ff: mov rbx, r9
    rbx = v3777;

    // 0x1807f0502: shr rbx, 0x20
    rbx = t18;

    // 0x1807f0506: shr rbx, cl
    rbx = t19;

    // 0x1807f0509: xor rbx, r9
    rbx = t20;

    // 0x1807f050c: imul rbx, rdi
    rbx = t21;

    // 0x1807f0510: mov rax, r14
    rax = v2833;

    // 0x1807f0532: xor r15, r11
    r15 = t22;

    // 0x1807f0546: add r9, r15
    r9 = t23;

    // 0x1807f0549: xor rbx, r11
    rbx = t24;

    // 0x1807f055b: sete al
    rax = t25;

    // 0x1807f056f: mov rbx, rsi
    rbx = v3768;

    // 0x1807f0579: xor rbx, rdi
    rbx = t26;

    // 0x1807f057c: imul rbx, rdi
    rbx = t27;

    // 0x1807f0580: mov rcx, rbx
    rcx = v3954;

    // 0x1807f0583: shr rcx, 0x3c
    rcx = t28;

    // 0x1807f0587: mov r15, rbx
    r15 = v3954;

    // 0x1807f058a: shr r15, 0x20
    r15 = t29;

    // 0x1807f058e: shr r15, cl
    r15 = t30;

    // 0x1807f05a1: xor r15, rbx
    r15 = t31;

    // 0x1807f05a4: imul r15, rdi
    r15 = t32;

    // 0x1807f05a8: xor r15, r11
    r15 = t33;

    // 0x1807f05b8: sete r15b
    r15 = t34;

    // 0x1807f05ca: mov r10, rsi
    r10 = v3768;

    // 0x1807f05cd: xor r10, rdi
    r10 = t35;

    // 0x1807f05d0: imul r10, rdi
    r10 = t36;

    // 0x1807f05d4: mov rcx, r10
    rcx = v4049;

    // 0x1807f05d7: shr rcx, 0x3c
    rcx = t37;

    // 0x1807f05db: mov rbx, r10
    rbx = v4049;

    // 0x1807f05de: shr rbx, 0x20
    rbx = t38;

    // 0x1807f05e2: shr rbx, cl
    rbx = t39;

    // 0x1807f05e5: xor rbx, r10
    rbx = t40;

    // 0x1807f05e8: imul rbx, rdi
    rbx = t41;

    // 0x1807f05ec: xor rbx, r11
    rbx = t42;

    // 0x1807f05ef: mov edi, r15d
    rdi = t43;

    // 0x1807f05f2: and dil, al
    rdi = t44;

    // 0x1807f0604: sete al
    rax = t45;

    // 0x1807f0614: mov rbx, rdx
    rbx = v2986;

    // 0x1807f0617: xor rbx, r11
    rbx = t46;

    // 0x1807f061a: imul rbx, r11
    rbx = t47;

    // 0x1807f061e: mov rcx, rbx
    rcx = v4143;

    // 0x1807f0621: shr rcx, 0x3c
    rcx = t48;

    // 0x1807f0625: mov r10, rbx
    r10 = v4143;

    // 0x1807f0628: shr r10, 0x20
    r10 = t49;

    // 0x1807f062c: shr r10, cl
    r10 = t50;

    // 0x1807f063d: xor r10, rbx
    r10 = t51;

    // 0x1807f0640: imul r10, r11
    r10 = t52;

    // 0x1807f064e: mov r11, rdx
    r11 = v2986;

    // 0x1807f0651: xor r11, r8
    r11 = t53;

    // 0x1807f0654: imul r11, r8
    r11 = t54;

    // 0x1807f0658: mov rcx, r11
    rcx = v4203;

    // 0x1807f065b: shr rcx, 0x3c
    rcx = t55;

    // 0x1807f065f: mov rbx, r11
    rbx = v4203;

    // 0x1807f0662: shr rbx, 0x20
    rbx = t56;

    // 0x1807f0666: shr rbx, cl
    rbx = t57;

    // 0x1807f0669: xor rbx, r11
    rbx = t58;

    // 0x1807f066c: imul rbx, r8
    rbx = t59;

    // 0x1807f0670: movzx ecx, dil
    rcx = t60;

    // 0x1807f0674: and ecx, eax
    rcx = t61;

    // 0x1807f067a: imul r9, rcx
    r9 = t62;

    // 0x1807f0695: sub r8, r9
    r8 = t63;

    // 0x1807f06a2: imul r8, rax
    r8 = v4292;

    // 0x1807f06a6: xor rbx, r10
    rbx = t64;

    // 0x1807f06b8: sete al
    rax = t65;

    // 0x1807f06c8: mov r11, rdx
    r11 = v2986;

    // 0x1807f06cb: xor r11, rdi
    r11 = t66;

    // 0x1807f06ce: imul r11, rdi
    r11 = t67;

    // 0x1807f06d2: mov rcx, r11
    rcx = v4361;

    // 0x1807f06d5: shr rcx, 0x3c
    rcx = t68;

    // 0x1807f06d9: mov rbx, r11
    rbx = v4361;

    // 0x1807f06dc: shr rbx, 0x20
    rbx = t69;

    // 0x1807f06e0: shr rbx, cl
    rbx = t70;

    // 0x1807f06e3: xor rbx, r11
    rbx = t71;

    // 0x1807f06e6: imul rbx, rdi
    rbx = t72;

    // 0x1807f06ea: xor rbx, r10
    rbx = t73;

    // 0x1807f06fc: sete dil
    rdi = t74;

    // 0x1807f0700: mov r14d, edi
    r14 = t75;

    // 0x1807f0710: mov r11, rdx
    r11 = v2986;

    // 0x1807f0713: xor r11, rdi
    r11 = t76;

    // 0x1807f0716: imul r11, rdi
    r11 = t77;

    // 0x1807f071a: mov rcx, r11
    rcx = v4448;

    // 0x1807f071d: shr rcx, 0x3c
    rcx = t78;

    // 0x1807f0721: mov rbx, r11
    rbx = v4448;

    // 0x1807f0724: shr rbx, 0x20
    rbx = t79;

    // 0x1807f0728: shr rbx, cl
    rbx = t80;

    // 0x1807f072b: xor rbx, r11
    rbx = t81;

    // 0x1807f072e: imul rbx, rdi
    rbx = t82;

    // 0x1807f0732: mov r11d, eax
    r11 = t83;

    // 0x1807f0735: and r11b, r14b
    r11 = t84;

    // 0x1807f0738: and r11b, r13b
    r11 = t85;

    // 0x1807f073b: xor rbx, r10
    rbx = t86;

    // 0x1807f074d: sete al
    rax = t87;

    // 0x1807f0750: mov r15d, eax
    r15 = t88;

    // 0x1807f0760: xor rdx, rdi
    rdx = t89;

    // 0x1807f0763: imul rdx, rdi
    rdx = t90;

    // 0x1807f0767: mov rcx, rdx
    rcx = v4550;

    // 0x1807f076a: shr rcx, 0x3c
    rcx = t91;

    // 0x1807f076e: mov rax, rdx
    rax = v4550;

    // 0x1807f0771: shr rax, 0x20
    rax = t92;

    // 0x1807f0775: shr rax, cl
    rax = t93;

    // 0x1807f0778: xor rax, rdx
    rax = t94;

    // 0x1807f077b: imul rax, rdi
    rax = t95;

    // 0x1807f077f: xor rax, r10
    rax = t96;

    // 0x1807f0789: add r8, r9
    r8 = t97;

    // 0x1807f078c: mov rcx, rax
    rcx = v4590;

    // 0x1807f078f: sub rcx, r8
    rcx = t98;

    // 0x1807f079c: add r13, rcx
    r13 = t99;

    // 0x1807f07a9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3014;

    // 0x1807f07ad: mov r9, rsi
    r9 = v4638;

    // 0x1807f07b0: xor r9, rdi
    r9 = v4636;

    // 0x1807f07b7: mov rcx, r9
    rcx = v4649;

    // 0x1807f07be: mov rdx, r9
    rdx = v4649;

    // 0x1807f07d2: mov rbx, rsi
    rbx = v4638;

    // 0x1807f07d5: xor rbx, r10
    rbx = v4678;

    // 0x1807f07dc: mov rcx, rbx
    rcx = v4689;

    // 0x1807f07e3: mov r14, rbx
    r14 = v4689;

    // 0x1807f07fb: movzx eax, r11b
    rax = t100;

    // 0x1807f07ff: and eax, r15d
    rax = t101;

    // 0x1807f0806: imul r13, rax
    r13 = t102;

    // 0x1807f082c: mov r9, rsi
    r9 = v4638;

    // 0x1807f082f: xor r9, rdi
    r9 = v4800;

    // 0x1807f0836: mov rcx, r9
    rcx = v4811;

    // 0x1807f083d: mov r10, r9
    r10 = v4811;

    // 0x1807f0874: mov r9, rsi
    r9 = v4638;

    // 0x1807f0877: mov r11, rsi
    r11 = v4638;

    // 0x1807f087a: xor r9, rdi
    r9 = v4886;

    // 0x1807f0881: mov rcx, r9
    rcx = v4899;

    // 0x1807f0888: mov r10, r9
    r10 = v4899;

    // 0x1807f08d9: mov rdi, r11
    rdi = v4890;

    // 0x1807f08dc: xor rdi, rsi
    rdi = v5011;

    // 0x1807f08e3: mov rcx, rdi
    rcx = v5022;

    // 0x1807f08ea: mov rax, rdi
    rax = v5022;

    // 0x1807f0905: add r13, r8
    r13 = t103;

    // 0x1807f0908: mov rcx, rax
    rcx = v5062;

    // 0x1807f090b: sub rcx, r13
    rcx = t104;

    // 0x1807f0918: add r15, rcx
    r15 = t105;

    // 0x1807f0925: imul r15, rax
    r15 = v5100;

    // 0x1807f0935: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2833;

    // 0x1807f0949: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2818;

    // 0x1807f094d: mov rsi, rbx
    rsi = v5155;

    // 0x1807f0950: xor rsi, r8
    rsi = t106;

    // 0x1807f0953: imul rsi, r8
    rsi = t107;

    // 0x1807f0957: mov rcx, rsi
    rcx = v5166;

    // 0x1807f095a: shr rcx, 0x3c
    rcx = t108;

    // 0x1807f095e: mov rdi, rsi
    rdi = v5166;

    // 0x1807f0961: shr rdi, 0x20
    rdi = t109;

    // 0x1807f0965: shr rdi, cl
    rdi = t110;

    // 0x1807f0968: xor rdi, rsi
    rdi = t111;

    // 0x1807f0975: mov r10, rbx
    r10 = v5155;

    // 0x1807f0978: xor r10, r9
    r10 = t112;

    // 0x1807f097b: imul r10, r9
    r10 = t113;

    // 0x1807f097f: mov rcx, r10
    rcx = v5213;

    // 0x1807f0982: shr rcx, 0x3c
    rcx = t114;

    // 0x1807f0986: mov rsi, r10
    rsi = v5213;

    // 0x1807f0989: shr rsi, 0x20
    rsi = t115;

    // 0x1807f098d: shr rsi, cl
    rsi = t116;

    // 0x1807f0990: imul rdi, r8
    rdi = t117;

    // 0x1807f0994: xor rsi, r10
    rsi = t118;

    // 0x1807f0997: imul rsi, r9
    rsi = t119;

    // 0x1807f099b: xor rdi, rsi
    rdi = t120;

    // 0x1807f09a8: mov r9, rbx
    r9 = v5155;

    // 0x1807f09ab: xor r9, r8
    r9 = t121;

    // 0x1807f09ae: imul r9, r8
    r9 = t122;

    // 0x1807f09b2: mov rcx, r9
    rcx = v5275;

    // 0x1807f09b5: shr rcx, 0x3c
    rcx = t123;

    // 0x1807f09b9: mov r10, r9
    r10 = v5275;

    // 0x1807f09bc: shr r10, 0x20
    r10 = t124;

    // 0x1807f09c0: shr r10, cl
    r10 = t125;

    // 0x1807f09cd: xor rcx, rdi
    rcx = t126;

    // 0x1807f09d0: xor r10, r9
    r10 = t127;

    // 0x1807f09d3: imul r10, r8
    r10 = t128;

    // 0x1807f09d7: xor r10, rsi
    r10 = t129;

    // 0x1807f09e4: xor r8, r10
    r8 = t130;

    // 0x1807f09e7: or r8, rcx
    r8 = t131;

    // 0x1807f09f4: mov r9, rbx
    r9 = v5155;

    // 0x1807f09f7: xor r9, rdi
    r9 = t132;

    // 0x1807f09fa: imul r9, rdi
    r9 = t133;

    // 0x1807f09fe: mov rcx, r9
    rcx = v5358;

    // 0x1807f0a01: shr rcx, 0x3c
    rcx = t134;

    // 0x1807f0a05: mov r10, r9
    r10 = v5358;

    // 0x1807f0a08: shr r10, 0x20
    r10 = t135;

    // 0x1807f0a0c: shr r10, cl
    r10 = t136;

    // 0x1807f0a0f: xor r10, r9
    r10 = t137;

    // 0x1807f0a12: imul r10, rdi
    r10 = t138;

    // 0x1807f0a16: xor r10, rsi
    r10 = t139;

    // 0x1807f0a23: xor rcx, r10
    rcx = t140;

    // 0x1807f0a3b: lea rdx, [r15 + r13]
    rdx = t141;

    // 0x1807f0a49: sub rdi, rdx
    rdi = t142;

    // 0x1807f0a53: or rcx, r8
    rcx = t143;

    // 0x1807f0a56: sete r10b
    r10 = t144;

    // 0x1807f0a64: mov r9, rbx
    r9 = v5155;

    // 0x1807f0a67: xor r9, r8
    r9 = t145;

    // 0x1807f0a6a: imul r9, r8
    r9 = t146;

    // 0x1807f0a6e: mov rcx, r9
    rcx = v5488;

    // 0x1807f0a71: shr rcx, 0x3c
    rcx = t147;

    // 0x1807f0a75: mov rax, r9
    rax = v5488;

    // 0x1807f0a78: shr rax, 0x20
    rax = t148;

    // 0x1807f0a7c: shr rax, cl
    rax = t149;

    // 0x1807f0a89: mov r11, qword ptr [rbp - 0x38]
    r11 = v3641;

    // 0x1807f0a95: xor rax, r9
    rax = t150;

    // 0x1807f0a98: imul rax, r8
    rax = t151;

    // 0x1807f0a9c: xor rax, rsi
    rax = t152;

    // 0x1807f0aa3: sub rax, r13
    rax = t153;

    // 0x1807f0aa6: sub rax, r15
    rax = t154;

    // 0x1807f0aa9: sub rax, rdi
    rax = v5567;

    // 0x1807f0ab6: add rcx, rax
    rcx = t155;

    // 0x1807f0ab9: add rdx, qword ptr [rbp - 0xb8]
    rdx = t156;

    // 0x1807f0ac0: add rdx, rdi
    rdx = v5593;

    // 0x1807f0ace: add rdx, rcx
    rdx = v5601;

    // 0x1807f0ae2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2833;

    // 0x1807f0ae9: mov rax, rbx
    rax = v5155;

    // 0x1807f0aec: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2831;

    // 0x1807f0af0: sub rax, rdi
    rax = t157;

    // 0x1807f0af3: sub rax, rcx
    rax = t158;

    // 0x1807f0af6: mov rdx, rax
    rdx = v5673;

    // 0x1807f0b03: add rax, rdx
    rax = t159;

    // 0x1807f0b08: mov r8, rsi
    r8 = v5652;

    // 0x1807f0b13: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2861;

    // 0x1807f0b17: or rsi, rdx
    rsi = v5701;

    // 0x1807f0b2a: mov rdx, r10
    rdx = v5609;

    // 0x1807f0b2d: or rdx, qword ptr [rbp - 0x90]
    rdx = v5432;

    // 0x1807f0b34: mov rcx, rsi
    rcx = v5710;

    // 0x1807f0b37: mov r9, qword ptr [rbp - 0x40]
    r9 = v4745;

    // 0x1807f0b3b: or rcx, r9
    rcx = v5746;

    // 0x1807f0b3e: or rcx, rdx
    rcx = v5748;

    // 0x1807f0b41: mov rdi, rdx
    rdi = v5737;

    // 0x1807f0b48: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5110;

    // 0x1807f0b4c: or rcx, rsi
    rcx = t160;

    // 0x1807f0b4f: imul rax, rcx
    rax = t161;

    // 0x1807f0b53: mov rbx, rcx
    rbx = v5777;

    // 0x1807f0b5a: add r11, rax
    r11 = t162;

    // 0x1807f0b61: mov r14, qword ptr [rbp - 0x18]
    r14 = v2805;

    // 0x1807f0b65: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3768;

    // 0x1807f0b6c: sub r14, rdx
    r14 = t163;

    // 0x1807f0b6f: mov r10, qword ptr [rbp - 0x98]
    r10 = v4300;

    // 0x1807f0b76: or r10, qword ptr [rbp - 0x58]
    r10 = t164;

    // 0x1807f0b7a: or r10, r9
    r10 = t165;

    // 0x1807f0b7d: or r10, rdi
    r10 = v5841;

    // 0x1807f0b80: or r10, rsi
    r10 = t166;

    // 0x1807f0b83: imul r14, r10
    r14 = t167;

    // 0x1807f0b90: mov r13, qword ptr [rbp - 0x50]
    r13 = v3014;

    // 0x1807f0b97: add r14, rdx
    r14 = t168;

    // 0x1807f0b9a: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2960;

    // 0x1807f0ba1: sub r11, r13
    r11 = v5900;

    // 0x1807f0ba4: imul r11, rbx
    r11 = t169;

    // 0x1807f0ba8: add r11, r13
    r11 = v5910;

    // 0x1807f0bb0: mov ecx, edx
    rcx = t170;

    // 0x1807f0bb2: and ecx, eax
    rcx = t171;

    // 0x1807f0bb4: add ecx, ecx
    rcx = t172;

    // 0x1807f0bb6: lea esi, [rdx + rax]
    rsi = t173;

    // 0x1807f0bbf: and esi, r8d
    rsi = t174;

    // 0x1807f0bc2: neg ecx
    rcx = t175;

    // 0x1807f0bc4: lea r9d, [rdx + rcx]
    r9 = t176;

    // 0x1807f0bc8: add r9d, 0x2889a5a
    r9 = t177;

    // 0x1807f0bcf: and r9d, r8d
    r9 = t178;

    // 0x1807f0bd2: mov r15, rdx
    r15 = v5822;

    // 0x1807f0bd5: shr r15, 0x1b
    r15 = t179;

    // 0x1807f0bd9: mov rbx, rdx
    rbx = v5822;

    // 0x1807f0bdc: shr rbx, 0x1a
    rbx = t180;

    // 0x1807f0be0: and ebx, 0x13567d6
    rbx = t181;

    // 0x1807f0bea: setb cl
    rcx = t182;

    // 0x1807f0bf2: seta dil
    rdi = t183;

    // 0x1807f0bf6: add r15d, ecx
    r15 = t184;

    // 0x1807f0bfe: add eax, r15d
    rax = t185;

    // 0x1807f0c01: mov esi, eax
    rsi = t185;

    // 0x1807f0c03: and esi, r8d
    rsi = t186;

    // 0x1807f0c06: sub eax, ebx
    rax = t187;

    // 0x1807f0c08: sub eax, edi
    rax = t188;

    // 0x1807f0c0a: and r8d, eax
    r8 = t189;

    // 0x1807f0c0d: shl rax, 0x1b
    rax = t190;

    // 0x1807f0c11: or r9, rax
    r9 = t191;

    // 0x1807f0c14: mov r12, rdx
    r12 = v5822;

    // 0x1807f0c17: shr r12, 0x36
    r12 = t192;

    // 0x1807f0c1b: shr rdx, 0x35
    rdx = t193;

    // 0x1807f0c1f: and edx, 0x223
    rdx = t194;

    // 0x1807f0c2e: sete al
    rax = t195;

    // 0x1807f0c31: and eax, ecx
    rax = t196;

    // 0x1807f0c3e: setb cl
    rcx = t197;

    // 0x1807f0c41: or ecx, eax
    rcx = t198;

    // 0x1807f0c45: or ebx, edi
    rbx = t199;

    // 0x1807f0c47: sete al
    rax = t200;

    // 0x1807f0c4a: and eax, edi
    rax = t201;

    // 0x1807f0c51: seta dil
    rdi = t202;

    // 0x1807f0c55: or edi, eax
    rdi = t203;

    // 0x1807f0c57: add edi, edx
    rdi = t204;

    // 0x1807f0c59: add ecx, r12d
    rcx = t205;

    // 0x1807f0c5c: sub ecx, edi
    rcx = t206;

    // 0x1807f0c68: and rdx, r9
    rdx = t207;

    // 0x1807f0c6b: add ecx, 0x311
    rcx = t208;

    // 0x1807f0c71: shl rcx, 0x36
    rcx = t209;

    // 0x1807f0c75: or rdx, rcx
    rdx = t210;

    // 0x1807f0c78: mov r9, qword ptr [rbp - 0x88]
    r9 = v3768;

    // 0x1807f0c7f: sub r9, rdx
    r9 = t211;

    // 0x1807f0c82: mov rcx, r9
    rcx = v6302;

    // 0x1807f0c85: mov r12, qword ptr [rbp - 0x58]
    r12 = v4248;

    // 0x1807f0c89: imul rcx, r12
    rcx = t212;

    // 0x1807f0c8d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3014;

    // 0x1807f0c98: mov rsi, rax
    rsi = v6320;

    // 0x1807f0c9b: or rsi, rdi
    rsi = v6322;

    // 0x1807f0ca1: add rsi, rax
    rsi = v6333;

    // 0x1807f0cab: add rax, rdi
    rax = v6322;

    // 0x1807f0cd0: or rsi, r8
    rsi = v6398;

    // 0x1807f0cd3: sub rsi, rdx
    rsi = t213;

    // 0x1807f0cd6: add rdx, rcx
    rdx = t214;

    // 0x1807f0cd9: sub rsi, rcx
    rsi = t215;

    // 0x1807f0cdc: sub r9, rcx
    r9 = t216;

    // 0x1807f0cdf: mov r15, qword ptr [rbp - 0x98]
    r15 = v4300;

    // 0x1807f0ce6: imul rsi, r15
    rsi = v6437;

    // 0x1807f0cea: add rdx, rsi
    rdx = t217;

    // 0x1807f0ced: sub r9, rsi
    r9 = t218;

    // 0x1807f0cf0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4745;

    // 0x1807f0cf4: or rcx, qword ptr [rbp - 0x48]
    rcx = t219;

    // 0x1807f0cf8: or rcx, qword ptr [rbp - 0x10]
    rcx = v6477;

    // 0x1807f0cfc: imul r9, rcx
    r9 = t220;

    // 0x1807f0d00: add r9, rdx
    r9 = t221;

    // 0x1807f0d0d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2805;

    // 0x1807f0d11: mov rdx, rdi
    rdx = v6505;

    // 0x1807f0d14: and rdx, rcx
    rdx = t222;

    // 0x1807f0d17: add rdx, rdx
    rdx = t223;

    // 0x1807f0d1a: add rcx, rdi
    rcx = t224;

    // 0x1807f0d1d: mov rsi, rcx
    rsi = v6524;

    // 0x1807f0d20: sub rcx, rdx
    rcx = t225;

    // 0x1807f0d23: mov rdx, rdi
    rdx = v6505;

    // 0x1807f0d26: and rdx, rax
    rdx = t226;

    // 0x1807f0d29: and rsi, rax
    rsi = t227;

    // 0x1807f0d2c: and rcx, rax
    rcx = t228;

    // 0x1807f0d2f: mov rax, rdi
    rax = v6505;

    // 0x1807f0d32: shr rax, 0x28
    rax = t229;

    // 0x1807f0d36: shr rdi, 0x27
    rdi = t230;

    // 0x1807f0d3a: and edi, 0xb8ce54
    rdi = t231;

    // 0x1807f0d40: mov r8, rdi
    r8 = v6582;

    // 0x1807f0d48: seta dil
    rdi = t232;

    // 0x1807f0d4c: or edi, r8d
    rdi = t233;

    // 0x1807f0d5c: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5631;

    // 0x1807f0d63: lea r8, [rsi + rdx + 0x505a8]
    r8 = t234;

    // 0x1807f0d6f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x1807f0d7d: mov r8, qword ptr [rbp - 0x30]
    r8 = v5801;

    // 0x1807f0d89: adc eax, 0
    rax = t235;

    // 0x1807f0d93: sub eax, edi
    rax = t236;

    // 0x1807f0d95: add eax, 0xffdc672a
    rax = t237;

    // 0x1807f0d9a: shl rax, 0x28
    rax = t238;

    // 0x1807f0d9e: or rax, rcx
    rax = t239;

    // 0x1807f0da1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2988;

    // 0x1807f0da8: sub rcx, rax
    rcx = t240;

    // 0x1807f0dab: imul rcx, qword ptr [rbp - 0x60]
    rcx = t241;

    // 0x1807f0db0: add rcx, rax
    rcx = t242;

    // 0x1807f0dba: mov rax, qword ptr [rbp - 0xb0]
    rax = v2960;

    // 0x1807f0dc1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3001;

    // 0x1807f0dc8: sub rcx, rax
    rcx = t243;

    // 0x1807f0dcb: imul rcx, r10
    rcx = t244;

    // 0x1807f0dcf: add rcx, rax
    rcx = t245;

    // 0x1807f0dd9: mov rax, rbx
    rax = v6318;

    // 0x1807f0ddc: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3166;

    // 0x1807f0df3: mov rdi, r12
    rdi = v6312;

    // 0x1807f0df6: imul rdi, rax
    rdi = t246;

    // 0x1807f0dfa: add r14, rdi
    r14 = t247;

    // 0x1807f0dfd: sub r13, r14
    r13 = t248;

    // 0x1807f0e0a: mov r9, rbx
    r9 = v6318;

    // 0x1807f0e0d: xor r9, rdx
    r9 = v6853;

    // 0x1807f0e14: mov rcx, r9
    rcx = v6864;

    // 0x1807f0e1b: mov r8, r9
    r8 = v6864;

    // 0x1807f0e25: add r13, r10
    r13 = t249;

    // 0x1807f0e32: xor rbx, r10
    rbx = v6901;

    // 0x1807f0e39: mov rcx, rbx
    rcx = v6910;

    // 0x1807f0e40: mov r11, rbx
    r11 = v6910;

    // 0x1807f0e76: sub rdx, r14
    rdx = t250;

    // 0x1807f0e79: imul r13, r15
    r13 = v6893;

    // 0x1807f0e7d: mov r12, r15
    r12 = v6453;

    // 0x1807f0e80: add rdi, r13
    rdi = t251;

    // 0x1807f0e83: sub rdx, r13
    rdx = t252;

    // 0x1807f0e86: sub rax, rdi
    rax = t253;

    // 0x1807f0e89: mov rcx, rax
    rcx = v7013;

    // 0x1807f0e8c: mov r15, qword ptr [rbp - 0x40]
    r15 = v4745;

    // 0x1807f0e90: imul rcx, r15
    rcx = t254;

    // 0x1807f0e94: sub rdx, rcx
    rdx = t255;

    // 0x1807f0ea1: add r8, rdx
    r8 = t256;

    // 0x1807f0ea4: add rdi, qword ptr [rbp - 0x108]
    rdi = t257;

    // 0x1807f0eab: sub rax, rcx
    rax = t258;

    // 0x1807f0eae: add rdi, rcx
    rdi = t259;

    // 0x1807f0eb1: mov r14, qword ptr [rbp - 0x48]
    r14 = v5110;

    // 0x1807f0eb5: imul r8, r14
    r8 = v7039;

    // 0x1807f0eb9: sub rax, r8
    rax = t260;

    // 0x1807f0ebc: add rdi, r8
    rdi = t261;

    // 0x1807f0ebf: mov r11, qword ptr [rbp - 0x10]
    r11 = v5737;

    // 0x1807f0ec7: add rdi, rax
    rdi = v7085;

    // 0x1807f0eca: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3040;

    // 0x1807f0ee2: mov r8, qword ptr [rbp - 0x128]
    r8 = v3027;

    // 0x1807f0efc: mov eax, dword ptr [rbp - 0x80]
    rax = t262;

    // 0x1807f0eff: and al, byte ptr [rbp - 1]
    rax = t263;

    // 0x1807f0f02: movzx eax, al
    rax = t264;

    // 0x1807f0f05: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3919;

    // 0x1807f0f0c: and edx, eax
    rdx = t265;

    // 0x1807f0f0e: mov rax, qword ptr [rbp - 0xa0]
    rax = v3631;

    // 0x1807f0f1a: mov r9, qword ptr [rbp - 0x20]
    r9 = v2833;

    // 0x1807f0f21: or edx, ebx
    rdx = t266;

    // 0x1807f0f36: mov ebx, dword ptr [rbp - 0x78]
    rbx = t267;

    // 0x1807f0f39: and ebx, eax
    rbx = t268;

    // 0x1807f0f3b: mov eax, dword ptr [rbp - 0x7c]
    rax = t269;

    // 0x1807f0f3e: and eax, dword ptr [rbp - 0x74]
    rax = t270;

    // 0x1807f0f41: and eax, ebx
    rax = t271;

    // 0x1807f0f43: or eax, r10d
    rax = t272;

    // 0x1807f0f46: mov ebx, eax
    rbx = t272;

    // 0x1807f0f48: mov rax, rdx
    rax = v7192;

    // 0x1807f0f4b: mov r13, qword ptr [rbp - 0x28]
    r13 = v5609;

    // 0x1807f0f4f: or eax, r13d
    rax = t266;

    // 0x1807f0f52: or eax, ebx
    rax = t273;

    // 0x1807f0f58: mul rcx
    rax = t274;
    rdx = t275;

    // 0x1807f0f5b: add rdx, r8
    rdx = v7290;

    // 0x1807f0f5e: add rax, qword ptr [rbp - 0x110]
    rax = t276;

    // 0x1807f0f65: adc rdx, qword ptr [rbp - 0x118]
    rdx = t277;

    // 0x1807f0f6c: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2673;

    // 0x1807f0f88: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3867;

    // 0x1807f0f8f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4590;

    // 0x1807f0f96: sub rcx, rdx
    rcx = t278;

    // 0x1807f0fa3: add rax, rcx
    rax = t279;

    // 0x1807f0fb3: imul rax, r15
    rax = t280;

    // 0x1807f0fb7: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2792;

    // 0x1807f0fbe: add rdx, r8
    rdx = t281;

    // 0x1807f0fc1: sub rcx, rdx
    rcx = t282;

    // 0x1807f0fc4: add rdx, rax
    rdx = t283;

    // 0x1807f0fc7: sub rcx, rax
    rcx = t284;

    // 0x1807f0fd4: sub rax, rdx
    rax = t285;

    // 0x1807f0fd7: imul rax, r14
    rax = v7424;

    // 0x1807f0fdb: sub rcx, rax
    rcx = t286;

    // 0x1807f0fe8: add rdi, rcx
    rdi = t287;

    // 0x1807f0feb: add rax, rdx
    rax = t288;

    // 0x1807f0ff8: add rcx, rax
    rcx = t289;

    // 0x1807f0fff: add rcx, rdi
    rcx = v7464;

    // 0x1807f1009: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4248;

    // 0x1807f100d: imul rsi, rdi
    rsi = t290;

    // 0x1807f1011: mov rax, qword ptr [rbp - 0x130]
    rax = v2927;

    // 0x1807f1018: add rsi, rax
    rsi = t291;

    // 0x1807f101b: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5062;

    // 0x1807f103a: add rax, qword ptr [rbp - 0x38]
    rax = t292;

    // 0x1807f103e: sub rax, rcx
    rax = v7535;

    // 0x1807f104b: add rdx, rax
    rdx = t293;

    // 0x1807f1052: mov rax, r10
    rax = v7511;

    // 0x1807f1058: add rax, rcx
    rax = v7567;

    // 0x1807f105b: mov rcx, rax
    rcx = v7575;

    // 0x1807f106b: add rax, rdx
    rax = v7587;

    // 0x1807f107f: imul rax, rdi
    rax = t294;

    // 0x1807f108d: add rcx, rax
    rcx = t295;

    // 0x1807f1090: imul rcx, r12
    rcx = v7622;

    // 0x1807f1094: sub rax, rcx
    rax = t296;

    // 0x1807f10a1: add rdx, rax
    rdx = t297;

    // 0x1807f10a4: imul rdx, r15
    rdx = t298;

    // 0x1807f10a8: sub rax, rdx
    rax = t299;

    // 0x1807f10b5: add rdi, rax
    rdi = t300;

    // 0x1807f10b8: imul rdi, r14
    rdi = v7666;

    // 0x1807f10bc: sub rax, rdi
    rax = t301;

    // 0x1807f10c9: add r8, rax
    r8 = t302;

    // 0x1807f10d0: add rsi, rcx
    rsi = t303;

    // 0x1807f10d3: add rsi, rdx
    rsi = t304;

    // 0x1807f10d6: add rsi, rdi
    rsi = t305;

    // 0x1807f10d9: add rsi, r8
    rsi = v7716;

    // 0x1807f10e6: add rax, rsi
    rax = t306;

    // 0x1807f10e9: add rax, qword ptr [rbp - 0x18]
    rax = t307;

    // 0x1807f10ed: mov r12, rbx
    r12 = v7318;

    // 0x1807f10f7: pop rbp
    rbp = v2057;

    // 0x180df483b: mov rbp, rsp
    rbp = v7765;

    // 0x180df4842: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180df484a: mov r14, qword ptr [r12 + 0x198]
    r14 = v7476;

    // 0x180df4852: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v7595;

    // 0x180df48e5: mov r8, r14
    r8 = v7789;

    // 0x180df48e8: xor r8, rsi
    r8 = t308;

    // 0x180df48eb: imul r8, rsi
    r8 = t309;

    // 0x180df48ef: mov rcx, r8
    rcx = v7934;

    // 0x180df48f2: shr rcx, 0x3c
    rcx = t310;

    // 0x180df48f6: mov rdi, r8
    rdi = v7934;

    // 0x180df48f9: shr rdi, 0x20
    rdi = t311;

    // 0x180df4907: shr rdi, cl
    rdi = t312;

    // 0x180df490d: xor rdi, r8
    rdi = t313;

    // 0x180df4910: imul rdi, rsi
    rdi = t314;

    // 0x180df491e: mov r8, r14
    r8 = v7789;

    // 0x180df4921: xor r8, rdx
    r8 = t315;

    // 0x180df4924: imul r8, rdx
    r8 = t316;

    // 0x180df4928: mov rcx, r8
    rcx = v7995;

    // 0x180df492b: shr rcx, 0x3c
    rcx = t317;

    // 0x180df492f: mov rsi, r8
    rsi = v7995;

    // 0x180df4932: shr rsi, 0x20
    rsi = t318;

    // 0x180df4936: shr rsi, cl
    rsi = t319;

    // 0x180df4939: xor rsi, r8
    rsi = t320;

    // 0x180df493c: imul rsi, rdx
    rsi = t321;

    // 0x180df4940: xor rdi, rsi
    rdi = t322;

    // 0x180df494d: add rdx, rdi
    rdx = t323;

    // 0x180df495a: mov r11, r14
    r11 = v7789;

    // 0x180df495d: xor r11, r8
    r11 = t324;

    // 0x180df4960: imul r11, r8
    r11 = t325;

    // 0x180df4964: mov rcx, r11
    rcx = v8063;

    // 0x180df4967: shr rcx, 0x3c
    rcx = t326;

    // 0x180df496b: mov rdi, r11
    rdi = v8063;

    // 0x180df496e: shr rdi, 0x20
    rdi = t327;

    // 0x180df4972: shr rdi, cl
    rdi = t328;

    // 0x180df4975: xor rdi, r11
    rdi = t329;

    // 0x180df4978: imul rdi, r8
    rdi = t330;

    // 0x180df497c: xor rdi, rsi
    rdi = t331;

    // 0x180df4989: mov r10, r14
    r10 = v7789;

    // 0x180df4990: xor r10, r8
    r10 = t332;

    // 0x180df4993: imul r10, r8
    r10 = t333;

    // 0x180df4997: mov rcx, r10
    rcx = v8132;

    // 0x180df499a: shr rcx, 0x3c
    rcx = t334;

    // 0x180df499e: mov r11, r10
    r11 = v8132;

    // 0x180df49a1: shr r11, 0x20
    r11 = t335;

    // 0x180df49a5: shr r11, cl
    r11 = t336;

    // 0x180df49b2: xor rcx, rdi
    rcx = t337;

    // 0x180df49b5: xor r11, r10
    r11 = t338;

    // 0x180df49b8: imul r11, r8
    r11 = t339;

    // 0x180df49bc: xor r11, rsi
    r11 = t340;

    // 0x180df49c9: xor r8, r11
    r8 = t341;

    // 0x180df49cc: imul r15, rbx
    r15 = v7852;

    // 0x180df49d0: imul r9, rbx
    r9 = v7898;

    // 0x180df49d4: imul rax, rbx
    rax = v7965;

    // 0x180df49de: or r8, rcx
    r8 = t342;

    // 0x180df49e1: sete dil
    rdi = t343;

    // 0x180df49ef: xor r14, r8
    r14 = t344;

    // 0x180df49f2: imul r14, r8
    r14 = t345;

    // 0x180df49f6: mov rcx, r14
    rcx = v8245;

    // 0x180df49f9: shr rcx, 0x3c
    rcx = t346;

    // 0x180df49fd: mov r10, r14
    r10 = v8245;

    // 0x180df4a00: shr r10, 0x20
    r10 = t347;

    // 0x180df4a04: shr r10, cl
    r10 = t348;

    // 0x180df4a07: mov rax, qword ptr [r12]
    rax = v6628;

    // 0x180df4a0f: mov rax, qword ptr [r12 + 8]
    rax = v5892;

    // 0x180df4a18: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180df4a21: mov r11, qword ptr [r12 + 0x120]
    r11 = v6790;

    // 0x180df4a29: mov rax, qword ptr [r12 + 0x170]
    rax = v7099;

    // 0x180df4a3d: xor r10, r14
    r10 = t349;

    // 0x180df4a40: imul r10, r8
    r10 = t350;

    // 0x180df4a44: xor r10, rsi
    r10 = t351;

    // 0x180df4a57: sete r15b
    r15 = t352;

    // 0x180df4a5b: and r15d, edi
    r15 = t353;

    // 0x180df4a5e: imul r15, rdx
    r15 = t354;

    // 0x180df4a66: mov r9, rax
    r9 = v8328;

    // 0x180df4a73: mov rdi, r13
    rdi = v8390;

    // 0x180df4a76: xor rdi, rsi
    rdi = v8394;

    // 0x180df4a7d: mov rcx, rdi
    rcx = v8405;

    // 0x180df4a84: mov rax, rdi
    rax = v8405;

    // 0x180df4a98: mov r10, r13
    r10 = v8390;

    // 0x180df4a9b: xor r10, r8
    r10 = v8434;

    // 0x180df4aa2: mov rcx, r10
    rcx = v8445;

    // 0x180df4aa9: mov rdx, r10
    rdx = v8445;

    // 0x180df4adb: mov rdi, r13
    rdi = v8390;

    // 0x180df4ade: xor rdi, rax
    rdi = v8512;

    // 0x180df4ae5: mov rcx, rdi
    rcx = v8523;

    // 0x180df4aec: mov r8, rdi
    r8 = v8523;

    // 0x180df4b0d: mov r8, qword ptr [rbp - 8]
    r8 = v7791;

    // 0x180df4b1e: sub rdi, r15
    rdi = t355;

    // 0x180df4b21: imul rdi, r8
    rdi = v8590;

    // 0x180df4b35: mov r10, r13
    r10 = v8390;

    // 0x180df4b38: xor r10, rsi
    r10 = v8611;

    // 0x180df4b3f: mov rcx, r10
    rcx = v8622;

    // 0x180df4b46: mov r14, r10
    r14 = v8622;

    // 0x180df4b6b: mov rax, qword ptr [rbp - 0x10]
    rax = v8205;

    // 0x180df4b81: mov r14, r13
    r14 = v8390;

    // 0x180df4b84: xor r14, r10
    r14 = v8699;

    // 0x180df4b8b: mov rcx, r14
    rcx = v8710;

    // 0x180df4b92: mov rax, r14
    rax = v8710;

    // 0x180df4bb8: sub rax, r15
    rax = t356;

    // 0x180df4bbb: sub rax, rdi
    rax = t357;

    // 0x180df4bc8: add rdx, rax
    rdx = t358;

    // 0x180df4bcb: mov r10, qword ptr [rbp - 0x18]
    r10 = v8274;

    // 0x180df4bcf: add r15, r10
    r15 = t359;

    // 0x180df4bd2: add r15, rdi
    r15 = t360;

    // 0x180df4bdf: add rax, r15
    rax = t361;

    // 0x180df4be6: add rax, rdx
    rax = v8822;

    // 0x180df4be9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8287;

    // 0x180df4bed: sub r13, rdx
    r13 = t362;

    // 0x180df4bf0: or r8, rsi
    r8 = v8581;

    // 0x180df4bf3: imul r13, r8
    r13 = v8844;

    // 0x180df4bf7: add r13, rdx
    r13 = t363;

    // 0x180df4c03: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7789;

    // 0x180df4c07: sub r11, rdx
    r11 = t364;

    // 0x180df4c0a: imul r11, r8
    r11 = v8895;

    // 0x180df4c0e: add r11, rdx
    r11 = t365;

    // 0x180df4c23: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8315;

    // 0x180df4c27: imul rdx, rdi
    rdx = t366;

    // 0x180df4c2b: imul rdx, r8
    rdx = v8930;

    // 0x180df4c2f: add rdx, rdi
    rdx = t367;

    // 0x180df4c69: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8300;

    // 0x180df4c6d: mov rdi, r10
    rdi = v8802;

    // 0x180df4c70: add rdi, rsi
    rdi = t368;

    // 0x180df4c7d: add rdx, rdi
    rdx = t369;

    // 0x180df4c80: add rdx, rcx
    rdx = v9016;

    // 0x180df4c95: imul rcx, r8
    rcx = v9043;

    // 0x180df4c99: add rax, rsi
    rax = t370;

    // 0x180df4ca9: add rdx, rax
    rdx = t371;

    // 0x180df4cb0: pop rbp
    rbp = v7760;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8979;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9024;

    // 0x180390c4e: mov rsp, r12
    rsp = v7750;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t372;
    zmm0 = t373;
    zmm0 = t374;
    zmm0 = t375;
    zmm0 = t376;
    zmm0 = t377;
    zmm0 = t378;
    zmm0 = t379;
    zmm0 = t380;
    zmm0 = t381;
    zmm0 = t382;
    zmm0 = t383;

    // 0x180390c85: mov r12, rsp
    r12 = v9897;

    // 0x180d81545: mov rax, qword ptr [r12]
    rax = v8834;

    // 0x180d81553: add rcx, rax
    rcx = t384;

    // 0x180d81564: add rdx, rax
    rdx = t385;

    // 0x180d8156f: add rcx, qword ptr [r12 + 0x50]
    rcx = t386;

    // 0x180d8157e: add rax, rcx
    rax = t387;

    // 0x180df483b: mov rbp, rsp
    rbp = v9989;

    // 0x180df4852: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v9950;

    // 0x180df4869: seta bl
    rbx = t388;

    // 0x180df4876: xor rax, rsi
    rax = t389;

    // 0x180df4884: add rax, rcx
    rax = t390;

    // 0x180df4891: add r15, rax
    r15 = t391;

    // 0x180df489e: xor rax, rsi
    rax = t392;

    // 0x180df48ab: add r13, rax
    r13 = t393;

    // 0x180df48b8: xor rdx, rsi
    rdx = t394;

    // 0x180df48bb: add rdx, rcx
    rdx = t395;

    // 0x180df48c8: add r9, rdx
    r9 = t396;

    // 0x180df48d5: xor rdx, rsi
    rdx = t397;

    // 0x180df48d8: add rdx, rcx
    rdx = t398;

    // 0x180df48e5: mov r8, r14
    r8 = v10013;

    // 0x180df48e8: xor r8, rsi
    r8 = v10147;

    // 0x180df48ef: mov rcx, r8
    rcx = v10158;

    // 0x180df48f6: mov rdi, r8
    rdi = v10158;

    // 0x180df490a: add rax, rdx
    rax = t399;

    // 0x180df491e: mov r8, r14
    r8 = v10013;

    // 0x180df4921: xor r8, rdx
    r8 = v10208;

    // 0x180df4928: mov rcx, r8
    rcx = v10219;

    // 0x180df492f: mov rsi, r8
    rsi = v10219;

    // 0x180df495a: mov r11, r14
    r11 = v10013;

    // 0x180df495d: xor r11, r8
    r11 = v10276;

    // 0x180df4964: mov rcx, r11
    rcx = v10287;

    // 0x180df496b: mov rdi, r11
    rdi = v10287;

    // 0x180df4989: mov r10, r14
    r10 = v10013;

    // 0x180df4990: xor r10, r8
    r10 = v10334;

    // 0x180df4997: mov rcx, r10
    rcx = v10356;

    // 0x180df499e: mov r11, r10
    r11 = v10356;

    // 0x180df49cc: imul r15, rbx
    r15 = t400;

    // 0x180df49d0: imul r9, rbx
    r9 = t401;

    // 0x180df49d4: imul rax, rbx
    rax = t402;

    // 0x180df49ef: xor r14, r8
    r14 = v10460;

    // 0x180df49f6: mov rcx, r14
    rcx = v10469;

    // 0x180df49fd: mov r10, r14
    r10 = v10469;

    // 0x180df4a07: mov rax, qword ptr [r12]
    rax = v9929;

    // 0x180df4a0f: mov rax, qword ptr [r12 + 8]
    rax = v8863;

    // 0x180df4a21: mov r11, qword ptr [r12 + 0x120]
    r11 = v8907;

    // 0x180df4a29: mov rax, qword ptr [r12 + 0x170]
    rax = v8938;

    // 0x180df4a62: mov r13, qword ptr [r9 + rax]
    r13 = v10095;

    // 0x180df4a66: mov r9, rax
    r9 = v10552;

    // 0x180df4a73: mov rdi, r13
    rdi = v10613;

    // 0x180df4a76: xor rdi, rsi
    rdi = t403;

    // 0x180df4a79: imul rdi, rsi
    rdi = t404;

    // 0x180df4a7d: mov rcx, rdi
    rcx = v10628;

    // 0x180df4a80: shr rcx, 0x3c
    rcx = t405;

    // 0x180df4a84: mov rax, rdi
    rax = v10628;

    // 0x180df4a87: shr rax, 0x20
    rax = t406;

    // 0x180df4a8b: shr rax, cl
    rax = t407;

    // 0x180df4a98: mov r10, r13
    r10 = v10613;

    // 0x180df4a9b: xor r10, r8
    r10 = t408;

    // 0x180df4a9e: imul r10, r8
    r10 = t409;

    // 0x180df4aa2: mov rcx, r10
    rcx = v10668;

    // 0x180df4aa5: shr rcx, 0x3c
    rcx = t410;

    // 0x180df4aa9: mov rdx, r10
    rdx = v10668;

    // 0x180df4aac: shr rdx, 0x20
    rdx = t411;

    // 0x180df4ab0: shr rdx, cl
    rdx = t412;

    // 0x180df4ab3: xor rax, rdi
    rax = t413;

    // 0x180df4ab6: imul rax, rsi
    rax = t414;

    // 0x180df4aba: xor rdx, r10
    rdx = t415;

    // 0x180df4abd: imul rdx, r8
    rdx = t416;

    // 0x180df4ac1: xor rax, rdx
    rax = t417;

    // 0x180df4ace: xor rsi, rax
    rsi = t418;

    // 0x180df4adb: mov rdi, r13
    rdi = v10613;

    // 0x180df4ade: xor rdi, rax
    rdi = t419;

    // 0x180df4ae1: imul rdi, rax
    rdi = t420;

    // 0x180df4ae5: mov rcx, rdi
    rcx = v10746;

    // 0x180df4ae8: shr rcx, 0x3c
    rcx = t421;

    // 0x180df4aec: mov r8, rdi
    r8 = v10746;

    // 0x180df4aef: shr r8, 0x20
    r8 = t422;

    // 0x180df4af3: shr r8, cl
    r8 = t423;

    // 0x180df4af6: xor r8, rdi
    r8 = t424;

    // 0x180df4af9: imul r8, rax
    r8 = t425;

    // 0x180df4afd: xor r8, rdx
    r8 = t426;

    // 0x180df4b0a: xor rax, r8
    rax = t427;

    // 0x180df4b0d: mov r8, qword ptr [rbp - 8]
    r8 = v10015;

    // 0x180df4b11: and r8d, ebx
    r8 = t428;

    // 0x180df4b1e: sub rdi, r15
    rdi = v10812;

    // 0x180df4b21: imul rdi, r8
    rdi = t429;

    // 0x180df4b25: or rax, rsi
    rax = t430;

    // 0x180df4b28: sete al
    rax = t431;

    // 0x180df4b35: mov r10, r13
    r10 = v10613;

    // 0x180df4b38: xor r10, rsi
    r10 = t432;

    // 0x180df4b3b: imul r10, rsi
    r10 = t433;

    // 0x180df4b3f: mov rcx, r10
    rcx = v10846;

    // 0x180df4b42: shr rcx, 0x3c
    rcx = t434;

    // 0x180df4b46: mov r14, r10
    r14 = v10846;

    // 0x180df4b49: shr r14, 0x20
    r14 = t435;

    // 0x180df4b4d: shr r14, cl
    r14 = t436;

    // 0x180df4b50: xor r14, r10
    r14 = t437;

    // 0x180df4b53: imul r14, rsi
    r14 = t438;

    // 0x180df4b57: and bl, al
    rbx = t439;

    // 0x180df4b59: xor r14, rdx
    r14 = t440;

    // 0x180df4b6b: mov rax, qword ptr [rbp - 0x10]
    rax = v10429;

    // 0x180df4b6f: mov r9, qword ptr [rax + r9]
    r9 = v10095;

    // 0x180df4b73: sete sil
    rsi = t441;

    // 0x180df4b81: mov r14, r13
    r14 = v10613;

    // 0x180df4b84: xor r14, r10
    r14 = t442;

    // 0x180df4b87: imul r14, r10
    r14 = t443;

    // 0x180df4b8b: mov rcx, r14
    rcx = v10934;

    // 0x180df4b8e: shr rcx, 0x3c
    rcx = t444;

    // 0x180df4b92: mov rax, r14
    rax = v10934;

    // 0x180df4b95: shr rax, 0x20
    rax = t445;

    // 0x180df4b99: shr rax, cl
    rax = t446;

    // 0x180df4b9c: movzx ecx, bl
    rcx = t447;

    // 0x180df4b9f: and esi, ecx
    rsi = t448;

    // 0x180df4ba1: xor rax, r14
    rax = t449;

    // 0x180df4ba4: imul rax, r10
    rax = t450;

    // 0x180df4ba8: xor rax, rdx
    rax = t451;

    // 0x180df4bb5: add rcx, rax
    rcx = t452;

    // 0x180df4bb8: sub rax, r15
    rax = v10986;

    // 0x180df4bbb: sub rax, rdi
    rax = t453;

    // 0x180df4bc8: add rdx, rax
    rdx = t454;

    // 0x180df4bcb: mov r10, qword ptr [rbp - 0x18]
    r10 = v10498;

    // 0x180df4bcf: add r15, r10
    r15 = v11029;

    // 0x180df4bd2: add r15, rdi
    r15 = t455;

    // 0x180df4bdf: add rax, r15
    rax = t456;

    // 0x180df4be2: imul rdx, rsi
    rdx = t457;

    // 0x180df4be6: add rax, rdx
    rax = t458;

    // 0x180df4be9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10511;

    // 0x180df4bed: sub r13, rdx
    r13 = t459;

    // 0x180df4bf0: or r8, rsi
    r8 = t460;

    // 0x180df4bf3: imul r13, r8
    r13 = t461;

    // 0x180df4bf7: add r13, rdx
    r13 = t462;

    // 0x180df4c03: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10013;

    // 0x180df4c07: sub r11, rdx
    r11 = v10537;

    // 0x180df4c0a: imul r11, r8
    r11 = t463;

    // 0x180df4c0e: add r11, rdx
    r11 = v11130;

    // 0x180df4c23: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10539;

    // 0x180df4c27: imul rdx, rdi
    rdx = t464;

    // 0x180df4c2b: imul rdx, r8
    rdx = t465;

    // 0x180df4c2f: add rdx, rdi
    rdx = t466;

    // 0x180df4c4c: xor rdx, qword ptr [rbp - 8]
    rdx = t467;

    // 0x180df4c5a: add rdi, rdx
    rdi = t468;

    // 0x180df4c65: imul rcx, rsi
    rcx = t469;

    // 0x180df4c69: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10524;

    // 0x180df4c6d: mov rdi, r10
    rdi = v11029;

    // 0x180df4c70: add rdi, rsi
    rdi = t470;

    // 0x180df4c7d: add rdx, rdi
    rdx = t471;

    // 0x180df4c80: add rdx, rcx
    rdx = t472;

    // 0x180df4c95: imul rcx, r8
    rcx = t473;

    // 0x180df4c99: add rax, rsi
    rax = t474;

    // 0x180df4ca6: add rdx, rcx
    rdx = t475;

    // 0x180df4ca9: add rdx, rax
    rdx = t476;

    // 0x180df4cb0: pop rbp
    rbp = v9083;

    // 0x180407f73: mov rsp, r12
    rsp = v9906;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11090;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6665;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5914;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6495;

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
    r9 = v6755;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11134;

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
    rax = v11165;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t372;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180407f83: ret
    rsp = 0x7fff001ff0a0;

    // 0x1803fb485: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x1803fb48a;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t477;
    *(uint8_t*)0x7fff001fee4e = t478;
    *(uint8_t*)0x7fff001fee4d = t479;
    *(uint8_t*)0x7fff001fee4c = t480;
    *(uint8_t*)0x7fff001fee4b = t481;
    *(uint8_t*)0x7fff001fee4a = t482;
    *(uint8_t*)0x7fff001fee49 = t483;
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
    *(uint8_t*)0x7fff001fee7f = t484;
    *(uint8_t*)0x7fff001fee7e = t485;
    *(uint8_t*)0x7fff001fee7d = t486;
    *(uint8_t*)0x7fff001fee7c = t487;
    *(uint8_t*)0x7fff001fee7b = t488;
    *(uint8_t*)0x7fff001fee7a = t489;
    *(uint8_t*)0x7fff001fee79 = t490;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t491;
    *(uint8_t*)0x7fff001fee26 = t492;
    *(uint8_t*)0x7fff001fee25 = t493;
    *(uint8_t*)0x7fff001fee24 = t494;
    *(uint8_t*)0x7fff001fee23 = t495;
    *(uint8_t*)0x7fff001fee22 = t496;
    *(uint8_t*)0x7fff001fee21 = t497;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t498;
    *(uint8_t*)0x7fff001feebe = t499;
    *(uint8_t*)0x7fff001feebd = t500;
    *(uint8_t*)0x7fff001feebc = t501;
    *(uint8_t*)0x7fff001feebb = t502;
    *(uint8_t*)0x7fff001feeba = t503;
    *(uint8_t*)0x7fff001feeb9 = t504;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t505;
    *(uint8_t*)0x7fff001feec6 = t506;
    *(uint8_t*)0x7fff001feec5 = t507;
    *(uint8_t*)0x7fff001feec4 = t508;
    *(uint8_t*)0x7fff001feec3 = t509;
    *(uint8_t*)0x7fff001feec2 = t510;
    *(uint8_t*)0x7fff001feec1 = t511;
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
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t512;
    *(uint8_t*)0x7fff001feee6 = t513;
    *(uint8_t*)0x7fff001feee5 = t514;
    *(uint8_t*)0x7fff001feee4 = t515;
    *(uint8_t*)0x7fff001feee3 = t516;
    *(uint8_t*)0x7fff001feee2 = t517;
    *(uint8_t*)0x7fff001feee1 = t518;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t519;
    *(uint8_t*)0x7fff001feefe = t520;
    *(uint8_t*)0x7fff001feefd = t521;
    *(uint8_t*)0x7fff001feefc = t522;
    *(uint8_t*)0x7fff001feefb = t523;
    *(uint8_t*)0x7fff001feefa = t524;
    *(uint8_t*)0x7fff001feef9 = t525;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t526;
    *(uint8_t*)0x7fff001fef0e = t527;
    *(uint8_t*)0x7fff001fef0d = t528;
    *(uint8_t*)0x7fff001fef0c = t529;
    *(uint8_t*)0x7fff001fef0b = t530;
    *(uint8_t*)0x7fff001fef0a = t531;
    *(uint8_t*)0x7fff001fef09 = t532;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t533;
    *(uint8_t*)0x7fff001fef36 = t534;
    *(uint8_t*)0x7fff001fef35 = t535;
    *(uint8_t*)0x7fff001fef34 = t536;
    *(uint8_t*)0x7fff001fef33 = t537;
    *(uint8_t*)0x7fff001fef32 = t538;
    *(uint8_t*)0x7fff001fef31 = t539;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t540;
    *(uint8_t*)0x7fff001fef66 = t541;
    *(uint8_t*)0x7fff001fef65 = t542;
    *(uint8_t*)0x7fff001fef64 = t543;
    *(uint8_t*)0x7fff001fef63 = t544;
    *(uint8_t*)0x7fff001fef62 = t545;
    *(uint8_t*)0x7fff001fef61 = t546;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t547;
    *(uint8_t*)0x7fff001fef7e = t548;
    *(uint8_t*)0x7fff001fef7d = t549;
    *(uint8_t*)0x7fff001fef7c = t550;
    *(uint8_t*)0x7fff001fef7b = t551;
    *(uint8_t*)0x7fff001fef7a = t552;
    *(uint8_t*)0x7fff001fef79 = t553;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t554;
    *(uint8_t*)0x7fff001fefbe = t555;
    *(uint8_t*)0x7fff001fefbd = t556;
    *(uint8_t*)0x7fff001fefbc = t557;
    *(uint8_t*)0x7fff001fefbb = t558;
    *(uint8_t*)0x7fff001fefba = t559;
    *(uint8_t*)0x7fff001fefb9 = t560;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803fb494: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18161a6ed: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18161a6fe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807f0162: push rbp
    *(uint8_t*)0x7fff001fee37 = t554;
    *(uint8_t*)0x7fff001fee36 = t555;
    *(uint8_t*)0x7fff001fee35 = t556;
    *(uint8_t*)0x7fff001fee34 = t557;
    *(uint8_t*)0x7fff001fee33 = t558;
    *(uint8_t*)0x7fff001fee32 = t559;
    *(uint8_t*)0x7fff001fee31 = t560;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807f0171: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x63;
    *(uint8_t*)0x7fff001fed7e = 0x56;
    *(uint8_t*)0x7fff001fed7d = 0xc5;
    *(uint8_t*)0x7fff001fed7c = 0x8d;
    *(uint8_t*)0x7fff001fed7b = 0x26;
    *(uint8_t*)0x7fff001fed7a = 0x56;
    *(uint8_t*)0x7fff001fed79 = 0x38;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1807f017d: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t561;
    *(uint8_t*)0x7fff001fee1e = t562;
    *(uint8_t*)0x7fff001fee1d = t563;
    *(uint8_t*)0x7fff001fee1c = t564;
    *(uint8_t*)0x7fff001fee1b = t565;
    *(uint8_t*)0x7fff001fee1a = t566;
    *(uint8_t*)0x7fff001fee19 = t567;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1807f0186: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t568;
    *(uint8_t*)0x7fff001fee26 = t569;
    *(uint8_t*)0x7fff001fee25 = t570;
    *(uint8_t*)0x7fff001fee24 = t571;
    *(uint8_t*)0x7fff001fee23 = t572;
    *(uint8_t*)0x7fff001fee22 = t573;
    *(uint8_t*)0x7fff001fee21 = t574;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x1807f01b3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x30c29aa1f0cb3629;

    // 0x1807f01b9: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2861;

    // 0x1807f01c9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x30c29aa1f0cb362a;

    // 0x1807f01f7: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v2927;

    // 0x1807f020d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t575;
    *(uint8_t*)0x7fff001fed86 = t576;
    *(uint8_t*)0x7fff001fed85 = t577;
    *(uint8_t*)0x7fff001fed84 = t578;
    *(uint8_t*)0x7fff001fed83 = t579;
    *(uint8_t*)0x7fff001fed82 = t580;
    *(uint8_t*)0x7fff001fed81 = t581;
    *(uint64_t*)0x7fff001fed80 = v2960;

    // 0x1807f0214: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1807f0233: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t582;
    *(uint8_t*)0x7fff001fed46 = t583;
    *(uint8_t*)0x7fff001fed45 = t584;
    *(uint8_t*)0x7fff001fed44 = t585;
    *(uint8_t*)0x7fff001fed43 = t586;
    *(uint8_t*)0x7fff001fed42 = t587;
    *(uint8_t*)0x7fff001fed41 = t588;
    *(uint64_t*)0x7fff001fed40 = v2988;

    // 0x1807f0242: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t589;
    *(uint8_t*)0x7fff001fed3e = t590;
    *(uint8_t*)0x7fff001fed3d = t591;
    *(uint8_t*)0x7fff001fed3c = t592;
    *(uint8_t*)0x7fff001fed3b = t593;
    *(uint8_t*)0x7fff001fed3a = t594;
    *(uint8_t*)0x7fff001fed39 = t595;
    *(uint64_t*)0x7fff001fed38 = v3001;

    // 0x1807f0251: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3014;

    // 0x1807f025d: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3027;

    // 0x1807f026c: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3040;

    // 0x1807f027d: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecf7 = t589;
    *(uint8_t*)0x7fff001fecf6 = t590;
    *(uint8_t*)0x7fff001fecf5 = t591;
    *(uint8_t*)0x7fff001fecf4 = t592;
    *(uint8_t*)0x7fff001fecf3 = t593;
    *(uint8_t*)0x7fff001fecf2 = t594;
    *(uint8_t*)0x7fff001fecf1 = t595;
    *(uint64_t*)0x7fff001fecf0 = v3001;

    // 0x1807f02b5: mov qword ptr [rdi + rsi], r11
    *(uint8_t*)0x7fff001fecf7 = t561;
    *(uint8_t*)0x7fff001fecf6 = t562;
    *(uint8_t*)0x7fff001fecf5 = t563;
    *(uint8_t*)0x7fff001fecf4 = t564;
    *(uint8_t*)0x7fff001fecf3 = t565;
    *(uint8_t*)0x7fff001fecf2 = t566;
    *(uint8_t*)0x7fff001fecf1 = t567;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x1807f02e9: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x21;
    *(uint8_t*)0x7fff001fed4e = 0xe6;
    *(uint8_t*)0x7fff001fed4d = 0x75;
    *(uint8_t*)0x7fff001fed4c = 0x21;
    *(uint8_t*)0x7fff001fed4b = 0x56;
    *(uint8_t*)0x7fff001fed4a = 0x52;
    *(uint8_t*)0x7fff001fed49 = 0xf6;
    *(uint64_t*)0x7fff001fed48 = v3166;

    // 0x1807f030e: mov qword ptr [rsi + r8], rdi
    *(uint64_t*)0x7fff001fecf0 = v3139;

    // 0x1807f0315: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x2d;
    *(uint8_t*)0x7fff001fed2e = 0xc9;
    *(uint8_t*)0x7fff001fed2d = 0x30;
    *(uint8_t*)0x7fff001fed2c = 0xf8;
    *(uint8_t*)0x7fff001fed2b = 0x8e;
    *(uint8_t*)0x7fff001fed2a = 0xa5;
    *(uint8_t*)0x7fff001fed29 = 0x78;
    *(uint64_t*)0x7fff001fed28 = v3201;

    // 0x1807f0350: mov qword ptr [rax + rdi], r11
    *(uint64_t*)0x7fff001fecf0 = v3220;

    // 0x1807f038b: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x72;
    *(uint8_t*)0x7fff001fed36 = 0x7;
    *(uint8_t*)0x7fff001fed35 = 0x9e;
    *(uint8_t*)0x7fff001fed34 = 0x29;
    *(uint8_t*)0x7fff001fed33 = 0xb2;
    *(uint8_t*)0x7fff001fed32 = 0x27;
    *(uint8_t*)0x7fff001fed31 = 0x94;
    *(uint64_t*)0x7fff001fed30 = v3346;

    // 0x1807f03a1: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xca;
    *(uint8_t*)0x7fff001fed26 = 0x8;
    *(uint8_t*)0x7fff001fed25 = 0x6f;
    *(uint8_t*)0x7fff001fed24 = 0x6;
    *(uint8_t*)0x7fff001fed23 = 0x8e;
    *(uint8_t*)0x7fff001fed22 = 0x6d;
    *(uint8_t*)0x7fff001fed21 = 0xa5;
    *(uint64_t*)0x7fff001fed20 = v3373;

    // 0x1807f03ac: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v3392;

    // 0x1807f044e: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x1807f0482: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3641;

    // 0x1807f0513: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x1807f052f: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x7181fb4c;

    // 0x1807f0535: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t596;
    *(uint8_t*)0x7fff001fed56 = t597;
    *(uint8_t*)0x7fff001fed55 = t598;
    *(uint8_t*)0x7fff001fed54 = t599;
    *(uint8_t*)0x7fff001fed53 = t600;
    *(uint8_t*)0x7fff001fed52 = t601;
    *(uint8_t*)0x7fff001fed51 = t602;
    *(uint64_t*)0x7fff001fed50 = v3867;

    // 0x1807f0558: cmp rbx, rcx
    *(bytes<0>*)<sym> = t603;

    // 0x1807f055e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3919;

    // 0x1807f0572: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t604;
    *(uint8_t*)0x7fff001fedae = t605;
    *(uint8_t*)0x7fff001fedad = t606;
    *(uint8_t*)0x7fff001fedac = t607;
    *(uint8_t*)0x7fff001fedab = t608;
    *(uint8_t*)0x7fff001fedaa = t609;
    *(uint8_t*)0x7fff001feda9 = t610;
    *(uint64_t*)0x7fff001feda8 = v3768;

    // 0x1807f05b5: cmp r15, rcx
    *(bytes<0>*)<sym> = t611;

    // 0x1807f05bc: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t612;
    *(uint8_t*)0x7fff001fee2f = t612;

    // 0x1807f05ef: mov edi, r15d
    *(bytes<0>*)<sym> = t613;

    // 0x1807f0601: cmp rbx, rcx
    *(bytes<0>*)<sym> = t614;

    // 0x1807f0607: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = t615;
    *(uint32_t*)0x7fff001fedb0 = t616;

    // 0x1807f0670: movzx ecx, dil
    *(bytes<0>*)<sym> = t617;
    *(bytes<0>*)<sym> = t618;

    // 0x1807f0674: and ecx, eax
    *(bytes<0>*)<sym> = t619;

    // 0x1807f0676: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t620;
    *(uint8_t*)0x7fff001fedde = t621;
    *(uint8_t*)0x7fff001feddd = t622;
    *(uint8_t*)0x7fff001feddc = t623;
    *(uint8_t*)0x7fff001feddb = t624;
    *(uint8_t*)0x7fff001fedda = t625;
    *(uint8_t*)0x7fff001fedd9 = t626;
    *(uint64_t*)0x7fff001fedd8 = v4248;

    // 0x1807f067e: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3631;

    // 0x1807f069b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4300;

    // 0x1807f06b5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t627;

    // 0x1807f06bb: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = t628;
    *(uint32_t*)0x7fff001fedb8 = t629;

    // 0x1807f06f9: cmp rbx, rcx
    *(bytes<0>*)<sym> = t630;

    // 0x1807f0700: mov r14d, edi
    *(bytes<0>*)<sym> = t631;

    // 0x1807f0703: mov dword ptr [rbp - 0x7c], edi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t632;
    *(uint32_t*)0x7fff001fedb4 = t631;

    // 0x1807f0732: mov r11d, eax
    *(bytes<0>*)<sym> = t629;

    // 0x1807f074a: cmp rbx, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x1807f0750: mov r15d, eax
    *(bytes<0>*)<sym> = t634;

    // 0x1807f0753: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t635;
    *(uint32_t*)0x7fff001fedbc = t634;

    // 0x1807f0782: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t636;
    *(uint8_t*)0x7fff001fed66 = t637;
    *(uint8_t*)0x7fff001fed65 = t638;
    *(uint8_t*)0x7fff001fed64 = t639;
    *(uint8_t*)0x7fff001fed63 = t640;
    *(uint8_t*)0x7fff001fed62 = t641;
    *(uint8_t*)0x7fff001fed61 = t642;
    *(uint64_t*)0x7fff001fed60 = v4590;

    // 0x1807f07fb: movzx eax, r11b
    *(bytes<0>*)<sym> = t643;
    *(bytes<0>*)<sym> = t644;

    // 0x1807f07ff: and eax, r15d
    *(bytes<0>*)<sym> = t645;

    // 0x1807f0802: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t646;
    *(uint8_t*)0x7fff001fedf6 = t647;
    *(uint8_t*)0x7fff001fedf5 = t648;
    *(uint8_t*)0x7fff001fedf4 = t649;
    *(uint8_t*)0x7fff001fedf3 = t650;
    *(uint8_t*)0x7fff001fedf2 = t651;
    *(uint8_t*)0x7fff001fedf1 = t652;
    *(uint64_t*)0x7fff001fedf0 = v4745;

    // 0x1807f0819: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f081f: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1807f085d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f0867: mov dword ptr [rbp - 0x6c], edi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x1807f089c: movdqu xmmword ptr [rcx + r12], xmm0
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint8_t*)0x7fff001fecf8 = 0xff;
    *(uint8_t*)0x7fff001fecf7 = 0xca;
    *(uint8_t*)0x7fff001fecf6 = 0x8;
    *(uint8_t*)0x7fff001fecf5 = 0x6f;
    *(uint8_t*)0x7fff001fecf4 = 0x6;
    *(uint128_t*)0x7fff001fecf0 = 0xffffffffffffffffca086f068e6da51c;

    // 0x1807f08c3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f08cc: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x1;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x1807f08fe: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xb5;
    *(uint8_t*)0x7fff001fed6e = 0x4a;
    *(uint8_t*)0x7fff001fed6d = 0x3d;
    *(uint8_t*)0x7fff001fed6c = 0xce;
    *(uint8_t*)0x7fff001fed6b = 0xce;
    *(uint8_t*)0x7fff001fed6a = 0xe3;
    *(uint8_t*)0x7fff001fed69 = 0x9d;
    *(uint64_t*)0x7fff001fed68 = v5062;

    // 0x1807f0921: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5110;

    // 0x1807f0939: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc63f7dd567b6db98;

    // 0x1807f0a2b: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1807f0a34: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5432;

    // 0x1807f0a91: mov dword ptr [rcx + r11], r14d
    *(uint8_t*)0x7fff001fecf3 = 0x71;
    *(uint8_t*)0x7fff001fecf2 = 0x81;
    *(uint8_t*)0x7fff001fecf1 = 0xfb;
    *(uint32_t*)0x7fff001fecf0 = 0x7181fb4c;

    // 0x1807f0a9f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t653;
    *(uint8_t*)0x7fff001fedfe = t654;
    *(uint8_t*)0x7fff001fedfd = t655;
    *(uint8_t*)0x7fff001fedfc = t656;
    *(uint8_t*)0x7fff001fedfb = t657;
    *(uint8_t*)0x7fff001fedfa = t658;
    *(uint8_t*)0x7fff001fedf9 = t659;
    *(uint64_t*)0x7fff001fedf8 = v5541;

    // 0x1807f0aca: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5609;

    // 0x1807f0ad1: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t660;
    *(uint8_t*)0x7fff001fed76 = t661;
    *(uint8_t*)0x7fff001fed75 = t662;
    *(uint8_t*)0x7fff001fed74 = t663;
    *(uint8_t*)0x7fff001fed73 = t664;
    *(uint8_t*)0x7fff001fed72 = t665;
    *(uint8_t*)0x7fff001fed71 = t666;
    *(uint64_t*)0x7fff001fed70 = v5631;

    // 0x1807f0b44: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5737;

    // 0x1807f0b56: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t667;
    *(uint8_t*)0x7fff001fedd6 = t668;
    *(uint8_t*)0x7fff001fedd5 = t669;
    *(uint8_t*)0x7fff001fedd4 = t670;
    *(uint8_t*)0x7fff001fedd3 = t671;
    *(uint8_t*)0x7fff001fedd2 = t672;
    *(uint8_t*)0x7fff001fedd1 = t673;
    *(uint64_t*)0x7fff001fedd0 = v5777;

    // 0x1807f0b5d: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t674;
    *(uint8_t*)0x7fff001fee06 = t675;
    *(uint8_t*)0x7fff001fee05 = t676;
    *(uint8_t*)0x7fff001fee04 = t677;
    *(uint8_t*)0x7fff001fee03 = t678;
    *(uint8_t*)0x7fff001fee02 = t679;
    *(uint8_t*)0x7fff001fee01 = t680;
    *(uint64_t*)0x7fff001fee00 = v5801;

    // 0x1807f0bb0: mov ecx, edx
    *(bytes<0>*)<sym> = t681;

    // 0x1807f0bb2: and ecx, eax
    *(bytes<0>*)<sym> = t682;

    // 0x1807f0bb4: add ecx, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x1807f0bb6: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t684;

    // 0x1807f0bbf: and esi, r8d
    *(bytes<0>*)<sym> = t685;

    // 0x1807f0bc2: neg ecx
    *(bytes<0>*)<sym> = t686;

    // 0x1807f0bc4: lea r9d, [rdx + rcx]
    *(bytes<0>*)<sym> = t687;

    // 0x1807f0bc8: add r9d, 0x2889a5a
    *(bytes<0>*)<sym> = t688;

    // 0x1807f0bcf: and r9d, r8d
    *(bytes<0>*)<sym> = t689;

    // 0x1807f0be0: and ebx, 0x13567d6
    *(bytes<0>*)<sym> = t690;

    // 0x1807f0be8: cmp esi, eax
    *(bytes<0>*)<sym> = t691;

    // 0x1807f0bef: cmp r9d, esi
    *(bytes<0>*)<sym> = t692;

    // 0x1807f0bf6: add r15d, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x1807f0bfe: add eax, r15d
    *(bytes<0>*)<sym> = t694;

    // 0x1807f0c03: and esi, r8d
    *(bytes<0>*)<sym> = t695;

    // 0x1807f0c06: sub eax, ebx
    *(bytes<0>*)<sym> = t696;

    // 0x1807f0c08: sub eax, edi
    *(bytes<0>*)<sym> = t697;

    // 0x1807f0c0a: and r8d, eax
    *(bytes<0>*)<sym> = t698;

    // 0x1807f0c1f: and edx, 0x223
    *(bytes<0>*)<sym> = t699;

    // 0x1807f0c27: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t700;

    // 0x1807f0c31: and eax, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x1807f0c3b: cmp esi, r15d
    *(bytes<0>*)<sym> = t702;

    // 0x1807f0c41: or ecx, eax
    *(bytes<0>*)<sym> = t703;

    // 0x1807f0c45: or ebx, edi
    *(bytes<0>*)<sym> = t704;

    // 0x1807f0c4a: and eax, edi
    *(bytes<0>*)<sym> = t705;

    // 0x1807f0c4e: cmp r8d, esi
    *(bytes<0>*)<sym> = t706;

    // 0x1807f0c55: or edi, eax
    *(bytes<0>*)<sym> = t707;

    // 0x1807f0c57: add edi, edx
    *(bytes<0>*)<sym> = t708;

    // 0x1807f0c59: add ecx, r12d
    *(bytes<0>*)<sym> = t709;

    // 0x1807f0c5c: sub ecx, edi
    *(bytes<0>*)<sym> = t710;

    // 0x1807f0c6b: add ecx, 0x311
    *(bytes<0>*)<sym> = t711;

    // 0x1807f0cb1: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807f0cb8: cmp rax, rsi
    *(bytes<0>*)<sym> = v6357;

    // 0x1807f0d3a: and edi, 0xb8ce54
    *(bytes<0>*)<sym> = t712;

    // 0x1807f0d45: cmp rcx, rsi
    *(bytes<0>*)<sym> = t713;

    // 0x1807f0d4c: or edi, r8d
    *(bytes<0>*)<sym> = t714;

    // 0x1807f0d4f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t715;

    // 0x1807f0d6b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t716;
    *(uint8_t*)0x7fff001fee1e = t717;
    *(uint8_t*)0x7fff001fee1d = t718;
    *(uint8_t*)0x7fff001fee1c = t719;
    *(uint8_t*)0x7fff001fee1b = t720;
    *(uint8_t*)0x7fff001fee1a = t721;
    *(uint8_t*)0x7fff001fee19 = t722;
    *(uint64_t*)0x7fff001fee18 = v6628;

    // 0x1807f0d76: mov qword ptr [rdx], r8
    *(uint8_t*)0x7fff001fee47 = t716;
    *(uint8_t*)0x7fff001fee46 = t717;
    *(uint8_t*)0x7fff001fee45 = t718;
    *(uint8_t*)0x7fff001fee44 = t719;
    *(uint8_t*)0x7fff001fee43 = t720;
    *(uint8_t*)0x7fff001fee42 = t721;
    *(uint8_t*)0x7fff001fee41 = t722;
    *(uint64_t*)0x7fff001fee40 = v6628;

    // 0x1807f0d79: mov qword ptr [rdx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t723;
    *(uint8_t*)0x7fff001fee4e = t724;
    *(uint8_t*)0x7fff001fee4d = t725;
    *(uint8_t*)0x7fff001fee4c = t726;
    *(uint8_t*)0x7fff001fee4b = t727;
    *(uint8_t*)0x7fff001fee4a = t728;
    *(uint8_t*)0x7fff001fee49 = t729;
    *(uint64_t*)0x7fff001fee48 = v5892;

    // 0x1807f0d81: mov qword ptr [rdx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t730;
    *(uint8_t*)0x7fff001fee7e = t731;
    *(uint8_t*)0x7fff001fee7d = t732;
    *(uint8_t*)0x7fff001fee7c = t733;
    *(uint8_t*)0x7fff001fee7b = t734;
    *(uint8_t*)0x7fff001fee7a = t735;
    *(uint8_t*)0x7fff001fee79 = t736;
    *(uint64_t*)0x7fff001fee78 = v6665;

    // 0x1807f0d85: mov qword ptr [rdx + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t737;
    *(uint8_t*)0x7fff001feebe = t738;
    *(uint8_t*)0x7fff001feebd = t739;
    *(uint8_t*)0x7fff001feebc = t740;
    *(uint8_t*)0x7fff001feebb = t741;
    *(uint8_t*)0x7fff001feeba = t742;
    *(uint8_t*)0x7fff001feeb9 = t743;
    *(uint64_t*)0x7fff001feeb8 = v5914;

    // 0x1807f0d89: adc eax, 0
    *(bytes<0>*)<sym> = t744;

    // 0x1807f0d8c: mov qword ptr [rdx + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t745;
    *(uint8_t*)0x7fff001feec6 = t746;
    *(uint8_t*)0x7fff001feec5 = t747;
    *(uint8_t*)0x7fff001feec4 = t748;
    *(uint8_t*)0x7fff001feec3 = t749;
    *(uint8_t*)0x7fff001feec2 = t750;
    *(uint8_t*)0x7fff001feec1 = t751;
    *(uint64_t*)0x7fff001feec0 = v6495;

    // 0x1807f0d93: sub eax, edi
    *(bytes<0>*)<sym> = t752;

    // 0x1807f0d95: add eax, 0xffdc672a
    *(bytes<0>*)<sym> = t753;

    // 0x1807f0db3: mov qword ptr [rdx + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t754;
    *(uint8_t*)0x7fff001fef0e = t755;
    *(uint8_t*)0x7fff001fef0d = t756;
    *(uint8_t*)0x7fff001fef0c = t757;
    *(uint8_t*)0x7fff001fef0b = t758;
    *(uint8_t*)0x7fff001fef0a = t759;
    *(uint8_t*)0x7fff001fef09 = t760;
    *(uint64_t*)0x7fff001fef08 = v6755;

    // 0x1807f0dd2: mov qword ptr [rdx + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t761;
    *(uint8_t*)0x7fff001fef66 = t762;
    *(uint8_t*)0x7fff001fef65 = t763;
    *(uint8_t*)0x7fff001fef64 = t764;
    *(uint8_t*)0x7fff001fef63 = t765;
    *(uint8_t*)0x7fff001fef62 = t766;
    *(uint8_t*)0x7fff001fef61 = t767;
    *(uint64_t*)0x7fff001fef60 = v6790;

    // 0x1807f0efc: mov eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t616;

    // 0x1807f0f02: movzx eax, al
    *(bytes<0>*)<sym> = t768;
    *(bytes<0>*)<sym> = t769;

    // 0x1807f0f0c: and edx, eax
    *(bytes<0>*)<sym> = t770;

    // 0x1807f0f21: or edx, ebx
    *(bytes<0>*)<sym> = t771;

    // 0x1807f0f36: mov ebx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t629;

    // 0x1807f0f39: and ebx, eax
    *(bytes<0>*)<sym> = t772;

    // 0x1807f0f3b: mov eax, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t631;

    // 0x1807f0f3e: and eax, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t773;

    // 0x1807f0f41: and eax, ebx
    *(bytes<0>*)<sym> = t774;

    // 0x1807f0f43: or eax, r10d
    *(bytes<0>*)<sym> = t775;

    // 0x1807f0f52: or eax, ebx
    *(bytes<0>*)<sym> = t776;

    // 0x1807f0f73: mov qword ptr [rbx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t777;
    *(uint8_t*)0x7fff001fefb6 = t778;
    *(uint8_t*)0x7fff001fefb5 = t779;
    *(uint8_t*)0x7fff001fefb4 = t780;
    *(uint8_t*)0x7fff001fefb3 = t781;
    *(uint8_t*)0x7fff001fefb2 = t782;
    *(uint8_t*)0x7fff001fefb1 = t783;
    *(uint64_t*)0x7fff001fefb0 = v7099;

    // 0x1807f0f7a: mov qword ptr [rbx + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t784;
    *(uint8_t*)0x7fff001fefc6 = t785;
    *(uint8_t*)0x7fff001fefc5 = t786;
    *(uint8_t*)0x7fff001fefc4 = t787;
    *(uint8_t*)0x7fff001fefc3 = t788;
    *(uint8_t*)0x7fff001fefc2 = t789;
    *(uint8_t*)0x7fff001fefc1 = t790;
    *(uint64_t*)0x7fff001fefc0 = v7302;

    // 0x1807f0f81: mov qword ptr [rbx + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t791;
    *(uint8_t*)0x7fff001fefce = t792;
    *(uint8_t*)0x7fff001fefcd = t793;
    *(uint8_t*)0x7fff001fefcc = t794;
    *(uint8_t*)0x7fff001fefcb = t795;
    *(uint8_t*)0x7fff001fefca = t796;
    *(uint8_t*)0x7fff001fefc9 = t797;
    *(uint64_t*)0x7fff001fefc8 = v7310;

    // 0x1807f1002: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t798;
    *(uint8_t*)0x7fff001fefde = t799;
    *(uint8_t*)0x7fff001fefdd = t800;
    *(uint8_t*)0x7fff001fefdc = t801;
    *(uint8_t*)0x7fff001fefdb = t802;
    *(uint8_t*)0x7fff001fefda = t803;
    *(uint8_t*)0x7fff001fefd9 = t804;
    *(uint64_t*)0x7fff001fefd8 = v7476;

    // 0x1807f106e: mov qword ptr [rbx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7595;

    // 0x180df483a: push rbp
    *(uint8_t*)0x7fff001fee37 = t805;
    *(uint8_t*)0x7fff001fee36 = t806;
    *(uint8_t*)0x7fff001fee35 = t807;
    *(uint8_t*)0x7fff001fee34 = t808;
    *(uint8_t*)0x7fff001fee33 = t809;
    *(uint8_t*)0x7fff001fee32 = t810;
    *(uint8_t*)0x7fff001fee31 = t811;
    *(uint64_t*)0x7fff001fee30 = v7760;

    // 0x180df4866: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2de4005e62652cca;

    // 0x180df4879: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0xad;
    *(uint8_t*)0x7fff001fee2e = 0xa3;
    *(uint8_t*)0x7fff001fee2d = 0xa9;
    *(uint8_t*)0x7fff001fee2c = 0xf2;
    *(uint8_t*)0x7fff001fee2b = 0x96;
    *(uint8_t*)0x7fff001fee2a = 0xbc;
    *(uint8_t*)0x7fff001fee29 = 0x54;
    *(uint64_t*)0x7fff001fee28 = v7791;

    // 0x180df498c: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t812;
    *(uint8_t*)0x7fff001fee06 = t813;
    *(uint8_t*)0x7fff001fee05 = t814;
    *(uint8_t*)0x7fff001fee04 = t815;
    *(uint8_t*)0x7fff001fee03 = t816;
    *(uint8_t*)0x7fff001fee02 = t817;
    *(uint8_t*)0x7fff001fee01 = t818;
    *(uint64_t*)0x7fff001fee00 = v7789;

    // 0x180df49d8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x2;
    *(uint64_t*)0x7fff001fee20 = v8205;

    // 0x180df4a0b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t819;
    *(uint8_t*)0x7fff001fee1e = t820;
    *(uint8_t*)0x7fff001fee1d = t821;
    *(uint8_t*)0x7fff001fee1c = t822;
    *(uint8_t*)0x7fff001fee1b = t823;
    *(uint8_t*)0x7fff001fee1a = t824;
    *(uint8_t*)0x7fff001fee19 = t825;
    *(uint64_t*)0x7fff001fee18 = v8274;

    // 0x180df4a14: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t826;
    *(uint8_t*)0x7fff001fee16 = t827;
    *(uint8_t*)0x7fff001fee15 = t828;
    *(uint8_t*)0x7fff001fee14 = t829;
    *(uint8_t*)0x7fff001fee13 = t830;
    *(uint8_t*)0x7fff001fee12 = t831;
    *(uint8_t*)0x7fff001fee11 = t832;
    *(uint64_t*)0x7fff001fee10 = v8287;

    // 0x180df4a1d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v8300;

    // 0x180df4a31: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t833;
    *(uint8_t*)0x7fff001fee0e = t834;
    *(uint8_t*)0x7fff001fee0d = t835;
    *(uint8_t*)0x7fff001fee0c = t836;
    *(uint8_t*)0x7fff001fee0b = t837;
    *(uint8_t*)0x7fff001fee0a = t838;
    *(uint8_t*)0x7fff001fee09 = t839;
    *(uint64_t*)0x7fff001fee08 = v8315;

    // 0x180df4a39: mov qword ptr [r15 + rax], r13
    *(uint64_t*)0x7fff001ff080 = v7871;

    // 0x180df4a54: cmp r10, rcx
    *(bytes<0>*)<sym> = t840;

    // 0x180df4a5b: and r15d, edi
    *(bytes<0>*)<sym> = t841;

    // 0x180df4b68: cmp r14, rax
    *(bytes<0>*)<sym> = 0x90941bc992226e6a;

    // 0x180df4bfa: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t842;
    *(uint8_t*)0x7fff001fee46 = t843;
    *(uint8_t*)0x7fff001fee45 = t844;
    *(uint8_t*)0x7fff001fee44 = t845;
    *(uint8_t*)0x7fff001fee43 = t846;
    *(uint8_t*)0x7fff001fee42 = t847;
    *(uint8_t*)0x7fff001fee41 = t848;
    *(uint64_t*)0x7fff001fee40 = v8834;

    // 0x180df4bfe: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t849;
    *(uint8_t*)0x7fff001fee4e = t850;
    *(uint8_t*)0x7fff001fee4d = t851;
    *(uint8_t*)0x7fff001fee4c = t852;
    *(uint8_t*)0x7fff001fee4b = t853;
    *(uint8_t*)0x7fff001fee4a = t854;
    *(uint8_t*)0x7fff001fee49 = t855;
    *(uint64_t*)0x7fff001fee48 = v8863;

    // 0x180df4c11: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t856;
    *(uint8_t*)0x7fff001fef66 = t857;
    *(uint8_t*)0x7fff001fef65 = t858;
    *(uint8_t*)0x7fff001fef64 = t859;
    *(uint8_t*)0x7fff001fef63 = t860;
    *(uint8_t*)0x7fff001fef62 = t861;
    *(uint8_t*)0x7fff001fef61 = t862;
    *(uint64_t*)0x7fff001fef60 = v8907;

    // 0x180df4c32: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t863;
    *(uint8_t*)0x7fff001fefb6 = t864;
    *(uint8_t*)0x7fff001fefb5 = t865;
    *(uint8_t*)0x7fff001fefb4 = t866;
    *(uint8_t*)0x7fff001fefb3 = t867;
    *(uint8_t*)0x7fff001fefb2 = t868;
    *(uint8_t*)0x7fff001fefb1 = t869;
    *(uint64_t*)0x7fff001fefb0 = v8938;

    // 0x180df4c3a: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v8695;

    // 0x180df4c5d: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v8979;

    // 0x180df4c83: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t870;
    *(uint8_t*)0x7fff001fefee = t871;
    *(uint8_t*)0x7fff001fefed = t872;
    *(uint8_t*)0x7fff001fefec = t873;
    *(uint8_t*)0x7fff001fefeb = t874;
    *(uint8_t*)0x7fff001fefea = t875;
    *(uint8_t*)0x7fff001fefe9 = t876;
    *(uint64_t*)0x7fff001fefe8 = v9024;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v9087;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t877;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v7343;
    *(uint8_t*)0x7fff001ff066 = v7344;
    *(uint8_t*)0x7fff001ff065 = v7345;
    *(uint8_t*)0x7fff001ff064 = v7346;
    *(uint8_t*)0x7fff001ff063 = v7347;
    *(uint8_t*)0x7fff001ff062 = v7348;
    *(uint8_t*)0x7fff001ff061 = v7349;
    *(uint8_t*)0x7fff001ff060 = v7350;
    *(uint8_t*)0x7fff001ff05f = v7332;
    *(uint8_t*)0x7fff001ff05e = v7333;
    *(uint8_t*)0x7fff001ff05d = v7334;
    *(uint8_t*)0x7fff001ff05c = v7335;
    *(uint8_t*)0x7fff001ff05b = v7336;
    *(uint8_t*)0x7fff001ff05a = v7337;
    *(uint8_t*)0x7fff001ff059 = v7338;
    *(uint128_t*)0x7fff001ff058 = v9143;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t878;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v2633;
    *(uint8_t*)0x7fff001ff056 = v2634;
    *(uint8_t*)0x7fff001ff055 = v2635;
    *(uint8_t*)0x7fff001ff054 = v2636;
    *(uint8_t*)0x7fff001ff053 = v2637;
    *(uint8_t*)0x7fff001ff052 = v2638;
    *(uint8_t*)0x7fff001ff051 = v2639;
    *(uint8_t*)0x7fff001ff050 = v2640;
    *(uint8_t*)0x7fff001ff04f = v8947;
    *(uint8_t*)0x7fff001ff04e = v8948;
    *(uint8_t*)0x7fff001ff04d = v8949;
    *(uint8_t*)0x7fff001ff04c = v8950;
    *(uint8_t*)0x7fff001ff04b = v8951;
    *(uint8_t*)0x7fff001ff04a = v8952;
    *(uint8_t*)0x7fff001ff049 = v8953;
    *(uint128_t*)0x7fff001ff048 = v9174;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t879;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2554;
    *(uint8_t*)0x7fff001ff016 = v2555;
    *(uint8_t*)0x7fff001ff015 = v2556;
    *(uint8_t*)0x7fff001ff014 = v2557;
    *(uint8_t*)0x7fff001ff013 = v2558;
    *(uint8_t*)0x7fff001ff012 = v2559;
    *(uint8_t*)0x7fff001ff011 = v2560;
    *(uint8_t*)0x7fff001ff010 = v2561;
    *(uint8_t*)0x7fff001ff00f = v2535;
    *(uint8_t*)0x7fff001ff00e = v2536;
    *(uint8_t*)0x7fff001ff00d = v2537;
    *(uint8_t*)0x7fff001ff00c = v2538;
    *(uint8_t*)0x7fff001ff00b = v2539;
    *(uint8_t*)0x7fff001ff00a = v2540;
    *(uint8_t*)0x7fff001ff009 = v2541;
    *(uint128_t*)0x7fff001ff008 = v9295;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t880;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2543;
    *(uint8_t*)0x7fff001ff006 = v2544;
    *(uint8_t*)0x7fff001ff005 = v2545;
    *(uint8_t*)0x7fff001ff004 = v2546;
    *(uint8_t*)0x7fff001ff003 = v2547;
    *(uint8_t*)0x7fff001ff002 = v2548;
    *(uint8_t*)0x7fff001ff001 = v2549;
    *(uint8_t*)0x7fff001ff000 = v2550;
    *(uint8_t*)0x7fff001fefff = v8916;
    *(uint8_t*)0x7fff001feffe = v8917;
    *(uint8_t*)0x7fff001feffd = v8918;
    *(uint8_t*)0x7fff001feffc = v8919;
    *(uint8_t*)0x7fff001feffb = v8920;
    *(uint8_t*)0x7fff001feffa = v8921;
    *(uint8_t*)0x7fff001feff9 = v8922;
    *(uint128_t*)0x7fff001feff8 = v9326;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t881;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2475;
    *(uint8_t*)0x7fff001fefd6 = v2476;
    *(uint8_t*)0x7fff001fefd5 = v2477;
    *(uint8_t*)0x7fff001fefd4 = v2478;
    *(uint8_t*)0x7fff001fefd3 = v2479;
    *(uint8_t*)0x7fff001fefd2 = v2480;
    *(uint8_t*)0x7fff001fefd1 = v2481;
    *(uint8_t*)0x7fff001fefcf = v2464;
    *(uint8_t*)0x7fff001fefce = v2465;
    *(uint8_t*)0x7fff001fefcd = v2466;
    *(uint8_t*)0x7fff001fefcc = v2467;
    *(uint8_t*)0x7fff001fefcb = v2468;
    *(uint8_t*)0x7fff001fefca = v2469;
    *(uint8_t*)0x7fff001fefc9 = v2470;
    *(uint128_t*)0x7fff001fefc8 = v9417;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t882;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v6764;
    *(uint8_t*)0x7fff001fefa6 = v6765;
    *(uint8_t*)0x7fff001fefa5 = v6766;
    *(uint8_t*)0x7fff001fefa4 = v6767;
    *(uint8_t*)0x7fff001fefa3 = v6768;
    *(uint8_t*)0x7fff001fefa2 = v6769;
    *(uint8_t*)0x7fff001fefa1 = v6770;
    *(uint8_t*)0x7fff001fef9f = v2401;
    *(uint8_t*)0x7fff001fef9e = v2402;
    *(uint8_t*)0x7fff001fef9d = v2403;
    *(uint8_t*)0x7fff001fef9c = v2404;
    *(uint8_t*)0x7fff001fef9b = v2405;
    *(uint8_t*)0x7fff001fef9a = v2406;
    *(uint8_t*)0x7fff001fef99 = v2407;
    *(uint128_t*)0x7fff001fef98 = v9508;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t883;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2376;
    *(uint8_t*)0x7fff001fef96 = v2377;
    *(uint8_t*)0x7fff001fef95 = v2378;
    *(uint8_t*)0x7fff001fef94 = v2379;
    *(uint8_t*)0x7fff001fef93 = v2380;
    *(uint8_t*)0x7fff001fef92 = v2381;
    *(uint8_t*)0x7fff001fef91 = v2382;
    *(uint8_t*)0x7fff001fef8f = v2357;
    *(uint8_t*)0x7fff001fef8e = v2358;
    *(uint8_t*)0x7fff001fef8d = v2359;
    *(uint8_t*)0x7fff001fef8c = v2360;
    *(uint8_t*)0x7fff001fef8b = v2361;
    *(uint8_t*)0x7fff001fef8a = v2362;
    *(uint8_t*)0x7fff001fef89 = v2363;
    *(uint128_t*)0x7fff001fef88 = v9539;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t884;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2365;
    *(uint8_t*)0x7fff001fef86 = v2366;
    *(uint8_t*)0x7fff001fef85 = v2367;
    *(uint8_t*)0x7fff001fef84 = v2368;
    *(uint8_t*)0x7fff001fef83 = v2369;
    *(uint8_t*)0x7fff001fef82 = v2370;
    *(uint8_t*)0x7fff001fef81 = v2371;
    *(uint8_t*)0x7fff001fef7f = v2346;
    *(uint8_t*)0x7fff001fef7e = v2347;
    *(uint8_t*)0x7fff001fef7d = v2348;
    *(uint8_t*)0x7fff001fef7c = v2349;
    *(uint8_t*)0x7fff001fef7b = v2350;
    *(uint8_t*)0x7fff001fef7a = v2351;
    *(uint8_t*)0x7fff001fef79 = v2352;
    *(uint128_t*)0x7fff001fef78 = v9570;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t885;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2316;
    *(uint8_t*)0x7fff001fef66 = v2317;
    *(uint8_t*)0x7fff001fef65 = v2318;
    *(uint8_t*)0x7fff001fef64 = v2319;
    *(uint8_t*)0x7fff001fef63 = v2320;
    *(uint8_t*)0x7fff001fef62 = v2321;
    *(uint8_t*)0x7fff001fef61 = v2322;
    *(uint8_t*)0x7fff001fef5f = v6699;
    *(uint8_t*)0x7fff001fef5e = v6700;
    *(uint8_t*)0x7fff001fef5d = v6701;
    *(uint8_t*)0x7fff001fef5c = v6702;
    *(uint8_t*)0x7fff001fef5b = v6703;
    *(uint8_t*)0x7fff001fef5a = v6704;
    *(uint8_t*)0x7fff001fef59 = v6705;
    *(uint128_t*)0x7fff001fef58 = v9631;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t886;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v6679;
    *(uint8_t*)0x7fff001fef56 = v6680;
    *(uint8_t*)0x7fff001fef55 = v6681;
    *(uint8_t*)0x7fff001fef54 = v6682;
    *(uint8_t*)0x7fff001fef53 = v6683;
    *(uint8_t*)0x7fff001fef52 = v6684;
    *(uint8_t*)0x7fff001fef51 = v6685;
    *(uint8_t*)0x7fff001fef4f = v2275;
    *(uint8_t*)0x7fff001fef4e = v2276;
    *(uint8_t*)0x7fff001fef4d = v2277;
    *(uint8_t*)0x7fff001fef4c = v2278;
    *(uint8_t*)0x7fff001fef4b = v2279;
    *(uint8_t*)0x7fff001fef4a = v2280;
    *(uint8_t*)0x7fff001fef49 = v2281;
    *(uint128_t*)0x7fff001fef48 = v9662;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xff;
    *(uint8_t*)0x7fff001fef29 = 0xb6;
    *(uint128_t*)0x7fff001fef28 = 0x17fffb669;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t887;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v6668;
    *(uint8_t*)0x7fff001fef16 = v6669;
    *(uint8_t*)0x7fff001fef15 = v6670;
    *(uint8_t*)0x7fff001fef14 = v6671;
    *(uint8_t*)0x7fff001fef13 = v6672;
    *(uint8_t*)0x7fff001fef12 = v6673;
    *(uint8_t*)0x7fff001fef11 = v6674;
    *(uint8_t*)0x7fff001fef0f = v2146;
    *(uint8_t*)0x7fff001fef0e = v2147;
    *(uint8_t*)0x7fff001fef0d = v2148;
    *(uint8_t*)0x7fff001fef0c = v2149;
    *(uint8_t*)0x7fff001fef0b = v2150;
    *(uint8_t*)0x7fff001fef0a = v2151;
    *(uint8_t*)0x7fff001fef09 = v2152;
    *(uint128_t*)0x7fff001fef08 = v9783;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;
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
    *(uint128_t*)0x7fff001feee8 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t888;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v8883;
    *(uint8_t*)0x7fff001feee6 = v8884;
    *(uint8_t*)0x7fff001feee5 = v8885;
    *(uint8_t*)0x7fff001feee4 = v8886;
    *(uint8_t*)0x7fff001feee3 = v8887;
    *(uint8_t*)0x7fff001feee2 = v8888;
    *(uint8_t*)0x7fff001feee1 = v8889;
    *(uint8_t*)0x7fff001feedf = v8872;
    *(uint8_t*)0x7fff001feede = v8873;
    *(uint8_t*)0x7fff001feedd = v8874;
    *(uint8_t*)0x7fff001feedc = v8875;
    *(uint8_t*)0x7fff001feedb = v8876;
    *(uint8_t*)0x7fff001feeda = v8877;
    *(uint8_t*)0x7fff001feed9 = v8878;
    *(uint128_t*)0x7fff001feed8 = v9874;

    // 0x180d81556: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feedf = t889;
    *(uint8_t*)0x7fff001feede = t890;
    *(uint8_t*)0x7fff001feedd = t891;
    *(uint8_t*)0x7fff001feedc = t892;
    *(uint8_t*)0x7fff001feedb = t893;
    *(uint8_t*)0x7fff001feeda = t894;
    *(uint8_t*)0x7fff001feed9 = t895;
    *(uint64_t*)0x7fff001feed8 = v9929;

    // 0x180d81567: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff07f = t896;
    *(uint8_t*)0x7fff001ff07e = t897;
    *(uint8_t*)0x7fff001ff07d = t898;
    *(uint8_t*)0x7fff001ff07c = t899;
    *(uint8_t*)0x7fff001ff07b = t900;
    *(uint8_t*)0x7fff001ff07a = t901;
    *(uint8_t*)0x7fff001ff079 = t902;
    *(uint64_t*)0x7fff001ff078 = v9950;

    // 0x180df483a: push rbp
    *(uint8_t*)0x7fff001feec7 = t903;
    *(uint8_t*)0x7fff001feec6 = t904;
    *(uint8_t*)0x7fff001feec5 = t905;
    *(uint8_t*)0x7fff001feec4 = t906;
    *(uint8_t*)0x7fff001feec3 = t907;
    *(uint8_t*)0x7fff001feec2 = t908;
    *(uint8_t*)0x7fff001feec1 = t909;
    *(uint64_t*)0x7fff001feec0 = v9083;

    // 0x180df4866: cmp rsi, rax
    *(bytes<0>*)<sym> = t910;

    // 0x180df4879: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001feebf = t911;
    *(uint8_t*)0x7fff001feebe = t912;
    *(uint8_t*)0x7fff001feebd = t913;
    *(uint8_t*)0x7fff001feebc = t914;
    *(uint8_t*)0x7fff001feebb = t915;
    *(uint8_t*)0x7fff001feeba = t916;
    *(uint8_t*)0x7fff001feeb9 = t917;
    *(uint64_t*)0x7fff001feeb8 = v10015;

    // 0x180df498c: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v10013;

    // 0x180df49d8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001feeb7 = t918;
    *(uint8_t*)0x7fff001feeb6 = t919;
    *(uint8_t*)0x7fff001feeb5 = t920;
    *(uint8_t*)0x7fff001feeb4 = t921;
    *(uint8_t*)0x7fff001feeb3 = t922;
    *(uint8_t*)0x7fff001feeb2 = t923;
    *(uint8_t*)0x7fff001feeb1 = t924;
    *(uint64_t*)0x7fff001feeb0 = v10429;

    // 0x180df4a0b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001feeaf = t925;
    *(uint8_t*)0x7fff001feeae = t926;
    *(uint8_t*)0x7fff001feead = t927;
    *(uint8_t*)0x7fff001feeac = t928;
    *(uint8_t*)0x7fff001feeab = t929;
    *(uint8_t*)0x7fff001feeaa = t930;
    *(uint8_t*)0x7fff001feea9 = t931;
    *(uint64_t*)0x7fff001feea8 = v10498;

    // 0x180df4a14: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001feea7 = t932;
    *(uint8_t*)0x7fff001feea6 = t933;
    *(uint8_t*)0x7fff001feea5 = t934;
    *(uint8_t*)0x7fff001feea4 = t935;
    *(uint8_t*)0x7fff001feea3 = t936;
    *(uint8_t*)0x7fff001feea2 = t937;
    *(uint8_t*)0x7fff001feea1 = t938;
    *(uint64_t*)0x7fff001feea0 = v10511;

    // 0x180df4a1d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x7f;
    *(uint8_t*)0x7fff001fee8a = 0xff;
    *(uint8_t*)0x7fff001fee89 = 0xb6;
    *(uint64_t*)0x7fff001fee88 = v10524;

    // 0x180df4a31: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee9f = t939;
    *(uint8_t*)0x7fff001fee9e = t940;
    *(uint8_t*)0x7fff001fee9d = t941;
    *(uint8_t*)0x7fff001fee9c = t942;
    *(uint8_t*)0x7fff001fee9b = t943;
    *(uint8_t*)0x7fff001fee9a = t944;
    *(uint8_t*)0x7fff001fee99 = t945;
    *(uint64_t*)0x7fff001fee98 = v10539;

    // 0x180df4a39: mov qword ptr [r15 + rax], r13
    *(uint8_t*)0x7fff001fee87 = t946;
    *(uint8_t*)0x7fff001fee86 = t947;
    *(uint8_t*)0x7fff001fee85 = t948;
    *(uint8_t*)0x7fff001fee84 = t949;
    *(uint8_t*)0x7fff001fee83 = t950;
    *(uint8_t*)0x7fff001fee82 = t951;
    *(uint8_t*)0x7fff001fee81 = t952;
    *(uint64_t*)0x7fff001fee80 = v10095;

    // 0x180df4a54: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x218f5c6d37b970df;

    // 0x180df4b11: and r8d, ebx
    *(bytes<0>*)<sym> = t953;

    // 0x180df4b68: cmp r14, rax
    *(bytes<0>*)<sym> = t954;

    // 0x180df4b9c: movzx ecx, bl
    *(bytes<0>*)<sym> = t955;
    *(bytes<0>*)<sym> = t956;

    // 0x180df4b9f: and esi, ecx
    *(bytes<0>*)<sym> = t957;

    // 0x180df4bfa: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001feedf = t958;
    *(uint8_t*)0x7fff001feede = t959;
    *(uint8_t*)0x7fff001feedd = t960;
    *(uint8_t*)0x7fff001feedc = t961;
    *(uint8_t*)0x7fff001feedb = t962;
    *(uint8_t*)0x7fff001feeda = t963;
    *(uint8_t*)0x7fff001feed9 = t964;
    *(uint64_t*)0x7fff001feed8 = v11061;

    // 0x180df4bfe: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001feee7 = t965;
    *(uint8_t*)0x7fff001feee6 = t966;
    *(uint8_t*)0x7fff001feee5 = t967;
    *(uint8_t*)0x7fff001feee4 = t968;
    *(uint8_t*)0x7fff001feee3 = t969;
    *(uint8_t*)0x7fff001feee2 = t970;
    *(uint8_t*)0x7fff001feee1 = t971;
    *(uint64_t*)0x7fff001feee0 = v11090;

    // 0x180df4c11: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fefff = t972;
    *(uint8_t*)0x7fff001feffe = t973;
    *(uint8_t*)0x7fff001feffd = t974;
    *(uint8_t*)0x7fff001feffc = t975;
    *(uint8_t*)0x7fff001feffb = t976;
    *(uint8_t*)0x7fff001feffa = t977;
    *(uint8_t*)0x7fff001feff9 = t978;
    *(uint64_t*)0x7fff001feff8 = v11134;

    // 0x180df4c32: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001ff04f = t979;
    *(uint8_t*)0x7fff001ff04e = t980;
    *(uint8_t*)0x7fff001ff04d = t981;
    *(uint8_t*)0x7fff001ff04c = t982;
    *(uint8_t*)0x7fff001ff04b = t983;
    *(uint8_t*)0x7fff001ff04a = t984;
    *(uint8_t*)0x7fff001ff049 = t985;
    *(uint64_t*)0x7fff001ff048 = v11165;

    // 0x180df4c3a: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001ff077 = t986;
    *(uint8_t*)0x7fff001ff076 = t987;
    *(uint8_t*)0x7fff001ff075 = t988;
    *(uint8_t*)0x7fff001ff074 = t989;
    *(uint8_t*)0x7fff001ff073 = t990;
    *(uint8_t*)0x7fff001ff072 = t991;
    *(uint8_t*)0x7fff001ff071 = t992;
    *(uint64_t*)0x7fff001ff070 = v10919;

    // 0x180df4c5d: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001ff07f = t993;
    *(uint8_t*)0x7fff001ff07e = t994;
    *(uint8_t*)0x7fff001ff07d = t995;
    *(uint8_t*)0x7fff001ff07c = t996;
    *(uint8_t*)0x7fff001ff07b = t997;
    *(uint8_t*)0x7fff001ff07a = t998;
    *(uint8_t*)0x7fff001ff079 = t999;
    *(uint64_t*)0x7fff001ff078 = v11206;

    // 0x180df4c83: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff087 = t1000;
    *(uint8_t*)0x7fff001ff086 = t1001;
    *(uint8_t*)0x7fff001ff085 = t1002;
    *(uint8_t*)0x7fff001ff084 = t1003;
    *(uint8_t*)0x7fff001ff083 = t1004;
    *(uint8_t*)0x7fff001ff082 = t1005;
    *(uint8_t*)0x7fff001ff081 = t1006;
    *(uint64_t*)0x7fff001ff080 = v11251;

    // 0x180407f76: call 0x180390039
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x1;
    *(uint8_t*)0x7fff001feed3 = 0x80;
    *(uint8_t*)0x7fff001feed2 = 0x40;
    *(uint8_t*)0x7fff001feed1 = 0x7f;
    *(uint64_t*)0x7fff001feed0 = 0x180407f7b;
```

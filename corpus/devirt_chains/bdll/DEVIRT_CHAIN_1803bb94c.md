# Devirtualized pseudocode — chain bdll_1803bb94c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bb94c` |
| seed | `0x31f7a4e07597abaa` |
| insns_emulated | `4000` |
| expected_insns | `2274` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd00` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2027 |
| raw mem_writes | 5642 |
| stmts after lifting | 4421 |
| constant-only writes before fold | 2258 |
| constant-only writes after fold  | 2258 |
| byte-stores coalesced | 228 |
| stmts killed by DCE | 1605 |
| CSE duplicate RHS avoided | 99 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.29 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xf0f4f500d2d9d7c9
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0xd02
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x1)
    t2 = (v2967 ^ v2058)
    t3 = (v4086 ^ v4082)
    t4 = (v4088 * v4082)
    t5 = (v4099 >> 0x3c)
    t6 = (v4108 >> 0x20)
    t7 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
    t8 = (v4126 ^ v4124)
    t9 = (v4130 * v4124)
   t10 = (v4141 >> 0x3c)
   t11 = (v4150 >> 0x20)
   t12 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t13 = (v4117 ^ v4095)
   t14 = (v4166 * v4082)
   t15 = (v4159 ^ v4137)
   t16 = (v4177 * v4124)
   t17 = (v4173 ^ v4184)
   t18 = (v4195 ^ v4188)
   t19 = (v4208 ^ v4204)
   t20 = (v4210 * v4204)
   t21 = (v4221 >> 0x3c)
   t22 = (v4230 >> 0x20)
   t23 = (v4232 >> (zext<64>(extract<7:0>(v4223)) & 0x3f))
   t24 = (v4239 ^ v4217)
   t25 = (v4246 * v4204)
   t26 = (v4253 ^ v4184)
   t27 = (v4264 ^ v4257)
   t28 = (v4266 | v4197)
   t29 = concat(extract<63:8>(v4309), ((v4314 == 1) ? 0x1 : 0x0))
   t30 = (v4320 ^ v4318)
   t31 = (v4322 * v4318)
   t32 = (v4333 >> 0x3c)
   t33 = (v4342 >> 0x20)
   t34 = (v4344 >> (zext<64>(extract<7:0>(v4335)) & 0x3f))
   t35 = (v4351 ^ v4329)
   t36 = (v4358 * v4318)
   t37 = concat(extract<63:8>(v4309), (((v4314 == 1) ? 0x1 : 0x0) & 0x1))
   t38 = (v4365 ^ v4184)
   t39 = concat(0x0, ((v4391 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4398)
   t41 = zext<?>(v4401)
   t42 = (v4424 ^ v4422)
   t43 = (v4426 * v4422)
   t44 = (v4437 >> 0x3c)
   t45 = (v4446 >> 0x20)
   t46 = (v4448 >> (zext<64>(extract<7:0>(v4439)) & 0x3f))
   t47 = (v4455 ^ v4433)
   t48 = (v4462 * v4422)
   t49 = (v4469 ^ v4184)
   t50 = (v4480 - v4074)
   t51 = (v4482 - v4305)
   t52 = (v4498 + v4490)
   t53 = (v4500 * v4409)
   t54 = (v4842 + v4508)
   t55 = -(v4844)
   t56 = (v4918 + v4910)
   t57 = (v4938 + v4508)
   t58 = (v4962 + v4954)
   t59 = (v5004 - v3543)
   t60 = concat(extract<63:8>(v4508), 0x0)
   t61 = zext<?>(v5027)
   t62 = concat(extract<63:8>(v5028), 0x96)
   t63 = (v5102 + v4473)
   t64 = (v5130 - v5096)
   t65 = (v5144 - v5140)
   t66 = (v5160 + v5152)
   t67 = (v5162 * v5170)
   t68 = (v5170 | v5138)
   t69 = (v5217 * v5006)
   t70 = (v5224 + v3543)
   t71 = (v5262 - v5264)
   t72 = (v5297 - v5299)
   t73 = (v5334 - v5341)
   t74 = (v5351 + v5343)
   t75 = zext<?>(v5402)
   t76 = zext<?>(v5419)
   t77 = zext<?>(v5427)
   t78 = (v5442 * v5435)
   t79 = (v5448 + v5444)
   t80 = (v5450 * v5458)
   t81 = (v5458 - v5484)
   t82 = (v5486 + v5477)
   t83 = (v5502 + v5494)
   t84 = (v5606 * v5176)
   t85 = (v5614 + v5630)
   t86 = (v5622 + v5630)
   t87 = (v5650 + v5642)
   t88 = -(v5634)
   t89 = (v5721 + v5172)
   t90 = (v5837 * v5176)
   t91 = (v5827 - v5845)
   t92 = (v5871 + v5863)
   t93 = (v5893 + v5845)
   t94 = (v5925 + v5917)
   t95 = (v5927 + v4976)
   t96 = (v5943 + v5957)
   t97 = (v5963 + v5957)
   t98 = zext<?>(v5990)
   t99 = zext<?>(v6105)
  t100 = zext<?>(v6258)
  t101 = zext<?>(v6297)
  t102 = zext<?>(v6374)
  t103 = zext<?>(v6413)
  t104 = zext<?>(v6452)
  t105 = zext<?>(v6567)
  t106 = zext<?>(v6682)
  t107 = zext<?>(v6721)
  t108 = zext<?>(v6874)
  t109 = zext<?>(v6951)
  t110 = (v5975 & 0xfffffffffffffff0)
  t111 = (v6992 - 0x8)
  t112 = (v7011 + v7009)
  t113 = (v7032 + v7009)
  t114 = (v7013 + 0x17fffb669)
  t115 = (v7061 + v7053)
  t116 = (v6999 - 0x8)
  t117 = (v7073 - 0x1a0)
  t118 = (v7160 ^ v7158)
  t119 = concat(0x0, (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0))
  t120 = (0xfffffffffffffe60 + v7085)
  t121 = (v7192 - v7188)
  t122 = (v7204 - v7162)
  t123 = (v7214 + v7206)
  t124 = (v7216 * v7186)
  t125 = (v7162 + v7188)
  t126 = (v7241 + v7237)
  t127 = (v7361 ^ v7158)
  t128 = (v7370 - v7363)
  t129 = (v7380 + v7372)
  t130 = (v7382 * v7186)
  t131 = (v7363 + v7188)
  t132 = (v7394 + v7390)
  t133 = (v7423 ^ v7158)
  t134 = (v7432 - v7425)
  t135 = (v7442 + v7434)
  t136 = (v7444 * v7186)
  t137 = (v7425 + v7188)
  t138 = (v7456 + v7452)
  t139 = (v7476 ^ v7158)
  t140 = (v7485 - v7478)
  t141 = (v7495 + v7487)
  t142 = (v7505 + v7188)
  t143 = (v7507 + v7478)
  t144 = (v7523 ^ v7158)
  t145 = (v7532 + v7525)
  t146 = (v7497 * v7186)
  t147 = (v7557 ^ v7158)
  t148 = (v7559 + v7145)
  t149 = (v7574 - v7566)
  t150 = (v7584 + v7576)
  t151 = (v7586 * v7186)
  t152 = (v7594 + v7566)
  t153 = (v7606 ^ v7158)
  t154 = (v7615 - v7608)
  t155 = (v7625 + v7617)
  t156 = (v7627 * v7186)
  t157 = (v7608 + v7188)
  t158 = (v7639 + v7635)
  t159 = (v7655 ^ v7158)
  t160 = (v7682 + v7657)
  t161 = (0xffffffffffffffff + zext<?>(v7686))
  t162 = zext<?>(v7735)
  t163 = zext<?>(v7738)
  t164 = zext<?>(v7741)
  t165 = (v7765 ^ v7158)
  t166 = (v7196 - v7767)
  t167 = (v7782 + v7774)
  t168 = (v7784 * v7186)
  t169 = (v7767 + v7188)
  t170 = (v7796 + v7792)
  t171 = (v7823 ^ v7158)
  t172 = (v7845 + v7825)
  t173 = (v8010 * v7188)
  t174 = (v8016 ^ v7832)
  t175 = (v8018 + v8012)
  t176 = (v8025 - v8003)
  t177 = (v8041 + v8033)
  t178 = (v8043 * v7186)
  t179 = (v8235 - v8228)
  t180 = (v8237 * v7186)
  t181 = (0xffffffffffffff88 + v7085)
  t182 = (v8326 - v8333)
  t183 = (v8719 ^ v7158)
  t184 = (v8728 * v7188)
  t185 = (v8730 + v7085)
  t186 = (v8734 + 0xffffffffffffff88)
  t187 = (v8742 - v8721)
  t188 = (v8800 + v8750)
  t189 = (v8012 - v9114)
  t190 = (v9116 + v8721)
  t191 = (v9124 + v9152)
  t192 = (v9156 - v8874)
  t193 = (v9172 + v9164)
  t194 = (v8874 + v9114)
  t195 = (v9174 * v7186)
  t196 = -(v9114)
  t197 = (v9353 - v9346)
  t198 = (v9346 - v9200)
  t199 = (v9374 - v9206)
  t200 = (v10384 + v9382)
  t201 = (v10430 * v10526)
  t202 = zext<?>(v10534)
  t203 = zext<?>(v10539)
  t204 = zext<?>(v10547)
  t205 = zext<?>(v10550)
  t206 = zext<?>(v10558)
  t207 = zext<?>(v10561)
  t208 = zext<?>(v10570)
  t209 = (v10578 >> 0x18)
  t210 = zext<?>(v10587)
  t211 = zext<?>(v10590)
  t212 = concat(0x0, (((~(v10618) & ~(v10622)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v10626)
  t214 = zext<?>(v10635)
  t215 = zext<?>(v10638)
  t216 = zext<?>(v10656)
  t217 = (v10657 << 0x18)
  t218 = (v10571 | v10667)
  t219 = (v10681 >> 0x30)
  t220 = zext<?>(v10699)
  t221 = zext<?>(v10710)
  t222 = concat(0x0, (((~(v10727) & ~(v10731)) == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, ((v10747 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v10751)
  t225 = zext<?>(v10759)
  t226 = concat(extract<63:16>(v10775), ((extract<15:0>(v10759) + extract<15:0>(v10699)) + zext<?>(v10769)))
  t227 = zext<?>(v10786)
  t228 = (v10787 << 0x30)
  t229 = (v10674 & v10796)
  t230 = (v10798 - v10805)
  t231 = (v10807 + v10789)
  t232 = zext<?>(v10823)
  t233 = zext<?>(v10826)
  t234 = (v10852 - v10805)
  t235 = (v10854 - v10837)
  t236 = (v10862 * v10526)
  t237 = zext<?>(v10887)
  t238 = zext<?>(v10903)
  t239 = (v10904 << 0x18)
  t240 = (v10888 | v10914)
  t241 = zext<?>(v10928)
  t242 = (v10944 + v10805)
  t243 = concat(extract<63:16>(v10760), ((extract<15:0>(v10759) + extract<15:0>(v10699)) + zext<?>(v10938)))
  t244 = zext<?>(v10959)
  t245 = (v10960 << 0x30)
  t246 = (v10921 & v10796)
  t247 = (v10969 | v10962)
  t248 = zext<?>(v11579)
  t249 = zext<?>(v11584)
  t250 = (v11621 * v11585)
  t251 = (v11573 + v11623)
  t252 = (v11794 + v11796)
  t253 = (v11954 - v11623)
  t254 = (v11970 + v11962)
  t255 = (v11613 - v11623)
  t256 = (v12088 - v11627)
  t257 = (v11627 + v12069)
  t258 = concat(0x0, (0x1 & (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)))
  t259 = zext<?>(v12151)
  t260 = (v12121 * v12152)
  t261 = (v12113 + v12154)
  t262 = (v12129 - v12154)
  t263 = (v12187 + v12179)
  t264 = zext<?>(v12199)
  t265 = (v12189 * v12200)
  t266 = (v12207 + v12171)
  t267 = (v12270 | v12211)
  t268 = (v12288 | v12158)
  t269 = (v12247 * v12295)
  t270 = zext<?>(v12336)
  t271 = (v12337 - v12339)
  t272 = (v12349 + v12339)
  t273 = -(v12578)
  t274 = (v12588 * v12268)
  t275 = (v12349 + v12596)
  t276 = -(v12600)
  t277 = (v12578 + v12596)
  t278 = (v12856 - v12596)
  t279 = (v12872 * v12152)
  t280 = (v12624 + v12888)
  t281 = (v12880 - v12888)
  t282 = (v12900 * v12200)
  t283 = (v12908 + v12892)
  t284 = (v12920 ^ v7158)
  t285 = (v12922 - v12929)
  t286 = (v12939 + v12931)
  t287 = zext<?>(v12957)
  t288 = zext<?>(v12960)
  t289 = zext<?>(v12968)
  t290 = zext<?>(v12977)
  t291 = zext<?>(v12980)
  t292 = zext<?>(v12988)
  t293 = zext<?>(v12997)
  t294 = zext<?>(v13000)
  t295 = zext<?>(v13009)
  t296 = (v13017 >> 0x18)
  t297 = (v13026 >> 0x17)
  t298 = zext<?>(v13035)
  t299 = concat(0x0, ((v13052 == 1) ? 0x1 : 0x0))
  t300 = concat(0x0, (((~(v13069) & ~(v13073)) == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v13077)
  t302 = zext<?>(v13088)
  t303 = zext<?>(v13093)
  t304 = zext<?>(v13102)
  t305 = (v13103 << 0x18)
  t306 = (v13010 | v13113)
  t307 = zext<?>(v13129)
  t308 = zext<?>(v13137)
  t309 = (v13145 >> 0x30)
  t310 = (v12955 >> 0x2f)
  t311 = zext<?>(v13161)
  t312 = concat(0x0, ((v13178 == 1) ? 0x1 : 0x0))
  t313 = concat(0x0, ((v13198 == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v13202)
  t315 = zext<?>(v13210)
  t316 = concat(0x0, (((~(v13227) & ~(v13231)) == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v13276)
  t318 = zext<?>(v13284)
  t319 = concat(0x0, ((v13305 == 1) ? 0x1 : 0x0))
  t320 = zext<?>(v13309)
  t321 = zext<?>(v13317)
  t322 = zext<?>(v13325)
  t323 = zext<?>(v13333)
  t324 = zext<?>(v13342)
  t325 = zext<?>(v13351)
  t326 = (v13352 << 0x30)
  t327 = (v13120 & v13367)
  t328 = (v13369 | v13360)
  t329 = (v13383 - v12929)
  t330 = (v13385 - v12949)
  t331 = (v13401 * v13403)
  t332 = (v12949 + v13405)
  t333 = (v13393 - v13405)
  t334 = (v13409 + v12929)
  t335 = -(v13409)
  t336 = (v13451 * v13467)
  t337 = (v13443 + v13469)
  t338 = (v13459 - v13469)
  t339 = (v13481 * v13489)
  t340 = (v13491 + v13473)
  t341 = (v13709 * v13403)
  t342 = (v13719 - v13711)
  t343 = -(v13711)
  t344 = (v13759 * v13467)
  t345 = (v13751 + v13775)
  t346 = (v13767 - v13775)
  t347 = (v13787 * v13489)
  t348 = (v13795 + v13779)
  t349 = (v13820 * v13822)
  t350 = (v13828 * v13822)
  t351 = (v13834 * v13822)
  t352 = (v13830 + v13840)
  t353 = (v13836 - v13850)
  t354 = (v13854 + v13840)
  t355 = (v13862 * v12295)
  t356 = (v13850 + v13824)
  t357 = (v13882 + v13874)
  t358 = (v13884 + v13870)
  t359 = (v13913 >> 0x30)
  t360 = zext<?>(v13924)
  t361 = zext<?>(v13932)
  t362 = zext<?>(v13935)
  t363 = zext<?>(v13943)
  t364 = (v13911 & v13367)
  t365 = (v13944 << 0x30)
  t366 = (v13952 | v13959)
  t367 = (v13973 ^ v13975)
  t368 = (v13984 - v13986)
  t369 = concat(extract<63:8>(v13975), (extract<7:0>(v13975) ^ 0x48))
  t370 = concat(extract<63:8>(v13975), ((extract<7:0>(v13975) ^ 0x48) + 0xa4))
  t371 = (v13986 + v13996)
  t372 = -(v14024)
  t373 = (v14032 * v14040)
  t374 = (v13996 + v14042)
  t375 = (v14063 - v14042)
  t376 = (v14081 - v14042)
  t377 = (v14042 + v14024)
  t378 = -(v14046)
  t379 = (v14119 * v14143)
  t380 = (v14127 - v14145)
  t381 = (v14135 + v14145)
  t382 = (v14149 * v13489)
  t383 = (v14157 + v14165)
  t384 = (v13376 - v13715)
  t385 = (v14196 - v13715)
  t386 = (v14208 * v14040)
  t387 = (v14206 + v14212)
  t388 = (v14198 - v14212)
  t389 = (v14188 - v14212)
  t390 = (v14254 * v14143)
  t391 = (v14246 + v14270)
  t392 = (v14262 - v14270)
  t393 = (v14282 * v13489)
  t394 = (v14290 + v14274)
  t395 = (v14331 - v14325)
  t396 = (v14347 + v14339)
  t397 = (v14357 * v14040)
  t398 = (v14325 + v14359)
  t399 = (v14349 - v14359)
  t400 = -(v14363)
  t401 = (v14409 * v14143)
  t402 = (v14401 + v14425)
  t403 = (v14417 - v14425)
  t404 = (v14437 * v13489)
  t405 = (v14445 + v14429)
  t406 = -(v7657)
  t407 = -((v14469 + zext<?>(v14463)))
  t408 = (v14481 + v14461)
  t409 = ((v14473 + v14469) + zext<?>(v14485))
  t410 = zext<?>(v14539)
  t411 = zext<?>(v14547)
  t412 = zext<?>(v14562)
  t413 = zext<?>(v14572)
  t414 = zext<?>(v14580)
  t415 = (v14491 * v14581)
  t416 = (v14592 * v14483)
  t417 = extract<127:64>((zext<?>(v14592) * zext<?>(v14483)))
  t418 = (v14595 + v14588)
  t419 = (v14594 + v7684)
  t420 = ((v14599 + v7703) + zext<?>(v14609))
  t421 = (v14674 | v13489)
  t422 = (v14693 | v14143)
  t423 = -(v14730)
  t424 = (v14742 + v14734)
  t425 = (v14784 + v14776)
  t426 = (v14768 * v13489)
  t427 = (v14786 + v14794)
  t428 = (v14817 + v14730)
  t429 = (v14819 + v11936)
  t430 = (v14860 * v14040)
  t431 = (v14854 - v14862)
  t432 = (v14874 + v14866)
  t433 = (v14858 + v14888)
  t434 = (v14896 * v14143)
  t435 = (v14888 - v14904)
  t436 = (v14916 + v14908)
  t437 = (v14918 * v13489)
  t438 = (v14930 + v14862)
  t439 = (v14946 + v14904)
  t440 = (v14954 + v14926)
  t441 = (v14970 + v14962)
  t442 = (v14972 + v12224)
  t443 = (v7087 + 0x1a0)
  t444 = (v14988 + 0x8)
  t445 = (v15000 - 0x8)
  t446 = zext<?>(v15072)
  t447 = (v15002 + 0x8)
  t448 = (0x1c0 + v15078)
  t449 = (v15079 - 0x8)
  t450 = extract<63:56>(v2059)
  t451 = extract<55:48>(v2059)
  t452 = extract<47:40>(v2059)
  t453 = extract<39:32>(v2059)
  t454 = extract<31:24>(v2059)
  t455 = extract<23:16>(v2059)
  t456 = extract<15:8>(v2059)
  t457 = extract<63:56>(v2050)
  t458 = extract<55:48>(v2050)
  t459 = extract<47:40>(v2050)
  t460 = extract<39:32>(v2050)
  t461 = extract<31:24>(v2050)
  t462 = extract<23:16>(v2050)
  t463 = extract<15:8>(v2050)
  t464 = extract<63:56>(v2056)
  t465 = extract<55:48>(v2056)
  t466 = extract<47:40>(v2056)
  t467 = extract<39:32>(v2056)
  t468 = extract<31:24>(v2056)
  t469 = extract<23:16>(v2056)
  t470 = extract<15:8>(v2056)
  t471 = extract<63:56>(v2048)
  t472 = extract<55:48>(v2048)
  t473 = extract<47:40>(v2048)
  t474 = extract<39:32>(v2048)
  t475 = extract<31:24>(v2048)
  t476 = extract<23:16>(v2048)
  t477 = extract<15:8>(v2048)
  t478 = extract<63:56>(v2049)
  t479 = extract<55:48>(v2049)
  t480 = extract<47:40>(v2049)
  t481 = extract<39:32>(v2049)
  t482 = extract<31:24>(v2049)
  t483 = extract<23:16>(v2049)
  t484 = extract<15:8>(v2049)
  t485 = extract<63:56>(v2055)
  t486 = extract<55:48>(v2055)
  t487 = extract<47:40>(v2055)
  t488 = extract<39:32>(v2055)
  t489 = extract<31:24>(v2055)
  t490 = extract<23:16>(v2055)
  t491 = extract<15:8>(v2055)
  t492 = extract<63:56>(v2054)
  t493 = extract<55:48>(v2054)
  t494 = extract<47:40>(v2054)
  t495 = extract<39:32>(v2054)
  t496 = extract<31:24>(v2054)
  t497 = extract<23:16>(v2054)
  t498 = extract<15:8>(v2054)
  t499 = extract<63:56>(v2051)
  t500 = extract<55:48>(v2051)
  t501 = extract<47:40>(v2051)
  t502 = extract<39:32>(v2051)
  t503 = extract<31:24>(v2051)
  t504 = extract<23:16>(v2051)
  t505 = extract<15:8>(v2051)
  t506 = extract<63:56>(v2247)
  t507 = extract<55:48>(v2247)
  t508 = extract<47:40>(v2247)
  t509 = extract<39:32>(v2247)
  t510 = extract<31:24>(v2247)
  t511 = extract<23:16>(v2247)
  t512 = extract<15:8>(v2247)
  t513 = extract<63:56>(v2058)
  t514 = extract<55:48>(v2058)
  t515 = extract<47:40>(v2058)
  t516 = extract<39:32>(v2058)
  t517 = extract<31:24>(v2058)
  t518 = extract<23:16>(v2058)
  t519 = extract<15:8>(v2058)
  t520 = extract<63:56>(v2053)
  t521 = extract<55:48>(v2053)
  t522 = extract<47:40>(v2053)
  t523 = extract<39:32>(v2053)
  t524 = extract<31:24>(v2053)
  t525 = extract<23:16>(v2053)
  t526 = extract<15:8>(v2053)
  t527 = extract<63:56>(v2057)
  t528 = extract<55:48>(v2057)
  t529 = extract<47:40>(v2057)
  t530 = extract<39:32>(v2057)
  t531 = extract<31:24>(v2057)
  t532 = extract<23:16>(v2057)
  t533 = extract<15:8>(v2057)
  t534 = extract<63:56>(v2805)
  t535 = extract<55:48>(v2805)
  t536 = extract<47:40>(v2805)
  t537 = extract<39:32>(v2805)
  t538 = extract<31:24>(v2805)
  t539 = extract<23:16>(v2805)
  t540 = extract<15:8>(v2805)
  t541 = extract<63:56>(v2975)
  t542 = extract<55:48>(v2975)
  t543 = extract<47:40>(v2975)
  t544 = extract<39:32>(v2975)
  t545 = extract<31:24>(v2975)
  t546 = extract<23:16>(v2975)
  t547 = extract<15:8>(v2975)
  t548 = extract<63:56>(v2988)
  t549 = extract<55:48>(v2988)
  t550 = extract<47:40>(v2988)
  t551 = extract<39:32>(v2988)
  t552 = extract<31:24>(v2988)
  t553 = extract<23:16>(v2988)
  t554 = extract<15:8>(v2988)
  t555 = extract<63:56>(v3019)
  t556 = extract<55:48>(v3019)
  t557 = extract<47:40>(v3019)
  t558 = extract<39:32>(v3019)
  t559 = extract<31:24>(v3019)
  t560 = extract<23:16>(v3019)
  t561 = extract<15:8>(v3019)
  t562 = extract<63:56>(v3032)
  t563 = extract<55:48>(v3032)
  t564 = extract<47:40>(v3032)
  t565 = extract<39:32>(v3032)
  t566 = extract<31:24>(v3032)
  t567 = extract<23:16>(v3032)
  t568 = extract<15:8>(v3032)
  t569 = extract<63:56>(v3045)
  t570 = extract<55:48>(v3045)
  t571 = extract<47:40>(v3045)
  t572 = extract<39:32>(v3045)
  t573 = extract<31:24>(v3045)
  t574 = extract<23:16>(v3045)
  t575 = extract<15:8>(v3045)
  t576 = (v4376 - v4383)
  t577 = (((v4314 == 1) ? 0x1 : 0x0) & 0x1)
  t578 = zext<?>(v4397)
  t579 = (extract<31:0>(v4395) & v4398)
  t580 = extract<63:56>(v4402)
  t581 = extract<55:48>(v4402)
  t582 = extract<47:40>(v4402)
  t583 = extract<39:32>(v4402)
  t584 = extract<31:24>(v4401)
  t585 = extract<23:16>(v4401)
  t586 = extract<15:8>(v4401)
  t587 = extract<63:56>(v4976)
  t588 = extract<55:48>(v4976)
  t589 = extract<47:40>(v4976)
  t590 = extract<39:32>(v4976)
  t591 = extract<31:24>(v4976)
  t592 = extract<23:16>(v4976)
  t593 = extract<15:8>(v4976)
  t594 = extract<63:56>(v5006)
  t595 = extract<55:48>(v5006)
  t596 = extract<47:40>(v5006)
  t597 = extract<39:32>(v5006)
  t598 = extract<31:24>(v5006)
  t599 = extract<23:16>(v5006)
  t600 = extract<15:8>(v5006)
  t601 = extract<31:0>(v5025)
  t602 = extract<63:56>(v5238)
  t603 = extract<55:48>(v5238)
  t604 = extract<47:40>(v5238)
  t605 = extract<39:32>(v5238)
  t606 = extract<31:24>(v5238)
  t607 = extract<23:16>(v5238)
  t608 = extract<15:8>(v5238)
  t609 = extract<63:56>(v5228)
  t610 = extract<55:48>(v5228)
  t611 = extract<47:40>(v5228)
  t612 = extract<39:32>(v5228)
  t613 = extract<31:24>(v5228)
  t614 = extract<23:16>(v5228)
  t615 = extract<15:8>(v5228)
  t616 = extract<63:56>(v5278)
  t617 = extract<55:48>(v5278)
  t618 = extract<47:40>(v5278)
  t619 = extract<39:32>(v5278)
  t620 = extract<31:24>(v5278)
  t621 = extract<23:16>(v5278)
  t622 = extract<15:8>(v5278)
  t623 = extract<63:56>(v5313)
  t624 = extract<55:48>(v5313)
  t625 = extract<47:40>(v5313)
  t626 = extract<39:32>(v5313)
  t627 = extract<31:24>(v5313)
  t628 = extract<23:16>(v5313)
  t629 = extract<15:8>(v5313)
  t630 = extract<63:56>(v5365)
  t631 = extract<55:48>(v5365)
  t632 = extract<47:40>(v5365)
  t633 = extract<39:32>(v5365)
  t634 = extract<31:24>(v5365)
  t635 = extract<23:16>(v5365)
  t636 = extract<15:8>(v5365)
  t637 = (0x1 | extract<31:0>(v5176))
  t638 = (0x97 & v5402)
  t639 = (v5419 & 0x1)
  t640 = extract<63:56>(v5460)
  t641 = extract<55:48>(v5460)
  t642 = extract<47:40>(v5460)
  t643 = extract<39:32>(v5460)
  t644 = extract<31:24>(v5460)
  t645 = extract<23:16>(v5460)
  t646 = extract<15:8>(v5460)
  t647 = extract<63:56>(v5516)
  t648 = extract<55:48>(v5516)
  t649 = extract<47:40>(v5516)
  t650 = extract<39:32>(v5516)
  t651 = extract<31:24>(v5516)
  t652 = extract<23:16>(v5516)
  t653 = extract<15:8>(v5516)
  t654 = extract<63:56>(v5674)
  t655 = extract<55:48>(v5674)
  t656 = extract<47:40>(v5674)
  t657 = extract<39:32>(v5674)
  t658 = extract<31:24>(v5674)
  t659 = extract<23:16>(v5674)
  t660 = extract<15:8>(v5674)
  t661 = extract<63:56>(v5729)
  t662 = extract<55:48>(v5729)
  t663 = extract<47:40>(v5729)
  t664 = extract<39:32>(v5729)
  t665 = extract<31:24>(v5729)
  t666 = extract<23:16>(v5729)
  t667 = extract<15:8>(v5729)
  t668 = concat(v5252, v5253, v5254, v5255, v5256, v5257, v5258, v5259, v5241, v5242, v5243, v5244, v5245, v5246, v5247, v5248)
  t669 = concat(v5287, v5288, v5289, v5290, v5291, v5292, v5293, v5294, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t670 = concat(v5322, v5323, v5324, v5325, v5326, v5327, v5328, v5329, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t671 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5374, v5375, v5376, v5377, v5378, v5379, v5380, v5381)
  t672 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t673 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t674 = concat(v5525, v5526, v5527, v5528, v5529, v5530, v5531, v5532, v5465, v5466, v5467, v5468, v5469, v5470, v5471, v5472)
  t675 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t676 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t677 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t678 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v2622, v2623, v2624, v2625, v2626, v2627, v2628, v2629)
  t679 = concat(v5683, v5684, v5685, v5686, v5687, v5688, v5689, v5690, v2663, v2664, v2665, v2666, v2667, v2668, v2669, v2670)
  t680 = extract<63:56>(v7013)
  t681 = extract<55:48>(v7013)
  t682 = extract<47:40>(v7013)
  t683 = extract<39:32>(v7013)
  t684 = extract<31:24>(v7013)
  t685 = extract<23:16>(v7013)
  t686 = extract<15:8>(v7013)
  t687 = extract<63:56>(v7034)
  t688 = extract<55:48>(v7034)
  t689 = extract<47:40>(v7034)
  t690 = extract<39:32>(v7034)
  t691 = extract<31:24>(v7034)
  t692 = extract<23:16>(v7034)
  t693 = extract<15:8>(v7034)
  t694 = extract<63:56>(v5953)
  t695 = extract<55:48>(v5953)
  t696 = extract<47:40>(v5953)
  t697 = extract<39:32>(v5953)
  t698 = extract<31:24>(v5953)
  t699 = extract<23:16>(v5953)
  t700 = extract<15:8>(v5953)
  t701 = extract<63:56>(v6990)
  t702 = extract<55:48>(v6990)
  t703 = extract<47:40>(v6990)
  t704 = extract<39:32>(v6990)
  t705 = extract<31:24>(v6990)
  t706 = extract<23:16>(v6990)
  t707 = extract<15:8>(v6990)
  t708 = extract<63:56>(v7106)
  t709 = extract<55:48>(v7106)
  t710 = extract<47:40>(v7106)
  t711 = extract<39:32>(v7106)
  t712 = extract<31:24>(v7106)
  t713 = extract<23:16>(v7106)
  t714 = extract<15:8>(v7106)
  t715 = extract<63:56>(v7119)
  t716 = extract<55:48>(v7119)
  t717 = extract<47:40>(v7119)
  t718 = extract<39:32>(v7119)
  t719 = extract<31:24>(v7119)
  t720 = extract<23:16>(v7119)
  t721 = extract<15:8>(v7119)
  t722 = extract<63:56>(v7132)
  t723 = extract<55:48>(v7132)
  t724 = extract<47:40>(v7132)
  t725 = extract<39:32>(v7132)
  t726 = extract<31:24>(v7132)
  t727 = extract<23:16>(v7132)
  t728 = extract<15:8>(v7132)
  t729 = (v7158 - v7169)
  t730 = extract<63:56>(v7224)
  t731 = extract<55:48>(v7224)
  t732 = extract<47:40>(v7224)
  t733 = extract<39:32>(v7224)
  t734 = extract<31:24>(v7224)
  t735 = extract<23:16>(v7224)
  t736 = extract<15:8>(v7224)
  t737 = extract<63:56>(v7257)
  t738 = extract<55:48>(v7257)
  t739 = extract<47:40>(v7257)
  t740 = extract<39:32>(v7257)
  t741 = extract<31:24>(v7257)
  t742 = extract<23:16>(v7257)
  t743 = extract<15:8>(v7257)
  t744 = extract<63:56>(v7270)
  t745 = extract<55:48>(v7270)
  t746 = extract<47:40>(v7270)
  t747 = extract<39:32>(v7270)
  t748 = extract<31:24>(v7270)
  t749 = extract<23:16>(v7270)
  t750 = extract<15:8>(v7270)
  t751 = extract<63:56>(v7283)
  t752 = extract<55:48>(v7283)
  t753 = extract<47:40>(v7283)
  t754 = extract<39:32>(v7283)
  t755 = extract<31:24>(v7283)
  t756 = extract<23:16>(v7283)
  t757 = extract<15:8>(v7283)
  t758 = extract<63:56>(v7534)
  t759 = extract<55:48>(v7534)
  t760 = extract<47:40>(v7534)
  t761 = extract<39:32>(v7534)
  t762 = extract<31:24>(v7534)
  t763 = extract<23:16>(v7534)
  t764 = extract<15:8>(v7534)
  t765 = extract<63:56>(v7657)
  t766 = extract<55:48>(v7657)
  t767 = extract<47:40>(v7657)
  t768 = extract<39:32>(v7657)
  t769 = extract<31:24>(v7657)
  t770 = extract<23:16>(v7657)
  t771 = extract<15:8>(v7657)
  t772 = extract<63:56>(v7684)
  t773 = extract<55:48>(v7684)
  t774 = extract<47:40>(v7684)
  t775 = extract<39:32>(v7684)
  t776 = extract<31:24>(v7684)
  t777 = extract<23:16>(v7684)
  t778 = extract<15:8>(v7684)
  t779 = extract<63:56>(v7703)
  t780 = extract<55:48>(v7703)
  t781 = extract<47:40>(v7703)
  t782 = extract<39:32>(v7703)
  t783 = extract<31:24>(v7703)
  t784 = extract<23:16>(v7703)
  t785 = extract<15:8>(v7703)
  t786 = extract<63:56>(v7515)
  t787 = extract<55:48>(v7515)
  t788 = extract<47:40>(v7515)
  t789 = extract<39:32>(v7515)
  t790 = extract<31:24>(v7515)
  t791 = extract<23:16>(v7515)
  t792 = extract<15:8>(v7515)
  t793 = zext<?>(v7684)
  t794 = zext<?>(v7703)
  t795 = concat(v7703, v7684)
  t796 = extract<63:56>(v7188)
  t797 = extract<55:48>(v7188)
  t798 = extract<47:40>(v7188)
  t799 = extract<39:32>(v7188)
  t800 = extract<31:24>(v7188)
  t801 = extract<23:16>(v7188)
  t802 = extract<15:8>(v7188)
  t803 = extract<63:56>(v7158)
  t804 = extract<55:48>(v7158)
  t805 = extract<47:40>(v7158)
  t806 = extract<39:32>(v7158)
  t807 = extract<31:24>(v7158)
  t808 = extract<23:16>(v7158)
  t809 = extract<15:8>(v7158)
  t810 = extract<63:56>(v7847)
  t811 = extract<55:48>(v7847)
  t812 = extract<47:40>(v7847)
  t813 = extract<39:32>(v7847)
  t814 = extract<31:24>(v7847)
  t815 = extract<23:16>(v7847)
  t816 = extract<15:8>(v7847)
  t817 = extract<63:56>(v9202)
  t818 = extract<55:48>(v9202)
  t819 = extract<47:40>(v9202)
  t820 = extract<39:32>(v9202)
  t821 = extract<31:24>(v9202)
  t822 = extract<23:16>(v9202)
  t823 = extract<15:8>(v9202)
  t824 = extract<63:56>(v9355)
  t825 = extract<55:48>(v9355)
  t826 = extract<47:40>(v9355)
  t827 = extract<39:32>(v9355)
  t828 = extract<31:24>(v9355)
  t829 = extract<23:16>(v9355)
  t830 = extract<15:8>(v9355)
  t831 = extract<31:0>(v10532)
  t832 = (v10534 & 0xffffff)
  t833 = extract<31:0>((v10532 + v10518))
  t834 = (v10547 & 0xffffff)
  t835 = (v10558 + 0x20)
  t836 = (v10561 & 0xffffff)
  t837 = extract<31:0>(v10580)
  t838 = (v10587 & 0xffffff)
  t839 = (v10539 - v10550)
  t840 = (0xffffffff + extract<31:0>(v10624))
  t841 = extract<31:0>((v10627 + v10580))
  t842 = (v10635 & 0xffffff)
  t843 = (v10570 - v10550)
  t844 = ((v10626 + extract<31:0>(v10580)) + zext<?>(v10648))
  t845 = (0xffff + extract<31:0>(v10683))
  t846 = (v10656 & 0xffffff)
  t847 = (v10590 - v10638)
  t848 = (v10626 & 0xffffff)
  t849 = (extract<31:0>(v10749) & extract<31:0>(v10624))
  t850 = (v10751 | extract<31:0>(v10733))
  t851 = (v10710 - v10638)
  t852 = ((extract<15:0>(v10759) + extract<15:0>(v10699)) + zext<?>(v10769))
  t853 = zext<?>(v10785)
  t854 = (v10823 + 0x30)
  t855 = extract<63:56>(v10837)
  t856 = extract<55:48>(v10837)
  t857 = extract<47:40>(v10837)
  t858 = extract<39:32>(v10837)
  t859 = extract<31:24>(v10837)
  t860 = extract<23:16>(v10837)
  t861 = extract<15:8>(v10837)
  t862 = extract<63:56>(v10870)
  t863 = extract<55:48>(v10870)
  t864 = extract<47:40>(v10870)
  t865 = extract<39:32>(v10870)
  t866 = extract<31:24>(v10870)
  t867 = extract<23:16>(v10870)
  t868 = extract<15:8>(v10870)
  t869 = (v10826 & 0xffffff)
  t870 = (v10887 - v10550)
  t871 = ((v10626 + extract<31:0>(v10580)) + zext<?>(v10897))
  t872 = (v10903 & 0xffffff)
  t873 = (v10928 - v10638)
  t874 = ((extract<15:0>(v10759) + extract<15:0>(v10699)) + zext<?>(v10938))
  t875 = zext<?>(v10958)
  t876 = extract<63:56>(v10976)
  t877 = extract<55:48>(v10976)
  t878 = extract<47:40>(v10976)
  t879 = extract<39:32>(v10976)
  t880 = extract<31:24>(v10976)
  t881 = extract<23:16>(v10976)
  t882 = extract<15:8>(v10976)
  t883 = extract<31:0>(v11577)
  t884 = (v11579 & extract<31:0>(v11582))
  t885 = extract<63:56>(v11585)
  t886 = extract<55:48>(v11585)
  t887 = extract<47:40>(v11585)
  t888 = extract<39:32>(v11585)
  t889 = extract<31:24>(v11584)
  t890 = extract<23:16>(v11584)
  t891 = extract<15:8>(v11584)
  t892 = extract<63:56>(v11808)
  t893 = extract<55:48>(v11808)
  t894 = extract<47:40>(v11808)
  t895 = extract<39:32>(v11808)
  t896 = extract<31:24>(v11808)
  t897 = extract<23:16>(v11808)
  t898 = extract<15:8>(v11808)
  t899 = extract<63:56>(v12069)
  t900 = extract<55:48>(v12069)
  t901 = extract<47:40>(v12069)
  t902 = extract<39:32>(v12069)
  t903 = extract<31:24>(v12069)
  t904 = extract<23:16>(v12069)
  t905 = extract<15:8>(v12069)
  t906 = (0x1 & (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0))
  t907 = zext<?>(v12150)
  t908 = extract<63:56>(v12152)
  t909 = extract<55:48>(v12152)
  t910 = extract<47:40>(v12152)
  t911 = extract<39:32>(v12152)
  t912 = extract<31:24>(v12151)
  t913 = extract<23:16>(v12151)
  t914 = extract<15:8>(v12151)
  t915 = (0x1 & extract<31:0>(v12141))
  t916 = extract<63:56>(v12200)
  t917 = extract<55:48>(v12200)
  t918 = extract<47:40>(v12200)
  t919 = extract<39:32>(v12200)
  t920 = extract<31:24>(v12199)
  t921 = extract<23:16>(v12199)
  t922 = extract<15:8>(v12199)
  t923 = extract<63:56>(v12224)
  t924 = extract<55:48>(v12224)
  t925 = extract<47:40>(v12224)
  t926 = extract<39:32>(v12224)
  t927 = extract<31:24>(v12224)
  t928 = extract<23:16>(v12224)
  t929 = extract<15:8>(v12224)
  t930 = extract<63:56>(v12270)
  t931 = extract<55:48>(v12270)
  t932 = extract<47:40>(v12270)
  t933 = extract<39:32>(v12270)
  t934 = extract<63:56>(v12295)
  t935 = extract<55:48>(v12295)
  t936 = extract<47:40>(v12295)
  t937 = extract<39:32>(v12295)
  t938 = extract<31:24>(v12295)
  t939 = extract<23:16>(v12295)
  t940 = extract<15:8>(v12295)
  t941 = extract<63:56>(v12317)
  t942 = extract<55:48>(v12317)
  t943 = extract<47:40>(v12317)
  t944 = extract<39:32>(v12317)
  t945 = extract<31:24>(v12317)
  t946 = extract<23:16>(v12317)
  t947 = extract<15:8>(v12317)
  t948 = extract<31:0>(v7270)
  t949 = extract<31:0>(v12955)
  t950 = (v12957 & 0x34abf6)
  t951 = (v12960 + v12960)
  t952 = extract<31:0>((v12955 + v12953))
  t953 = (v12977 & 0xffffff)
  t954 = -(v12968)
  t955 = extract<31:0>((v12955 + v12989))
  t956 = (v12997 + 0x34abf6)
  t957 = (v13000 & 0xffffff)
  t958 = (extract<31:0>(v13028) & 0xffdda9f8)
  t959 = (v12980 - 0x34abf6)
  t960 = (v13009 - v12980)
  t961 = (extract<31:0>(v13019) + extract<31:0>(v13058))
  t962 = extract<31:0>((v13078 + v13086))
  t963 = (v13088 - v13035)
  t964 = (v13093 - extract<31:0>(v13075))
  t965 = (v13088 & 0xffffff)
  t966 = (v13102 & 0xffffff)
  t967 = (extract<31:0>(v13154) & 0x4106)
  t968 = (v13129 - 0x6ed4fc)
  t969 = (v13077 & 0xffffff)
  t970 = (extract<31:0>(v13200) & extract<31:0>(v13058))
  t971 = (v13202 | extract<31:0>(v13184))
  t972 = (v13137 - v13129)
  t973 = extract<63:56>(v13235)
  t974 = extract<55:48>(v13235)
  t975 = extract<47:40>(v13235)
  t976 = extract<39:32>(v13235)
  t977 = extract<31:24>(v13235)
  t978 = extract<23:16>(v13235)
  t979 = extract<15:8>(v13235)
  t980 = extract<63:56>(v13248)
  t981 = extract<55:48>(v13248)
  t982 = extract<47:40>(v13248)
  t983 = extract<39:32>(v13248)
  t984 = extract<31:24>(v13248)
  t985 = extract<23:16>(v13248)
  t986 = extract<15:8>(v13248)
  t987 = extract<63:56>(v12912)
  t988 = extract<55:48>(v12912)
  t989 = extract<47:40>(v12912)
  t990 = extract<39:32>(v12912)
  t991 = extract<31:24>(v12912)
  t992 = extract<23:16>(v12912)
  t993 = extract<15:8>(v12912)
  t994 = (v13035 | extract<31:0>(v13075))
  t995 = -(v13276)
  t996 = (v13284 & 0xffffff)
  t997 = (extract<31:0>(v13307) & extract<31:0>(v13075))
  t998 = (v13309 | extract<31:0>(v13274))
  t999 = (v13317 | v13161)
  t1000 = (v13210 + extract<31:0>(v13147))
  t1001 = (v13333 - v13325)
  t1002 = (v13342 + 0xffffa083)
  t1003 = extract<63:56>(v13495)
  t1004 = extract<55:48>(v13495)
  t1005 = extract<47:40>(v13495)
  t1006 = extract<39:32>(v13495)
  t1007 = extract<31:24>(v13495)
  t1008 = extract<23:16>(v13495)
  t1009 = extract<15:8>(v13495)
  t1010 = extract<63:56>(v13799)
  t1011 = extract<55:48>(v13799)
  t1012 = extract<47:40>(v13799)
  t1013 = extract<39:32>(v13799)
  t1014 = extract<31:24>(v13799)
  t1015 = extract<23:16>(v13799)
  t1016 = extract<15:8>(v13799)
  t1017 = extract<63:56>(v13892)
  t1018 = extract<55:48>(v13892)
  t1019 = extract<47:40>(v13892)
  t1020 = extract<39:32>(v13892)
  t1021 = extract<31:24>(v13892)
  t1022 = extract<23:16>(v13892)
  t1023 = extract<15:8>(v13892)
  t1024 = (extract<31:0>(v13922) << 0xc)
  t1025 = extract<31:0>((v13925 + v13915))
  t1026 = (v13924 & extract<31:0>(v13915))
  t1027 = (v13932 - v13935)
  t1028 = extract<63:56>(v14169)
  t1029 = extract<55:48>(v14169)
  t1030 = extract<47:40>(v14169)
  t1031 = extract<39:32>(v14169)
  t1032 = extract<31:24>(v14169)
  t1033 = extract<23:16>(v14169)
  t1034 = extract<15:8>(v14169)
  t1035 = extract<63:56>(v14294)
  t1036 = extract<55:48>(v14294)
  t1037 = extract<47:40>(v14294)
  t1038 = extract<39:32>(v14294)
  t1039 = extract<31:24>(v14294)
  t1040 = extract<23:16>(v14294)
  t1041 = extract<15:8>(v14294)
  t1042 = (0x1 & extract<31:0>(v14510))
  t1043 = (0x1 & v14539)
  t1044 = (v14547 | v11584)
  t1045 = (v14572 | v14562)
  t1046 = extract<63:56>(v14457)
  t1047 = extract<55:48>(v14457)
  t1048 = extract<47:40>(v14457)
  t1049 = extract<39:32>(v14457)
  t1050 = extract<31:24>(v14457)
  t1051 = extract<23:16>(v14457)
  t1052 = extract<15:8>(v14457)
  t1053 = extract<63:56>(v14615)
  t1054 = extract<55:48>(v14615)
  t1055 = extract<47:40>(v14615)
  t1056 = extract<39:32>(v14615)
  t1057 = extract<31:24>(v14615)
  t1058 = extract<23:16>(v14615)
  t1059 = extract<15:8>(v14615)
  t1060 = extract<63:56>(v14607)
  t1061 = extract<55:48>(v14607)
  t1062 = extract<47:40>(v14607)
  t1063 = extract<39:32>(v14607)
  t1064 = extract<31:24>(v14607)
  t1065 = extract<23:16>(v14607)
  t1066 = extract<15:8>(v14607)
  t1067 = extract<63:56>(v14798)
  t1068 = extract<55:48>(v14798)
  t1069 = extract<47:40>(v14798)
  t1070 = extract<39:32>(v14798)
  t1071 = extract<31:24>(v14798)
  t1072 = extract<23:16>(v14798)
  t1073 = extract<15:8>(v14798)
  t1074 = extract<63:56>(v14827)
  t1075 = extract<55:48>(v14827)
  t1076 = extract<47:40>(v14827)
  t1077 = extract<39:32>(v14827)
  t1078 = extract<31:24>(v14827)
  t1079 = extract<23:16>(v14827)
  t1080 = extract<15:8>(v14827)
  t1081 = concat(v14635, v14636, v14637, v14638, v14639, v14640, v14641, v14642, v14646, v14647, v14648, v14649, v14650, v14651, v14652, v14653)
  t1082 = extract<7:0>(v15068)
  t1083 = (0x2 * extract<7:0>(v15068))
  t1084 = (0x3 * extract<7:0>(v15068))
  t1085 = (0x4 * extract<7:0>(v15068))
  t1086 = (0x5 * extract<7:0>(v15068))
  t1087 = (0x6 * extract<7:0>(v15068))
  t1088 = (0x7 * extract<7:0>(v15068))
  t1089 = (0x8 * extract<7:0>(v15068))
  t1090 = (0x9 * extract<7:0>(v15068))
  t1091 = (0xa * extract<7:0>(v15068))
  t1092 = (0xb * extract<7:0>(v15068))
  t1093 = (0xc * extract<7:0>(v15068))
  t1094 = (0xd * extract<7:0>(v15068))
  t1095 = (0xe * extract<7:0>(v15068))
  t1096 = (0xf * extract<7:0>(v15068))
  t1097 = (0x10 * extract<7:0>(v15068))
  t1098 = (0x11 * extract<7:0>(v15068))
  t1099 = (0x12 * extract<7:0>(v15068))
  t1100 = (0x13 * extract<7:0>(v15068))
  t1101 = (0x14 * extract<7:0>(v15068))
  t1102 = (0x15 * extract<7:0>(v15068))
  t1103 = (0x16 * extract<7:0>(v15068))
  t1104 = (0x17 * extract<7:0>(v15068))
  t1105 = (0x18 * extract<7:0>(v15068))
  t1106 = (0x19 * extract<7:0>(v15068))
  t1107 = (0x1a * extract<7:0>(v15068))
  t1108 = (0x1b * extract<7:0>(v15068))
  t1109 = (0x1c * extract<7:0>(v15068))
  t1110 = (0x1d * extract<7:0>(v15068))
  t1111 = (0x1e * extract<7:0>(v15068))
  t1112 = (0x1f * extract<7:0>(v15068))
  t1113 = (0x20 * extract<7:0>(v15068))
  t1114 = (0x21 * extract<7:0>(v15068))
  t1115 = (0x22 * extract<7:0>(v15068))
  t1116 = (0x23 * extract<7:0>(v15068))
  t1117 = (0x24 * extract<7:0>(v15068))
  t1118 = (0x25 * extract<7:0>(v15068))
  t1119 = (0x26 * extract<7:0>(v15068))
  t1120 = (0x27 * extract<7:0>(v15068))
  t1121 = (0x28 * extract<7:0>(v15068))
  t1122 = (0x29 * extract<7:0>(v15068))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ab0e3f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ddc15c: mov rbp, rsp
    rbp = v2770;

    // 0x180ddc166: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ddc16e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ddc177: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180ddc199: seta r15b
    r15 = t1;

    // 0x180ddc1af: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180ddc1da: mov rdi, rdx
    rdi = v2889;

    // 0x180ddc1ed: imul r8, rcx
    r8 = v2909;

    // 0x180ddc22b: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x180ddc237: xor r10, qword ptr [r12 + 0x120]
    r10 = t2;

    // 0x180ddc246: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180ddc24f: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x180ddc25b: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180ddc267: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180ddc27d: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180ddc2a0: mov rdi, rdx
    rdi = v2889;

    // 0x180ddc2b3: imul r8, rcx
    r8 = v3105;

    // 0x180ddc2e1: imul r8, rcx
    r8 = v3163;

    // 0x180ddc2f5: mov r9, r12
    r9 = v3069;

    // 0x180ddc2f8: xor r9, rdx
    r9 = v3191;

    // 0x180ddc2ff: mov rcx, r9
    rcx = v3202;

    // 0x180ddc306: mov r8, r9
    r8 = v3202;

    // 0x180ddc31d: mov r10, r12
    r10 = v3069;

    // 0x180ddc320: xor r10, r9
    r10 = v3238;

    // 0x180ddc327: mov rcx, r10
    rcx = v3249;

    // 0x180ddc32e: mov rbx, r10
    rbx = v3249;

    // 0x180ddc343: mov r14, rbx
    r14 = v3289;

    // 0x180ddc350: mov r9, r12
    r9 = v3069;

    // 0x180ddc353: xor r9, rdx
    r9 = v3295;

    // 0x180ddc35a: mov rcx, r9
    rcx = v3306;

    // 0x180ddc361: mov rbx, r9
    rbx = v3306;

    // 0x180ddc38c: mov r9, r12
    r9 = v3069;

    // 0x180ddc38f: xor r9, rdx
    r9 = v3362;

    // 0x180ddc396: mov rcx, r9
    rcx = v3373;

    // 0x180ddc39d: mov rbx, r9
    rbx = v3373;

    // 0x180ddc3e4: mov r10, r12
    r10 = v3069;

    // 0x180ddc3e7: xor r10, r9
    r10 = v3473;

    // 0x180ddc3ee: mov rcx, r10
    rcx = v3484;

    // 0x180ddc3f5: mov r14, r10
    r14 = v3484;

    // 0x180ddc420: mov rcx, qword ptr [rcx + rsi]
    rcx = v2948;

    // 0x180ddc432: mov rsi, qword ptr [rcx + rdi]
    rsi = v2948;

    // 0x180ddc440: mov r14, rcx
    r14 = v3564;

    // 0x180ddc454: mov rbx, rsi
    rbx = v3558;

    // 0x180ddc457: mov r8, rsi
    r8 = v3558;

    // 0x180ddc461: mov rcx, r8
    rcx = v3597;

    // 0x180ddc468: mov rsi, r8
    rsi = v3597;

    // 0x180ddc47f: mov r10, rbx
    r10 = v3586;

    // 0x180ddc489: mov rcx, r10
    rcx = v3644;

    // 0x180ddc490: mov r8, r10
    r8 = v3644;

    // 0x180ddc4b2: mov r9, rbx
    r9 = v3586;

    // 0x180ddc4b5: mov r13, rbx
    r13 = v3586;

    // 0x180ddc4bf: mov rcx, r9
    rcx = v3708;

    // 0x180ddc4c6: mov r10, r9
    r10 = v3708;

    // 0x180ddc4dd: mov r8, rcx
    r8 = v3739;

    // 0x180ddc519: sub rdi, rdx
    rdi = v3821;

    // 0x180ddc51c: imul rdi, rcx
    rdi = v3823;

    // 0x180ddc520: mov rcx, r8
    rcx = v3746;

    // 0x180ddc533: mov r9, r13
    r9 = v3699;

    // 0x180ddc544: mov rcx, r9
    rcx = v3868;

    // 0x180ddc54b: mov r10, r9
    r10 = v3868;

    // 0x180ddc577: mov r10, rcx
    r10 = v3949;

    // 0x180ddc584: mov r9, r13
    r9 = v3699;

    // 0x180ddc58e: mov rcx, r9
    rcx = v3964;

    // 0x180ddc595: mov rbx, r9
    rbx = v3964;

    // 0x180ddc5ba: add rdi, rdx
    rdi = v3831;

    // 0x180ddc5bd: mov rax, rbx
    rax = v4024;

    // 0x180ddc5d4: add r9, rdi
    r9 = v4042;

    // 0x180ddc5e1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3032;

    // 0x180ddc5e5: mov r8, rdi
    r8 = v4084;

    // 0x180ddc5e8: xor r8, rsi
    r8 = t3;

    // 0x180ddc5eb: imul r8, rsi
    r8 = t4;

    // 0x180ddc5ef: mov rcx, r8
    rcx = v4095;

    // 0x180ddc5f2: shr rcx, 0x3c
    rcx = t5;

    // 0x180ddc5f6: mov rax, r8
    rax = v4095;

    // 0x180ddc5f9: shr rax, 0x20
    rax = t6;

    // 0x180ddc5fd: shr rax, cl
    rax = t7;

    // 0x180ddc60a: mov r10, rdi
    r10 = v4084;

    // 0x180ddc60d: mov rbx, rdi
    rbx = v4084;

    // 0x180ddc610: xor r10, rdx
    r10 = t8;

    // 0x180ddc613: imul r10, rdx
    r10 = t9;

    // 0x180ddc617: mov rcx, r10
    rcx = v4137;

    // 0x180ddc61a: shr rcx, 0x3c
    rcx = t10;

    // 0x180ddc61e: mov rdi, r10
    rdi = v4137;

    // 0x180ddc621: shr rdi, 0x20
    rdi = t11;

    // 0x180ddc625: shr rdi, cl
    rdi = t12;

    // 0x180ddc628: xor rax, r8
    rax = t13;

    // 0x180ddc62b: imul rax, rsi
    rax = t14;

    // 0x180ddc62f: xor rdi, r10
    rdi = t15;

    // 0x180ddc632: imul rdi, rdx
    rdi = t16;

    // 0x180ddc636: xor rax, rdi
    rax = t17;

    // 0x180ddc643: xor rsi, rax
    rsi = t18;

    // 0x180ddc650: mov r10, rbx
    r10 = v4128;

    // 0x180ddc653: mov rdx, rbx
    rdx = v4128;

    // 0x180ddc656: xor rdx, rax
    rdx = t19;

    // 0x180ddc659: imul rdx, rax
    rdx = t20;

    // 0x180ddc65d: mov rcx, rdx
    rcx = v4217;

    // 0x180ddc660: shr rcx, 0x3c
    rcx = t21;

    // 0x180ddc664: mov r8, rdx
    r8 = v4217;

    // 0x180ddc667: shr r8, 0x20
    r8 = t22;

    // 0x180ddc66b: shr r8, cl
    r8 = t23;

    // 0x180ddc66e: xor r8, rdx
    r8 = t24;

    // 0x180ddc671: imul r8, rax
    r8 = t25;

    // 0x180ddc675: xor r8, rdi
    r8 = t26;

    // 0x180ddc682: xor rax, r8
    rax = t27;

    // 0x180ddc6a2: imul r8, rcx
    r8 = v4284;

    // 0x180ddc6a6: or rax, rsi
    rax = t28;

    // 0x180ddc6a9: sete al
    rax = t29;

    // 0x180ddc6b6: mov rsi, rbx
    rsi = v4128;

    // 0x180ddc6b9: xor rsi, rdx
    rsi = t30;

    // 0x180ddc6bc: imul rsi, rdx
    rsi = t31;

    // 0x180ddc6c0: mov rcx, rsi
    rcx = v4329;

    // 0x180ddc6c3: shr rcx, 0x3c
    rcx = t32;

    // 0x180ddc6c7: mov rbx, rsi
    rbx = v4329;

    // 0x180ddc6ca: shr rbx, 0x20
    rbx = t33;

    // 0x180ddc6ce: shr rbx, cl
    rbx = t34;

    // 0x180ddc6d1: xor rbx, rsi
    rbx = t35;

    // 0x180ddc6d4: imul rbx, rdx
    rbx = t36;

    // 0x180ddc6d8: and al, r15b
    rax = t37;

    // 0x180ddc6db: xor rbx, rdi
    rbx = t38;

    // 0x180ddc6f0: sete cl
    rcx = t39;

    // 0x180ddc6f3: movzx eax, al
    rax = t40;

    // 0x180ddc6f6: and ecx, eax
    rcx = t41;

    // 0x180ddc6f8: mov rbx, rcx
    rbx = v4402;

    // 0x180ddc709: mov rdx, r10
    rdx = v4206;

    // 0x180ddc70c: xor rdx, rax
    rdx = t42;

    // 0x180ddc70f: imul rdx, rax
    rdx = t43;

    // 0x180ddc713: mov rcx, rdx
    rcx = v4433;

    // 0x180ddc716: shr rcx, 0x3c
    rcx = t44;

    // 0x180ddc71a: mov rsi, rdx
    rsi = v4433;

    // 0x180ddc71d: shr rsi, 0x20
    rsi = t45;

    // 0x180ddc721: shr rsi, cl
    rsi = t46;

    // 0x180ddc724: xor rsi, rdx
    rsi = t47;

    // 0x180ddc727: imul rsi, rax
    rsi = t48;

    // 0x180ddc72b: xor rsi, rdi
    rsi = t49;

    // 0x180ddc72e: mov rax, rsi
    rax = v4473;

    // 0x180ddc731: sub rax, r9
    rax = t50;

    // 0x180ddc734: sub rax, r8
    rax = t51;

    // 0x180ddc741: add r14, rax
    r14 = t52;

    // 0x180ddc744: imul r14, rbx
    r14 = t53;

    // 0x180ddc785: mov rbx, r12
    rbx = v3069;

    // 0x180ddc788: xor rbx, rdi
    rbx = v4574;

    // 0x180ddc78f: mov rcx, rbx
    rcx = v4585;

    // 0x180ddc796: mov rax, rbx
    rax = v4585;

    // 0x180ddc7aa: mov r15, r12
    r15 = v3069;

    // 0x180ddc7ad: xor r15, rdx
    r15 = v4614;

    // 0x180ddc7b4: mov rcx, r15
    rcx = v4625;

    // 0x180ddc7bb: mov r11, r15
    r11 = v4625;

    // 0x180ddc7ed: mov r11, r12
    r11 = v3069;

    // 0x180ddc7f0: xor r11, rdx
    r11 = v4692;

    // 0x180ddc7f7: mov rcx, r11
    rcx = v4703;

    // 0x180ddc7fe: mov rbx, r11
    rbx = v4703;

    // 0x180ddc82c: xor r12, rdi
    r12 = v4766;

    // 0x180ddc833: mov rcx, r12
    rcx = v4775;

    // 0x180ddc83a: mov r11, r12
    r11 = v4775;

    // 0x180ddc841: shr r11, cl
    r11 = v4790;

    // 0x180ddc85b: mov r11, qword ptr [rbp - 0x68]
    r11 = v2818;

    // 0x180ddc86a: add rdi, r14
    rdi = t54;

    // 0x180ddc86d: neg rdi
    rdi = t55;

    // 0x180ddc878: mov r15, rdi
    r15 = v4852;

    // 0x180ddc88d: mov r10, rax
    r10 = v4890;

    // 0x180ddc894: sub rdi, r15
    rdi = v4852;

    // 0x180ddc8a1: add rax, rdi
    rax = t56;

    // 0x180ddc8a4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x180ddc8ae: add r9, r14
    r9 = t57;

    // 0x180ddc8b1: add r9, r15
    r9 = v4946;

    // 0x180ddc8be: add rdx, r9
    rdx = t58;

    // 0x180ddc8c5: add rdx, rax
    rdx = v4964;

    // 0x180ddc8cc: mov rax, qword ptr [rbp - 0x78]
    rax = v3931;

    // 0x180ddc8d4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x180ddc8d8: sub rdx, qword ptr [rbp - 0x40]
    rdx = t59;

    // 0x180ddc8e0: mov r14b, byte ptr [rbp - 2]
    r14 = t60;

    // 0x180ddc8e4: mov r10d, r14d
    r10 = t61;

    // 0x180ddc8e7: or r10b, r12b
    r10 = t62;

    // 0x180ddc902: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3429;

    // 0x180ddc916: mov r15, qword ptr [rbp - 0x38]
    r15 = v3995;

    // 0x180ddc91a: mov r13, r15
    r13 = v5083;

    // 0x180ddc91d: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3803;

    // 0x180ddc924: or r13, rbx
    r13 = v5087;

    // 0x180ddc927: imul rax, r13
    rax = v5075;

    // 0x180ddc92b: mov r9, qword ptr [rbp - 0x58]
    r9 = v3006;

    // 0x180ddc932: mov rdx, r9
    rdx = v5102;

    // 0x180ddc945: add r9, rsi
    r9 = t63;

    // 0x180ddc948: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4292;

    // 0x180ddc94f: imul rdi, rsi
    rdi = v5122;

    // 0x180ddc953: sub r9, rax
    r9 = t64;

    // 0x180ddc956: sub r9, rdi
    r9 = t65;

    // 0x180ddc963: add rdx, r9
    rdx = t66;

    // 0x180ddc966: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4402;

    // 0x180ddc96a: imul rdx, rcx
    rdx = t67;

    // 0x180ddc96e: or rcx, rsi
    rcx = t68;

    // 0x180ddc977: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4860;

    // 0x180ddc97b: mov r14, qword ptr [rbp - 0x18]
    r14 = v4890;

    // 0x180ddc97f: or rsi, r14
    rsi = v5199;

    // 0x180ddc982: or rsi, rcx
    rsi = v5176;

    // 0x180ddc989: or rsi, r8
    rsi = v5208;

    // 0x180ddc98c: imul rsi, qword ptr [rbp - 0x10]
    rsi = t69;

    // 0x180ddc991: add rsi, qword ptr [rbp - 0x40]
    rsi = t70;

    // 0x180ddc995: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2673;

    // 0x180ddc99c: mov r8, qword ptr [rbp - 0x28]
    r8 = v4976;

    // 0x180ddc9a7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2988;

    // 0x180ddc9ae: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2975;

    // 0x180ddc9b5: sub rsi, r8
    rsi = t71;

    // 0x180ddc9bc: add rsi, r8
    rsi = v5264;

    // 0x180ddc9c3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2805;

    // 0x180ddc9c7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3019;

    // 0x180ddc9ce: sub rsi, r8
    rsi = t72;

    // 0x180ddc9d5: add rsi, r8
    rsi = v5299;

    // 0x180ddc9e9: mov r9, qword ptr [rbp - 0x30]
    r9 = v3032;

    // 0x180ddc9ed: sub rsi, r9
    rsi = t73;

    // 0x180ddc9fa: add r8, rsi
    r8 = t74;

    // 0x180ddca01: add r8, r9
    r8 = v5341;

    // 0x180ddca11: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3564;

    // 0x180ddca1a: or esi, ecx
    rsi = t75;

    // 0x180ddca1c: or esi, r15d
    rsi = t75;

    // 0x180ddca23: and r8d, esi
    r8 = t76;

    // 0x180ddca26: and r8d, 1
    r8 = t77;

    // 0x180ddca2a: or r8d, r14d
    r8 = t77;

    // 0x180ddca37: imul rsi, r8
    rsi = t78;

    // 0x180ddca45: add r8, rsi
    r8 = t79;

    // 0x180ddca48: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2860;

    // 0x180ddca4f: imul r8, r9
    r8 = t80;

    // 0x180ddca67: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3045;

    // 0x180ddca6e: sub r9, r8
    r9 = t81;

    // 0x180ddca71: add r9, rsi
    r9 = t82;

    // 0x180ddca7e: add rsi, r9
    rsi = t83;

    // 0x180ddca85: add rsi, r8
    rsi = v5484;

    // 0x180ddca99: mov r12, qword ptr [rbp - 0x50]
    r12 = v2792;

    // 0x180ddcaa4: mov r14, rbx
    r14 = v5393;

    // 0x180ddcaa7: lea r8, [r12 + rsi]
    r8 = v5537;

    // 0x180ddcaab: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3699;

    // 0x180ddcacf: imul r9, r13
    r9 = v5567;

    // 0x180ddcae6: add rsi, r9
    rsi = v5584;

    // 0x180ddcaec: imul r15, rcx
    r15 = t84;

    // 0x180ddcaf0: add rsi, r15
    rsi = t85;

    // 0x180ddcaf3: add r9, r15
    r9 = t86;

    // 0x180ddcb00: add r8, r9
    r8 = t87;

    // 0x180ddcb03: neg rsi
    rsi = t88;

    // 0x180ddcb06: mov r11, qword ptr [rbp - 0x20]
    r11 = v4860;

    // 0x180ddcb0e: add r8, rsi
    r8 = v5652;

    // 0x180ddcb18: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3429;

    // 0x180ddcb32: add rax, rdx
    rax = t89;

    // 0x180ddcb52: mov r9, qword ptr [rbp - 0x58]
    r9 = v3006;

    // 0x180ddcb66: add rdx, rax
    rdx = v5774;

    // 0x180ddcb96: add rsi, rdx
    rsi = v5813;

    // 0x180ddcb99: imul rsi, r13
    rsi = v5815;

    // 0x180ddcbad: imul rdi, rcx
    rdi = t90;

    // 0x180ddcbb1: sub rdx, rdi
    rdx = t91;

    // 0x180ddcbb4: mov rcx, r11
    rcx = v5668;

    // 0x180ddcbbb: sub rdx, rcx
    rdx = v5849;

    // 0x180ddcbc8: add r8, rdx
    r8 = t92;

    // 0x180ddcbd0: add rax, r9
    rax = v5762;

    // 0x180ddcbd6: add rax, rdi
    rax = t93;

    // 0x180ddcbd9: add rax, rcx
    rax = v5901;

    // 0x180ddcbdc: add rax, r8
    rax = v5909;

    // 0x180ddcbe9: add rcx, rax
    rcx = t94;

    // 0x180ddcbec: add rcx, qword ptr [rbp - 0x28]
    rcx = t95;

    // 0x180ddcbf0: mov r12, r10
    r12 = v5236;

    // 0x180ddcbfa: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5674;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5729;

    // 0x18039059f: mov rsp, r12
    rsp = v5943;

    // 0x1803905a2: lea rdx, [r12 + rax]
    rdx = t96;

    // 0x1803905bf: add rsp, rax
    rsp = t97;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t98;
    zmm0 = t99;
    zmm0 = t100;
    zmm0 = t101;
    zmm0 = t102;
    zmm0 = t103;
    zmm0 = t104;
    zmm0 = t105;
    zmm0 = t106;
    zmm0 = t107;
    zmm0 = t108;
    zmm0 = t109;

    // 0x1803905d6: mov r12, rsp
    r12 = v5975;

    // 0x1803905d9: and rsp, 0xfffffffffffffff0
    rsp = t110;

    // 0x1803905dd: sub rsp, 8
    rsp = t111;

    // 0x18084a572: mov rax, qword ptr [r12]
    rax = v5238;

    // 0x18084a580: add rcx, rax
    rcx = t112;

    // 0x18084a591: add rdx, rax
    rdx = t113;

    // 0x18084a59c: add rcx, qword ptr [r12 + 0x50]
    rcx = t114;

    // 0x18084a5ab: add rax, rcx
    rax = t115;

    // 0x1810faf95: push rbp
    rsp = t116;

    // 0x1810faf96: mov rbp, rsp
    rbp = v7073;

    // 0x1810faf99: sub rsp, 0x1a0
    rsp = t117;

    // 0x1810fafa7: mov rax, qword ptr [r12]
    rax = v7013;

    // 0x1810fafb2: mov rdi, qword ptr [r12 + 8]
    rdi = v5228;

    // 0x1810fafbe: mov rax, qword ptr [r12 + 0x38]
    rax = v5278;

    // 0x1810fafd6: mov r10, qword ptr [r12 + 0x198]
    r10 = v7034;

    // 0x1810fafe8: xor rcx, r10
    rcx = t118;

    // 0x1810faffb: seta r13b
    r13 = t119;

    // 0x1810fafff: mov r14, qword ptr [r12 + 0xc0]
    r14 = v5460;

    // 0x1810fb007: lea rdx, [rbp - 0x1a0]
    rdx = t120;

    // 0x1810fb00e: mov rax, rdx
    rax = v7190;

    // 0x1810fb011: mov r11, rdx
    r11 = v7190;

    // 0x1810fb014: sub rax, r14
    rax = t121;

    // 0x1810fb017: mov rdx, rax
    rdx = v7196;

    // 0x1810fb01a: sub rdx, rcx
    rdx = t122;

    // 0x1810fb027: add rsi, rdx
    rsi = t123;

    // 0x1810fb02a: mov rdx, qword ptr [r12 + 0x78]
    rdx = v5313;

    // 0x1810fb036: imul rsi, r13
    rsi = t124;

    // 0x1810fb03a: add rcx, r14
    rcx = t125;

    // 0x1810fb03d: add rcx, rsi
    rcx = t126;

    // 0x1810fb040: mov rdx, qword ptr [r12 + 0x80]
    rdx = v5365;

    // 0x1810fb04f: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v5516;

    // 0x1810fb05e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1810fb0c1: xor rcx, r10
    rcx = t127;

    // 0x1810fb0c4: mov rdx, rax
    rdx = v7196;

    // 0x1810fb0c7: sub rdx, rcx
    rdx = t128;

    // 0x1810fb0d4: add rsi, rdx
    rsi = t129;

    // 0x1810fb0d7: imul rsi, r13
    rsi = t130;

    // 0x1810fb0db: add rcx, r14
    rcx = t131;

    // 0x1810fb0de: add rcx, rsi
    rcx = t132;

    // 0x1810fb0f9: xor rcx, r10
    rcx = t133;

    // 0x1810fb0fc: mov rdx, rax
    rdx = v7196;

    // 0x1810fb0ff: sub rdx, rcx
    rdx = t134;

    // 0x1810fb10c: add rsi, rdx
    rsi = t135;

    // 0x1810fb10f: imul rsi, r13
    rsi = t136;

    // 0x1810fb113: add rcx, r14
    rcx = t137;

    // 0x1810fb116: add rcx, rsi
    rcx = t138;

    // 0x1810fb131: xor rdx, r10
    rdx = t139;

    // 0x1810fb134: mov rcx, rax
    rcx = v7196;

    // 0x1810fb137: sub rcx, rdx
    rcx = t140;

    // 0x1810fb144: add rsi, rcx
    rsi = t141;

    // 0x1810fb151: add rcx, r14
    rcx = t142;

    // 0x1810fb154: add rcx, rdx
    rcx = t143;

    // 0x1810fb161: xor rdx, r10
    rdx = t144;

    // 0x1810fb16e: add rdi, rdx
    rdi = t145;

    // 0x1810fb171: imul rsi, r13
    rsi = t146;

    // 0x1810fb183: xor rsi, r10
    rsi = t147;

    // 0x1810fb186: add rsi, r8
    rsi = t148;

    // 0x1810fb189: mov rdi, r11
    rdi = v7194;

    // 0x1810fb18c: sub rdi, rsi
    rdi = t149;

    // 0x1810fb199: add rdx, rdi
    rdx = t150;

    // 0x1810fb19c: imul rdx, r13
    rdx = t151;

    // 0x1810fb1a0: add rdx, rsi
    rdx = t152;

    // 0x1810fb1ad: xor rsi, r10
    rsi = t153;

    // 0x1810fb1b0: mov rdi, rax
    rdi = v7196;

    // 0x1810fb1b3: sub rdi, rsi
    rdi = t154;

    // 0x1810fb1c0: add r8, rdi
    r8 = t155;

    // 0x1810fb1c3: imul r8, r13
    r8 = t156;

    // 0x1810fb1c7: add rsi, r14
    rsi = t157;

    // 0x1810fb1ca: add rsi, r8
    rsi = t158;

    // 0x1810fb1d7: xor rdi, r10
    rdi = t159;

    // 0x1810fb1ee: add r9, rdi
    r9 = t160;

    // 0x1810fb1f8: adc r8, -1
    r8 = t161;

    // 0x1810fb211: movq xmm0, r9
    zmm0 = t162;

    // 0x1810fb216: movq xmm1, r8
    zmm1 = t163;

    // 0x1810fb21b: punpcklqdq xmm0, xmm1
    zmm0 = t164;

    // 0x1810fb238: xor rdi, r10
    rdi = t165;

    // 0x1810fb23b: sub rax, rdi
    rax = t166;

    // 0x1810fb248: add rcx, rax
    rcx = t167;

    // 0x1810fb24b: imul rcx, r13
    rcx = t168;

    // 0x1810fb24f: add rdi, r14
    rdi = t169;

    // 0x1810fb259: add rdi, rcx
    rdi = t170;

    // 0x1810fb266: xor rax, r10
    rax = t171;

    // 0x1810fb269: mov r11, r10
    r11 = v7158;

    // 0x1810fb27a: add r8, rax
    r8 = t172;

    // 0x1810fb294: mov rcx, r12
    rcx = v7474;

    // 0x1810fb2be: or rax, r9
    rax = v7868;

    // 0x1810fb2c4: mov r10, r12
    r10 = v7474;

    // 0x1810fb2ef: or rax, rdi
    rax = v7996;

    // 0x1810fb2fc: imul rdi, r14
    rdi = t173;

    // 0x1810fb30a: xor r8, r11
    r8 = t174;

    // 0x1810fb30d: add r8, rdi
    r8 = t175;

    // 0x1810fb310: sub r8, rax
    r8 = t176;

    // 0x1810fb31d: add r9, r8
    r9 = t177;

    // 0x1810fb320: imul r9, r13
    r9 = t178;

    // 0x1810fb345: mov r8, r14
    r8 = v8066;

    // 0x1810fb36e: or r11, rax
    r11 = v8088;

    // 0x1810fb374: mov rax, r14
    rax = v8066;

    // 0x1810fb39a: or r11, rax
    r11 = v8221;

    // 0x1810fb39d: lea rax, [rbp - 0x1a0]
    rax = t120;

    // 0x1810fb3a4: sub rax, r11
    rax = t179;

    // 0x1810fb3a7: imul rax, r13
    rax = t180;

    // 0x1810fb3c4: or r8, rcx
    r8 = v8253;

    // 0x1810fb3e0: lea rdx, [rbp - 0x78]
    rdx = t181;

    // 0x1810fb3e4: sub r8, rdx
    r8 = t182;

    // 0x1810fb3e7: add r8, rax
    r8 = v8335;

    // 0x1810fb3f4: mov rsi, rcx
    rsi = v8315;

    // 0x1810fb3f7: mov r10, rcx
    r10 = v8315;

    // 0x1810fb3fa: xor rsi, rdx
    rsi = v8351;

    // 0x1810fb401: mov rcx, rsi
    rcx = v8364;

    // 0x1810fb408: mov rax, rsi
    rax = v8364;

    // 0x1810fb41f: mov r9, r10
    r9 = v8355;

    // 0x1810fb422: mov r11, r10
    r11 = v8355;

    // 0x1810fb425: xor r9, rsi
    r9 = v8400;

    // 0x1810fb42c: mov rcx, r9
    rcx = v8413;

    // 0x1810fb433: mov r10, r9
    r10 = v8413;

    // 0x1810fb43a: shr r10, cl
    r10 = v8428;

    // 0x1810fb46e: mov rsi, r11
    rsi = v8404;

    // 0x1810fb475: xor rsi, rax
    rsi = v8493;

    // 0x1810fb47c: mov rcx, rsi
    rcx = v8515;

    // 0x1810fb483: mov r9, rsi
    r9 = v8515;

    // 0x1810fb4b6: or rcx, rdx
    rcx = v8473;

    // 0x1810fb4c6: mov rsi, r11
    rsi = v8404;

    // 0x1810fb4c9: xor rsi, rdx
    rsi = v8618;

    // 0x1810fb4d0: mov rcx, rsi
    rcx = v8629;

    // 0x1810fb4d7: mov r9, rsi
    r9 = v8629;

    // 0x1810fb50e: mov r11, rcx
    r11 = v8710;

    // 0x1810fb51b: xor r15, qword ptr [rbp - 0x70]
    r15 = t183;

    // 0x1810fb529: imul rax, qword ptr [rbp - 0xa0]
    rax = t184;

    // 0x1810fb531: add rax, rbp
    rax = t185;

    // 0x1810fb534: add rax, -0x78
    rax = t186;

    // 0x1810fb538: sub rax, r15
    rax = t187;

    // 0x1810fb545: mov r12, r14
    r12 = v8066;

    // 0x1810fb548: mov r10, r14
    r10 = v8066;

    // 0x1810fb54b: xor r10, r9
    r10 = v8758;

    // 0x1810fb552: mov rcx, r10
    rcx = v8771;

    // 0x1810fb559: mov r14, r10
    r14 = v8771;

    // 0x1810fb56d: add rsi, rax
    rsi = t188;

    // 0x1810fb577: mov r13, r14
    r13 = v8817;

    // 0x1810fb584: mov r9, r12
    r9 = v8760;

    // 0x1810fb587: xor r9, rax
    r9 = v8823;

    // 0x1810fb58e: mov rcx, r9
    rcx = v8834;

    // 0x1810fb595: mov r10, r9
    r10 = v8834;

    // 0x1810fb5a6: imul r8, r11
    r8 = v8343;

    // 0x1810fb5aa: mov r14, r11
    r14 = v8717;

    // 0x1810fb5d6: mov r9, r12
    r9 = v8760;

    // 0x1810fb5d9: xor r9, rax
    r9 = v8924;

    // 0x1810fb5e0: mov rcx, r9
    rcx = v8935;

    // 0x1810fb5e7: mov r10, r9
    r10 = v8935;

    // 0x1810fb624: mov r9, r12
    r9 = v8760;

    // 0x1810fb627: xor r9, rax
    r9 = v9021;

    // 0x1810fb62e: mov rcx, r9
    rcx = v9032;

    // 0x1810fb635: mov r10, r9
    r10 = v9032;

    // 0x1810fb666: lea rdx, [rbp - 0x78]
    rdx = t181;

    // 0x1810fb66a: sub rdi, rdx
    rdi = t189;

    // 0x1810fb66d: add rdi, r15
    rdi = t190;

    // 0x1810fb679: imul rsi, rax
    rsi = v8802;

    // 0x1810fb67d: add rdi, rsi
    rdi = t191;

    // 0x1810fb680: sub rdi, r8
    rdi = t192;

    // 0x1810fb68d: add rax, rdi
    rax = t193;

    // 0x1810fb690: lea rcx, [r8 + rdx]
    rcx = t194;

    // 0x1810fb694: imul rax, qword ptr [rbp - 0x68]
    rax = t195;

    // 0x1810fb69d: mov rax, rdi
    rax = v9188;

    // 0x1810fb6a0: sub rax, rdx
    rax = t196;

    // 0x1810fb6a3: mov r15, rdx
    r15 = v9114;

    // 0x1810fb6a6: imul rax, r14
    rax = v9192;

    // 0x1810fb6aa: mov r8, rax
    r8 = v9202;

    // 0x1810fb6cd: mov r14, qword ptr [rbp - 0xc8]
    r14 = v8097;

    // 0x1810fb6f0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8176;

    // 0x1810fb70c: mov rax, r15
    rax = v9200;

    // 0x1810fb70f: sub rax, r13
    rax = t197;

    // 0x1810fb719: sub r13, r15
    r13 = t198;

    // 0x1810fb71c: sub r13, r8
    r13 = t199;

    // 0x1810fb726: mov rax, rdi
    rax = v9188;

    // 0x1810fb735: mov r9, rdi
    r9 = v9188;

    // 0x1810fb7f1: mov r8, qword ptr [rbp - 0x60]
    r8 = v8760;

    // 0x1810fb821: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9188;

    // 0x1810fb890: mov rax, qword ptr [rbp - 0x28]
    rax = v9558;

    // 0x1810fb898: or r10, rax
    r10 = v10013;

    // 0x1810fb8ac: or r10, rdx
    r10 = v10027;

    // 0x1810fb8c4: mov rsi, r10
    rsi = v10043;

    // 0x1810fb8c7: xor rsi, rdx
    rsi = v10068;

    // 0x1810fb8ce: mov rcx, rsi
    rcx = v10079;

    // 0x1810fb8d5: mov r8, rsi
    r8 = v10079;

    // 0x1810fb8f3: mov rsi, r10
    rsi = v10043;

    // 0x1810fb8f6: xor rsi, rdx
    rsi = v10126;

    // 0x1810fb8fd: mov rcx, rsi
    rcx = v10137;

    // 0x1810fb904: mov rdi, rsi
    rdi = v10137;

    // 0x1810fb92f: mov rdi, r10
    rdi = v10043;

    // 0x1810fb932: xor rdi, rsi
    rdi = v10193;

    // 0x1810fb939: mov rcx, rdi
    rcx = v10204;

    // 0x1810fb940: mov r11, rdi
    r11 = v10204;

    // 0x1810fb96b: xor r10, rsi
    r10 = v10260;

    // 0x1810fb972: mov rcx, r10
    rcx = v10269;

    // 0x1810fb979: mov rdi, r10
    rdi = v10269;

    // 0x1810fb9b2: or rdx, qword ptr [rbp - 0x30]
    rdx = v10364;

    // 0x1810fb9b6: imul rdx, qword ptr [rbp - 0x88]
    rdx = v9355;

    // 0x1810fb9c8: mov r8, qword ptr [rbp - 8]
    r8 = v8404;

    // 0x1810fb9cc: mov rdi, r8
    rdi = v10390;

    // 0x1810fb9cf: xor rdi, rsi
    rdi = v10388;

    // 0x1810fb9d6: mov rcx, rdi
    rcx = v10401;

    // 0x1810fb9dd: mov rax, rdi
    rax = v10401;

    // 0x1810fb9e7: add rdx, r13
    rdx = t200;

    // 0x1810fb9fb: mov rdi, r8
    rdi = v10390;

    // 0x1810fb9fe: xor rdi, rsi
    rdi = v10449;

    // 0x1810fba05: mov rcx, rdi
    rcx = v10460;

    // 0x1810fba0c: mov r8, rdi
    r8 = v10460;

    // 0x1810fba3a: mov r12, qword ptr [rbp - 0x68]
    r12 = v7186;

    // 0x1810fba3e: imul rdx, r12
    rdx = t201;

    // 0x1810fba42: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7188;

    // 0x1810fba49: mov r8d, r15d
    r8 = t202;

    // 0x1810fba51: and r8d, esi
    r8 = t203;

    // 0x1810fba54: lea r9d, [r15 + r13]
    r9 = t204;

    // 0x1810fba58: and r9d, esi
    r9 = t205;

    // 0x1810fba5b: lea ecx, [r15 + r13]
    rcx = t206;

    // 0x1810fba5f: add ecx, 0x20
    rcx = t207;

    // 0x1810fba62: and ecx, esi
    rcx = t208;

    // 0x1810fba64: mov rdi, r15
    rdi = v10532;

    // 0x1810fba67: shr rdi, 0x18
    rdi = t209;

    // 0x1810fba6b: mov eax, edi
    rax = t210;

    // 0x1810fba6d: and eax, esi
    rax = t211;

    // 0x1810fba75: mov rsi, r13
    rsi = v10518;

    // 0x1810fba81: seta bl
    rbx = t212;

    // 0x1810fba84: add esi, ebx
    rsi = t213;

    // 0x1810fba86: lea r8d, [rsi + rdi]
    r8 = t214;

    // 0x1810fba8a: and r8d, r10d
    r8 = t215;

    // 0x1810fba90: mov r11d, esi
    r11 = t213;

    // 0x1810fba93: adc r11d, edi
    r11 = t216;

    // 0x1810fba96: mov r10d, r11d
    r10 = t216;

    // 0x1810fba99: shl r11, 0x18
    r11 = t217;

    // 0x1810fba9d: or rcx, r11
    rcx = t218;

    // 0x1810fbaa0: mov r11, r15
    r11 = v10532;

    // 0x1810fbaa3: shr r11, 0x30
    r11 = t219;

    // 0x1810fbaa7: mov r14, r13
    r14 = v10518;

    // 0x1810fbaae: add r14d, r11d
    r14 = t220;

    // 0x1810fbab7: and r10d, r11d
    r10 = t221;

    // 0x1810fbac0: seta r11b
    r11 = t222;

    // 0x1810fbacc: sete al
    rax = t223;

    // 0x1810fbacf: and eax, ebx
    rax = t224;

    // 0x1810fbad1: or eax, r11d
    rax = t225;

    // 0x1810fbad7: mov ebx, eax
    rbx = t225;

    // 0x1810fbad9: adc bx, r14w
    rbx = t226;

    // 0x1810fbadd: movzx r10d, bx
    r10 = t227;

    // 0x1810fbae1: shl r10, 0x30
    r10 = t228;

    // 0x1810fbaef: and rcx, r11
    rcx = t229;

    // 0x1810fbaf2: lea rbx, [rbp - 0x78]
    rbx = t181;

    // 0x1810fbaf6: sub rcx, rbx
    rcx = t230;

    // 0x1810fbaf9: add rcx, r10
    rcx = t231;

    // 0x1810fbafc: lea r10d, [r15 + r13]
    r10 = t232;

    // 0x1810fbb00: add r10d, 0x30
    r10 = t233;

    // 0x1810fbb04: mov r13, qword ptr [rbp - 0x58]
    r13 = v8717;

    // 0x1810fbb08: imul rcx, r13
    rcx = v10815;

    // 0x1810fbb10: lea r15, [rbp - 0x1a0]
    r15 = t120;

    // 0x1810fbb17: sub r15, rbx
    r15 = t234;

    // 0x1810fbb1a: sub r15, rcx
    r15 = t235;

    // 0x1810fbb1d: imul r15, r12
    r15 = t236;

    // 0x1810fbb2b: and r10d, r15d
    r10 = t237;

    // 0x1810fbb31: adc esi, edi
    rsi = t238;

    // 0x1810fbb33: mov ecx, esi
    rcx = t238;

    // 0x1810fbb35: shl rsi, 0x18
    rsi = t239;

    // 0x1810fbb39: or r10, rsi
    r10 = t240;

    // 0x1810fbb3c: and ecx, r15d
    rcx = t241;

    // 0x1810fbb42: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9202;

    // 0x1810fbb46: lea rcx, [rcx + rbx]
    rcx = t242;

    // 0x1810fbb4e: adc ax, r14w
    rax = t243;

    // 0x1810fbb52: movzx eax, ax
    rax = t244;

    // 0x1810fbb55: shl rax, 0x30
    rax = t245;

    // 0x1810fbb59: and r10, r11
    r10 = t246;

    // 0x1810fbb5c: or r10, rax
    r10 = t247;

    // 0x1810fbb6d: mov rdi, rdx
    rdi = v10948;

    // 0x1810fbb70: xor rdi, rax
    rdi = v10994;

    // 0x1810fbb77: mov rcx, rdi
    rcx = v11005;

    // 0x1810fbb7e: mov rsi, rdi
    rsi = v11005;

    // 0x1810fbb92: mov r10, rdx
    r10 = v10948;

    // 0x1810fbb95: mov r9, rdx
    r9 = v10948;

    // 0x1810fbb98: xor r10, r8
    r10 = v11034;

    // 0x1810fbb9f: mov rcx, r10
    rcx = v11047;

    // 0x1810fbba6: mov rdx, r10
    rdx = v11047;

    // 0x1810fbbad: shr rdx, cl
    rdx = v11062;

    // 0x1810fbbd8: mov rdi, r9
    rdi = v11038;

    // 0x1810fbbdb: xor rdi, rsi
    rdi = v11115;

    // 0x1810fbbe2: mov rcx, rdi
    rcx = v11126;

    // 0x1810fbbe9: mov r8, rdi
    r8 = v11126;

    // 0x1810fbc14: mov r8, r9
    r8 = v11038;

    // 0x1810fbc1b: xor r8, rsi
    r8 = v11182;

    // 0x1810fbc22: mov rcx, r8
    rcx = v11204;

    // 0x1810fbc29: mov r10, r8
    r10 = v11204;

    // 0x1810fbc5d: mov r8, r9
    r8 = v11038;

    // 0x1810fbc60: xor r8, rdi
    r8 = v11276;

    // 0x1810fbc67: mov rcx, r8
    rcx = v11287;

    // 0x1810fbc6e: mov r10, r8
    r10 = v11287;

    // 0x1810fbc99: mov rdx, rcx
    rdx = v11348;

    // 0x1810fbca6: mov r8, qword ptr [rbp - 8]
    r8 = v8404;

    // 0x1810fbcaa: xor r8, rsi
    r8 = v11357;

    // 0x1810fbcb1: mov rcx, r8
    rcx = v11368;

    // 0x1810fbcb8: mov rdi, r8
    rdi = v11368;

    // 0x1810fbcd1: sub rdi, rdx
    rdi = v11412;

    // 0x1810fbcd4: mov r12, rdx
    r12 = v11397;

    // 0x1810fbcf2: mov r11, qword ptr [rbp - 0xd8]
    r11 = v7296;

    // 0x1810fbcf9: mov rsi, r11
    rsi = v11452;

    // 0x1810fbcfc: xor rsi, rax
    rsi = v11450;

    // 0x1810fbd03: mov rcx, rsi
    rcx = v11463;

    // 0x1810fbd0a: mov rdi, rsi
    rdi = v11463;

    // 0x1810fbd11: shr rdi, cl
    rdi = v11478;

    // 0x1810fbd21: mov r10, r11
    r10 = v11452;

    // 0x1810fbd24: xor r10, r8
    r10 = v11499;

    // 0x1810fbd2b: mov rcx, r10
    rcx = v11510;

    // 0x1810fbd32: mov rsi, r10
    rsi = v11510;

    // 0x1810fbd51: imul r15, r13
    r15 = v11442;

    // 0x1810fbd55: mov rax, qword ptr [rbp - 0x70]
    rax = v7158;

    // 0x1810fbd59: mov ecx, eax
    rcx = t248;

    // 0x1810fbd5b: mov r14, qword ptr [rbp - 0x68]
    r14 = v7186;

    // 0x1810fbd5f: and ecx, r14d
    rcx = t249;

    // 0x1810fbd76: mov rbx, rax
    rbx = v11613;

    // 0x1810fbd79: imul rbx, rcx
    rbx = t250;

    // 0x1810fbd7d: add r15, rbx
    r15 = t251;

    // 0x1810fbda2: mov r10, r11
    r10 = v11452;

    // 0x1810fbda5: mov r8, r11
    r8 = v11452;

    // 0x1810fbda8: xor r10, rdi
    r10 = v11668;

    // 0x1810fbdaf: mov rcx, r10
    rcx = v11681;

    // 0x1810fbdb6: mov r11, r10
    r11 = v11681;

    // 0x1810fbdbd: shr r11, cl
    r11 = v11696;

    // 0x1810fbded: mov r10, r8
    r10 = v11672;

    // 0x1810fbdf0: xor r10, r9
    r10 = v11754;

    // 0x1810fbdf7: mov rcx, r10
    rcx = v11765;

    // 0x1810fbdfe: mov r11, r10
    r11 = v11765;

    // 0x1810fbe08: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10837;

    // 0x1810fbe0c: lea rdx, [rbp - 0x78]
    rdx = t181;

    // 0x1810fbe10: add rcx, rdx
    rcx = t252;

    // 0x1810fbe13: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10870;

    // 0x1810fbe17: mov r13, qword ptr [rbp - 0x10]
    r13 = v10976;

    // 0x1810fbe32: mov r10, r14
    r10 = v11582;

    // 0x1810fbe5d: xor r8, rdi
    r8 = v11887;

    // 0x1810fbe64: mov rcx, r8
    rcx = v11896;

    // 0x1810fbe6b: mov r11, r8
    r11 = v11896;

    // 0x1810fbe86: sub r12, rbx
    r12 = t253;

    // 0x1810fbe93: add rsi, r12
    rsi = t254;

    // 0x1810fbe96: sub rax, rbx
    rax = t255;

    // 0x1810fbea3: mov r8, qword ptr [rbp - 0x60]
    r8 = v8760;

    // 0x1810fbea7: xor r8, rdi
    r8 = v11988;

    // 0x1810fbeae: mov rcx, r8
    rcx = v11999;

    // 0x1810fbeb5: mov rdx, r8
    rdx = v11999;

    // 0x1810fbeca: mov rdi, qword ptr [rbp - 8]
    rdi = v11397;

    // 0x1810fbece: sub rdx, rdi
    rdx = v12039;

    // 0x1810fbed8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7106;

    // 0x1810fbedf: add rdi, rcx
    rdi = v12067;

    // 0x1810fbee6: mov rcx, rdx
    rcx = v12048;

    // 0x1810fbee9: sub rcx, r15
    rcx = t256;

    // 0x1810fbeec: lea rdx, [r15 + rdi]
    rdx = t257;

    // 0x1810fbefb: add rdx, rsi
    rdx = v12098;

    // 0x1810fbefe: sub rax, rsi
    rax = v11980;

    // 0x1810fbf01: sub rcx, rsi
    rcx = v12090;

    // 0x1810fbf04: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10364;

    // 0x1810fbf0a: mov rsi, r10
    rsi = v11850;

    // 0x1810fbf0d: and bl, sil
    rbx = t258;

    // 0x1810fbf10: movzx edi, bl
    rdi = t259;

    // 0x1810fbf13: imul rax, rdi
    rax = t260;

    // 0x1810fbf17: mov r9, rdi
    r9 = v12152;

    // 0x1810fbf1e: add rdx, rax
    rdx = t261;

    // 0x1810fbf21: sub rcx, rax
    rcx = t262;

    // 0x1810fbf2e: add rdi, rcx
    rdi = t263;

    // 0x1810fbf31: mov rax, qword ptr [rbp - 0x30]
    rax = v9134;

    // 0x1810fbf35: and eax, esi
    rax = t264;

    // 0x1810fbf37: imul rdi, rax
    rdi = t265;

    // 0x1810fbf3b: mov rsi, rax
    rsi = v12200;

    // 0x1810fbf42: add rdi, rdx
    rdi = t266;

    // 0x1810fbf49: mov rax, qword ptr [rbp - 0xa8]
    rax = v7119;

    // 0x1810fbf50: mov rcx, qword ptr [rbp - 0x138]
    rcx = v7474;

    // 0x1810fbf57: sub rax, rcx
    rax = v12243;

    // 0x1810fbf5a: mov rdx, r11
    rdx = v12102;

    // 0x1810fbf61: mov r14, qword ptr [rbp - 0x18]
    r14 = v11585;

    // 0x1810fbf65: or rdx, r14
    rdx = v12268;

    // 0x1810fbf6f: or rdx, rsi
    rdx = t267;

    // 0x1810fbf72: or rdx, r9
    rdx = t268;

    // 0x1810fbf7c: imul rax, rdx
    rax = t269;

    // 0x1810fbf80: add rax, rcx
    rax = v12313;

    // 0x1810fbf8a: mov r12d, dword ptr [rbp - 0x100]
    r12 = t270;

    // 0x1810fbf91: mov r9, qword ptr [rbp - 0xe8]
    r9 = v7132;

    // 0x1810fbf98: sub r12, r9
    r12 = t271;

    // 0x1810fbf9b: imul r12, qword ptr [rbp - 0x58]
    r12 = v12341;

    // 0x1810fbfa0: mov r15, qword ptr [rbp - 0x20]
    r15 = v11038;

    // 0x1810fbfe0: mov rdi, rsi
    rdi = v12447;

    // 0x1810fbfe7: or rdx, rdi
    rdx = v12457;

    // 0x1810fc022: lea rdi, [r12 + r9]
    rdi = t272;

    // 0x1810fc026: sub rdx, rdi
    rdx = t273;

    // 0x1810fc029: add rdx, rsi
    rdx = v12580;

    // 0x1810fc02c: imul rdx, r14
    rdx = t274;

    // 0x1810fc030: add r12, rdx
    r12 = t275;

    // 0x1810fc033: neg r12
    r12 = t276;

    // 0x1810fc036: mov rcx, r12
    rcx = v12608;

    // 0x1810fc03d: lea rbx, [rdi + rdx]
    rbx = t277;

    // 0x1810fc041: add rbx, rcx
    rbx = v12622;

    // 0x1810fc044: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8760;

    // 0x1810fc07f: mov r11, r8
    r11 = v12727;

    // 0x1810fc086: or rax, r11
    rax = v12737;

    // 0x1810fc0c3: or rax, r8
    rax = v12835;

    // 0x1810fc0c6: sub rax, rdi
    rax = t273;

    // 0x1810fc0c9: sub rax, rdx
    rax = t278;

    // 0x1810fc0cc: sub rax, rcx
    rax = v12864;

    // 0x1810fc0cf: sub r12, rcx
    r12 = v12608;

    // 0x1810fc0d2: imul rax, qword ptr [rbp - 8]
    rax = t279;

    // 0x1810fc0d7: add rbx, rax
    rbx = t280;

    // 0x1810fc0da: sub r12, rax
    r12 = t281;

    // 0x1810fc0dd: imul r12, qword ptr [rbp - 0x30]
    r12 = t282;

    // 0x1810fc0e2: add r12, rbx
    r12 = t283;

    // 0x1810fc0ef: xor rax, qword ptr [rbp - 0x70]
    rax = t284;

    // 0x1810fc0f3: mov r13, qword ptr [rbp - 0xf8]
    r13 = v7224;

    // 0x1810fc0fa: sub rax, r13
    rax = t285;

    // 0x1810fc107: add rbx, rax
    rbx = t286;

    // 0x1810fc10a: imul rbx, qword ptr [rbp - 0x58]
    rbx = v12941;

    // 0x1810fc114: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7283;

    // 0x1810fc11b: mov ecx, esi
    rcx = t287;

    // 0x1810fc11d: and ecx, eax
    rcx = t288;

    // 0x1810fc11f: add ecx, ecx
    rcx = t289;

    // 0x1810fc121: lea edx, [rsi + rax]
    rdx = t290;

    // 0x1810fc124: and edx, r9d
    rdx = t291;

    // 0x1810fc127: neg ecx
    rcx = t292;

    // 0x1810fc129: lea r15d, [rsi + rcx]
    r15 = t293;

    // 0x1810fc12d: add r15d, 0x34abf6
    r15 = t294;

    // 0x1810fc134: and r15d, r9d
    r15 = t295;

    // 0x1810fc137: mov rdi, rsi
    rdi = v12955;

    // 0x1810fc13a: shr rdi, 0x18
    rdi = t296;

    // 0x1810fc13e: mov rcx, rsi
    rcx = v12955;

    // 0x1810fc141: shr rcx, 0x17
    rcx = t297;

    // 0x1810fc145: and ecx, 0xffdda9f8
    rcx = t298;

    // 0x1810fc150: setb r10b
    r10 = t299;

    // 0x1810fc15a: seta r11b
    r11 = t300;

    // 0x1810fc15e: add edi, r10d
    rdi = t301;

    // 0x1810fc166: lea edx, [rdi + rax]
    rdx = t302;

    // 0x1810fc169: mov r8d, edx
    r8 = t302;

    // 0x1810fc16c: sub edx, ecx
    rdx = t303;

    // 0x1810fc16e: sub edx, r11d
    rdx = t304;

    // 0x1810fc171: mov r9d, edx
    r9 = t304;

    // 0x1810fc174: shl rdx, 0x18
    rdx = t305;

    // 0x1810fc178: or r15, rdx
    r15 = t306;

    // 0x1810fc180: and r8d, edx
    r8 = t307;

    // 0x1810fc183: and r9d, edx
    r9 = t308;

    // 0x1810fc186: mov r14, rsi
    r14 = v12955;

    // 0x1810fc189: shr r14, 0x30
    r14 = t309;

    // 0x1810fc18d: shr rsi, 0x2f
    rsi = t310;

    // 0x1810fc191: and esi, 0x4106
    rsi = t311;

    // 0x1810fc19c: setb dl
    rdx = t312;

    // 0x1810fc1a7: sete al
    rax = t313;

    // 0x1810fc1aa: and eax, r10d
    rax = t314;

    // 0x1810fc1ad: or eax, edx
    rax = t315;

    // 0x1810fc1b4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6990;

    // 0x1810fc1bb: mov r8, qword ptr [rbp - 0x48]
    r8 = v12224;

    // 0x1810fc1c2: mov r8, qword ptr [rbp - 0xa8]
    r8 = v12317;

    // 0x1810fc1d1: mov r8, rdi
    r8 = v13233;

    // 0x1810fc1d4: seta dl
    rdx = t316;

    // 0x1810fc1d7: or ecx, r11d
    rcx = t317;

    // 0x1810fc1da: neg ecx
    rcx = t318;

    // 0x1810fc1e4: sete dil
    rdi = t319;

    // 0x1810fc1e8: and edi, r11d
    rdi = t320;

    // 0x1810fc1eb: or edi, edx
    rdi = t321;

    // 0x1810fc1ed: or edi, esi
    rdi = t322;

    // 0x1810fc1ef: add eax, r14d
    rax = t323;

    // 0x1810fc1f2: sub eax, edi
    rax = t324;

    // 0x1810fc1f4: add eax, 0xffffa083
    rax = t325;

    // 0x1810fc1f9: shl rax, 0x30
    rax = t326;

    // 0x1810fc207: and r15, r10
    r15 = t327;

    // 0x1810fc20a: or r15, rax
    r15 = t328;

    // 0x1810fc20d: mov rax, r15
    rax = v13376;

    // 0x1810fc210: sub rax, r13
    rax = t329;

    // 0x1810fc213: sub rax, rbx
    rax = t330;

    // 0x1810fc216: mov rcx, rax
    rcx = v13393;

    // 0x1810fc219: mov r12, qword ptr [rbp - 0x18]
    r12 = v11585;

    // 0x1810fc21d: imul rcx, r12
    rcx = t331;

    // 0x1810fc221: add rbx, rcx
    rbx = t332;

    // 0x1810fc224: sub rax, rcx
    rax = t333;

    // 0x1810fc227: lea rcx, [rbx + r13]
    rcx = t334;

    // 0x1810fc22b: neg rbx
    rbx = t335;

    // 0x1810fc22e: mov rdx, rbx
    rdx = v13427;

    // 0x1810fc231: mov r13, qword ptr [rbp - 0x10]
    r13 = v12102;

    // 0x1810fc239: add rcx, rdx
    rcx = v13425;

    // 0x1810fc23c: sub rax, rdx
    rax = v13417;

    // 0x1810fc23f: sub rbx, rdx
    rbx = v13427;

    // 0x1810fc242: mov rdi, qword ptr [rbp - 8]
    rdi = v12152;

    // 0x1810fc246: imul rax, rdi
    rax = t336;

    // 0x1810fc24a: add rcx, rax
    rcx = t337;

    // 0x1810fc24d: sub rbx, rax
    rbx = t338;

    // 0x1810fc250: mov r14, qword ptr [rbp - 0x30]
    r14 = v12200;

    // 0x1810fc254: imul rbx, r14
    rbx = t339;

    // 0x1810fc258: add rbx, rcx
    rbx = t340;

    // 0x1810fc25f: mov r9, qword ptr [rbp - 0x128]
    r9 = v9830;

    // 0x1810fc272: mov r11, qword ptr [rbp - 0x60]
    r11 = v8760;

    // 0x1810fc276: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9188;

    // 0x1810fc27d: sub rsi, r11
    rsi = v13535;

    // 0x1810fc280: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8717;

    // 0x1810fc288: add rsi, r11
    rsi = v13533;

    // 0x1810fc294: mov r8, qword ptr [rbp - 0x98]
    r8 = v9896;

    // 0x1810fc29f: mov rdx, rcx
    rdx = v13578;

    // 0x1810fc2a6: or r9, rdx
    r9 = v13526;

    // 0x1810fc2b6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9992;

    // 0x1810fc2c6: sub r9, rsi
    r9 = v13636;

    // 0x1810fc2c9: add r9, rdx
    r9 = v13643;

    // 0x1810fc2cc: mov rax, r8
    rax = v13576;

    // 0x1810fc2d3: mov r8, qword ptr [rbp - 0x130]
    r8 = v9853;

    // 0x1810fc2da: or r8, rax
    r8 = v13661;

    // 0x1810fc2dd: mov rax, rcx
    rax = v13619;

    // 0x1810fc2e7: sub r8, rsi
    r8 = v13686;

    // 0x1810fc2ea: add r8, rax
    r8 = v13679;

    // 0x1810fc2ed: mov rdx, r9
    rdx = v13651;

    // 0x1810fc2f0: imul rdx, r12
    rdx = t341;

    // 0x1810fc2f4: mov r9, qword ptr [rbp - 0x148]
    r9 = v7257;

    // 0x1810fc2fb: mov rax, r9
    rax = v13715;

    // 0x1810fc2fe: sub rax, rsi
    rax = v13717;

    // 0x1810fc301: lea rcx, [rsi + rdx]
    rcx = v13711;

    // 0x1810fc305: sub rax, rdx
    rax = t342;

    // 0x1810fc308: sub r8, rdx
    r8 = t343;

    // 0x1810fc30b: mov rdx, rax
    rdx = v13729;

    // 0x1810fc312: add rcx, rdx
    rcx = v13727;

    // 0x1810fc315: sub r8, rdx
    r8 = v13737;

    // 0x1810fc318: sub rax, rdx
    rax = v13729;

    // 0x1810fc31b: imul r8, rdi
    r8 = t344;

    // 0x1810fc31f: add rcx, r8
    rcx = t345;

    // 0x1810fc322: sub rax, r8
    rax = t346;

    // 0x1810fc325: imul rax, r14
    rax = t347;

    // 0x1810fc329: add rax, rcx
    rax = t348;

    // 0x1810fc32c: mov r12, qword ptr [rbp - 0xd0]
    r12 = v6990;

    // 0x1810fc345: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7188;

    // 0x1810fc34c: imul rax, rsi
    rax = t349;

    // 0x1810fc35a: imul rcx, rsi
    rcx = t350;

    // 0x1810fc368: imul rdx, rsi
    rdx = t351;

    // 0x1810fc376: add rcx, rsi
    rcx = t352;

    // 0x1810fc379: imul rcx, rbx
    rcx = v13842;

    // 0x1810fc37d: sub rdx, rcx
    rdx = t353;

    // 0x1810fc380: add rdx, rsi
    rdx = t354;

    // 0x1810fc383: imul rdx, qword ptr [rbp - 0x110]
    rdx = t355;

    // 0x1810fc38b: add rcx, rax
    rcx = t356;

    // 0x1810fc398: add rax, rcx
    rax = t357;

    // 0x1810fc39b: add rax, rdx
    rax = t358;

    // 0x1810fc3a6: mov r8, qword ptr [rbp - 0xe8]
    r8 = v7132;

    // 0x1810fc3ad: mov rax, r8
    rax = v13911;

    // 0x1810fc3b0: shr rax, 0x30
    rax = t359;

    // 0x1810fc3b4: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7224;

    // 0x1810fc3bb: shl edx, 0xc
    rdx = t360;

    // 0x1810fc3be: lea ecx, [rdx + rax]
    rcx = t361;

    // 0x1810fc3c1: and edx, eax
    rdx = t362;

    // 0x1810fc3c3: sub ecx, edx
    rcx = t363;

    // 0x1810fc3c5: and r8, r10
    r8 = t364;

    // 0x1810fc3c8: shl rcx, 0x30
    rcx = t365;

    // 0x1810fc3cc: or r8, rcx
    r8 = t366;

    // 0x1810fc3d9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7158;

    // 0x1810fc3dd: xor rax, rcx
    rax = t367;

    // 0x1810fc3e0: mov rdx, r8
    rdx = v13966;

    // 0x1810fc3e3: mov r10, qword ptr [rbp - 0x100]
    r10 = v7270;

    // 0x1810fc3ea: sub rdx, r10
    rdx = t368;

    // 0x1810fc3ed: imul rdx, rbx
    rdx = v13988;

    // 0x1810fc3f1: xor cl, 0x48
    rcx = t369;

    // 0x1810fc3f4: add cl, 0xa4
    rcx = t370;

    // 0x1810fc3f7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11038;

    // 0x1810fc3fe: add r10, rdx
    r10 = t371;

    // 0x1810fc401: sub rsi, r10
    rsi = t372;

    // 0x1810fc404: mov r13, qword ptr [rbp - 0x18]
    r13 = v11585;

    // 0x1810fc408: imul rsi, r13
    rsi = t373;

    // 0x1810fc40c: add rdx, rsi
    rdx = t374;

    // 0x1810fc40f: mov rdi, r11
    rdi = v13533;

    // 0x1810fc415: sub rdi, r10
    rdi = t372;

    // 0x1810fc418: sub rdi, rsi
    rdi = t375;

    // 0x1810fc41b: mov rcx, r11
    rcx = v13533;

    // 0x1810fc41e: sub rcx, r10
    rcx = t372;

    // 0x1810fc421: sub rcx, rsi
    rcx = t376;

    // 0x1810fc424: add rsi, r10
    rsi = t377;

    // 0x1810fc427: neg rdx
    rdx = t378;

    // 0x1810fc42a: mov r10, qword ptr [rbp - 0x10]
    r10 = v12102;

    // 0x1810fc432: sub rdi, rdx
    rdi = v14071;

    // 0x1810fc435: sub rcx, rdx
    rcx = v14089;

    // 0x1810fc438: add rsi, rdx
    rsi = v14097;

    // 0x1810fc43b: mov r11, qword ptr [rbp - 8]
    r11 = v12152;

    // 0x1810fc43f: imul rdi, r11
    rdi = t379;

    // 0x1810fc443: sub rcx, rdi
    rcx = t380;

    // 0x1810fc446: add rsi, rdi
    rsi = t381;

    // 0x1810fc449: imul rcx, r14
    rcx = t382;

    // 0x1810fc44d: add rsi, rcx
    rsi = t383;

    // 0x1810fc458: sub r15, r9
    r15 = t384;

    // 0x1810fc45b: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7283;

    // 0x1810fc462: sub rsi, r9
    rsi = t385;

    // 0x1810fc465: mov rdx, r9
    rdx = v13715;

    // 0x1810fc468: mov rcx, r15
    rcx = v14188;

    // 0x1810fc46b: mov r9, r13
    r9 = v14040;

    // 0x1810fc46e: imul rcx, r13
    rcx = t386;

    // 0x1810fc472: add rdx, rcx
    rdx = t387;

    // 0x1810fc475: sub rsi, rcx
    rsi = t388;

    // 0x1810fc478: sub r15, rcx
    r15 = t389;

    // 0x1810fc47b: mov rcx, rsi
    rcx = v14224;

    // 0x1810fc482: add rdx, rcx
    rdx = v14216;

    // 0x1810fc485: sub r15, rcx
    r15 = v14232;

    // 0x1810fc488: sub rsi, rcx
    rsi = v14224;

    // 0x1810fc48b: imul r15, r11
    r15 = t390;

    // 0x1810fc48f: add rdx, r15
    rdx = t391;

    // 0x1810fc492: sub rsi, r15
    rsi = t392;

    // 0x1810fc495: imul rsi, r14
    rsi = t393;

    // 0x1810fc499: add rsi, rdx
    rsi = t394;

    // 0x1810fc4a4: mov rdx, r8
    rdx = v13966;

    // 0x1810fc4a7: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7296;

    // 0x1810fc4ae: sub rdx, rsi
    rdx = v14313;

    // 0x1810fc4b1: imul rdx, rbx
    rdx = v14317;

    // 0x1810fc4b5: mov r8, rbx
    r8 = v13545;

    // 0x1810fc4b8: sub rax, rsi
    rax = v13977;

    // 0x1810fc4bb: sub rax, rdx
    rax = t395;

    // 0x1810fc4c8: add rcx, rax
    rcx = t396;

    // 0x1810fc4cb: mov rax, rcx
    rax = v14349;

    // 0x1810fc4ce: imul rax, r13
    rax = t397;

    // 0x1810fc4d2: add rdx, rax
    rdx = t398;

    // 0x1810fc4d5: sub rcx, rax
    rcx = t399;

    // 0x1810fc4d8: add rsi, rdx
    rsi = v14363;

    // 0x1810fc4db: neg rdx
    rdx = t400;

    // 0x1810fc4de: mov rax, rdx
    rax = v14387;

    // 0x1810fc4e5: add rsi, rax
    rsi = v14379;

    // 0x1810fc4e8: sub rcx, rax
    rcx = v14371;

    // 0x1810fc4eb: sub rdx, rax
    rdx = v14387;

    // 0x1810fc4ee: imul rcx, r11
    rcx = t401;

    // 0x1810fc4f2: add rsi, rcx
    rsi = t402;

    // 0x1810fc4f5: sub rdx, rcx
    rdx = t403;

    // 0x1810fc4f8: imul rdx, r14
    rdx = t404;

    // 0x1810fc4fc: add rdx, rsi
    rdx = t405;

    // 0x1810fc4ff: mov rsi, rdx
    rsi = v14449;

    // 0x1810fc502: mov rdx, qword ptr [rbp - 0x178]
    rdx = v7322;

    // 0x1810fc509: sub rdx, qword ptr [rbp - 0x160]
    rdx = t406;

    // 0x1810fc51a: mov rdi, qword ptr [rbp - 0x180]
    rdi = v7309;

    // 0x1810fc521: sbb rdi, rax
    rdi = t407;

    // 0x1810fc52e: add rcx, rdx
    rcx = t408;

    // 0x1810fc531: adc rdi, rax
    rdi = t409;

    // 0x1810fc543: mov r15, qword ptr [rbp - 0x68]
    r15 = v7186;

    // 0x1810fc560: and edx, r15d
    rdx = t410;

    // 0x1810fc563: and eax, edx
    rax = t411;

    // 0x1810fc565: or ebx, r9d
    rbx = t249;

    // 0x1810fc568: or eax, ebx
    rax = t412;

    // 0x1810fc56a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10364;

    // 0x1810fc56e: and edx, r15d
    rdx = t413;

    // 0x1810fc571: or edx, eax
    rdx = t414;

    // 0x1810fc573: imul rdi, rdx
    rdi = t415;

    // 0x1810fc577: mov rax, rdx
    rax = v14581;

    // 0x1810fc57a: mul rcx
    rax = t416;
    rdx = t417;

    // 0x1810fc57d: add rdx, rdi
    rdx = t418;

    // 0x1810fc580: add rax, qword ptr [rbp - 0x168]
    rax = t419;

    // 0x1810fc587: adc rdx, qword ptr [rbp - 0x170]
    rdx = t420;

    // 0x1810fc5a6: mov rax, qword ptr [rbp - 0x140]
    rax = v8693;

    // 0x1810fc5ad: or rax, qword ptr [rbp - 0x158]
    rax = v8480;

    // 0x1810fc5b4: mov rcx, qword ptr [rbp - 0x150]
    rcx = v8589;

    // 0x1810fc5bb: or rcx, qword ptr [rbp - 0x118]
    rcx = v12270;

    // 0x1810fc5c2: or rcx, rax
    rcx = v14667;

    // 0x1810fc5c5: mov rax, qword ptr [rbp - 0x188]
    rax = v7335;

    // 0x1810fc5cc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11038;

    // 0x1810fc5d0: sub rax, rdx
    rax = v14681;

    // 0x1810fc5d3: or rcx, r14
    rcx = t421;

    // 0x1810fc5d6: or rcx, r11
    rcx = t422;

    // 0x1810fc5dd: add rcx, rdx
    rcx = v14683;

    // 0x1810fc5e8: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7106;

    // 0x1810fc5ef: mov rcx, qword ptr [rbp - 0x88]
    rcx = v11554;

    // 0x1810fc5f6: sub rcx, rsi
    rcx = t423;

    // 0x1810fc603: add rax, rcx
    rax = t424;

    // 0x1810fc60a: mov rdx, qword ptr [rbp - 0x120]
    rdx = v12048;

    // 0x1810fc611: sub rdx, rax
    rdx = v14756;

    // 0x1810fc621: add rax, qword ptr [rbp - 0x80]
    rax = v12069;

    // 0x1810fc62f: add rdx, rax
    rdx = t425;

    // 0x1810fc632: imul rcx, r14
    rcx = t426;

    // 0x1810fc636: add rdx, rcx
    rdx = t427;

    // 0x1810fc64b: add rax, rsi
    rax = t428;

    // 0x1810fc64e: add rax, qword ptr [rbp - 0x28]
    rax = t429;

    // 0x1810fc664: imul rax, r8
    rax = v14846;

    // 0x1810fc672: imul rdx, r8
    rdx = v14852;

    // 0x1810fc684: imul rsi, r13
    rsi = t430;

    // 0x1810fc688: sub rdx, rsi
    rdx = t431;

    // 0x1810fc695: add rdi, rdx
    rdi = t432;

    // 0x1810fc69c: sub rdx, rdi
    rdx = v14866;

    // 0x1810fc69f: add rcx, rdx
    rcx = t433;

    // 0x1810fc6a2: imul rcx, r11
    rcx = t434;

    // 0x1810fc6a6: sub rdx, rcx
    rdx = t435;

    // 0x1810fc6b3: add r8, rdx
    r8 = t436;

    // 0x1810fc6b6: imul r8, r14
    r8 = t437;

    // 0x1810fc6c1: add rax, rsi
    rax = t438;

    // 0x1810fc6c4: add rax, rdi
    rax = v14938;

    // 0x1810fc6c7: add rax, rcx
    rax = t439;

    // 0x1810fc6ca: add rax, r8
    rax = t440;

    // 0x1810fc6d7: add rcx, rax
    rcx = t441;

    // 0x1810fc6da: add rcx, qword ptr [rbp - 0x48]
    rcx = t442;

    // 0x1810fc6de: add rsp, 0x1a0
    rsp = t443;

    // 0x1810fc6e5: pop rbp
    rbp = v5953;
    rsp = t444;

    // 0x18039997d: mov rsp, r12
    rsp = v13807;

    // 0x180399980: call 0x180390039
    rsp = t445;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13248;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12912;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13495;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13799;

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
    r9 = v14169;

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
    rsi = v14294;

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
    rax = v14457;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t446;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14711;

    // 0x180390124: ret
    rsp = t447;

    // 0x180399985: lea rsp, [rsp + 0x1c0]
    rsp = t448;

    // 0x18039998d: call qword ptr [r10 + 0x10]
    rsp = t449;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t450;
    *(uint8_t*)0x7fff001fee4e = t451;
    *(uint8_t*)0x7fff001fee4d = t452;
    *(uint8_t*)0x7fff001fee4c = t453;
    *(uint8_t*)0x7fff001fee4b = t454;
    *(uint8_t*)0x7fff001fee4a = t455;
    *(uint8_t*)0x7fff001fee49 = t456;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t457;
    *(uint8_t*)0x7fff001fee7e = t458;
    *(uint8_t*)0x7fff001fee7d = t459;
    *(uint8_t*)0x7fff001fee7c = t460;
    *(uint8_t*)0x7fff001fee7b = t461;
    *(uint8_t*)0x7fff001fee7a = t462;
    *(uint8_t*)0x7fff001fee79 = t463;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t464;
    *(uint8_t*)0x7fff001fee26 = t465;
    *(uint8_t*)0x7fff001fee25 = t466;
    *(uint8_t*)0x7fff001fee24 = t467;
    *(uint8_t*)0x7fff001fee23 = t468;
    *(uint8_t*)0x7fff001fee22 = t469;
    *(uint8_t*)0x7fff001fee21 = t470;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t471;
    *(uint8_t*)0x7fff001feebe = t472;
    *(uint8_t*)0x7fff001feebd = t473;
    *(uint8_t*)0x7fff001feebc = t474;
    *(uint8_t*)0x7fff001feebb = t475;
    *(uint8_t*)0x7fff001feeba = t476;
    *(uint8_t*)0x7fff001feeb9 = t477;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t478;
    *(uint8_t*)0x7fff001feec6 = t479;
    *(uint8_t*)0x7fff001feec5 = t480;
    *(uint8_t*)0x7fff001feec4 = t481;
    *(uint8_t*)0x7fff001feec3 = t482;
    *(uint8_t*)0x7fff001feec2 = t483;
    *(uint8_t*)0x7fff001feec1 = t484;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t485;
    *(uint8_t*)0x7fff001feee6 = t486;
    *(uint8_t*)0x7fff001feee5 = t487;
    *(uint8_t*)0x7fff001feee4 = t488;
    *(uint8_t*)0x7fff001feee3 = t489;
    *(uint8_t*)0x7fff001feee2 = t490;
    *(uint8_t*)0x7fff001feee1 = t491;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t492;
    *(uint8_t*)0x7fff001feefe = t493;
    *(uint8_t*)0x7fff001feefd = t494;
    *(uint8_t*)0x7fff001feefc = t495;
    *(uint8_t*)0x7fff001feefb = t496;
    *(uint8_t*)0x7fff001feefa = t497;
    *(uint8_t*)0x7fff001feef9 = t498;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t499;
    *(uint8_t*)0x7fff001fef0e = t500;
    *(uint8_t*)0x7fff001fef0d = t501;
    *(uint8_t*)0x7fff001fef0c = t502;
    *(uint8_t*)0x7fff001fef0b = t503;
    *(uint8_t*)0x7fff001fef0a = t504;
    *(uint8_t*)0x7fff001fef09 = t505;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t506;
    *(uint8_t*)0x7fff001fef36 = t507;
    *(uint8_t*)0x7fff001fef35 = t508;
    *(uint8_t*)0x7fff001fef34 = t509;
    *(uint8_t*)0x7fff001fef33 = t510;
    *(uint8_t*)0x7fff001fef32 = t511;
    *(uint8_t*)0x7fff001fef31 = t512;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t513;
    *(uint8_t*)0x7fff001fef66 = t514;
    *(uint8_t*)0x7fff001fef65 = t515;
    *(uint8_t*)0x7fff001fef64 = t516;
    *(uint8_t*)0x7fff001fef63 = t517;
    *(uint8_t*)0x7fff001fef62 = t518;
    *(uint8_t*)0x7fff001fef61 = t519;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t520;
    *(uint8_t*)0x7fff001fef7e = t521;
    *(uint8_t*)0x7fff001fef7d = t522;
    *(uint8_t*)0x7fff001fef7c = t523;
    *(uint8_t*)0x7fff001fef7b = t524;
    *(uint8_t*)0x7fff001fef7a = t525;
    *(uint8_t*)0x7fff001fef79 = t526;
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
    *(uint8_t*)0x7fff001fefbf = t527;
    *(uint8_t*)0x7fff001fefbe = t528;
    *(uint8_t*)0x7fff001fefbd = t529;
    *(uint8_t*)0x7fff001fefbc = t530;
    *(uint8_t*)0x7fff001fefbb = t531;
    *(uint8_t*)0x7fff001fefba = t532;
    *(uint8_t*)0x7fff001fefb9 = t533;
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

    // 0x1803bb963: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ab0e50: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ab0e61: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ddc15b: push rbp
    *(uint8_t*)0x7fff001fee37 = t527;
    *(uint8_t*)0x7fff001fee36 = t528;
    *(uint8_t*)0x7fff001fee35 = t529;
    *(uint8_t*)0x7fff001fee34 = t530;
    *(uint8_t*)0x7fff001fee33 = t531;
    *(uint8_t*)0x7fff001fee32 = t532;
    *(uint8_t*)0x7fff001fee31 = t533;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ddc16a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x180ddc173: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t534;
    *(uint8_t*)0x7fff001fedd6 = t535;
    *(uint8_t*)0x7fff001fedd5 = t536;
    *(uint8_t*)0x7fff001fedd4 = t537;
    *(uint8_t*)0x7fff001fedd3 = t538;
    *(uint8_t*)0x7fff001fedd2 = t539;
    *(uint8_t*)0x7fff001fedd1 = t540;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x180ddc196: cmp r11, rax
    *(bytes<0>*)<sym> = 0x329a91c8e769f030;

    // 0x180ddc1a9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x44ad7affd1d78ec4;

    // 0x180ddc1c1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x44ad7affd1d78ec3;

    // 0x180ddc230: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t541;
    *(uint8_t*)0x7fff001fed66 = t542;
    *(uint8_t*)0x7fff001fed65 = t543;
    *(uint8_t*)0x7fff001fed64 = t544;
    *(uint8_t*)0x7fff001fed63 = t545;
    *(uint8_t*)0x7fff001fed62 = t546;
    *(uint8_t*)0x7fff001fed61 = t547;
    *(uint64_t*)0x7fff001fed60 = v2975;

    // 0x180ddc23f: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t548;
    *(uint8_t*)0x7fff001fed76 = t549;
    *(uint8_t*)0x7fff001fed75 = t550;
    *(uint8_t*)0x7fff001fed74 = t551;
    *(uint8_t*)0x7fff001fed73 = t552;
    *(uint8_t*)0x7fff001fed72 = t553;
    *(uint8_t*)0x7fff001fed71 = t554;
    *(uint64_t*)0x7fff001fed70 = v2988;

    // 0x180ddc24b: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3006;

    // 0x180ddc254: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t555;
    *(uint8_t*)0x7fff001fed6e = t556;
    *(uint8_t*)0x7fff001fed6d = t557;
    *(uint8_t*)0x7fff001fed6c = t558;
    *(uint8_t*)0x7fff001fed6b = t559;
    *(uint8_t*)0x7fff001fed6a = t560;
    *(uint8_t*)0x7fff001fed69 = t561;
    *(uint64_t*)0x7fff001fed68 = v3019;

    // 0x180ddc263: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t562;
    *(uint8_t*)0x7fff001fee06 = t563;
    *(uint8_t*)0x7fff001fee05 = t564;
    *(uint8_t*)0x7fff001fee04 = t565;
    *(uint8_t*)0x7fff001fee03 = t566;
    *(uint8_t*)0x7fff001fee02 = t567;
    *(uint8_t*)0x7fff001fee01 = t568;
    *(uint64_t*)0x7fff001fee00 = v3032;

    // 0x180ddc26f: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t569;
    *(uint8_t*)0x7fff001fed5e = t570;
    *(uint8_t*)0x7fff001fed5d = t571;
    *(uint8_t*)0x7fff001fed5c = t572;
    *(uint8_t*)0x7fff001fed5b = t573;
    *(uint8_t*)0x7fff001fed5a = t574;
    *(uint8_t*)0x7fff001fed59 = t575;
    *(uint64_t*)0x7fff001fed58 = v3045;

    // 0x180ddc276: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x180ddc28f: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001fed50 = v2948;

    // 0x180ddc2b7: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v2860;

    // 0x180ddc3c1: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3429;

    // 0x180ddc413: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x180405bcb24abdef;

    // 0x180ddc424: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3543;

    // 0x180ddc443: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3564;

    // 0x180ddc4e0: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3739;

    // 0x180ddc4fb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3779;

    // 0x180ddc508: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3803;

    // 0x180ddc536: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v3699;

    // 0x180ddc570: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3931;

    // 0x180ddc5a5: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3995;

    // 0x180ddc5b3: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v4024;

    // 0x180ddc69b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4292;

    // 0x180ddc6e8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t576;

    // 0x180ddc6f3: movzx eax, al
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x180ddc6f6: and ecx, eax
    *(bytes<0>*)<sym> = t579;

    // 0x180ddc6fb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t580;
    *(uint8_t*)0x7fff001fedc6 = t581;
    *(uint8_t*)0x7fff001fedc5 = t582;
    *(uint8_t*)0x7fff001fedc4 = t583;
    *(uint8_t*)0x7fff001fedc3 = t584;
    *(uint8_t*)0x7fff001fedc2 = t585;
    *(uint8_t*)0x7fff001fedc1 = t586;
    *(uint64_t*)0x7fff001fedc0 = v4402;

    // 0x180ddc752: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x180ddc756: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa6a05ebb2fe920e5;

    // 0x180ddc769: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa6a05ebb2fe920e6;

    // 0x180ddc874: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4860;

    // 0x180ddc890: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4890;

    // 0x180ddc8c8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t587;
    *(uint8_t*)0x7fff001fee0e = t588;
    *(uint8_t*)0x7fff001fee0d = t589;
    *(uint8_t*)0x7fff001fee0c = t590;
    *(uint8_t*)0x7fff001fee0b = t591;
    *(uint8_t*)0x7fff001fee0a = t592;
    *(uint8_t*)0x7fff001fee09 = t593;
    *(uint64_t*)0x7fff001fee08 = v4976;

    // 0x180ddc8dc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t594;
    *(uint8_t*)0x7fff001fee26 = t595;
    *(uint8_t*)0x7fff001fee25 = t596;
    *(uint8_t*)0x7fff001fee24 = t597;
    *(uint8_t*)0x7fff001fee23 = t598;
    *(uint8_t*)0x7fff001fee22 = t599;
    *(uint8_t*)0x7fff001fee21 = t600;
    *(uint64_t*)0x7fff001fee20 = v5006;

    // 0x180ddc8e4: mov r10d, r14d
    *(bytes<0>*)<sym> = t601;

    // 0x180ddc9a0: mov qword ptr [r10], r8
    *(uint8_t*)0x7fff001fee47 = t602;
    *(uint8_t*)0x7fff001fee46 = t603;
    *(uint8_t*)0x7fff001fee45 = t604;
    *(uint8_t*)0x7fff001fee44 = t605;
    *(uint8_t*)0x7fff001fee43 = t606;
    *(uint8_t*)0x7fff001fee42 = t607;
    *(uint8_t*)0x7fff001fee41 = t608;
    *(uint64_t*)0x7fff001fee40 = v5238;

    // 0x180ddc9a3: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t609;
    *(uint8_t*)0x7fff001fee4e = t610;
    *(uint8_t*)0x7fff001fee4d = t611;
    *(uint8_t*)0x7fff001fee4c = t612;
    *(uint8_t*)0x7fff001fee4b = t613;
    *(uint8_t*)0x7fff001fee4a = t614;
    *(uint8_t*)0x7fff001fee49 = t615;
    *(uint64_t*)0x7fff001fee48 = v5228;

    // 0x180ddc9bf: mov qword ptr [r10 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t616;
    *(uint8_t*)0x7fff001fee7e = t617;
    *(uint8_t*)0x7fff001fee7d = t618;
    *(uint8_t*)0x7fff001fee7c = t619;
    *(uint8_t*)0x7fff001fee7b = t620;
    *(uint8_t*)0x7fff001fee7a = t621;
    *(uint8_t*)0x7fff001fee79 = t622;
    *(uint64_t*)0x7fff001fee78 = v5278;

    // 0x180ddc9d8: mov qword ptr [r10 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t623;
    *(uint8_t*)0x7fff001feebe = t624;
    *(uint8_t*)0x7fff001feebd = t625;
    *(uint8_t*)0x7fff001feebc = t626;
    *(uint8_t*)0x7fff001feebb = t627;
    *(uint8_t*)0x7fff001feeba = t628;
    *(uint8_t*)0x7fff001feeb9 = t629;
    *(uint64_t*)0x7fff001feeb8 = v5313;

    // 0x180ddca04: mov qword ptr [r10 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t630;
    *(uint8_t*)0x7fff001feec6 = t631;
    *(uint8_t*)0x7fff001feec5 = t632;
    *(uint8_t*)0x7fff001feec4 = t633;
    *(uint8_t*)0x7fff001feec3 = t634;
    *(uint8_t*)0x7fff001feec2 = t635;
    *(uint8_t*)0x7fff001feec1 = t636;
    *(uint64_t*)0x7fff001feec0 = v5365;

    // 0x180ddca1a: or esi, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x180ddca23: and r8d, esi
    *(bytes<0>*)<sym> = t638;

    // 0x180ddca26: and r8d, 1
    *(bytes<0>*)<sym> = t639;

    // 0x180ddca53: mov qword ptr [r10 + 0xc0], r8
    *(uint8_t*)0x7fff001fef07 = t640;
    *(uint8_t*)0x7fff001fef06 = t641;
    *(uint8_t*)0x7fff001fef05 = t642;
    *(uint8_t*)0x7fff001fef04 = t643;
    *(uint8_t*)0x7fff001fef03 = t644;
    *(uint8_t*)0x7fff001fef02 = t645;
    *(uint8_t*)0x7fff001fef01 = t646;
    *(uint64_t*)0x7fff001fef00 = v5460;

    // 0x180ddca88: mov qword ptr [r10 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t647;
    *(uint8_t*)0x7fff001fef0e = t648;
    *(uint8_t*)0x7fff001fef0d = t649;
    *(uint8_t*)0x7fff001fef0c = t650;
    *(uint8_t*)0x7fff001fef0b = t651;
    *(uint8_t*)0x7fff001fef0a = t652;
    *(uint8_t*)0x7fff001fef09 = t653;
    *(uint64_t*)0x7fff001fef08 = v5516;

    // 0x180ddcb11: mov qword ptr [r10 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t654;
    *(uint8_t*)0x7fff001fefde = t655;
    *(uint8_t*)0x7fff001fefdd = t656;
    *(uint8_t*)0x7fff001fefdc = t657;
    *(uint8_t*)0x7fff001fefdb = t658;
    *(uint8_t*)0x7fff001fefda = t659;
    *(uint8_t*)0x7fff001fefd9 = t660;
    *(uint64_t*)0x7fff001fefd8 = v5674;

    // 0x180ddcb35: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t661;
    *(uint8_t*)0x7fff001fefe6 = t662;
    *(uint8_t*)0x7fff001fefe5 = t663;
    *(uint8_t*)0x7fff001fefe4 = t664;
    *(uint8_t*)0x7fff001fefe3 = t665;
    *(uint8_t*)0x7fff001fefe2 = t666;
    *(uint8_t*)0x7fff001fefe1 = t667;
    *(uint64_t*)0x7fff001fefe0 = v5729;

    // 0x180ddcb69: mov qword ptr [r10 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v5782;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5957;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t668;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = v5252;
    *(uint8_t*)0x7fff001fedc6 = v5253;
    *(uint8_t*)0x7fff001fedc5 = v5254;
    *(uint8_t*)0x7fff001fedc4 = v5255;
    *(uint8_t*)0x7fff001fedc3 = v5256;
    *(uint8_t*)0x7fff001fedc2 = v5257;
    *(uint8_t*)0x7fff001fedc1 = v5258;
    *(uint8_t*)0x7fff001fedbf = v5241;
    *(uint8_t*)0x7fff001fedbe = v5242;
    *(uint8_t*)0x7fff001fedbd = v5243;
    *(uint8_t*)0x7fff001fedbc = v5244;
    *(uint8_t*)0x7fff001fedbb = v5245;
    *(uint8_t*)0x7fff001fedba = v5246;
    *(uint8_t*)0x7fff001fedb9 = v5247;
    *(uint128_t*)0x7fff001fedb8 = v5990;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint128_t*)0x7fff001fedc8 = 0x2;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t669;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = v5287;
    *(uint8_t*)0x7fff001fedf6 = v5288;
    *(uint8_t*)0x7fff001fedf5 = v5289;
    *(uint8_t*)0x7fff001fedf4 = v5290;
    *(uint8_t*)0x7fff001fedf3 = v5291;
    *(uint8_t*)0x7fff001fedf2 = v5292;
    *(uint8_t*)0x7fff001fedf1 = v5293;
    *(uint8_t*)0x7fff001fedef = v2146;
    *(uint8_t*)0x7fff001fedee = v2147;
    *(uint8_t*)0x7fff001feded = v2148;
    *(uint8_t*)0x7fff001fedec = v2149;
    *(uint8_t*)0x7fff001fedeb = v2150;
    *(uint8_t*)0x7fff001fedea = v2151;
    *(uint8_t*)0x7fff001fede9 = v2152;
    *(uint128_t*)0x7fff001fede8 = v6105;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xb6;
    *(uint128_t*)0x7fff001fee08 = 0x17fffb669;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t670;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v5322;
    *(uint8_t*)0x7fff001fee36 = v5323;
    *(uint8_t*)0x7fff001fee35 = v5324;
    *(uint8_t*)0x7fff001fee34 = v5325;
    *(uint8_t*)0x7fff001fee33 = v5326;
    *(uint8_t*)0x7fff001fee32 = v5327;
    *(uint8_t*)0x7fff001fee31 = v5328;
    *(uint8_t*)0x7fff001fee2f = v2275;
    *(uint8_t*)0x7fff001fee2e = v2276;
    *(uint8_t*)0x7fff001fee2d = v2277;
    *(uint8_t*)0x7fff001fee2c = v2278;
    *(uint8_t*)0x7fff001fee2b = v2279;
    *(uint8_t*)0x7fff001fee2a = v2280;
    *(uint8_t*)0x7fff001fee29 = v2281;
    *(uint128_t*)0x7fff001fee28 = v6258;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t671;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = v2316;
    *(uint8_t*)0x7fff001fee46 = v2317;
    *(uint8_t*)0x7fff001fee45 = v2318;
    *(uint8_t*)0x7fff001fee44 = v2319;
    *(uint8_t*)0x7fff001fee43 = v2320;
    *(uint8_t*)0x7fff001fee42 = v2321;
    *(uint8_t*)0x7fff001fee41 = v2322;
    *(uint8_t*)0x7fff001fee3f = v5374;
    *(uint8_t*)0x7fff001fee3e = v5375;
    *(uint8_t*)0x7fff001fee3d = v5376;
    *(uint8_t*)0x7fff001fee3c = v5377;
    *(uint8_t*)0x7fff001fee3b = v5378;
    *(uint8_t*)0x7fff001fee3a = v5379;
    *(uint8_t*)0x7fff001fee39 = v5380;
    *(uint128_t*)0x7fff001fee38 = v6297;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t672;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = v2365;
    *(uint8_t*)0x7fff001fee66 = v2366;
    *(uint8_t*)0x7fff001fee65 = v2367;
    *(uint8_t*)0x7fff001fee64 = v2368;
    *(uint8_t*)0x7fff001fee63 = v2369;
    *(uint8_t*)0x7fff001fee62 = v2370;
    *(uint8_t*)0x7fff001fee61 = v2371;
    *(uint8_t*)0x7fff001fee60 = v2372;
    *(uint8_t*)0x7fff001fee5f = v2346;
    *(uint8_t*)0x7fff001fee5e = v2347;
    *(uint8_t*)0x7fff001fee5d = v2348;
    *(uint8_t*)0x7fff001fee5c = v2349;
    *(uint8_t*)0x7fff001fee5b = v2350;
    *(uint8_t*)0x7fff001fee5a = v2351;
    *(uint8_t*)0x7fff001fee59 = v2352;
    *(uint128_t*)0x7fff001fee58 = v6374;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t673;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = v2376;
    *(uint8_t*)0x7fff001fee76 = v2377;
    *(uint8_t*)0x7fff001fee75 = v2378;
    *(uint8_t*)0x7fff001fee74 = v2379;
    *(uint8_t*)0x7fff001fee73 = v2380;
    *(uint8_t*)0x7fff001fee72 = v2381;
    *(uint8_t*)0x7fff001fee71 = v2382;
    *(uint8_t*)0x7fff001fee70 = v2383;
    *(uint8_t*)0x7fff001fee6f = v2357;
    *(uint8_t*)0x7fff001fee6e = v2358;
    *(uint8_t*)0x7fff001fee6d = v2359;
    *(uint8_t*)0x7fff001fee6c = v2360;
    *(uint8_t*)0x7fff001fee6b = v2361;
    *(uint8_t*)0x7fff001fee6a = v2362;
    *(uint8_t*)0x7fff001fee69 = v2363;
    *(uint128_t*)0x7fff001fee68 = v6413;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t674;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = v5525;
    *(uint8_t*)0x7fff001fee86 = v5526;
    *(uint8_t*)0x7fff001fee85 = v5527;
    *(uint8_t*)0x7fff001fee84 = v5528;
    *(uint8_t*)0x7fff001fee83 = v5529;
    *(uint8_t*)0x7fff001fee82 = v5530;
    *(uint8_t*)0x7fff001fee81 = v5531;
    *(uint8_t*)0x7fff001fee7f = v5465;
    *(uint8_t*)0x7fff001fee7e = v5466;
    *(uint8_t*)0x7fff001fee7d = v5467;
    *(uint8_t*)0x7fff001fee7c = v5468;
    *(uint8_t*)0x7fff001fee7b = v5469;
    *(uint8_t*)0x7fff001fee7a = v5470;
    *(uint8_t*)0x7fff001fee79 = v5471;
    *(uint128_t*)0x7fff001fee78 = v6452;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t675;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2475;
    *(uint8_t*)0x7fff001feeb6 = v2476;
    *(uint8_t*)0x7fff001feeb5 = v2477;
    *(uint8_t*)0x7fff001feeb4 = v2478;
    *(uint8_t*)0x7fff001feeb3 = v2479;
    *(uint8_t*)0x7fff001feeb2 = v2480;
    *(uint8_t*)0x7fff001feeb1 = v2481;
    *(uint8_t*)0x7fff001feeb0 = v2482;
    *(uint8_t*)0x7fff001feeaf = v2464;
    *(uint8_t*)0x7fff001feeae = v2465;
    *(uint8_t*)0x7fff001feead = v2466;
    *(uint8_t*)0x7fff001feeac = v2467;
    *(uint8_t*)0x7fff001feeab = v2468;
    *(uint8_t*)0x7fff001feeaa = v2469;
    *(uint8_t*)0x7fff001feea9 = v2470;
    *(uint128_t*)0x7fff001feea8 = v6567;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t676;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = v2543;
    *(uint8_t*)0x7fff001feee6 = v2544;
    *(uint8_t*)0x7fff001feee5 = v2545;
    *(uint8_t*)0x7fff001feee4 = v2546;
    *(uint8_t*)0x7fff001feee3 = v2547;
    *(uint8_t*)0x7fff001feee2 = v2548;
    *(uint8_t*)0x7fff001feee1 = v2549;
    *(uint8_t*)0x7fff001feedf = v2524;
    *(uint8_t*)0x7fff001feede = v2525;
    *(uint8_t*)0x7fff001feedd = v2526;
    *(uint8_t*)0x7fff001feedc = v2527;
    *(uint8_t*)0x7fff001feedb = v2528;
    *(uint8_t*)0x7fff001feeda = v2529;
    *(uint8_t*)0x7fff001feed9 = v2530;
    *(uint128_t*)0x7fff001feed8 = v6682;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t677;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v2554;
    *(uint8_t*)0x7fff001feef6 = v2555;
    *(uint8_t*)0x7fff001feef5 = v2556;
    *(uint8_t*)0x7fff001feef4 = v2557;
    *(uint8_t*)0x7fff001feef3 = v2558;
    *(uint8_t*)0x7fff001feef2 = v2559;
    *(uint8_t*)0x7fff001feef1 = v2560;
    *(uint8_t*)0x7fff001feef0 = v2561;
    *(uint8_t*)0x7fff001feeef = v2535;
    *(uint8_t*)0x7fff001feeee = v2536;
    *(uint8_t*)0x7fff001feeed = v2537;
    *(uint8_t*)0x7fff001feeec = v2538;
    *(uint8_t*)0x7fff001feeeb = v2539;
    *(uint8_t*)0x7fff001feeea = v2540;
    *(uint8_t*)0x7fff001feee9 = v2541;
    *(uint128_t*)0x7fff001feee8 = v6721;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t678;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = v2633;
    *(uint8_t*)0x7fff001fef36 = v2634;
    *(uint8_t*)0x7fff001fef35 = v2635;
    *(uint8_t*)0x7fff001fef34 = v2636;
    *(uint8_t*)0x7fff001fef33 = v2637;
    *(uint8_t*)0x7fff001fef32 = v2638;
    *(uint8_t*)0x7fff001fef31 = v2639;
    *(uint8_t*)0x7fff001fef2f = v2622;
    *(uint8_t*)0x7fff001fef2e = v2623;
    *(uint8_t*)0x7fff001fef2d = v2624;
    *(uint8_t*)0x7fff001fef2c = v2625;
    *(uint8_t*)0x7fff001fef2b = v2626;
    *(uint8_t*)0x7fff001fef2a = v2627;
    *(uint8_t*)0x7fff001fef29 = v2628;
    *(uint128_t*)0x7fff001fef28 = v6874;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t679;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef57 = v5683;
    *(uint8_t*)0x7fff001fef56 = v5684;
    *(uint8_t*)0x7fff001fef55 = v5685;
    *(uint8_t*)0x7fff001fef54 = v5686;
    *(uint8_t*)0x7fff001fef53 = v5687;
    *(uint8_t*)0x7fff001fef52 = v5688;
    *(uint8_t*)0x7fff001fef51 = v5689;
    *(uint8_t*)0x7fff001fef4f = v2663;
    *(uint8_t*)0x7fff001fef4e = v2664;
    *(uint8_t*)0x7fff001fef4d = v2665;
    *(uint8_t*)0x7fff001fef4c = v2666;
    *(uint8_t*)0x7fff001fef4b = v2667;
    *(uint8_t*)0x7fff001fef4a = v2668;
    *(uint8_t*)0x7fff001fef49 = v2669;
    *(uint128_t*)0x7fff001fef48 = v6951;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084a583: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fedbf = t680;
    *(uint8_t*)0x7fff001fedbe = t681;
    *(uint8_t*)0x7fff001fedbd = t682;
    *(uint8_t*)0x7fff001fedbc = t683;
    *(uint8_t*)0x7fff001fedbb = t684;
    *(uint8_t*)0x7fff001fedba = t685;
    *(uint8_t*)0x7fff001fedb9 = t686;
    *(uint64_t*)0x7fff001fedb8 = v7013;

    // 0x18084a594: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef57 = t687;
    *(uint8_t*)0x7fff001fef56 = t688;
    *(uint8_t*)0x7fff001fef55 = t689;
    *(uint8_t*)0x7fff001fef54 = t690;
    *(uint8_t*)0x7fff001fef53 = t691;
    *(uint8_t*)0x7fff001fef52 = t692;
    *(uint8_t*)0x7fff001fef51 = t693;
    *(uint64_t*)0x7fff001fef50 = v7034;

    // 0x1810faf95: push rbp
    *(uint8_t*)0x7fff001feda7 = t694;
    *(uint8_t*)0x7fff001feda6 = t695;
    *(uint8_t*)0x7fff001feda5 = t696;
    *(uint8_t*)0x7fff001feda4 = t697;
    *(uint8_t*)0x7fff001feda3 = t698;
    *(uint8_t*)0x7fff001feda2 = t699;
    *(uint8_t*)0x7fff001feda1 = t700;
    *(uint64_t*)0x7fff001feda0 = v5953;

    // 0x1810fafa0: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fecd7 = t701;
    *(uint8_t*)0x7fff001fecd6 = t702;
    *(uint8_t*)0x7fff001fecd5 = t703;
    *(uint8_t*)0x7fff001fecd4 = t704;
    *(uint8_t*)0x7fff001fecd3 = t705;
    *(uint8_t*)0x7fff001fecd2 = t706;
    *(uint8_t*)0x7fff001fecd1 = t707;
    *(uint64_t*)0x7fff001fecd0 = v6990;

    // 0x1810fafab: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fec9f = t708;
    *(uint8_t*)0x7fff001fec9e = t709;
    *(uint8_t*)0x7fff001fec9d = t710;
    *(uint8_t*)0x7fff001fec9c = t711;
    *(uint8_t*)0x7fff001fec9b = t712;
    *(uint8_t*)0x7fff001fec9a = t713;
    *(uint8_t*)0x7fff001fec99 = t714;
    *(uint64_t*)0x7fff001fec98 = v7106;

    // 0x1810fafb7: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fecff = t715;
    *(uint8_t*)0x7fff001fecfe = t716;
    *(uint8_t*)0x7fff001fecfd = t717;
    *(uint8_t*)0x7fff001fecfc = t718;
    *(uint8_t*)0x7fff001fecfb = t719;
    *(uint8_t*)0x7fff001fecfa = t720;
    *(uint8_t*)0x7fff001fecf9 = t721;
    *(uint64_t*)0x7fff001fecf8 = v7119;

    // 0x1810fafc3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fecbf = t722;
    *(uint8_t*)0x7fff001fecbe = t723;
    *(uint8_t*)0x7fff001fecbd = t724;
    *(uint8_t*)0x7fff001fecbc = t725;
    *(uint8_t*)0x7fff001fecbb = t726;
    *(uint8_t*)0x7fff001fecba = t727;
    *(uint8_t*)0x7fff001fecb9 = t728;
    *(uint64_t*)0x7fff001fecb8 = v7132;

    // 0x1810fafcf: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x1;
    *(uint8_t*)0x7fff001fec13 = 0x7f;
    *(uint8_t*)0x7fff001fec12 = 0xff;
    *(uint8_t*)0x7fff001fec11 = 0xb6;
    *(uint64_t*)0x7fff001fec10 = v7145;

    // 0x1810faff8: cmp r10, rax
    *(bytes<0>*)<sym> = t729;

    // 0x1810fb02f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fecaf = t730;
    *(uint8_t*)0x7fff001fecae = t731;
    *(uint8_t*)0x7fff001fecad = t732;
    *(uint8_t*)0x7fff001fecac = t733;
    *(uint8_t*)0x7fff001fecab = t734;
    *(uint8_t*)0x7fff001fecaa = t735;
    *(uint8_t*)0x7fff001feca9 = t736;
    *(uint64_t*)0x7fff001feca8 = v7224;

    // 0x1810fb048: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fec5f = t737;
    *(uint8_t*)0x7fff001fec5e = t738;
    *(uint8_t*)0x7fff001fec5d = t739;
    *(uint8_t*)0x7fff001fec5c = t740;
    *(uint8_t*)0x7fff001fec5b = t741;
    *(uint8_t*)0x7fff001fec5a = t742;
    *(uint8_t*)0x7fff001fec59 = t743;
    *(uint64_t*)0x7fff001fec58 = v7257;

    // 0x1810fb057: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001feca7 = t744;
    *(uint8_t*)0x7fff001feca6 = t745;
    *(uint8_t*)0x7fff001feca5 = t746;
    *(uint8_t*)0x7fff001feca4 = t747;
    *(uint8_t*)0x7fff001feca3 = t748;
    *(uint8_t*)0x7fff001feca2 = t749;
    *(uint8_t*)0x7fff001feca1 = t750;
    *(uint64_t*)0x7fff001feca0 = v7270;

    // 0x1810fb066: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fecb7 = t751;
    *(uint8_t*)0x7fff001fecb6 = t752;
    *(uint8_t*)0x7fff001fecb5 = t753;
    *(uint8_t*)0x7fff001fecb4 = t754;
    *(uint8_t*)0x7fff001fecb3 = t755;
    *(uint8_t*)0x7fff001fecb2 = t756;
    *(uint8_t*)0x7fff001fecb1 = t757;
    *(uint64_t*)0x7fff001fecb0 = v7283;

    // 0x1810fb075: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7296;

    // 0x1810fb084: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v7309;

    // 0x1810fb093: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v7322;

    // 0x1810fb0a2: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v7335;

    // 0x1810fb0b3: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fefff = t751;
    *(uint8_t*)0x7fff001feffe = t752;
    *(uint8_t*)0x7fff001feffd = t753;
    *(uint8_t*)0x7fff001feffc = t754;
    *(uint8_t*)0x7fff001feffb = t755;
    *(uint8_t*)0x7fff001feffa = t756;
    *(uint8_t*)0x7fff001feff9 = t757;
    *(uint64_t*)0x7fff001feff8 = v7283;

    // 0x1810fb0eb: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001feff7 = t715;
    *(uint8_t*)0x7fff001feff6 = t716;
    *(uint8_t*)0x7fff001feff5 = t717;
    *(uint8_t*)0x7fff001feff4 = t718;
    *(uint8_t*)0x7fff001feff3 = t719;
    *(uint8_t*)0x7fff001feff2 = t720;
    *(uint8_t*)0x7fff001feff1 = t721;
    *(uint64_t*)0x7fff001feff0 = v7119;

    // 0x1810fb175: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fefef = t758;
    *(uint8_t*)0x7fff001fefee = t759;
    *(uint8_t*)0x7fff001fefed = t760;
    *(uint8_t*)0x7fff001fefec = t761;
    *(uint8_t*)0x7fff001fefeb = t762;
    *(uint8_t*)0x7fff001fefea = t763;
    *(uint8_t*)0x7fff001fefe9 = t764;
    *(uint64_t*)0x7fff001fefe8 = v7534;

    // 0x1810fb1da: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fec47 = t765;
    *(uint8_t*)0x7fff001fec46 = t766;
    *(uint8_t*)0x7fff001fec45 = t767;
    *(uint8_t*)0x7fff001fec44 = t768;
    *(uint8_t*)0x7fff001fec43 = t769;
    *(uint8_t*)0x7fff001fec42 = t770;
    *(uint8_t*)0x7fff001fec41 = t771;
    *(uint64_t*)0x7fff001fec40 = v7657;

    // 0x1810fb1f1: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001fec3f = t772;
    *(uint8_t*)0x7fff001fec3e = t773;
    *(uint8_t*)0x7fff001fec3d = t774;
    *(uint8_t*)0x7fff001fec3c = t775;
    *(uint8_t*)0x7fff001fec3b = t776;
    *(uint8_t*)0x7fff001fec3a = t777;
    *(uint8_t*)0x7fff001fec39 = t778;
    *(uint64_t*)0x7fff001fec38 = v7684;

    // 0x1810fb1fc: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fec37 = t779;
    *(uint8_t*)0x7fff001fec36 = t780;
    *(uint8_t*)0x7fff001fec35 = t781;
    *(uint8_t*)0x7fff001fec34 = t782;
    *(uint8_t*)0x7fff001fec33 = t783;
    *(uint8_t*)0x7fff001fec32 = t784;
    *(uint8_t*)0x7fff001fec31 = t785;
    *(uint64_t*)0x7fff001fec30 = v7703;

    // 0x1810fb20d: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x180340f77 = t786;
    *(uint8_t*)0x180340f76 = t787;
    *(uint8_t*)0x180340f75 = t788;
    *(uint8_t*)0x180340f74 = t789;
    *(uint8_t*)0x180340f73 = t790;
    *(uint8_t*)0x180340f72 = t791;
    *(uint8_t*)0x180340f71 = t792;
    *(uint64_t*)0x180340f70 = v7515;

    // 0x1810fb211: movq xmm0, r9
    *(bytes<0>*)<sym> = t793;

    // 0x1810fb216: movq xmm1, r8
    *(bytes<0>*)<sym> = t794;

    // 0x1810fb21b: punpcklqdq xmm0, xmm1
    *(bytes<0>*)<sym> = t795;

    // 0x1810fb229: movdqu xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fefb7 = t779;
    *(uint8_t*)0x7fff001fefb6 = t780;
    *(uint8_t*)0x7fff001fefb5 = t781;
    *(uint8_t*)0x7fff001fefb4 = t782;
    *(uint8_t*)0x7fff001fefb3 = t783;
    *(uint8_t*)0x7fff001fefb2 = t784;
    *(uint8_t*)0x7fff001fefb1 = t785;
    *(uint8_t*)0x7fff001fefaf = t772;
    *(uint8_t*)0x7fff001fefae = t773;
    *(uint8_t*)0x7fff001fefad = t774;
    *(uint8_t*)0x7fff001fefac = t775;
    *(uint8_t*)0x7fff001fefab = t776;
    *(uint8_t*)0x7fff001fefaa = t777;
    *(uint8_t*)0x7fff001fefa9 = t778;
    *(uint128_t*)0x7fff001fefa8 = v7741;

    // 0x1810fb252: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed07 = t796;
    *(uint8_t*)0x7fff001fed06 = t797;
    *(uint8_t*)0x7fff001fed05 = t798;
    *(uint8_t*)0x7fff001fed04 = t799;
    *(uint8_t*)0x7fff001fed03 = t800;
    *(uint8_t*)0x7fff001fed02 = t801;
    *(uint8_t*)0x7fff001fed01 = t802;
    *(uint64_t*)0x7fff001fed00 = v7188;

    // 0x1810fb26c: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fed37 = t803;
    *(uint8_t*)0x7fff001fed36 = t804;
    *(uint8_t*)0x7fff001fed35 = t805;
    *(uint8_t*)0x7fff001fed34 = t806;
    *(uint8_t*)0x7fff001fed33 = t807;
    *(uint8_t*)0x7fff001fed32 = t808;
    *(uint8_t*)0x7fff001fed31 = t809;
    *(uint64_t*)0x7fff001fed30 = v7158;

    // 0x1810fb2a0: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1440;

    // 0x1810fb2b3: mov qword ptr [r10 + rdi], r8
    *(uint8_t*)0x7fff001fefbf = t810;
    *(uint8_t*)0x7fff001fefbe = t811;
    *(uint8_t*)0x7fff001fefbd = t812;
    *(uint8_t*)0x7fff001fefbc = t813;
    *(uint8_t*)0x7fff001fefbb = t814;
    *(uint8_t*)0x7fff001fefba = t815;
    *(uint8_t*)0x7fff001fefb9 = t816;
    *(uint64_t*)0x7fff001fefb8 = v7847;

    // 0x1810fb2c7: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7474;

    // 0x1810fb2d2: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb324: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7186;

    // 0x1810fb338: mov dword ptr [rbp - 0x34], ebx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1810fb34c: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8097;

    // 0x1810fb35c: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1810fb35f: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x18c1;

    // 0x1810fb37b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fed88 = v8176;

    // 0x1810fb37f: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb3b8: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x10;

    // 0x1810fb3c9: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb45d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v8480;

    // 0x1810fb471: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fed98 = v8404;

    // 0x1810fb497: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fed67 = 0xbf;
    *(uint8_t*)0x7fff001fed66 = 0x6b;
    *(uint8_t*)0x7fff001fed65 = 0x1f;
    *(uint8_t*)0x7fff001fed64 = 0xa3;
    *(uint64_t*)0x7fff001fed60 = v8453;

    // 0x1810fb4ad: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v8589;

    // 0x1810fb4f7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb4fd: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v8693;

    // 0x1810fb5ad: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8717;

    // 0x1810fb5c0: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb5c6: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x1;
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x1810fb5fb: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fed58 = v8821;

    // 0x1810fb60b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb614: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint32_t*)0x7fff001fece4 = 0x1;

    // 0x1810fb65a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb660: mov dword ptr [rbp - 0xb4], ebx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint32_t*)0x7fff001fecec = 0x1;

    // 0x1810fb675: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fed70 = v9134;

    // 0x1810fb6ad: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fed97 = t817;
    *(uint8_t*)0x7fff001fed96 = t818;
    *(uint8_t*)0x7fff001fed95 = t819;
    *(uint8_t*)0x7fff001fed94 = t820;
    *(uint8_t*)0x7fff001fed93 = t821;
    *(uint8_t*)0x7fff001fed92 = t822;
    *(uint8_t*)0x7fff001fed91 = t823;
    *(uint64_t*)0x7fff001fed90 = v9202;

    // 0x1810fb6b1: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8760;

    // 0x1810fb6c7: cmp esi, r13d
    *(bytes<0>*)<sym> = 0xff000008;

    // 0x1810fb6e5: cmp dword ptr [rbp - 0x20], edx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1810fb712: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fed1f = t824;
    *(uint8_t*)0x7fff001fed1e = t825;
    *(uint8_t*)0x7fff001fed1d = t826;
    *(uint8_t*)0x7fff001fed1c = t827;
    *(uint8_t*)0x7fff001fed1b = t828;
    *(uint8_t*)0x7fff001fed1a = t829;
    *(uint8_t*)0x7fff001fed19 = t830;
    *(uint64_t*)0x7fff001fed18 = v9355;

    // 0x1810fb71f: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9188;

    // 0x1810fb72d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fed50 = v9403;

    // 0x1810fb746: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1810fb750: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1810fb76e: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb778: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb791: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fed78 = v9558;

    // 0x1810fb7a3: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1810fb7b0: cmp dword ptr [rbp - 0x20], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb7b9: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb7cb: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb7e0: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb7fc: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb811: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb82b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v9830;

    // 0x1810fb83b: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9853;

    // 0x1810fb844: cmp dword ptr [rbp - 0x98], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb854: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9896;

    // 0x1810fb862: cmp dword ptr [rbp - 0x90], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb86f: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb889: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9992;

    // 0x1810fb9ae: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10364;

    // 0x1810fba49: mov r8d, r15d
    *(bytes<0>*)<sym> = t831;

    // 0x1810fba51: and r8d, esi
    *(bytes<0>*)<sym> = t832;

    // 0x1810fba54: lea r9d, [r15 + r13]
    *(bytes<0>*)<sym> = t833;

    // 0x1810fba58: and r9d, esi
    *(bytes<0>*)<sym> = t834;

    // 0x1810fba5b: lea ecx, [r15 + r13]
    *(bytes<0>*)<sym> = t833;

    // 0x1810fba5f: add ecx, 0x20
    *(bytes<0>*)<sym> = t835;

    // 0x1810fba62: and ecx, esi
    *(bytes<0>*)<sym> = t836;

    // 0x1810fba6b: mov eax, edi
    *(bytes<0>*)<sym> = t837;

    // 0x1810fba6d: and eax, esi
    *(bytes<0>*)<sym> = t838;

    // 0x1810fba7e: cmp r8d, r9d
    *(bytes<0>*)<sym> = t839;

    // 0x1810fba84: add esi, ebx
    *(bytes<0>*)<sym> = t840;

    // 0x1810fba86: lea r8d, [rsi + rdi]
    *(bytes<0>*)<sym> = t841;

    // 0x1810fba8a: and r8d, r10d
    *(bytes<0>*)<sym> = t842;

    // 0x1810fba8d: cmp ecx, r9d
    *(bytes<0>*)<sym> = t843;

    // 0x1810fba93: adc r11d, edi
    *(bytes<0>*)<sym> = t844;

    // 0x1810fbaae: add r14d, r11d
    *(bytes<0>*)<sym> = t845;

    // 0x1810fbab7: and r10d, r11d
    *(bytes<0>*)<sym> = t846;

    // 0x1810fbabd: cmp eax, r8d
    *(bytes<0>*)<sym> = t847;

    // 0x1810fbac6: test esi, 0xffffff
    *(bytes<0>*)<sym> = t848;

    // 0x1810fbacf: and eax, ebx
    *(bytes<0>*)<sym> = t849;

    // 0x1810fbad1: or eax, r11d
    *(bytes<0>*)<sym> = t850;

    // 0x1810fbad4: cmp r10d, r8d
    *(bytes<0>*)<sym> = t851;

    // 0x1810fbadd: movzx r10d, bx
    *(bytes<0>*)<sym> = t852;
    *(bytes<0>*)<sym> = t853;

    // 0x1810fbafc: lea r10d, [r15 + r13]
    *(bytes<0>*)<sym> = t833;

    // 0x1810fbb00: add r10d, 0x30
    *(bytes<0>*)<sym> = t854;

    // 0x1810fbb0c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fed27 = t855;
    *(uint8_t*)0x7fff001fed26 = t856;
    *(uint8_t*)0x7fff001fed25 = t857;
    *(uint8_t*)0x7fff001fed24 = t858;
    *(uint8_t*)0x7fff001fed23 = t859;
    *(uint8_t*)0x7fff001fed22 = t860;
    *(uint8_t*)0x7fff001fed21 = t861;
    *(uint64_t*)0x7fff001fed20 = v10837;

    // 0x1810fbb21: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fed7f = t862;
    *(uint8_t*)0x7fff001fed7e = t863;
    *(uint8_t*)0x7fff001fed7d = t864;
    *(uint8_t*)0x7fff001fed7c = t865;
    *(uint8_t*)0x7fff001fed7b = t866;
    *(uint8_t*)0x7fff001fed7a = t867;
    *(uint8_t*)0x7fff001fed79 = t868;
    *(uint64_t*)0x7fff001fed78 = v10870;

    // 0x1810fbb2b: and r10d, r15d
    *(bytes<0>*)<sym> = t869;

    // 0x1810fbb2e: cmp r10d, r9d
    *(bytes<0>*)<sym> = t870;

    // 0x1810fbb31: adc esi, edi
    *(bytes<0>*)<sym> = t871;

    // 0x1810fbb3c: and ecx, r15d
    *(bytes<0>*)<sym> = t872;

    // 0x1810fbb3f: cmp ecx, r8d
    *(bytes<0>*)<sym> = t873;

    // 0x1810fbb52: movzx eax, ax
    *(bytes<0>*)<sym> = t874;
    *(bytes<0>*)<sym> = t875;

    // 0x1810fbb5f: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fed97 = t876;
    *(uint8_t*)0x7fff001fed96 = t877;
    *(uint8_t*)0x7fff001fed95 = t878;
    *(uint8_t*)0x7fff001fed94 = t879;
    *(uint8_t*)0x7fff001fed93 = t880;
    *(uint8_t*)0x7fff001fed92 = t881;
    *(uint8_t*)0x7fff001fed91 = t882;
    *(uint64_t*)0x7fff001fed90 = v10976;

    // 0x1810fbc17: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11038;

    // 0x1810fbc8c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf9064537fc61a48;

    // 0x1810fbcd7: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fed98 = v11397;

    // 0x1810fbd4a: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11554;

    // 0x1810fbd59: mov ecx, eax
    *(bytes<0>*)<sym> = t883;

    // 0x1810fbd5f: and ecx, r14d
    *(bytes<0>*)<sym> = t884;

    // 0x1810fbd62: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fed8f = t885;
    *(uint8_t*)0x7fff001fed8e = t886;
    *(uint8_t*)0x7fff001fed8d = t887;
    *(uint8_t*)0x7fff001fed8c = t888;
    *(uint8_t*)0x7fff001fed8b = t889;
    *(uint8_t*)0x7fff001fed8a = t890;
    *(uint8_t*)0x7fff001fed89 = t891;
    *(uint64_t*)0x7fff001fed88 = v11585;

    // 0x1810fbd8f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfdf001d3a0ce24a9;

    // 0x1810fbd95: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1810fbdd6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4ecfb6eda8ed73f8;

    // 0x1810fbddd: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1810fbe1b: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fef9f = t892;
    *(uint8_t*)0x7fff001fef9e = t893;
    *(uint8_t*)0x7fff001fef9d = t894;
    *(uint8_t*)0x7fff001fef9c = t895;
    *(uint8_t*)0x7fff001fef9b = t896;
    *(uint8_t*)0x7fff001fef9a = t897;
    *(uint8_t*)0x7fff001fef99 = t898;
    *(uint64_t*)0x7fff001fef98 = v11808;

    // 0x1810fbe44: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9083f46a51b58e41;

    // 0x1810fbe4d: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x1810fbe7f: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fed7f = 0x7a;
    *(uint8_t*)0x7fff001fed7e = 0xd9;
    *(uint8_t*)0x7fff001fed7d = 0xc0;
    *(uint8_t*)0x7fff001fed7c = 0x66;
    *(uint8_t*)0x7fff001fed7b = 0xe;
    *(uint8_t*)0x7fff001fed7a = 0x61;
    *(uint8_t*)0x7fff001fed79 = 0xcb;
    *(uint64_t*)0x7fff001fed78 = v11936;

    // 0x1810fbed1: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fec87 = 0x4a;
    *(uint8_t*)0x7fff001fec86 = 0x1e;
    *(uint8_t*)0x7fff001fec85 = 0xb;
    *(uint8_t*)0x7fff001fec84 = 0x65;
    *(uint8_t*)0x7fff001fec83 = 0xec;
    *(uint8_t*)0x7fff001fec82 = 0xec;
    *(uint8_t*)0x7fff001fec81 = 0xf4;
    *(uint64_t*)0x7fff001fec80 = v12048;

    // 0x1810fbee2: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fed27 = t899;
    *(uint8_t*)0x7fff001fed26 = t900;
    *(uint8_t*)0x7fff001fed25 = t901;
    *(uint8_t*)0x7fff001fed24 = t902;
    *(uint8_t*)0x7fff001fed23 = t903;
    *(uint8_t*)0x7fff001fed22 = t904;
    *(uint8_t*)0x7fff001fed21 = t905;
    *(uint64_t*)0x7fff001fed20 = v12069;

    // 0x1810fbf10: movzx edi, bl
    *(bytes<0>*)<sym> = t906;
    *(bytes<0>*)<sym> = t907;

    // 0x1810fbf1a: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fed9f = t908;
    *(uint8_t*)0x7fff001fed9e = t909;
    *(uint8_t*)0x7fff001fed9d = t910;
    *(uint8_t*)0x7fff001fed9c = t911;
    *(uint8_t*)0x7fff001fed9b = t912;
    *(uint8_t*)0x7fff001fed9a = t913;
    *(uint8_t*)0x7fff001fed99 = t914;
    *(uint64_t*)0x7fff001fed98 = v12152;

    // 0x1810fbf35: and eax, esi
    *(bytes<0>*)<sym> = t915;

    // 0x1810fbf3e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fed77 = t916;
    *(uint8_t*)0x7fff001fed76 = t917;
    *(uint8_t*)0x7fff001fed75 = t918;
    *(uint8_t*)0x7fff001fed74 = t919;
    *(uint8_t*)0x7fff001fed73 = t920;
    *(uint8_t*)0x7fff001fed72 = t921;
    *(uint8_t*)0x7fff001fed71 = t922;
    *(uint64_t*)0x7fff001fed70 = v12200;

    // 0x1810fbf45: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fed5f = t923;
    *(uint8_t*)0x7fff001fed5e = t924;
    *(uint8_t*)0x7fff001fed5d = t925;
    *(uint8_t*)0x7fff001fed5c = t926;
    *(uint8_t*)0x7fff001fed5b = t927;
    *(uint8_t*)0x7fff001fed5a = t928;
    *(uint8_t*)0x7fff001fed59 = t929;
    *(uint64_t*)0x7fff001fed58 = v12224;

    // 0x1810fbf5d: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12102;

    // 0x1810fbf68: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fec8f = t930;
    *(uint8_t*)0x7fff001fec8e = t931;
    *(uint8_t*)0x7fff001fec8d = t932;
    *(uint8_t*)0x7fff001fec8c = t933;
    *(uint8_t*)0x7fff001fec8b = t889;
    *(uint8_t*)0x7fff001fec8a = t890;
    *(uint8_t*)0x7fff001fec89 = t891;
    *(uint64_t*)0x7fff001fec88 = v12270;

    // 0x1810fbf75: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fec97 = t934;
    *(uint8_t*)0x7fff001fec96 = t935;
    *(uint8_t*)0x7fff001fec95 = t936;
    *(uint8_t*)0x7fff001fec94 = t937;
    *(uint8_t*)0x7fff001fec93 = t938;
    *(uint8_t*)0x7fff001fec92 = t939;
    *(uint8_t*)0x7fff001fec91 = t940;
    *(uint64_t*)0x7fff001fec90 = v12295;

    // 0x1810fbf83: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fecff = t941;
    *(uint8_t*)0x7fff001fecfe = t942;
    *(uint8_t*)0x7fff001fecfd = t943;
    *(uint8_t*)0x7fff001fecfc = t944;
    *(uint8_t*)0x7fff001fecfb = t945;
    *(uint8_t*)0x7fff001fecfa = t946;
    *(uint8_t*)0x7fff001fecf9 = t947;
    *(uint64_t*)0x7fff001fecf8 = v12317;

    // 0x1810fbf8a: mov r12d, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t948;

    // 0x1810fbfd0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810fbfd7: cmp edx, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810fbff4: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fc009: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fc067: cmp dword ptr [rbp - 0x34], r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810fc072: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810fc097: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fc0b1: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fc11b: mov ecx, esi
    *(bytes<0>*)<sym> = t949;

    // 0x1810fc11d: and ecx, eax
    *(bytes<0>*)<sym> = t950;

    // 0x1810fc11f: add ecx, ecx
    *(bytes<0>*)<sym> = t951;

    // 0x1810fc121: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t952;

    // 0x1810fc124: and edx, r9d
    *(bytes<0>*)<sym> = t953;

    // 0x1810fc127: neg ecx
    *(bytes<0>*)<sym> = t954;

    // 0x1810fc129: lea r15d, [rsi + rcx]
    *(bytes<0>*)<sym> = t955;

    // 0x1810fc12d: add r15d, 0x34abf6
    *(bytes<0>*)<sym> = t956;

    // 0x1810fc134: and r15d, r9d
    *(bytes<0>*)<sym> = t957;

    // 0x1810fc145: and ecx, 0xffdda9f8
    *(bytes<0>*)<sym> = t958;

    // 0x1810fc14e: cmp edx, eax
    *(bytes<0>*)<sym> = t959;

    // 0x1810fc157: cmp r15d, edx
    *(bytes<0>*)<sym> = t960;

    // 0x1810fc15e: add edi, r10d
    *(bytes<0>*)<sym> = t961;

    // 0x1810fc166: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t962;

    // 0x1810fc16c: sub edx, ecx
    *(bytes<0>*)<sym> = t963;

    // 0x1810fc16e: sub edx, r11d
    *(bytes<0>*)<sym> = t964;

    // 0x1810fc180: and r8d, edx
    *(bytes<0>*)<sym> = t965;

    // 0x1810fc183: and r9d, edx
    *(bytes<0>*)<sym> = t966;

    // 0x1810fc191: and esi, 0x4106
    *(bytes<0>*)<sym> = t967;

    // 0x1810fc199: cmp r8d, eax
    *(bytes<0>*)<sym> = t968;

    // 0x1810fc1a1: test edi, 0xffffff
    *(bytes<0>*)<sym> = t969;

    // 0x1810fc1aa: and eax, r10d
    *(bytes<0>*)<sym> = t970;

    // 0x1810fc1ad: or eax, edx
    *(bytes<0>*)<sym> = t971;

    // 0x1810fc1b1: cmp r9d, r8d
    *(bytes<0>*)<sym> = t972;

    // 0x1810fc1bf: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fedbf = t973;
    *(uint8_t*)0x7fff001fedbe = t974;
    *(uint8_t*)0x7fff001fedbd = t975;
    *(uint8_t*)0x7fff001fedbc = t976;
    *(uint8_t*)0x7fff001fedbb = t977;
    *(uint8_t*)0x7fff001fedba = t978;
    *(uint8_t*)0x7fff001fedb9 = t979;
    *(uint64_t*)0x7fff001fedb8 = v13235;

    // 0x1810fc1c9: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fedc7 = t980;
    *(uint8_t*)0x7fff001fedc6 = t981;
    *(uint8_t*)0x7fff001fedc5 = t982;
    *(uint8_t*)0x7fff001fedc4 = t983;
    *(uint8_t*)0x7fff001fedc3 = t984;
    *(uint8_t*)0x7fff001fedc2 = t985;
    *(uint8_t*)0x7fff001fedc1 = t986;
    *(uint64_t*)0x7fff001fedc0 = v13248;

    // 0x1810fc1cd: mov qword ptr [rdi + 0x38], r12
    *(uint8_t*)0x7fff001fedf7 = t987;
    *(uint8_t*)0x7fff001fedf6 = t988;
    *(uint8_t*)0x7fff001fedf5 = t989;
    *(uint8_t*)0x7fff001fedf4 = t990;
    *(uint8_t*)0x7fff001fedf3 = t991;
    *(uint8_t*)0x7fff001fedf2 = t992;
    *(uint8_t*)0x7fff001fedf1 = t993;
    *(uint64_t*)0x7fff001fedf0 = v12912;

    // 0x1810fc1d7: or ecx, r11d
    *(bytes<0>*)<sym> = t994;

    // 0x1810fc1da: neg ecx
    *(bytes<0>*)<sym> = t995;

    // 0x1810fc1de: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t996;

    // 0x1810fc1e8: and edi, r11d
    *(bytes<0>*)<sym> = t997;

    // 0x1810fc1eb: or edi, edx
    *(bytes<0>*)<sym> = t998;

    // 0x1810fc1ed: or edi, esi
    *(bytes<0>*)<sym> = t999;

    // 0x1810fc1ef: add eax, r14d
    *(bytes<0>*)<sym> = t1000;

    // 0x1810fc1f2: sub eax, edi
    *(bytes<0>*)<sym> = t1001;

    // 0x1810fc1f4: add eax, 0xffffa083
    *(bytes<0>*)<sym> = t1002;

    // 0x1810fc25b: mov qword ptr [r8 + 0x78], rbx
    *(uint8_t*)0x7fff001fee37 = t1003;
    *(uint8_t*)0x7fff001fee36 = t1004;
    *(uint8_t*)0x7fff001fee35 = t1005;
    *(uint8_t*)0x7fff001fee34 = t1006;
    *(uint8_t*)0x7fff001fee33 = t1007;
    *(uint8_t*)0x7fff001fee32 = t1008;
    *(uint8_t*)0x7fff001fee31 = t1009;
    *(uint64_t*)0x7fff001fee30 = v13495;

    // 0x1810fc28d: cmp r9d, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fc2ab: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fc333: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001fee3f = t1010;
    *(uint8_t*)0x7fff001fee3e = t1011;
    *(uint8_t*)0x7fff001fee3d = t1012;
    *(uint8_t*)0x7fff001fee3c = t1013;
    *(uint8_t*)0x7fff001fee3b = t1014;
    *(uint8_t*)0x7fff001fee3a = t1015;
    *(uint8_t*)0x7fff001fee39 = t1016;
    *(uint64_t*)0x7fff001fee38 = v13799;

    // 0x1810fc39e: mov qword ptr [r12 + 0xc0], rax
    *(uint8_t*)0x7fff001fee7f = t1017;
    *(uint8_t*)0x7fff001fee7e = t1018;
    *(uint8_t*)0x7fff001fee7d = t1019;
    *(uint8_t*)0x7fff001fee7c = t1020;
    *(uint8_t*)0x7fff001fee7b = t1021;
    *(uint8_t*)0x7fff001fee7a = t1022;
    *(uint8_t*)0x7fff001fee79 = t1023;
    *(uint64_t*)0x7fff001fee78 = v13892;

    // 0x1810fc3bb: shl edx, 0xc
    *(bytes<0>*)<sym> = t1024;

    // 0x1810fc3be: lea ecx, [rdx + rax]
    *(bytes<0>*)<sym> = t1025;

    // 0x1810fc3c1: and edx, eax
    *(bytes<0>*)<sym> = t1026;

    // 0x1810fc3c3: sub ecx, edx
    *(bytes<0>*)<sym> = t1027;

    // 0x1810fc450: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fee87 = t1028;
    *(uint8_t*)0x7fff001fee86 = t1029;
    *(uint8_t*)0x7fff001fee85 = t1030;
    *(uint8_t*)0x7fff001fee84 = t1031;
    *(uint8_t*)0x7fff001fee83 = t1032;
    *(uint8_t*)0x7fff001fee82 = t1033;
    *(uint8_t*)0x7fff001fee81 = t1034;
    *(uint64_t*)0x7fff001fee80 = v14169;

    // 0x1810fc49c: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001feedf = t1035;
    *(uint8_t*)0x7fff001feede = t1036;
    *(uint8_t*)0x7fff001feedd = t1037;
    *(uint8_t*)0x7fff001feedc = t1038;
    *(uint8_t*)0x7fff001feedb = t1039;
    *(uint8_t*)0x7fff001feeda = t1040;
    *(uint8_t*)0x7fff001feed9 = t1041;
    *(uint64_t*)0x7fff001feed8 = v14294;

    // 0x1810fc560: and edx, r15d
    *(bytes<0>*)<sym> = t1042;

    // 0x1810fc563: and eax, edx
    *(bytes<0>*)<sym> = t1043;

    // 0x1810fc568: or eax, ebx
    *(bytes<0>*)<sym> = t1044;

    // 0x1810fc56e: and edx, r15d
    *(bytes<0>*)<sym> = t1042;

    // 0x1810fc571: or edx, eax
    *(bytes<0>*)<sym> = t1045;

    // 0x1810fc58e: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fef2f = t1046;
    *(uint8_t*)0x7fff001fef2e = t1047;
    *(uint8_t*)0x7fff001fef2d = t1048;
    *(uint8_t*)0x7fff001fef2c = t1049;
    *(uint8_t*)0x7fff001fef2b = t1050;
    *(uint8_t*)0x7fff001fef2a = t1051;
    *(uint8_t*)0x7fff001fef29 = t1052;
    *(uint64_t*)0x7fff001fef28 = v14457;

    // 0x1810fc596: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fef47 = t1053;
    *(uint8_t*)0x7fff001fef46 = t1054;
    *(uint8_t*)0x7fff001fef45 = t1055;
    *(uint8_t*)0x7fff001fef44 = t1056;
    *(uint8_t*)0x7fff001fef43 = t1057;
    *(uint8_t*)0x7fff001fef42 = t1058;
    *(uint8_t*)0x7fff001fef41 = t1059;
    *(uint64_t*)0x7fff001fef40 = v14615;

    // 0x1810fc59e: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fef3f = t1060;
    *(uint8_t*)0x7fff001fef3e = t1061;
    *(uint8_t*)0x7fff001fef3d = t1062;
    *(uint8_t*)0x7fff001fef3c = t1063;
    *(uint8_t*)0x7fff001fef3b = t1064;
    *(uint8_t*)0x7fff001fef3a = t1065;
    *(uint8_t*)0x7fff001fef39 = t1066;
    *(uint64_t*)0x7fff001fef38 = v14607;

    // 0x1810fc5e0: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v14711;

    // 0x1810fc639: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef57 = t1067;
    *(uint8_t*)0x7fff001fef56 = t1068;
    *(uint8_t*)0x7fff001fef55 = t1069;
    *(uint8_t*)0x7fff001fef54 = t1070;
    *(uint8_t*)0x7fff001fef53 = t1071;
    *(uint8_t*)0x7fff001fef52 = t1072;
    *(uint8_t*)0x7fff001fef51 = t1073;
    *(uint64_t*)0x7fff001fef50 = v14798;

    // 0x1810fc652: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fef5f = t1074;
    *(uint8_t*)0x7fff001fef5e = t1075;
    *(uint8_t*)0x7fff001fef5d = t1076;
    *(uint8_t*)0x7fff001fef5c = t1077;
    *(uint8_t*)0x7fff001fef5b = t1078;
    *(uint8_t*)0x7fff001fef5a = t1079;
    *(uint8_t*)0x7fff001fef59 = t1080;
    *(uint64_t*)0x7fff001fef58 = v14827;

    // 0x180399980: call 0x180390039
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x80;
    *(uint8_t*)0x7fff001fedb2 = 0x39;
    *(uint8_t*)0x7fff001fedb1 = 0x99;
    *(uint64_t*)0x7fff001fedb0 = 0x180399985;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t1081;

    // 0x18039998d: call qword ptr [r10 + 0x10]
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x1;
    *(uint8_t*)0x7fff001fef73 = 0x80;
    *(uint8_t*)0x7fff001fef72 = 0x39;
    *(uint8_t*)0x7fff001fef71 = 0x99;
    *(uint64_t*)0x7fff001fef70 = 0x180399991;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;
```

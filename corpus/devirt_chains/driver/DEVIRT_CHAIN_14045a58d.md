# Devirtualized pseudocode — chain driver_14045a58d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045a58d` |
| seed | `0x620583bf0b111620` |
| insns_emulated | `4000` |
| expected_insns | `776` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x997ba0c1649364b6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1760 |
| raw mem_writes | 7308 |
| stmts after lifting | 5440 |
| constant-only writes before fold | 3275 |
| constant-only writes after fold  | 3275 |
| byte-stores coalesced | 384 |
| stmts killed by DCE | 2607 |
| CSE duplicate RHS avoided | 82 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.60 |

## Final register state (meta.final_regs)

```
   rax = 0xf5f4a397417984f8
   rcx = 0xab036a24b280b7fe
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x997ba0c1649364b8
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3909 ^ v3905)
    t3 = (v3911 * v3905)
    t4 = (v3922 >> 0x3c)
    t5 = (v3931 >> 0x20)
    t6 = (v3933 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
    t7 = (v3949 ^ v3947)
    t8 = (v3951 * v3947)
    t9 = (v3962 >> 0x3c)
   t10 = (v3971 >> 0x20)
   t11 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
   t12 = (v3940 ^ v3918)
   t13 = (v3987 * v3905)
   t14 = (v3980 ^ v3958)
   t15 = (v3998 * v3947)
   t16 = (v3994 ^ v4005)
   t17 = (v4016 + v4009)
   t18 = (v4028 ^ v4026)
   t19 = (v4030 * v4026)
   t20 = (v4041 >> 0x3c)
   t21 = (v4050 >> 0x20)
   t22 = (v4052 >> (zext<64>(extract<7:0>(v4043)) & 0x3f))
   t23 = (v4059 ^ v4037)
   t24 = (v4066 * v4026)
   t25 = (v4073 ^ v4005)
   t26 = (v4084 ^ v4077)
   t27 = (v4095 ^ v4093)
   t28 = (v4097 * v4093)
   t29 = (v4108 >> 0x3c)
   t30 = (v4117 >> 0x20)
   t31 = (v4119 >> (zext<64>(extract<7:0>(v4110)) & 0x3f))
   t32 = (v4126 ^ v4104)
   t33 = (v4133 * v4093)
   t34 = (v4140 ^ v4005)
   t35 = (v4151 ^ v4144)
   t36 = (v4153 | v4086)
   t37 = concat(0x0, ((v4172 == 1) ? 0x1 : 0x0))
   t38 = (v4178 ^ v4176)
   t39 = (v4180 * v4176)
   t40 = (v4191 >> 0x3c)
   t41 = (v4200 >> 0x20)
   t42 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
   t43 = (v4209 ^ v4187)
   t44 = (v4216 * v4176)
   t45 = (v4223 ^ v4005)
   t46 = concat(0x0, ((v4249 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4310)
   t48 = (v4018 * v4311)
   t49 = (v4509 - v4474)
   t50 = (v4519 + v4474)
   t51 = (v4706 - v4698)
   t52 = (v4716 + v4708)
   t53 = (v4752 ^ v4750)
   t54 = (v4754 * v4750)
   t55 = (v4765 >> 0x3c)
   t56 = (v4774 >> 0x20)
   t57 = (v4776 >> (zext<64>(extract<7:0>(v4767)) & 0x3f))
   t58 = (v4790 - v4698)
   t59 = (v4783 ^ v4761)
   t60 = (v4808 * v4750)
   t61 = (v4821 ^ v4819)
   t62 = (v4823 * v4819)
   t63 = (v4834 >> 0x3c)
   t64 = (v4843 >> 0x20)
   t65 = (v4845 >> (zext<64>(extract<7:0>(v4836)) & 0x3f))
   t66 = (v4852 ^ v4830)
   t67 = (v4859 * v4819)
   t68 = (v4815 ^ v4866)
   t69 = (v4879 ^ v4877)
   t70 = (v4881 * v4877)
   t71 = (v4892 >> 0x3c)
   t72 = (v4901 >> 0x20)
   t73 = (v4903 >> (zext<64>(extract<7:0>(v4894)) & 0x3f))
   t74 = (v4917 ^ v4870)
   t75 = (v4910 ^ v4888)
   t76 = (v4926 * v4877)
   t77 = (v4933 ^ v4866)
   t78 = (v4944 ^ v4937)
   t79 = (v4946 | v4919)
   t80 = concat(extract<63:8>(v5014), ((v5019 == 1) ? 0x1 : 0x0))
   t81 = concat(extract<63:8>(v5014), 0x0)
   t82 = (v5032 ^ v5030)
   t83 = (v5034 * v5030)
   t84 = (v5045 >> 0x3c)
   t85 = (v5054 >> 0x20)
   t86 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
   t87 = (v5063 ^ v5041)
   t88 = (v5070 * v5030)
   t89 = (v5077 ^ v4866)
   t90 = concat(0x0, ((v5103 == 1) ? 0x1 : 0x0))
   t91 = (v5111 ^ v5109)
   t92 = (v5113 * v5109)
   t93 = (v5124 >> 0x3c)
   t94 = (v5133 >> 0x20)
   t95 = (v5135 >> (zext<64>(extract<7:0>(v5126)) & 0x3f))
   t96 = (v5142 ^ v5120)
   t97 = (v5169 * v5109)
   t98 = (v5176 ^ v4866)
   t99 = (v5187 - v4698)
  t100 = (v5213 + v5205)
  t101 = (v4698 + v3059)
  t102 = (v5259 & v3907)
  t103 = (v5263 + v5263)
  t104 = (v5278 + v3907)
  t105 = (v5280 - v5270)
  t106 = (v5288 & v5298)
  t107 = (v5307 >> 0x28)
  t108 = (v5316 >> 0x27)
  t109 = zext<?>(v5325)
  t110 = zext<?>(v5343)
  t111 = zext<?>(v5346)
  t112 = (v5290 & v5298)
  t113 = zext<?>(v5370)
  t114 = zext<?>(v5379)
  t115 = (v5380 << 0x28)
  t116 = (v5388 | v5355)
  t117 = (v5404 - v5395)
  t118 = (v5406 * v4311)
  t119 = (v5414 + v5395)
  t120 = (v5426 & v3907)
  t121 = (v5428 + v5428)
  t122 = (v5443 + v3907)
  t123 = (v5445 - v5435)
  t124 = (v5493 & v5491)
  t125 = (v5453 & v5491)
  t126 = (v5261 >> 0x29)
  t127 = zext<?>(v5516)
  t128 = zext<?>(v5532)
  t129 = (v5455 & v5491)
  t130 = zext<?>(v5556)
  t131 = zext<?>(v5565)
  t132 = (v5566 << 0x29)
  t133 = (v5574 | v5541)
  t134 = (v5588 * v5402)
  t135 = (v5581 >> 0xa)
  t136 = (v5594 - v5418)
  t137 = (v5590 - v5418)
  t138 = (v5418 + v5622)
  t139 = (v5626 - v5622)
  t140 = (v5673 * v5675)
  t141 = (v5724 * v5726)
  t142 = (0x37257 + (v6094 + v5251))
  t143 = (v6229 + v6237)
  t144 = (v6239 * v4311)
  t145 = zext<?>(v6247)
  t146 = zext<?>(v6250)
  t147 = (v6251 + v6251)
  t148 = (v6248 - v6258)
  t149 = (v6274 + v6266)
  t150 = (v6284 + v6276)
  t151 = (v6286 | 0x3ff)
  t152 = (v6276 - v6296)
  t153 = (v6294 & v6313)
  t154 = (v6303 & v6313)
  t155 = concat(0x0, (((~(v6338) & ~(v6342)) == 1) ? 0x1 : 0x0))
  t156 = (v6305 & v6313)
  t157 = zext<?>(v6361)
  t158 = (v6362 << 0x29)
  t159 = (v6346 + v6229)
  t160 = (v6377 - v6241)
  t161 = (v6385 + v6370)
  t162 = (v6405 * v6237)
  t163 = (v6407 + v6229)
  t164 = (v6411 - v6241)
  t165 = (v6241 + v6220)
  t166 = (v6419 - v6401)
  t167 = (v6427 + v6401)
  t168 = (v6451 + v6443)
  t169 = (v5180 - v6488)
  t170 = (v6518 + v6510)
  t171 = (v6661 + v6096)
  t172 = zext<?>(v7483)
  t173 = zext<?>(v7560)
  t174 = zext<?>(v7637)
  t175 = zext<?>(v7790)
  t176 = zext<?>(v8019)
  t177 = zext<?>(v8058)
  t178 = zext<?>(v8135)
  t179 = zext<?>(v8250)
  t180 = zext<?>(v8289)
  t181 = zext<?>(v8328)
  t182 = zext<?>(v8945)
  t183 = zext<?>(v9066)
  t184 = zext<?>(v9097)
  t185 = zext<?>(v9188)
  t186 = zext<?>(v9279)
  t187 = zext<?>(v9460)
  t188 = concat(extract<63:8>(v10200), 0x1)
  t189 = zext<?>(v10936)
  t190 = zext<?>(v11021)
  t191 = zext<?>(v11031)
  t192 = zext<?>(v11039)
  t193 = zext<?>(v11059)
  t194 = zext<?>(v11062)
  t195 = zext<?>(v11070)
  t196 = zext<?>(v11079)
  t197 = zext<?>(v11082)
  t198 = zext<?>(v11091)
  t199 = zext<?>(v11101)
  t200 = zext<?>(v11111)
  t201 = zext<?>(v11121)
  t202 = zext<?>(v11129)
  t203 = concat(0x0, (((~(v11146) & ~(v11150)) == 1) ? 0x1 : 0x0))
  t204 = concat(extract<63:16>(v11102), (extract<15:0>(v11101) + zext<?>(v11156)))
  t205 = zext<?>(v11170)
  t206 = zext<?>(v11181)
  t207 = zext<?>(v11190)
  t208 = zext<?>(v11201)
  t209 = zext<?>(v11209)
  t210 = zext<?>(v11217)
  t211 = zext<?>(v11227)
  t212 = zext<?>(v11235)
  t213 = concat(extract<63:8>(v11202), (((~(v11245) & ~(v11249)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v11253)
  t215 = zext<?>(v11262)
  t216 = concat(extract<63:8>(v11263), ((v11276 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, ((((~(v11146) & ~(v11150)) == 1) ? 0x1 : 0x0) & ((v11276 == 1) ? 0x1 : 0x0)))
  t218 = concat(0x0, (((((~(v11146) & ~(v11150)) == 1) ? 0x1 : 0x0) & ((v11276 == 1) ? 0x1 : 0x0)) | (((~(v11245) & ~(v11249)) == 1) ? 0x1 : 0x0)))
  t219 = concat(extract<63:8>(v11228), (extract<7:0>(v11227) + zext<?>(v11296)))
  t220 = concat(extract<63:8>(v11228), ((extract<7:0>(v11227) + zext<?>(v11296)) - ((((((~(v11146) & ~(v11150)) == 1) ? 0x1 : 0x0) & ((v11276 == 1) ? 0x1 : 0x0)) | (((~(v11245) & ~(v11249)) == 1) ? 0x1 : 0x0)) + zext<?>(v11310))))
  t221 = zext<?>(v11321)
  t222 = zext<?>(v11324)
  t223 = zext<?>(v11332)
  t224 = zext<?>(v11340)
  t225 = zext<?>(v11348)
  t226 = zext<?>(v11356)
  t227 = zext<?>(v11364)
  t228 = zext<?>(v11369)
  t229 = zext<?>(v11374)
  t230 = zext<?>(v11377)
  t231 = zext<?>(v11386)
  t232 = zext<?>(v11397)
  t233 = zext<?>(v11405)
  t234 = zext<?>(v11415)
  t235 = zext<?>(v11425)
  t236 = concat(extract<63:16>(v11416), (extract<15:0>(v11415) + zext<?>(v11435)))
  t237 = zext<?>(v11449)
  t238 = zext<?>(v11458)
  t239 = zext<?>(v11466)
  t240 = zext<?>(v11474)
  t241 = zext<?>(v11482)
  t242 = concat(extract<63:8>(v11483), ((extract<7:0>(v11482) + 0x2) + zext<?>(v11492)))
  t243 = zext<?>(v11507)
  t244 = zext<?>(v11510)
  t245 = zext<?>(v11518)
  t246 = zext<?>(v11526)
  t247 = (v11756 ^ v11752)
  t248 = (v11758 * v11752)
  t249 = (v11769 >> 0x3c)
  t250 = (v11778 >> 0x20)
  t251 = (v11780 >> (zext<64>(extract<7:0>(v11771)) & 0x3f))
  t252 = (v11796 ^ v11794)
  t253 = (v11798 * v11794)
  t254 = (v11809 >> 0x3c)
  t255 = (v11818 >> 0x20)
  t256 = (v11820 >> (zext<64>(extract<7:0>(v11811)) & 0x3f))
  t257 = (v11787 ^ v11765)
  t258 = (v11834 * v11752)
  t259 = (v11827 ^ v11805)
  t260 = (v11845 * v11794)
  t261 = (v11841 ^ v11852)
  t262 = (v11863 + v11856)
  t263 = (v11875 ^ v11873)
  t264 = (v11877 * v11873)
  t265 = (v11888 >> 0x3c)
  t266 = (v11897 >> 0x20)
  t267 = (v11899 >> (zext<64>(extract<7:0>(v11890)) & 0x3f))
  t268 = (v11906 ^ v11884)
  t269 = (v11913 * v11873)
  t270 = (v11920 ^ v11852)
  t271 = (v11931 ^ v11924)
  t272 = (v11942 ^ v11940)
  t273 = (v11944 * v11940)
  t274 = (v11955 >> 0x3c)
  t275 = (v11964 >> 0x20)
  t276 = (v11966 >> (zext<64>(extract<7:0>(v11957)) & 0x3f))
  t277 = (v11973 ^ v11951)
  t278 = (v11980 * v11940)
  t279 = (v11987 ^ v11852)
  t280 = (v11998 ^ v11991)
  t281 = (v12000 | v11933)
  t282 = concat(0x0, ((v12019 == 1) ? 0x1 : 0x0))
  t283 = (v12025 ^ v12023)
  t284 = (v12027 * v12023)
  t285 = (v12038 >> 0x3c)
  t286 = (v12047 >> 0x20)
  t287 = (v12049 >> (zext<64>(extract<7:0>(v12040)) & 0x3f))
  t288 = (v12056 ^ v12034)
  t289 = (v12063 * v12023)
  t290 = (v12070 ^ v11852)
  t291 = concat(0x0, ((v12096 == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v12157)
  t293 = (v11865 * v12158)
  t294 = (v12356 - v12321)
  t295 = (v12553 - v12545)
  t296 = (v12563 + v12555)
  t297 = (v12599 ^ v12597)
  t298 = (v12601 * v12597)
  t299 = (v12612 >> 0x3c)
  t300 = (v12621 >> 0x20)
  t301 = (v12623 >> (zext<64>(extract<7:0>(v12614)) & 0x3f))
  t302 = (v12637 - v12545)
  t303 = (v12630 ^ v12608)
  t304 = (v12655 * v12597)
  t305 = (v12668 ^ v12666)
  t306 = (v12670 * v12666)
  t307 = (v12681 >> 0x3c)
  t308 = (v12690 >> 0x20)
  t309 = (v12692 >> (zext<64>(extract<7:0>(v12683)) & 0x3f))
  t310 = (v12699 ^ v12677)
  t311 = (v12706 * v12666)
  t312 = (v12662 ^ v12713)
  t313 = (v12726 ^ v12724)
  t314 = (v12728 * v12724)
  t315 = (v12739 >> 0x3c)
  t316 = (v12748 >> 0x20)
  t317 = (v12750 >> (zext<64>(extract<7:0>(v12741)) & 0x3f))
  t318 = (v12764 ^ v12717)
  t319 = (v12757 ^ v12735)
  t320 = (v12773 * v12724)
  t321 = (v12780 ^ v12713)
  t322 = (v12791 ^ v12784)
  t323 = (v12793 | v12766)
  t324 = concat(extract<63:8>(v12861), ((v12866 == 1) ? 0x1 : 0x0))
  t325 = concat(extract<63:8>(v12861), 0x0)
  t326 = (v12879 ^ v12877)
  t327 = (v12881 * v12877)
  t328 = (v12892 >> 0x3c)
  t329 = (v12901 >> 0x20)
  t330 = (v12903 >> (zext<64>(extract<7:0>(v12894)) & 0x3f))
  t331 = (v12910 ^ v12888)
  t332 = (v12917 * v12877)
  t333 = (v12924 ^ v12713)
  t334 = concat(0x0, ((v12950 == 1) ? 0x1 : 0x0))
  t335 = (v12958 ^ v12956)
  t336 = (v12960 * v12956)
  t337 = (v12971 >> 0x3c)
  t338 = (v12980 >> 0x20)
  t339 = (v12982 >> (zext<64>(extract<7:0>(v12973)) & 0x3f))
  t340 = (v12989 ^ v12967)
  t341 = (v13016 * v12956)
  t342 = (v13023 ^ v12713)
  t343 = (v13034 - v12545)
  t344 = (v13060 + v13052)
  t345 = (v12545 + v10856)
  t346 = (v13106 & v11754)
  t347 = (v13110 + v13110)
  t348 = (v13125 + v11754)
  t349 = (v13127 - v13117)
  t350 = (v13135 & v13145)
  t351 = (v13154 >> 0x28)
  t352 = (v13163 >> 0x27)
  t353 = zext<?>(v13172)
  t354 = zext<?>(v13190)
  t355 = zext<?>(v13193)
  t356 = (v13137 & v13145)
  t357 = zext<?>(v13217)
  t358 = zext<?>(v13226)
  t359 = (v13227 << 0x28)
  t360 = (v13235 | v13202)
  t361 = (v13251 - v13242)
  t362 = (v13253 * v12158)
  t363 = (v13261 + v13242)
  t364 = (v13273 & v11754)
  t365 = (v13275 + v13275)
  t366 = (v13290 + v11754)
  t367 = (v13292 - v13282)
  t368 = (v13340 & v13338)
  t369 = (v13300 & v13338)
  t370 = (v13108 >> 0x29)
  t371 = zext<?>(v13363)
  t372 = zext<?>(v13379)
  t373 = (v13302 & v13338)
  t374 = zext<?>(v13403)
  t375 = zext<?>(v13412)
  t376 = (v13413 << 0x29)
  t377 = (v13421 | v13388)
  t378 = (v13435 * v13249)
  t379 = (v13428 >> 0x3a)
  t380 = (v13441 - v13265)
  t381 = (v13437 - v13265)
  t382 = (v13571 * v13573)
  t383 = (v13593 - v13591)
  t384 = (0x37257 + (v13941 + v13098))
  t385 = (v14076 + v14084)
  t386 = (v14086 * v12158)
  t387 = zext<?>(v14094)
  t388 = zext<?>(v14097)
  t389 = (v14098 + v14098)
  t390 = (v14095 - v14105)
  t391 = (v14121 + v14113)
  t392 = (v14131 + v14123)
  t393 = (v14133 | 0x3ff)
  t394 = (v14123 - v14143)
  t395 = (v14141 & v14160)
  t396 = (v14150 & v14160)
  t397 = concat(0x0, (((~(v14185) & ~(v14189)) == 1) ? 0x1 : 0x0))
  t398 = (v14152 & v14160)
  t399 = zext<?>(v14208)
  t400 = (v14209 << 0x29)
  t401 = (v14193 + v14076)
  t402 = (v14224 - v14088)
  t403 = (v14232 + v14217)
  t404 = (v14252 * v14084)
  t405 = (v14254 + v14076)
  t406 = (v14258 - v14088)
  t407 = (v14088 + v14067)
  t408 = (v14298 + v14290)
  t409 = (v13027 - v14335)
  t410 = (v14365 + v14357)
  t411 = (v14508 + v13943)
  t412 = (v14678 * v14676)
  t413 = (v14684 >> 0x20)
  t414 = (v14693 >> 0x3c)
  t415 = (v14686 >> (zext<64>(extract<7:0>(v14695)) & 0x3f))
  t416 = (v14702 ^ v14680)
  t417 = (v14709 * v14676)
  t418 = (v14716 ^ v14674)
  t419 = (v14727 * v14720)
  t420 = (v14733 ^ v14674)
  t421 = (v14735 ^ v14729)
  t422 = (v14749 * v14720)
  t423 = (v14755 ^ v14751)
  t424 = (v14764 * v14720)
  t425 = (v14770 - v14766)
  t426 = extract<63:56>(v2048)
  t427 = extract<55:48>(v2048)
  t428 = extract<47:40>(v2048)
  t429 = extract<39:32>(v2048)
  t430 = extract<31:24>(v2048)
  t431 = extract<23:16>(v2048)
  t432 = extract<15:8>(v2048)
  t433 = extract<63:56>(v2050)
  t434 = extract<55:48>(v2050)
  t435 = extract<47:40>(v2050)
  t436 = extract<39:32>(v2050)
  t437 = extract<31:24>(v2050)
  t438 = extract<23:16>(v2050)
  t439 = extract<15:8>(v2050)
  t440 = extract<63:56>(v2054)
  t441 = extract<55:48>(v2054)
  t442 = extract<47:40>(v2054)
  t443 = extract<39:32>(v2054)
  t444 = extract<31:24>(v2054)
  t445 = extract<23:16>(v2054)
  t446 = extract<15:8>(v2054)
  t447 = extract<63:56>(v2058)
  t448 = extract<55:48>(v2058)
  t449 = extract<47:40>(v2058)
  t450 = extract<39:32>(v2058)
  t451 = extract<31:24>(v2058)
  t452 = extract<23:16>(v2058)
  t453 = extract<15:8>(v2058)
  t454 = extract<63:56>(v2056)
  t455 = extract<55:48>(v2056)
  t456 = extract<47:40>(v2056)
  t457 = extract<39:32>(v2056)
  t458 = extract<31:24>(v2056)
  t459 = extract<23:16>(v2056)
  t460 = extract<15:8>(v2056)
  t461 = extract<63:56>(v2051)
  t462 = extract<55:48>(v2051)
  t463 = extract<47:40>(v2051)
  t464 = extract<39:32>(v2051)
  t465 = extract<31:24>(v2051)
  t466 = extract<23:16>(v2051)
  t467 = extract<15:8>(v2051)
  t468 = extract<63:56>(v2053)
  t469 = extract<55:48>(v2053)
  t470 = extract<47:40>(v2053)
  t471 = extract<39:32>(v2053)
  t472 = extract<31:24>(v2053)
  t473 = extract<23:16>(v2053)
  t474 = extract<15:8>(v2053)
  t475 = extract<63:56>(v2055)
  t476 = extract<55:48>(v2055)
  t477 = extract<47:40>(v2055)
  t478 = extract<39:32>(v2055)
  t479 = extract<31:24>(v2055)
  t480 = extract<23:16>(v2055)
  t481 = extract<15:8>(v2055)
  t482 = extract<63:56>(v2057)
  t483 = extract<55:48>(v2057)
  t484 = extract<47:40>(v2057)
  t485 = extract<39:32>(v2057)
  t486 = extract<31:24>(v2057)
  t487 = extract<23:16>(v2057)
  t488 = extract<15:8>(v2057)
  t489 = extract<63:56>(v2403)
  t490 = extract<55:48>(v2403)
  t491 = extract<47:40>(v2403)
  t492 = extract<39:32>(v2403)
  t493 = extract<31:24>(v2403)
  t494 = extract<23:16>(v2403)
  t495 = extract<15:8>(v2403)
  t496 = extract<63:56>(v2059)
  t497 = extract<55:48>(v2059)
  t498 = extract<47:40>(v2059)
  t499 = extract<39:32>(v2059)
  t500 = extract<31:24>(v2059)
  t501 = extract<23:16>(v2059)
  t502 = extract<15:8>(v2059)
  t503 = extract<63:56>(v2049)
  t504 = extract<55:48>(v2049)
  t505 = extract<47:40>(v2049)
  t506 = extract<39:32>(v2049)
  t507 = extract<31:24>(v2049)
  t508 = extract<23:16>(v2049)
  t509 = extract<15:8>(v2049)
  t510 = extract<63:56>(v3072)
  t511 = extract<55:48>(v3072)
  t512 = extract<47:40>(v3072)
  t513 = extract<39:32>(v3072)
  t514 = extract<31:24>(v3072)
  t515 = extract<23:16>(v3072)
  t516 = extract<15:8>(v3072)
  t517 = extract<63:56>(v3085)
  t518 = extract<55:48>(v3085)
  t519 = extract<47:40>(v3085)
  t520 = extract<39:32>(v3085)
  t521 = extract<31:24>(v3085)
  t522 = extract<23:16>(v3085)
  t523 = extract<15:8>(v3085)
  t524 = extract<63:56>(v3098)
  t525 = extract<55:48>(v3098)
  t526 = extract<47:40>(v3098)
  t527 = extract<39:32>(v3098)
  t528 = extract<31:24>(v3098)
  t529 = extract<23:16>(v3098)
  t530 = extract<15:8>(v3098)
  t531 = extract<63:56>(v3111)
  t532 = extract<55:48>(v3111)
  t533 = extract<47:40>(v3111)
  t534 = extract<39:32>(v3111)
  t535 = extract<31:24>(v3111)
  t536 = extract<23:16>(v3111)
  t537 = extract<15:8>(v3111)
  t538 = extract<63:56>(v3124)
  t539 = extract<55:48>(v3124)
  t540 = extract<47:40>(v3124)
  t541 = extract<39:32>(v3124)
  t542 = extract<31:24>(v3124)
  t543 = extract<23:16>(v3124)
  t544 = extract<15:8>(v3124)
  t545 = (v4227 - v4234)
  t546 = (extract<31:0>(v4253) & extract<31:0>(v4174))
  t547 = extract<63:56>(v4311)
  t548 = extract<55:48>(v4311)
  t549 = extract<47:40>(v4311)
  t550 = extract<39:32>(v4311)
  t551 = extract<31:24>(v4310)
  t552 = extract<23:16>(v4310)
  t553 = extract<15:8>(v4310)
  t554 = (v5081 - v5088)
  t555 = (extract<31:0>(v5318) & 0xcd1d)
  t556 = (v5300 - v5333)
  t557 = extract<31:0>(v5309)
  t558 = (v5343 + zext<?>(v5337))
  t559 = (v5300 - v5355)
  t560 = (v5346 - (v5325 + zext<?>(v5364)))
  t561 = (v5370 + 0xff80668e)
  t562 = (extract<31:0>(v5309) & 0x7d7feb)
  t563 = (v5502 - v5495)
  t564 = (extract<31:0>(v5509) + zext<?>(v5526))
  t565 = (v5502 - v5541)
  t566 = (v5532 - (v5516 + zext<?>(v5550)))
  t567 = (v5556 + 0x7ebff5)
  t568 = extract<63:56>(v6096)
  t569 = extract<55:48>(v6096)
  t570 = extract<47:40>(v6096)
  t571 = extract<39:32>(v6096)
  t572 = extract<31:24>(v6096)
  t573 = extract<23:16>(v6096)
  t574 = extract<15:8>(v6096)
  t575 = extract<63:56>(v5665)
  t576 = extract<55:48>(v5665)
  t577 = extract<47:40>(v5665)
  t578 = extract<39:32>(v5665)
  t579 = extract<31:24>(v5665)
  t580 = extract<23:16>(v5665)
  t581 = extract<15:8>(v5665)
  t582 = extract<63:56>(v5696)
  t583 = extract<55:48>(v5696)
  t584 = extract<47:40>(v5696)
  t585 = extract<39:32>(v5696)
  t586 = extract<31:24>(v5696)
  t587 = extract<23:16>(v5696)
  t588 = extract<15:8>(v5696)
  t589 = extract<63:56>(v5736)
  t590 = extract<55:48>(v5736)
  t591 = extract<47:40>(v5736)
  t592 = extract<39:32>(v5736)
  t593 = extract<31:24>(v5736)
  t594 = extract<23:16>(v5736)
  t595 = extract<15:8>(v5736)
  t596 = extract<31:0>(v6245)
  t597 = (extract<31:0>(v6245) & 0xf1270d22)
  t598 = (v6315 - v6322)
  t599 = (v6322 - v6346)
  t600 = (extract<31:0>(v6344) - zext<?>(v6355))
  t601 = extract<63:56>(v6467)
  t602 = extract<55:48>(v6467)
  t603 = extract<47:40>(v6467)
  t604 = extract<39:32>(v6467)
  t605 = extract<31:24>(v6467)
  t606 = extract<23:16>(v6467)
  t607 = extract<15:8>(v6467)
  t608 = extract<63:56>(v6703)
  t609 = extract<55:48>(v6703)
  t610 = extract<47:40>(v6703)
  t611 = extract<39:32>(v6703)
  t612 = extract<31:24>(v6703)
  t613 = extract<23:16>(v6703)
  t614 = extract<15:8>(v6703)
  t615 = extract<63:56>(v6709)
  t616 = extract<55:48>(v6709)
  t617 = extract<47:40>(v6709)
  t618 = extract<39:32>(v6709)
  t619 = extract<31:24>(v6709)
  t620 = extract<23:16>(v6709)
  t621 = extract<15:8>(v6709)
  t622 = extract<63:56>(v6715)
  t623 = extract<55:48>(v6715)
  t624 = extract<47:40>(v6715)
  t625 = extract<39:32>(v6715)
  t626 = extract<31:24>(v6715)
  t627 = extract<23:16>(v6715)
  t628 = extract<15:8>(v6715)
  t629 = extract<63:56>(v6723)
  t630 = extract<55:48>(v6723)
  t631 = extract<47:40>(v6723)
  t632 = extract<39:32>(v6723)
  t633 = extract<31:24>(v6723)
  t634 = extract<23:16>(v6723)
  t635 = extract<15:8>(v6723)
  t636 = extract<63:56>(v6753)
  t637 = extract<55:48>(v6753)
  t638 = extract<47:40>(v6753)
  t639 = extract<39:32>(v6753)
  t640 = extract<31:24>(v6753)
  t641 = extract<23:16>(v6753)
  t642 = extract<15:8>(v6753)
  t643 = extract<63:56>(v6733)
  t644 = extract<55:48>(v6733)
  t645 = extract<47:40>(v6733)
  t646 = extract<39:32>(v6733)
  t647 = extract<31:24>(v6733)
  t648 = extract<23:16>(v6733)
  t649 = extract<15:8>(v6733)
  t650 = extract<63:56>(v6737)
  t651 = extract<55:48>(v6737)
  t652 = extract<47:40>(v6737)
  t653 = extract<39:32>(v6737)
  t654 = extract<31:24>(v6737)
  t655 = extract<23:16>(v6737)
  t656 = extract<15:8>(v6737)
  t657 = extract<63:56>(v6739)
  t658 = extract<55:48>(v6739)
  t659 = extract<47:40>(v6739)
  t660 = extract<39:32>(v6739)
  t661 = extract<31:24>(v6739)
  t662 = extract<23:16>(v6739)
  t663 = extract<15:8>(v6739)
  t664 = extract<63:56>(v6745)
  t665 = extract<55:48>(v6745)
  t666 = extract<47:40>(v6745)
  t667 = extract<39:32>(v6745)
  t668 = extract<31:24>(v6745)
  t669 = extract<23:16>(v6745)
  t670 = extract<15:8>(v6745)
  t671 = extract<63:56>(v7125)
  t672 = extract<55:48>(v7125)
  t673 = extract<47:40>(v7125)
  t674 = extract<39:32>(v7125)
  t675 = extract<31:24>(v7125)
  t676 = extract<23:16>(v7125)
  t677 = extract<15:8>(v7125)
  t678 = extract<63:56>(v6755)
  t679 = extract<55:48>(v6755)
  t680 = extract<47:40>(v6755)
  t681 = extract<39:32>(v6755)
  t682 = extract<31:24>(v6755)
  t683 = extract<23:16>(v6755)
  t684 = extract<15:8>(v6755)
  t685 = extract<63:56>(v6759)
  t686 = extract<55:48>(v6759)
  t687 = extract<47:40>(v6759)
  t688 = extract<39:32>(v6759)
  t689 = extract<31:24>(v6759)
  t690 = extract<23:16>(v6759)
  t691 = extract<15:8>(v6759)
  t692 = concat(v6816, v6817, v6818, v6819, v6820, v6821, v6822, v6823, v6797, v6798, v6799, v6800, v6801, v6802, v6803, v6804)
  t693 = concat(v6846, v6847, v6848, v6849, v6850, v6851, v6852, v6853, v6827, v6828, v6829, v6830, v6831, v6832, v6833, v6834)
  t694 = concat(v6887, v6888, v6889, v6890, v6891, v6892, v6893, v6894, v6876, v6877, v6878, v6879, v6880, v6881, v6882, v6883)
  t695 = concat(v6993, v6994, v6995, v6996, v6997, v6998, v6999, v7000, v6955, v6956, v6957, v6958, v6959, v6960, v6961, v6962)
  t696 = concat(v7183, v7184, v7185, v7186, v7187, v7188, v7189, v7190, v7172, v7173, v7174, v7175, v7176, v7177, v7178, v7179)
  t697 = concat(v7205, v7206, v7207, v7208, v7209, v7210, v7211, v7212, v7194, v7195, v7196, v7197, v7198, v7199, v7200, v7201)
  t698 = concat(v7246, v7247, v7248, v7249, v7250, v7251, v7252, v7253, v7227, v7228, v7229, v7230, v7231, v7232, v7233, v7234)
  t699 = concat(v7306, v7307, v7308, v7309, v7310, v7311, v7312, v7313, v7287, v7288, v7289, v7290, v7291, v7292, v7293, v7294)
  t700 = concat(v7336, v7337, v7338, v7339, v7340, v7341, v7342, v7343, v7317, v7318, v7319, v7320, v7321, v7322, v7323, v7324)
  t701 = concat(v7347, v7348, v7349, v7350, v7351, v7352, v7353, v7354, v7328, v7329, v7330, v7331, v7332, v7333, v7334, v7335)
  t702 = extract<63:56>(v8488)
  t703 = extract<55:48>(v8488)
  t704 = extract<47:40>(v8488)
  t705 = extract<39:32>(v8488)
  t706 = extract<31:24>(v8488)
  t707 = extract<23:16>(v8488)
  t708 = extract<15:8>(v8488)
  t709 = extract<63:56>(v8490)
  t710 = extract<55:48>(v8490)
  t711 = extract<47:40>(v8490)
  t712 = extract<39:32>(v8490)
  t713 = extract<31:24>(v8490)
  t714 = extract<23:16>(v8490)
  t715 = extract<15:8>(v8490)
  t716 = extract<63:56>(v8502)
  t717 = extract<55:48>(v8502)
  t718 = extract<47:40>(v8502)
  t719 = extract<39:32>(v8502)
  t720 = extract<31:24>(v8502)
  t721 = extract<23:16>(v8502)
  t722 = extract<15:8>(v8502)
  t723 = extract<63:56>(v8498)
  t724 = extract<55:48>(v8498)
  t725 = extract<47:40>(v8498)
  t726 = extract<39:32>(v8498)
  t727 = extract<31:24>(v8498)
  t728 = extract<23:16>(v8498)
  t729 = extract<15:8>(v8498)
  t730 = extract<63:56>(v8500)
  t731 = extract<55:48>(v8500)
  t732 = extract<47:40>(v8500)
  t733 = extract<39:32>(v8500)
  t734 = extract<31:24>(v8500)
  t735 = extract<23:16>(v8500)
  t736 = extract<15:8>(v8500)
  t737 = extract<63:56>(v8631)
  t738 = extract<55:48>(v8631)
  t739 = extract<47:40>(v8631)
  t740 = extract<39:32>(v8631)
  t741 = extract<31:24>(v8631)
  t742 = extract<23:16>(v8631)
  t743 = extract<15:8>(v8631)
  t744 = extract<63:56>(v8808)
  t745 = extract<55:48>(v8808)
  t746 = extract<47:40>(v8808)
  t747 = extract<39:32>(v8808)
  t748 = extract<31:24>(v8808)
  t749 = extract<23:16>(v8808)
  t750 = extract<15:8>(v8808)
  t751 = extract<63:56>(v8804)
  t752 = extract<55:48>(v8804)
  t753 = extract<47:40>(v8804)
  t754 = extract<39:32>(v8804)
  t755 = extract<31:24>(v8804)
  t756 = extract<23:16>(v8804)
  t757 = extract<15:8>(v8804)
  t758 = extract<63:56>(v8802)
  t759 = extract<55:48>(v8802)
  t760 = extract<47:40>(v8802)
  t761 = extract<39:32>(v8802)
  t762 = extract<31:24>(v8802)
  t763 = extract<23:16>(v8802)
  t764 = extract<15:8>(v8802)
  t765 = extract<63:56>(v8806)
  t766 = extract<55:48>(v8806)
  t767 = extract<47:40>(v8806)
  t768 = extract<39:32>(v8806)
  t769 = extract<31:24>(v8806)
  t770 = extract<23:16>(v8806)
  t771 = extract<15:8>(v8806)
  t772 = extract<63:56>(v8810)
  t773 = extract<55:48>(v8810)
  t774 = extract<47:40>(v8810)
  t775 = extract<39:32>(v8810)
  t776 = extract<31:24>(v8810)
  t777 = extract<23:16>(v8810)
  t778 = extract<15:8>(v8810)
  t779 = concat(v8887, v8888, v8889, v8890, v8891, v8892, v8893, v8894, v8876, v8877, v8878, v8879, v8880, v8881, v8882, v8883)
  t780 = concat(v8293, v8294, v8295, v8296, v8297, v8298, v8299, v8300, v8865, v8866, v8867, v8868, v8869, v8870, v8871, v8872)
  t781 = concat(v8854, v8855, v8856, v8857, v8858, v8859, v8860, v8861, v8262, v8263, v8264, v8265, v8266, v8267, v8268, v8269)
  t782 = concat(v8843, v8844, v8845, v8846, v8847, v8848, v8849, v8850, v8147, v8148, v8149, v8150, v8151, v8152, v8153, v8154)
  t783 = concat(v8727, v8728, v8729, v8730, v8731, v8732, v8733, v8734, v8031, v8032, v8033, v8034, v8035, v8036, v8037, v8038)
  t784 = concat(v7794, v7795, v7796, v7797, v7798, v7799, v7800, v7801, v8813, v8814, v8815, v8816, v8817, v8818, v8819, v8820)
  t785 = extract<63:56>(v9751)
  t786 = extract<55:48>(v9751)
  t787 = extract<47:40>(v9751)
  t788 = extract<39:32>(v9751)
  t789 = extract<31:24>(v9751)
  t790 = extract<23:16>(v9751)
  t791 = extract<15:8>(v9751)
  t792 = extract<63:56>(v9789)
  t793 = extract<55:48>(v9789)
  t794 = extract<47:40>(v9789)
  t795 = extract<39:32>(v9789)
  t796 = extract<31:24>(v9789)
  t797 = extract<23:16>(v9789)
  t798 = extract<15:8>(v9789)
  t799 = extract<63:56>(v9801)
  t800 = extract<55:48>(v9801)
  t801 = extract<47:40>(v9801)
  t802 = extract<39:32>(v9801)
  t803 = extract<31:24>(v9801)
  t804 = extract<23:16>(v9801)
  t805 = extract<15:8>(v9801)
  t806 = extract<63:56>(v9809)
  t807 = extract<55:48>(v9809)
  t808 = extract<47:40>(v9809)
  t809 = extract<39:32>(v9809)
  t810 = extract<31:24>(v9809)
  t811 = extract<23:16>(v9809)
  t812 = extract<15:8>(v9809)
  t813 = extract<63:56>(v9839)
  t814 = extract<55:48>(v9839)
  t815 = extract<47:40>(v9839)
  t816 = extract<39:32>(v9839)
  t817 = extract<31:24>(v9839)
  t818 = extract<23:16>(v9839)
  t819 = extract<15:8>(v9839)
  t820 = extract<63:56>(v9819)
  t821 = extract<55:48>(v9819)
  t822 = extract<47:40>(v9819)
  t823 = extract<39:32>(v9819)
  t824 = extract<31:24>(v9819)
  t825 = extract<23:16>(v9819)
  t826 = extract<15:8>(v9819)
  t827 = extract<63:56>(v9823)
  t828 = extract<55:48>(v9823)
  t829 = extract<47:40>(v9823)
  t830 = extract<39:32>(v9823)
  t831 = extract<31:24>(v9823)
  t832 = extract<23:16>(v9823)
  t833 = extract<15:8>(v9823)
  t834 = extract<63:56>(v9825)
  t835 = extract<55:48>(v9825)
  t836 = extract<47:40>(v9825)
  t837 = extract<39:32>(v9825)
  t838 = extract<31:24>(v9825)
  t839 = extract<23:16>(v9825)
  t840 = extract<15:8>(v9825)
  t841 = extract<63:56>(v9831)
  t842 = extract<55:48>(v9831)
  t843 = extract<47:40>(v9831)
  t844 = extract<39:32>(v9831)
  t845 = extract<31:24>(v9831)
  t846 = extract<23:16>(v9831)
  t847 = extract<15:8>(v9831)
  t848 = extract<63:56>(v10200)
  t849 = extract<55:48>(v10200)
  t850 = extract<47:40>(v10200)
  t851 = extract<39:32>(v10200)
  t852 = extract<31:24>(v10200)
  t853 = extract<23:16>(v10200)
  t854 = extract<15:8>(v10200)
  t855 = extract<63:56>(v9841)
  t856 = extract<55:48>(v9841)
  t857 = extract<47:40>(v9841)
  t858 = extract<39:32>(v9841)
  t859 = extract<31:24>(v9841)
  t860 = extract<23:16>(v9841)
  t861 = extract<15:8>(v9841)
  t862 = extract<63:56>(v9845)
  t863 = extract<55:48>(v9845)
  t864 = extract<47:40>(v9845)
  t865 = extract<39:32>(v9845)
  t866 = extract<31:24>(v9845)
  t867 = extract<23:16>(v9845)
  t868 = extract<15:8>(v9845)
  t869 = extract<63:56>(v10869)
  t870 = extract<55:48>(v10869)
  t871 = extract<47:40>(v10869)
  t872 = extract<39:32>(v10869)
  t873 = extract<31:24>(v10869)
  t874 = extract<23:16>(v10869)
  t875 = extract<15:8>(v10869)
  t876 = extract<63:56>(v10895)
  t877 = extract<55:48>(v10895)
  t878 = extract<47:40>(v10895)
  t879 = extract<39:32>(v10895)
  t880 = extract<31:24>(v10895)
  t881 = extract<23:16>(v10895)
  t882 = extract<15:8>(v10895)
  t883 = extract<63:56>(v10908)
  t884 = extract<55:48>(v10908)
  t885 = extract<47:40>(v10908)
  t886 = extract<39:32>(v10908)
  t887 = extract<31:24>(v10908)
  t888 = extract<23:16>(v10908)
  t889 = extract<15:8>(v10908)
  t890 = extract<63:56>(v10921)
  t891 = extract<55:48>(v10921)
  t892 = extract<47:40>(v10921)
  t893 = extract<39:32>(v10921)
  t894 = extract<31:24>(v10921)
  t895 = extract<23:16>(v10921)
  t896 = extract<15:8>(v10921)
  t897 = extract<31:0>(v6715)
  t898 = (v10936 & 0x7fff)
  t899 = (v10936 & 0xe75)
  t900 = (v11031 + v11031)
  t901 = extract<31:0>((0x4e75 + v10937))
  t902 = (v11059 & 0x7fff)
  t903 = -(v11039)
  t904 = extract<31:0>((v10937 + v11071))
  t905 = (v11079 + 0x4e75)
  t906 = (v11082 & 0x7fff)
  t907 = (v10936 >> 0xf)
  t908 = (v11101 & 0x7fff)
  t909 = (v10936 >> 0xe)
  t910 = (v11121 & 0x5c5f)
  t911 = (extract<15:0>(v11091) - extract<15:0>(v11062))
  t912 = (extract<15:0>(v11062) - extract<15:0>(v11021))
  t913 = (extract<31:0>(v11162) + 0x6e2f)
  t914 = (v11170 - v11129)
  t915 = (v11181 - extract<31:0>(v11152))
  t916 = (v11190 & 0x7fff)
  t917 = (v11190 << 0xf)
  t918 = (v11091 | v11209)
  t919 = (v10936 >> 0x1e)
  t920 = (v11170 & 0x7fff)
  t921 = (extract<15:0>(v11201) - extract<15:0>(v11235))
  t922 = (v11129 + extract<31:0>(v11152))
  t923 = -(v11253)
  t924 = (v11262 & 0x7fff)
  t925 = (extract<15:0>(v11235) - extract<15:0>(v11111))
  t926 = ((extract<7:0>(v11227) + zext<?>(v11296)) - ((((((~(v11146) & ~(v11150)) == 1) ? 0x1 : 0x0) & ((v11276 == 1) ? 0x1 : 0x0)) | (((~(v11245) & ~(v11249)) == 1) ? 0x1 : 0x0)) + zext<?>(v11310)))
  t927 = zext<?>(v11320)
  t928 = (v11321 << 0x1e)
  t929 = (v11209 & 0x3ff00000)
  t930 = (v11332 | v11324)
  t931 = (v11217 & 0xfffff)
  t932 = (v11340 >> 0x14)
  t933 = (v11356 * 0x43b00000)
  t934 = (v11348 * 0x4d52f43b)
  t935 = extract<31:0>((v11370 + v11365))
  t936 = (v11364 + v11369)
  t937 = (v11377 + 0x11fb)
  t938 = (v11374 & 0x7fff)
  t939 = (v11386 & 0x7fff)
  t940 = (v11374 >> 0xf)
  t941 = (v11415 & 0x7fff)
  t942 = (extract<15:0>(v11405) - extract<15:0>(v11397))
  t943 = (extract<31:0>(v11441) + 0xf9)
  t944 = (0x7fff & v11449)
  t945 = (v11449 << 0xf)
  t946 = (v11466 | v11405)
  t947 = (v11374 >> 0x1e)
  t948 = (extract<15:0>(v11458) - extract<15:0>(v11425))
  t949 = ((extract<7:0>(v11482) + 0x2) + zext<?>(v11492))
  t950 = zext<?>(v11506)
  t951 = (v11507 << 0x1e)
  t952 = (v11474 & 0x3fffffff)
  t953 = (v11518 | v11510)
  t954 = extract<63:56>(v11527)
  t955 = extract<55:48>(v11527)
  t956 = extract<47:40>(v11527)
  t957 = extract<39:32>(v11527)
  t958 = extract<31:24>(v11526)
  t959 = extract<23:16>(v11526)
  t960 = extract<15:8>(v11526)
  t961 = extract<7:0>(v11526)
  t962 = (v12074 - v12081)
  t963 = (extract<31:0>(v12100) & extract<31:0>(v12021))
  t964 = extract<63:56>(v12158)
  t965 = extract<55:48>(v12158)
  t966 = extract<47:40>(v12158)
  t967 = extract<39:32>(v12158)
  t968 = extract<31:24>(v12157)
  t969 = extract<23:16>(v12157)
  t970 = extract<15:8>(v12157)
  t971 = (v12928 - v12935)
  t972 = (extract<31:0>(v13165) & 0xcd1d)
  t973 = (v13147 - v13180)
  t974 = extract<31:0>(v13156)
  t975 = (v13190 + zext<?>(v13184))
  t976 = (v13147 - v13202)
  t977 = (v13193 - (v13172 + zext<?>(v13211)))
  t978 = (v13217 + 0xff80668e)
  t979 = (extract<31:0>(v13156) & 0x7d7feb)
  t980 = (v13349 - v13342)
  t981 = (extract<31:0>(v13356) + zext<?>(v13373))
  t982 = (v13349 - v13388)
  t983 = (v13379 - (v13363 + zext<?>(v13397)))
  t984 = (v13403 + 0x7ebff5)
  t985 = extract<63:56>(v13943)
  t986 = extract<55:48>(v13943)
  t987 = extract<47:40>(v13943)
  t988 = extract<39:32>(v13943)
  t989 = extract<31:24>(v13943)
  t990 = extract<23:16>(v13943)
  t991 = extract<15:8>(v13943)
  t992 = extract<63:56>(v13512)
  t993 = extract<55:48>(v13512)
  t994 = extract<47:40>(v13512)
  t995 = extract<39:32>(v13512)
  t996 = extract<31:24>(v13512)
  t997 = extract<23:16>(v13512)
  t998 = extract<15:8>(v13512)
  t999 = extract<63:56>(v13583)
  t1000 = extract<55:48>(v13583)
  t1001 = extract<47:40>(v13583)
  t1002 = extract<39:32>(v13583)
  t1003 = extract<31:24>(v13583)
  t1004 = extract<23:16>(v13583)
  t1005 = extract<15:8>(v13583)
  t1006 = extract<31:0>(v14092)
  t1007 = (extract<31:0>(v14092) & 0xf1270d22)
  t1008 = (v14162 - v14169)
  t1009 = (v14169 - v14193)
  t1010 = (extract<31:0>(v14191) - zext<?>(v14202))
  t1011 = extract<63:56>(v14314)
  t1012 = extract<55:48>(v14314)
  t1013 = extract<47:40>(v14314)
  t1014 = extract<39:32>(v14314)
  t1015 = extract<31:24>(v14314)
  t1016 = extract<23:16>(v14314)
  t1017 = extract<15:8>(v14314)
  t1018 = extract<63:56>(v14570)
  t1019 = extract<55:48>(v14570)
  t1020 = extract<47:40>(v14570)
  t1021 = extract<39:32>(v14570)
  t1022 = extract<31:24>(v14570)
  t1023 = extract<23:16>(v14570)
  t1024 = extract<15:8>(v14570)
  t1025 = extract<63:56>(v14602)
  t1026 = extract<55:48>(v14602)
  t1027 = extract<47:40>(v14602)
  t1028 = extract<39:32>(v14602)
  t1029 = extract<31:24>(v14602)
  t1030 = extract<23:16>(v14602)
  t1031 = extract<15:8>(v14602)
  t1032 = extract<63:56>(v14600)
  t1033 = extract<55:48>(v14600)
  t1034 = extract<47:40>(v14600)
  t1035 = extract<39:32>(v14600)
  t1036 = extract<31:24>(v14600)
  t1037 = extract<23:16>(v14600)
  t1038 = extract<15:8>(v14600)
  t1039 = extract<7:0>(v14766)
  t1040 = (0x2 * extract<7:0>(v14766))
  t1041 = (0x3 * extract<7:0>(v14766))
  t1042 = (0x4 * extract<7:0>(v14766))
  t1043 = (0x5 * extract<7:0>(v14766))
  t1044 = (0x6 * extract<7:0>(v14766))
  t1045 = (0x7 * extract<7:0>(v14766))
  t1046 = (0x8 * extract<7:0>(v14766))
  t1047 = (0x9 * extract<7:0>(v14766))
  t1048 = (0xa * extract<7:0>(v14766))
  t1049 = (0xb * extract<7:0>(v14766))
  t1050 = (0xc * extract<7:0>(v14766))
  t1051 = (0xd * extract<7:0>(v14766))
  t1052 = (0xe * extract<7:0>(v14766))
  t1053 = (0xf * extract<7:0>(v14766))
  t1054 = (0x10 * extract<7:0>(v14766))
  t1055 = (0x11 * extract<7:0>(v14766))
  t1056 = (0x12 * extract<7:0>(v14766))
  t1057 = (0x13 * extract<7:0>(v14766))
  t1058 = (0x14 * extract<7:0>(v14766))
  t1059 = (0x15 * extract<7:0>(v14766))
  t1060 = (0x16 * extract<7:0>(v14766))
  t1061 = (0x17 * extract<7:0>(v14766))
  t1062 = (0x18 * extract<7:0>(v14766))
  t1063 = (0x19 * extract<7:0>(v14766))
  t1064 = (0x1a * extract<7:0>(v14766))
  t1065 = (0x1b * extract<7:0>(v14766))
  t1066 = (0x1c * extract<7:0>(v14766))
  t1067 = (0x1d * extract<7:0>(v14766))
  t1068 = (0x1e * extract<7:0>(v14766))
  t1069 = (0x1f * extract<7:0>(v14766))
  t1070 = (0x20 * extract<7:0>(v14766))
  t1071 = (0x21 * extract<7:0>(v14766))
  t1072 = (0x22 * extract<7:0>(v14766))
  t1073 = (0x23 * extract<7:0>(v14766))
  t1074 = (0x24 * extract<7:0>(v14766))
  t1075 = (0x25 * extract<7:0>(v14766))
  t1076 = (0x26 * extract<7:0>(v14766))
  t1077 = (0x27 * extract<7:0>(v14766))
  t1078 = (0x28 * extract<7:0>(v14766))
  t1079 = (0x29 * extract<7:0>(v14766))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14223d45e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14173759c: mov rbp, rsp
    rbp = v2770;

    // 0x1417375a6: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1417375ae: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1417375ba: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1417375d4: mov rax, rcx
    rax = v2820;

    // 0x1417375de: mov rcx, rdi
    rcx = v2829;

    // 0x1417375fd: mov r15, rax
    r15 = v2827;

    // 0x141737612: mov r13, rdx
    r13 = v2887;

    // 0x14173763c: mov rcx, r10
    rcx = v2807;

    // 0x14173763f: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141737647: setb bl
    rbx = t1;

    // 0x141737672: sub r8, r9
    r8 = v3006;

    // 0x141737678: add rsi, r9
    rsi = v3022;

    // 0x14173767b: or bl, r13b
    rbx = t1;

    // 0x141737686: add rsi, r8
    rsi = v3030;

    // 0x141737689: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x141737691: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x14173769a: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1417376a6: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1417376b2: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1417376c1: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1417376f2: mov rax, r15
    rax = v2868;

    // 0x1417376fc: sub r10, rdi
    r10 = v3175;

    // 0x141737706: add rsi, rdi
    rsi = v3195;

    // 0x141737709: add rsi, r10
    rsi = v3203;

    // 0x141737867: mov r9, rcx
    r9 = v2942;

    // 0x14173786d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2833;

    // 0x1417378a2: add rcx, r8
    rcx = v3757;

    // 0x1417378a5: mov rax, qword ptr [rbp - 0x20]
    rax = v2919;

    // 0x1417378a9: imul rcx, rax
    rcx = v3769;

    // 0x1417378cc: add rsi, rdi
    rsi = v3817;

    // 0x1417378e9: mov r15, r9
    r15 = v3709;

    // 0x14173790d: imul rdi, rax
    rdi = v3867;

    // 0x14173791e: mov r13, qword ptr [rbp - 0x48]
    r13 = v3098;

    // 0x141737922: mov r10, r13
    r10 = v3907;

    // 0x141737925: xor r10, rdi
    r10 = t2;

    // 0x141737928: imul r10, rdi
    r10 = t3;

    // 0x14173792c: mov rcx, r10
    rcx = v3918;

    // 0x14173792f: shr rcx, 0x3c
    rcx = t4;

    // 0x141737933: mov r9, r10
    r9 = v3918;

    // 0x141737936: shr r9, 0x20
    r9 = t5;

    // 0x14173793a: shr r9, cl
    r9 = t6;

    // 0x141737947: mov rbx, r13
    rbx = v3907;

    // 0x14173794a: xor rbx, r11
    rbx = t7;

    // 0x14173794d: imul rbx, r11
    rbx = t8;

    // 0x141737951: mov rcx, rbx
    rcx = v3958;

    // 0x141737954: shr rcx, 0x3c
    rcx = t9;

    // 0x141737958: mov r8, rbx
    r8 = v3958;

    // 0x14173795b: shr r8, 0x20
    r8 = t10;

    // 0x14173795f: shr r8, cl
    r8 = t11;

    // 0x141737962: xor r9, r10
    r9 = t12;

    // 0x141737965: imul r9, rdi
    r9 = t13;

    // 0x141737969: xor r8, rbx
    r8 = t14;

    // 0x14173796c: imul r8, r11
    r8 = t15;

    // 0x141737970: xor r9, r8
    r9 = t16;

    // 0x14173797d: add rdi, r9
    rdi = t17;

    // 0x14173798a: mov r10, r13
    r10 = v3907;

    // 0x14173798d: xor r10, r9
    r10 = t18;

    // 0x141737990: imul r10, r9
    r10 = t19;

    // 0x141737994: mov rcx, r10
    rcx = v4037;

    // 0x141737997: shr rcx, 0x3c
    rcx = t20;

    // 0x14173799b: mov r11, r10
    r11 = v4037;

    // 0x14173799e: shr r11, 0x20
    r11 = t21;

    // 0x1417379a2: shr r11, cl
    r11 = t22;

    // 0x1417379a5: xor r11, r10
    r11 = t23;

    // 0x1417379a8: imul r11, r9
    r11 = t24;

    // 0x1417379ac: xor r11, r8
    r11 = t25;

    // 0x1417379b9: xor r9, r11
    r9 = t26;

    // 0x1417379c6: mov r11, r13
    r11 = v3907;

    // 0x1417379c9: xor r11, r10
    r11 = t27;

    // 0x1417379cc: imul r11, r10
    r11 = t28;

    // 0x1417379d0: mov rcx, r11
    rcx = v4104;

    // 0x1417379d3: shr rcx, 0x3c
    rcx = t29;

    // 0x1417379d7: mov rbx, r11
    rbx = v4104;

    // 0x1417379da: shr rbx, 0x20
    rbx = t30;

    // 0x1417379de: shr rbx, cl
    rbx = t31;

    // 0x1417379e1: xor rbx, r11
    rbx = t32;

    // 0x1417379e4: imul rbx, r10
    rbx = t33;

    // 0x1417379e8: xor rbx, r8
    rbx = t34;

    // 0x1417379f5: xor rcx, rbx
    rcx = t35;

    // 0x1417379fa: or rcx, r9
    rcx = t36;

    // 0x1417379fd: sete bl
    rbx = t37;

    // 0x141737a0a: mov r10, r13
    r10 = v3907;

    // 0x141737a0d: xor r10, r9
    r10 = t38;

    // 0x141737a10: imul r10, r9
    r10 = t39;

    // 0x141737a14: mov rcx, r10
    rcx = v4187;

    // 0x141737a17: shr rcx, 0x3c
    rcx = t40;

    // 0x141737a1b: mov r11, r10
    r11 = v4187;

    // 0x141737a1e: shr r11, 0x20
    r11 = t41;

    // 0x141737a22: shr r11, cl
    r11 = t42;

    // 0x141737a25: xor r11, r10
    r11 = t43;

    // 0x141737a28: imul r11, r9
    r11 = t44;

    // 0x141737a2c: xor r11, r8
    r11 = t45;

    // 0x141737a3f: sete r8b
    r8 = t46;

    // 0x141737a43: mov r11, r8
    r11 = v4251;

    // 0x141737a50: mov r14, qword ptr [rbp - 0x30]
    r14 = v2794;

    // 0x141737a54: mov r10, r14
    r10 = v4257;

    // 0x141737a57: xor r10, r9
    r10 = v4255;

    // 0x141737a5e: mov rcx, r10
    rcx = v4268;

    // 0x141737a65: mov r8, r10
    r8 = v4268;

    // 0x141737a7d: and r11d, ebx
    r11 = t47;

    // 0x141737a95: mov r9, r14
    r9 = v4257;

    // 0x141737a98: xor r9, rsi
    r9 = v4340;

    // 0x141737a9f: mov rcx, r9
    rcx = v4351;

    // 0x141737aa6: mov rdx, r9
    rdx = v4351;

    // 0x141737ac4: mov r9, r14
    r9 = v4257;

    // 0x141737ac7: xor r9, rsi
    r9 = v4398;

    // 0x141737ace: mov rcx, r9
    rcx = v4409;

    // 0x141737ad5: mov r10, r9
    r10 = v4409;

    // 0x141737b03: imul rdi, r11
    rdi = t48;

    // 0x141737b1f: sub r12, rdi
    r12 = t49;

    // 0x141737b22: imul r12, r8
    r12 = v4511;

    // 0x141737b36: mov r8, r14
    r8 = v4257;

    // 0x141737b39: xor r8, rsi
    r8 = v4532;

    // 0x141737b40: mov rcx, r8
    rcx = v4543;

    // 0x141737b47: mov r9, r8
    r9 = v4543;

    // 0x141737b70: mov r9, rsi
    r9 = v4614;

    // 0x141737b7d: mov r8, r14
    r8 = v4257;

    // 0x141737b80: xor r8, rsi
    r8 = v4618;

    // 0x141737b87: mov rcx, r8
    rcx = v4629;

    // 0x141737b8e: mov r10, r8
    r10 = v4629;

    // 0x141737b9e: mov r14, r9
    r14 = v4660;

    // 0x141737bb2: add r12, rdi
    r12 = t50;

    // 0x141737bb5: mov rcx, r10
    rcx = v4680;

    // 0x141737bb8: sub rcx, r12
    rcx = t51;

    // 0x141737bc5: add rbx, rcx
    rbx = t52;

    // 0x141737bc8: mov r10, qword ptr [rbp - 0x10]
    r10 = v2868;

    // 0x141737be1: mov rdi, r13
    rdi = v3907;

    // 0x141737be4: xor rdi, rdx
    rdi = t53;

    // 0x141737be7: imul rdi, rdx
    rdi = t54;

    // 0x141737beb: mov rcx, rdi
    rcx = v4761;

    // 0x141737bee: shr rcx, 0x3c
    rcx = t55;

    // 0x141737bf2: mov rsi, rdi
    rsi = v4761;

    // 0x141737bf5: shr rsi, 0x20
    rsi = t56;

    // 0x141737bf9: shr rsi, cl
    rsi = t57;

    // 0x141737c06: sub rax, r12
    rax = t58;

    // 0x141737c09: sub rax, rbx
    rax = v4792;

    // 0x141737c0c: xor rsi, rdi
    rsi = t59;

    // 0x141737c0f: imul rsi, rdx
    rsi = t60;

    // 0x141737c1d: mov r8, r13
    r8 = v3907;

    // 0x141737c20: xor r8, rdi
    r8 = t61;

    // 0x141737c23: imul r8, rdi
    r8 = t62;

    // 0x141737c27: mov rcx, r8
    rcx = v4830;

    // 0x141737c2a: shr rcx, 0x3c
    rcx = t63;

    // 0x141737c2e: mov rdx, r8
    rdx = v4830;

    // 0x141737c31: shr rdx, 0x20
    rdx = t64;

    // 0x141737c35: shr rdx, cl
    rdx = t65;

    // 0x141737c38: xor rdx, r8
    rdx = t66;

    // 0x141737c3b: imul rdx, rdi
    rdx = t67;

    // 0x141737c3f: xor rsi, rdx
    rsi = t68;

    // 0x141737c4c: mov r8, r13
    r8 = v3907;

    // 0x141737c4f: xor r8, rdi
    r8 = t69;

    // 0x141737c52: imul r8, rdi
    r8 = t70;

    // 0x141737c56: mov rcx, r8
    rcx = v4888;

    // 0x141737c59: shr rcx, 0x3c
    rcx = t71;

    // 0x141737c5d: mov r9, r8
    r9 = v4888;

    // 0x141737c60: shr r9, 0x20
    r9 = t72;

    // 0x141737c64: shr r9, cl
    r9 = t73;

    // 0x141737c71: xor rcx, rsi
    rcx = t74;

    // 0x141737c74: xor r9, r8
    r9 = t75;

    // 0x141737c77: imul r9, rdi
    r9 = t76;

    // 0x141737c7b: xor r9, rdx
    r9 = t77;

    // 0x141737c88: xor rsi, r9
    rsi = t78;

    // 0x141737c8e: mov r8, qword ptr [rbp - 8]
    r8 = v2887;

    // 0x141737ca5: mov rdi, r10
    rdi = v4964;

    // 0x141737ca8: or rdi, r9
    rdi = v4977;

    // 0x141737cb3: or rsi, rcx
    rsi = t79;

    // 0x141737cb6: sete sil
    rsi = t80;

    // 0x141737cba: and sil, r8b
    rsi = t81;

    // 0x141737cc7: mov r8, r13
    r8 = v3907;

    // 0x141737cca: xor r8, rdi
    r8 = t82;

    // 0x141737ccd: imul r8, rdi
    r8 = t83;

    // 0x141737cd1: mov rcx, r8
    rcx = v5041;

    // 0x141737cd4: shr rcx, 0x3c
    rcx = t84;

    // 0x141737cd8: mov r9, r8
    r9 = v5041;

    // 0x141737cdb: shr r9, 0x20
    r9 = t85;

    // 0x141737cdf: shr r9, cl
    r9 = t86;

    // 0x141737ce2: xor r9, r8
    r9 = t87;

    // 0x141737ce5: imul r9, rdi
    r9 = t88;

    // 0x141737ce9: xor r9, rdx
    r9 = t89;

    // 0x141737cfb: sete dil
    rdi = t90;

    // 0x141737cff: mov r9, rdi
    r9 = v5105;

    // 0x141737d0c: mov r8, r13
    r8 = v3907;

    // 0x141737d0f: xor r8, rdi
    r8 = t91;

    // 0x141737d12: imul r8, rdi
    r8 = t92;

    // 0x141737d16: mov rcx, r8
    rcx = v5120;

    // 0x141737d19: shr rcx, 0x3c
    rcx = t93;

    // 0x141737d1d: mov r15, r8
    r15 = v5120;

    // 0x141737d20: shr r15, 0x20
    r15 = t94;

    // 0x141737d24: shr r15, cl
    r15 = t95;

    // 0x141737d32: xor r15, r8
    r15 = t96;

    // 0x141737d35: imul r15, rdi
    r15 = t97;

    // 0x141737d39: xor r15, rdx
    r15 = t98;

    // 0x141737d3c: mov rcx, r15
    rcx = v5180;

    // 0x141737d3f: sub rcx, r12
    rcx = t99;

    // 0x141737d42: sub rcx, rbx
    rcx = v5189;

    // 0x141737d45: sub rcx, rax
    rcx = v5197;

    // 0x141737d52: add rdx, rcx
    rdx = t100;

    // 0x141737d55: add r12, qword ptr [rbp - 0x60]
    r12 = t101;

    // 0x141737d59: add r12, rbx
    r12 = v5223;

    // 0x141737d5c: add r12, rax
    r12 = v5231;

    // 0x141737d63: add r12, rdx
    r12 = v5239;

    // 0x141737d70: mov r9, r13
    r9 = v3907;

    // 0x141737d73: and rax, r13
    rax = t102;

    // 0x141737d76: add rax, rax
    rax = t103;

    // 0x141737d83: add rcx, r13
    rcx = t104;

    // 0x141737d86: mov rdx, rcx
    rdx = v5280;

    // 0x141737d89: sub rcx, rax
    rcx = t105;

    // 0x141737d96: and rdx, rsi
    rdx = t106;

    // 0x141737d99: mov r10, r13
    r10 = v3907;

    // 0x141737d9c: shr r10, 0x28
    r10 = t107;

    // 0x141737da0: mov rdi, r13
    rdi = v3907;

    // 0x141737da3: shr rdi, 0x27
    rdi = t108;

    // 0x141737da7: and edi, 0xcd1d
    rdi = t109;

    // 0x141737dba: mov r8d, r10d
    r8 = t110;

    // 0x141737dbd: adc r8d, 0
    r8 = t111;

    // 0x141737dc1: and rcx, rsi
    rcx = t112;

    // 0x141737dc7: sbb r8d, edi
    r8 = t113;

    // 0x141737dca: add r8d, 0xff80668e
    r8 = t114;

    // 0x141737dd1: shl r8, 0x28
    r8 = t115;

    // 0x141737dd5: or r8, rcx
    r8 = t116;

    // 0x141737dd8: mov r11, qword ptr [rbp - 0x28]
    r11 = v3072;

    // 0x141737ddc: mov rdx, r11
    rdx = v5402;

    // 0x141737ddf: sub rdx, r8
    rdx = t117;

    // 0x141737de2: imul rdx, qword ptr [rbp - 0x50]
    rdx = t118;

    // 0x141737de7: add rdx, r8
    rdx = t119;

    // 0x141737df4: and rcx, r13
    rcx = t120;

    // 0x141737df7: add rcx, rcx
    rcx = t121;

    // 0x141737e04: add rsi, r13
    rsi = t122;

    // 0x141737e07: mov r8, rsi
    r8 = v5445;

    // 0x141737e0a: sub rsi, rcx
    rsi = t123;

    // 0x141737e0d: or r14, qword ptr [rbp - 0x18]
    r14 = v4491;

    // 0x141737e11: mov rbx, r14
    rbx = v5463;

    // 0x141737e14: mov r14, qword ptr [rbp - 0x40]
    r14 = v3855;

    // 0x141737e2b: mov rax, r9
    rax = v5261;

    // 0x141737e2e: and rax, r13
    rax = t124;

    // 0x141737e31: and r8, r13
    r8 = t125;

    // 0x141737e34: shr r9, 0x29
    r9 = t126;

    // 0x141737e38: and r10d, 0x7d7feb
    r10 = t127;

    // 0x141737e42: adc r9d, 0
    r9 = t128;

    // 0x141737e46: and rsi, r13
    rsi = t129;

    // 0x141737e4c: sbb r9d, r10d
    r9 = t130;

    // 0x141737e4f: add r9d, 0x7ebff5
    r9 = t131;

    // 0x141737e56: shl r9, 0x29
    r9 = t132;

    // 0x141737e5a: or r9, rsi
    r9 = t133;

    // 0x141737e67: imul r8, r11
    r8 = t134;

    // 0x141737e6b: shr r9, cl
    r9 = t135;

    // 0x141737e6e: sub r9, rdx
    r9 = t136;

    // 0x141737e71: mov rsi, rbx
    rsi = v5470;

    // 0x141737e78: imul r9, rbx
    r9 = v5601;

    // 0x141737e7c: sub r8, rdx
    r8 = t137;

    // 0x141737e7f: add rdx, r9
    rdx = t138;

    // 0x141737e82: sub r8, r9
    r8 = t139;

    // 0x141737e85: mov rax, qword ptr [rbp - 8]
    rax = v5151;

    // 0x141737e89: or rax, qword ptr [rbp - 0x10]
    rax = v4992;

    // 0x141737e91: mov rcx, rax
    rcx = v5652;

    // 0x141737e94: add r8, rdx
    r8 = v5634;

    // 0x141737ea1: mov rax, qword ptr [rbp - 0x90]
    rax = v3085;

    // 0x141737ea8: imul rbx, rax
    rbx = t140;

    // 0x141737eb4: add rbx, rax
    rbx = v5675;

    // 0x141737ec1: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x141737ecd: add r11, rax
    r11 = v5706;

    // 0x141737eda: mov rax, qword ptr [rbp - 0x98]
    rax = v3111;

    // 0x141737ee1: imul r10, rax
    r10 = t141;

    // 0x141737ee9: add r10, rax
    r10 = v5726;

    // 0x141737eec: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2794;

    // 0x141737ef0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3680;

    // 0x141737ef4: sub rdx, rcx
    rdx = v5746;

    // 0x141737ef7: imul rdx, rsi
    rdx = v5748;

    // 0x141737f08: add rdx, rcx
    rdx = v5756;

    // 0x141737f31: mov rax, rdi
    rax = v5810;

    // 0x141737f34: xor rax, r13
    rax = v5812;

    // 0x141737f3b: mov rcx, rax
    rcx = v5823;

    // 0x141737f42: mov rdx, rax
    rdx = v5823;

    // 0x141737f59: mov rsi, rdi
    rsi = v5810;

    // 0x141737f5c: xor rsi, r14
    rsi = v5859;

    // 0x141737f63: mov rcx, rsi
    rcx = v5870;

    // 0x141737f6a: mov rax, rsi
    rax = v5870;

    // 0x141737f8c: mov r14, rdi
    r14 = v5810;

    // 0x141737f8f: xor r14, rsi
    r14 = v5921;

    // 0x141737f96: mov rcx, r14
    rcx = v5932;

    // 0x141737f9d: mov r13, r14
    r13 = v5932;

    // 0x141737fcb: or rax, rcx
    rax = v5963;

    // 0x141737fd8: xor rdi, rsi
    rdi = v6004;

    // 0x141737fdf: mov rcx, rdi
    rcx = v6013;

    // 0x141737fe6: mov r14, rdi
    r14 = v6013;

    // 0x141738007: mov r13, qword ptr [rbp - 8]
    r13 = v5151;

    // 0x14173800b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4977;

    // 0x14173800f: or rsi, r13
    rsi = v6069;

    // 0x141738014: or rcx, rax
    rcx = v5997;

    // 0x141738021: lea r14, [rcx + r12 + 0x37257]
    r14 = t142;

    // 0x141738029: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x141738051: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x14173805b: or rdx, rax
    rdx = v6159;

    // 0x14173806c: add r9, qword ptr [rbp - 0x38]
    r9 = v5769;

    // 0x141738077: add rax, r9
    rax = v6179;

    // 0x14173809d: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3124;

    // 0x1417380a4: lea rdx, [rsi + r11]
    rdx = t143;

    // 0x1417380a8: imul rdx, qword ptr [rbp - 0x50]
    rdx = t144;

    // 0x1417380ad: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3098;

    // 0x1417380b1: mov r8d, edi
    r8 = t145;

    // 0x1417380b4: and edi, 0xf1270d22
    rdi = t146;

    // 0x1417380ba: add rdi, rdi
    rdi = t147;

    // 0x1417380bd: sub r8, rdi
    r8 = t148;

    // 0x1417380c5: add rdi, r8
    rdi = t149;

    // 0x1417380d2: add r8, rdi
    r8 = t150;

    // 0x1417380d5: mov r9, r8
    r9 = v6286;

    // 0x1417380d8: or r8, 0x3ff
    r8 = t151;

    // 0x1417380df: mov r10, rdi
    r10 = v6276;

    // 0x1417380e2: sub rdi, r8
    rdi = t152;

    // 0x1417380ef: and r9, rbx
    r9 = t153;

    // 0x1417380f2: and r10, rbx
    r10 = t154;

    // 0x1417380fb: seta r8b
    r8 = t155;

    // 0x1417380ff: and rdi, rbx
    rdi = t156;

    // 0x141738105: sbb r8d, 0
    r8 = t157;

    // 0x141738109: shl r8, 0x29
    r8 = t158;

    // 0x14173810d: add rdi, rsi
    rdi = t159;

    // 0x141738110: sub rdi, rdx
    rdi = t160;

    // 0x141738113: add rdi, r8
    rdi = t161;

    // 0x141738116: imul rdi, qword ptr [rbp - 0x70]
    rdi = v6393;

    // 0x141738125: imul r8, r11
    r8 = t162;

    // 0x141738129: add r8, rsi
    r8 = t163;

    // 0x14173812c: sub r8, rdx
    r8 = t164;

    // 0x14173812f: add rdx, rax
    rdx = t165;

    // 0x141738132: sub r8, rdi
    r8 = t166;

    // 0x141738135: add rdx, rdi
    rdx = t167;

    // 0x141738142: add rax, rdx
    rax = t168;

    // 0x141738145: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5663;

    // 0x14173814d: add rax, r8
    rax = v6453;

    // 0x141738162: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4680;

    // 0x141738171: sub r15, rsi
    r15 = t169;

    // 0x141738174: sub r15, rax
    r15 = v6502;

    // 0x141738181: add rdx, r15
    rdx = t170;

    // 0x14173818c: add rsi, rax
    rsi = v6532;

    // 0x14173819c: add rax, rdx
    rax = v6550;

    // 0x1417381b1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4491;

    // 0x1417381b5: imul rax, rsi
    rax = v6577;

    // 0x1417381ca: imul rdx, rsi
    rdx = v6587;

    // 0x1417381d6: sub rdx, rcx
    rdx = v6595;

    // 0x1417381d9: mov rsi, rdx
    rsi = v6611;

    // 0x1417381f1: add rax, rcx
    rax = v6635;

    // 0x1417381f4: add rax, rdx
    rax = v6643;

    // 0x141738204: add rcx, r14
    rcx = t171;

    // 0x14173820e: pop rbp
    rbp = v2057;

    // 0x140419ba9: mov rsp, r12
    rsp = v6098;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5665;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5696;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5736;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6199;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6467;

    // 0x14038d2f8: pop rax
    rax = v6735;

    // 0x14038d313: pop rax
    rax = v7003;

    // 0x14038d3d5: pop rbx
    rbx = v6753;

    // 0x14038d3d6: pop rax
    rax = v7050;

    // 0x141d847f3: mov rax, qword ptr [r12 + 0xb8]
    rax = v7112;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7428;

    // 0x14038efcd: mov rsp, r12
    rsp = v7395;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;
    zmm0 = t176;
    zmm0 = t177;
    zmm0 = t178;
    zmm0 = t179;
    zmm0 = t180;
    zmm0 = t181;

    // 0x14038f004: mov r12, rsp
    r12 = v7468;

    // 0x1416349ee: mov rbp, rsp
    rbp = v8462;

    // 0x1416349f2: mov rdx, qword ptr [r12 + 0x48]
    rdx = v6715;

    // 0x1416349f7: mov rsi, qword ptr [r12 + 0x80]
    rsi = v6723;

    // 0x141634a18: mov rdi, qword ptr [r12 + 0x118]
    rdi = v6745;

    // 0x141634a20: mov r8, qword ptr [r12 + 0x148]
    r8 = v7125;

    // 0x141634a28: mov r9, qword ptr [r12 + 0x150]
    r9 = v6755;

    // 0x141634a87: cmovne r10, rdx
    r10 = v8627;

    // 0x141634a8b: cmove rsi, r8
    rsi = v8500;

    // 0x141634a8f: mov r8, qword ptr [r10]
    r8 = v7450;

    // 0x141634a9c: cmove r10, r8
    r10 = v8635;

    // 0x141634aa8: cmove r10, r9
    r10 = v8615;

    // 0x141634ad3: cmovne r8, rdi
    r8 = v8613;

    // 0x141634b04: cmove rax, r11
    rax = v8685;

    // 0x141634b0c: pop rbp
    rbp = v6745;

    // 0x1410f4b71: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v8673;

    // 0x1410f4b93: mov rdx, qword ptr [rcx + 0xe0]
    rdx = v8500;

    // 0x1410f4b9a: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v8498;

    // 0x1410f4ba1: mov rdi, qword ptr [rcx + 0xf0]
    rdi = v8502;

    // 0x1410f4ba8: mov r8, qword ptr [rcx + 0xf8]
    r8 = v8490;

    // 0x1410f4baf: mov rcx, qword ptr [rcx + 0x100]
    rcx = v8488;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v8897;

    // 0x14038d534: mov rsp, r12
    rsp = v8443;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t182;
    zmm0 = t181;
    zmm0 = t183;
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t177;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t174;
    zmm0 = t172;

    // 0x14038d56b: mov r12, rsp
    r12 = v9723;

    // 0x141b4b4e7: mov rax, qword ptr [r12 + 0x190]
    rax = v8810;

    // 0x140492bc0: mov rsp, r12
    rsp = v9732;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v6703;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9751;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v8808;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v6733;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v6737;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v6739;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8804;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v8802;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v8806;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v6759;

    // 0x14038d0ae: pop rax
    rax = v9821;

    // 0x14038d0c9: pop rax
    rax = v10078;

    // 0x14038d18b: pop rbx
    rbx = v9839;

    // 0x14038d18c: pop rax
    rax = v10125;

    // 0x140181d65: mov rax, qword ptr [r12]
    rax = v10474;

    // 0x14173759c: mov rbp, rsp
    rbp = v10567;

    // 0x1417375a6: mov r14, qword ptr [r12 + 0xa8]
    r14 = v10112;

    // 0x1417375ae: mov rax, qword ptr [r12 + 0xf0]
    rax = v10203;

    // 0x1417375ba: mov r10, qword ptr [r12 + 0x198]
    r10 = v10528;

    // 0x1417375d4: mov rax, rcx
    rax = v10617;

    // 0x1417375de: mov rcx, rdi
    rcx = v10626;

    // 0x1417375fd: mov r15, rax
    r15 = v10624;

    // 0x141737612: mov r13, rdx
    r13 = v10684;

    // 0x14173763c: mov rcx, r10
    rcx = v10604;

    // 0x14173763f: mov r11, qword ptr [r12 + 0xc0]
    r11 = v10187;

    // 0x141737647: setb bl
    rbx = t188;

    // 0x141737672: sub r8, r9
    r8 = v10803;

    // 0x141737678: add rsi, r9
    rsi = v10819;

    // 0x14173767b: or bl, r13b
    rbx = t188;

    // 0x141737682: imul r8, r9
    r8 = v10811;

    // 0x141737689: mov r8, qword ptr [r12]
    r8 = v10507;

    // 0x141737691: mov r8, qword ptr [r12 + 8]
    r8 = v9789;

    // 0x14173769a: mov r8, qword ptr [r12 + 0x30]
    r8 = v9795;

    // 0x1417376a6: mov rax, qword ptr [r12 + 0x88]
    rax = v9809;

    // 0x1417376b2: mov r8, qword ptr [r12 + 0xe8]
    r8 = v9819;

    // 0x1417376c1: mov r8, qword ptr [r12 + 0x170]
    r8 = v9845;

    // 0x1417376da: mov r8d, dword ptr [r8 + rsi]
    r8 = t189;

    // 0x1417376f2: mov rax, r15
    rax = v10665;

    // 0x1417376fc: sub r10, rdi
    r10 = v10973;

    // 0x1417376ff: imul r10, r9
    r10 = v10981;

    // 0x141737706: add rsi, rdi
    rsi = v10993;

    // 0x141737711: mov r11d, r8d
    r11 = t189;

    // 0x141737714: and r11d, edi
    r11 = t190;

    // 0x141737717: mov r9d, r8d
    r9 = t189;

    // 0x14173771a: and r9d, 0xe75
    r9 = t191;

    // 0x141737721: add r9d, r9d
    r9 = t192;

    // 0x14173772b: lea r12d, [r8 + 0x4e75]
    r12 = t193;

    // 0x141737732: and r12d, edi
    r12 = t194;

    // 0x141737735: neg r9d
    r9 = t195;

    // 0x141737738: lea ebx, [r8 + r9]
    rbx = t196;

    // 0x14173773c: add ebx, 0x4e75
    rbx = t197;

    // 0x141737742: and ebx, edi
    rbx = t198;

    // 0x141737744: mov r9d, r8d
    r9 = t189;

    // 0x141737747: shr r9d, 0xf
    r9 = t199;

    // 0x14173774b: mov r10d, r9d
    r10 = t199;

    // 0x14173774e: and r10d, edi
    r10 = t200;

    // 0x141737751: mov r15d, r8d
    r15 = t189;

    // 0x141737754: shr r15d, 0xe
    r15 = t201;

    // 0x141737758: and r15d, 0x5c5f
    r15 = t202;

    // 0x141737766: seta r14b
    r14 = t203;

    // 0x14173776e: adc r9w, 0
    r9 = t204;

    // 0x141737773: add r9d, 0x6e2f
    r9 = t205;

    // 0x14173777a: mov r11d, r9d
    r11 = t205;

    // 0x14173777d: sub r11d, r15d
    r11 = t206;

    // 0x141737780: sub r11d, r14d
    r11 = t207;

    // 0x141737783: mov r12d, r11d
    r12 = t207;

    // 0x141737786: and r12d, edi
    r12 = t208;

    // 0x141737789: shl r11d, 0xf
    r11 = t209;

    // 0x14173778d: or ebx, r11d
    rbx = t210;

    // 0x141737790: mov r13d, r8d
    r13 = t189;

    // 0x141737793: shr r13d, 0x1e
    r13 = t211;

    // 0x141737797: and r9d, edi
    r9 = t212;

    // 0x14173779e: seta r12b
    r12 = t213;

    // 0x1417377a2: add r15d, r14d
    r15 = t214;

    // 0x1417377a5: neg r15d
    r15 = t215;

    // 0x1417377af: sete r15b
    r15 = t216;

    // 0x1417377b3: and r14b, r15b
    r14 = t217;

    // 0x1417377b6: or r14b, r12b
    r14 = t218;

    // 0x1417377bd: adc r13b, 0
    r13 = t219;

    // 0x1417377c6: sbb r13b, r14b
    r13 = t220;

    // 0x1417377c9: movzx r8d, r13b
    r8 = t221;

    // 0x1417377cd: shl r8d, 0x1e
    r8 = t222;

    // 0x1417377d1: and r11d, 0x3ff00000
    r11 = t223;

    // 0x1417377d8: or r11d, r8d
    r11 = t224;

    // 0x1417377db: and ebx, 0xfffff
    rbx = t225;

    // 0x1417377e1: shr r11d, 0x14
    r11 = t226;

    // 0x1417377e5: imul r8d, r11d, 0x43b00000
    r8 = t227;

    // 0x1417377ec: imul r9d, ebx, 0x4d52f43b
    r9 = t228;

    // 0x1417377f3: lea ebx, [r9 + r8]
    rbx = t229;

    // 0x1417377f7: add r8d, r9d
    r8 = t230;

    // 0x1417377fa: add r8d, 0x11fb
    r8 = t231;

    // 0x141737801: mov r9d, ebx
    r9 = t229;

    // 0x141737804: and r9d, edi
    r9 = t232;

    // 0x141737807: and r8d, edi
    r8 = t233;

    // 0x14173780a: mov r11d, ebx
    r11 = t229;

    // 0x14173780d: shr r11d, 0xf
    r11 = t234;

    // 0x141737811: mov r10d, r11d
    r10 = t234;

    // 0x141737814: and r10d, edi
    r10 = t235;

    // 0x14173781b: adc r11w, 0
    r11 = t236;

    // 0x141737820: add r11d, 0xf9
    r11 = t237;

    // 0x141737827: and edi, r11d
    rdi = t238;

    // 0x14173782a: shl r11d, 0xf
    r11 = t239;

    // 0x14173782e: or r11d, r8d
    r11 = t240;

    // 0x141737831: shr ebx, 0x1e
    rbx = t241;

    // 0x141737838: adc bl, 2
    rbx = t242;

    // 0x14173783b: movzx edi, bl
    rdi = t243;

    // 0x14173783e: shl edi, 0x1e
    rdi = t244;

    // 0x141737841: and r11d, 0x3fffffff
    r11 = t245;

    // 0x141737848: or r11d, edi
    r11 = t246;

    // 0x141737867: mov r9, rcx
    r9 = v10739;

    // 0x14173786d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10630;

    // 0x1417378a2: add rcx, r8
    rcx = v11604;

    // 0x1417378a5: mov rax, qword ptr [rbp - 0x20]
    rax = v10716;

    // 0x1417378b0: sub rdx, rcx
    rdx = v11630;

    // 0x1417378c4: add rsi, rcx
    rsi = v11656;

    // 0x1417378cc: add rsi, rdi
    rsi = v11664;

    // 0x1417378e9: mov r15, r9
    r15 = v11556;

    // 0x141737911: add rdx, rdi
    rdx = v11732;

    // 0x14173791e: mov r13, qword ptr [rbp - 0x48]
    r13 = v10895;

    // 0x141737922: mov r10, r13
    r10 = v11754;

    // 0x141737925: xor r10, rdi
    r10 = t247;

    // 0x141737928: imul r10, rdi
    r10 = t248;

    // 0x14173792c: mov rcx, r10
    rcx = v11765;

    // 0x14173792f: shr rcx, 0x3c
    rcx = t249;

    // 0x141737933: mov r9, r10
    r9 = v11765;

    // 0x141737936: shr r9, 0x20
    r9 = t250;

    // 0x14173793a: shr r9, cl
    r9 = t251;

    // 0x141737947: mov rbx, r13
    rbx = v11754;

    // 0x14173794a: xor rbx, r11
    rbx = t252;

    // 0x14173794d: imul rbx, r11
    rbx = t253;

    // 0x141737951: mov rcx, rbx
    rcx = v11805;

    // 0x141737954: shr rcx, 0x3c
    rcx = t254;

    // 0x141737958: mov r8, rbx
    r8 = v11805;

    // 0x14173795b: shr r8, 0x20
    r8 = t255;

    // 0x14173795f: shr r8, cl
    r8 = t256;

    // 0x141737962: xor r9, r10
    r9 = t257;

    // 0x141737965: imul r9, rdi
    r9 = t258;

    // 0x141737969: xor r8, rbx
    r8 = t259;

    // 0x14173796c: imul r8, r11
    r8 = t260;

    // 0x141737970: xor r9, r8
    r9 = t261;

    // 0x14173797d: add rdi, r9
    rdi = t262;

    // 0x14173798a: mov r10, r13
    r10 = v11754;

    // 0x14173798d: xor r10, r9
    r10 = t263;

    // 0x141737990: imul r10, r9
    r10 = t264;

    // 0x141737994: mov rcx, r10
    rcx = v11884;

    // 0x141737997: shr rcx, 0x3c
    rcx = t265;

    // 0x14173799b: mov r11, r10
    r11 = v11884;

    // 0x14173799e: shr r11, 0x20
    r11 = t266;

    // 0x1417379a2: shr r11, cl
    r11 = t267;

    // 0x1417379a5: xor r11, r10
    r11 = t268;

    // 0x1417379a8: imul r11, r9
    r11 = t269;

    // 0x1417379ac: xor r11, r8
    r11 = t270;

    // 0x1417379b9: xor r9, r11
    r9 = t271;

    // 0x1417379c6: mov r11, r13
    r11 = v11754;

    // 0x1417379c9: xor r11, r10
    r11 = t272;

    // 0x1417379cc: imul r11, r10
    r11 = t273;

    // 0x1417379d0: mov rcx, r11
    rcx = v11951;

    // 0x1417379d3: shr rcx, 0x3c
    rcx = t274;

    // 0x1417379d7: mov rbx, r11
    rbx = v11951;

    // 0x1417379da: shr rbx, 0x20
    rbx = t275;

    // 0x1417379de: shr rbx, cl
    rbx = t276;

    // 0x1417379e1: xor rbx, r11
    rbx = t277;

    // 0x1417379e4: imul rbx, r10
    rbx = t278;

    // 0x1417379e8: xor rbx, r8
    rbx = t279;

    // 0x1417379f5: xor rcx, rbx
    rcx = t280;

    // 0x1417379fa: or rcx, r9
    rcx = t281;

    // 0x1417379fd: sete bl
    rbx = t282;

    // 0x141737a0a: mov r10, r13
    r10 = v11754;

    // 0x141737a0d: xor r10, r9
    r10 = t283;

    // 0x141737a10: imul r10, r9
    r10 = t284;

    // 0x141737a14: mov rcx, r10
    rcx = v12034;

    // 0x141737a17: shr rcx, 0x3c
    rcx = t285;

    // 0x141737a1b: mov r11, r10
    r11 = v12034;

    // 0x141737a1e: shr r11, 0x20
    r11 = t286;

    // 0x141737a22: shr r11, cl
    r11 = t287;

    // 0x141737a25: xor r11, r10
    r11 = t288;

    // 0x141737a28: imul r11, r9
    r11 = t289;

    // 0x141737a2c: xor r11, r8
    r11 = t290;

    // 0x141737a3f: sete r8b
    r8 = t291;

    // 0x141737a43: mov r11, r8
    r11 = v12098;

    // 0x141737a50: mov r14, qword ptr [rbp - 0x30]
    r14 = v10591;

    // 0x141737a54: mov r10, r14
    r10 = v12104;

    // 0x141737a5e: mov rcx, r10
    rcx = v12115;

    // 0x141737a65: mov r8, r10
    r8 = v12115;

    // 0x141737a7d: and r11d, ebx
    r11 = t292;

    // 0x141737a95: mov r9, r14
    r9 = v12104;

    // 0x141737a9f: mov rcx, r9
    rcx = v12198;

    // 0x141737aa6: mov rdx, r9
    rdx = v12198;

    // 0x141737ac4: mov r9, r14
    r9 = v12104;

    // 0x141737ace: mov rcx, r9
    rcx = v12256;

    // 0x141737ad5: mov r10, r9
    r10 = v12256;

    // 0x141737b03: imul rdi, r11
    rdi = t293;

    // 0x141737b1f: sub r12, rdi
    r12 = t294;

    // 0x141737b36: mov r8, r14
    r8 = v12104;

    // 0x141737b40: mov rcx, r8
    rcx = v12390;

    // 0x141737b47: mov r9, r8
    r9 = v12390;

    // 0x141737b70: mov r9, rsi
    r9 = v12461;

    // 0x141737b7d: mov r8, r14
    r8 = v12104;

    // 0x141737b87: mov rcx, r8
    rcx = v12476;

    // 0x141737b8e: mov r10, r8
    r10 = v12476;

    // 0x141737b9e: mov r14, r9
    r14 = v12507;

    // 0x141737bb2: add r12, rdi
    r12 = v12321;

    // 0x141737bb5: mov rcx, r10
    rcx = v12527;

    // 0x141737bb8: sub rcx, r12
    rcx = t295;

    // 0x141737bc5: add rbx, rcx
    rbx = t296;

    // 0x141737bc8: mov r10, qword ptr [rbp - 0x10]
    r10 = v10665;

    // 0x141737be1: mov rdi, r13
    rdi = v11754;

    // 0x141737be4: xor rdi, rdx
    rdi = t297;

    // 0x141737be7: imul rdi, rdx
    rdi = t298;

    // 0x141737beb: mov rcx, rdi
    rcx = v12608;

    // 0x141737bee: shr rcx, 0x3c
    rcx = t299;

    // 0x141737bf2: mov rsi, rdi
    rsi = v12608;

    // 0x141737bf5: shr rsi, 0x20
    rsi = t300;

    // 0x141737bf9: shr rsi, cl
    rsi = t301;

    // 0x141737c06: sub rax, r12
    rax = t302;

    // 0x141737c09: sub rax, rbx
    rax = v12639;

    // 0x141737c0c: xor rsi, rdi
    rsi = t303;

    // 0x141737c0f: imul rsi, rdx
    rsi = t304;

    // 0x141737c1d: mov r8, r13
    r8 = v11754;

    // 0x141737c20: xor r8, rdi
    r8 = t305;

    // 0x141737c23: imul r8, rdi
    r8 = t306;

    // 0x141737c27: mov rcx, r8
    rcx = v12677;

    // 0x141737c2a: shr rcx, 0x3c
    rcx = t307;

    // 0x141737c2e: mov rdx, r8
    rdx = v12677;

    // 0x141737c31: shr rdx, 0x20
    rdx = t308;

    // 0x141737c35: shr rdx, cl
    rdx = t309;

    // 0x141737c38: xor rdx, r8
    rdx = t310;

    // 0x141737c3b: imul rdx, rdi
    rdx = t311;

    // 0x141737c3f: xor rsi, rdx
    rsi = t312;

    // 0x141737c4c: mov r8, r13
    r8 = v11754;

    // 0x141737c4f: xor r8, rdi
    r8 = t313;

    // 0x141737c52: imul r8, rdi
    r8 = t314;

    // 0x141737c56: mov rcx, r8
    rcx = v12735;

    // 0x141737c59: shr rcx, 0x3c
    rcx = t315;

    // 0x141737c5d: mov r9, r8
    r9 = v12735;

    // 0x141737c60: shr r9, 0x20
    r9 = t316;

    // 0x141737c64: shr r9, cl
    r9 = t317;

    // 0x141737c71: xor rcx, rsi
    rcx = t318;

    // 0x141737c74: xor r9, r8
    r9 = t319;

    // 0x141737c77: imul r9, rdi
    r9 = t320;

    // 0x141737c7b: xor r9, rdx
    r9 = t321;

    // 0x141737c88: xor rsi, r9
    rsi = t322;

    // 0x141737c8e: mov r8, qword ptr [rbp - 8]
    r8 = v10684;

    // 0x141737ca5: mov rdi, r10
    rdi = v12811;

    // 0x141737ca8: or rdi, r9
    rdi = v12824;

    // 0x141737cb3: or rsi, rcx
    rsi = t323;

    // 0x141737cb6: sete sil
    rsi = t324;

    // 0x141737cba: and sil, r8b
    rsi = t325;

    // 0x141737cc7: mov r8, r13
    r8 = v11754;

    // 0x141737cca: xor r8, rdi
    r8 = t326;

    // 0x141737ccd: imul r8, rdi
    r8 = t327;

    // 0x141737cd1: mov rcx, r8
    rcx = v12888;

    // 0x141737cd4: shr rcx, 0x3c
    rcx = t328;

    // 0x141737cd8: mov r9, r8
    r9 = v12888;

    // 0x141737cdb: shr r9, 0x20
    r9 = t329;

    // 0x141737cdf: shr r9, cl
    r9 = t330;

    // 0x141737ce2: xor r9, r8
    r9 = t331;

    // 0x141737ce5: imul r9, rdi
    r9 = t332;

    // 0x141737ce9: xor r9, rdx
    r9 = t333;

    // 0x141737cfb: sete dil
    rdi = t334;

    // 0x141737cff: mov r9, rdi
    r9 = v12952;

    // 0x141737d0c: mov r8, r13
    r8 = v11754;

    // 0x141737d0f: xor r8, rdi
    r8 = t335;

    // 0x141737d12: imul r8, rdi
    r8 = t336;

    // 0x141737d16: mov rcx, r8
    rcx = v12967;

    // 0x141737d19: shr rcx, 0x3c
    rcx = t337;

    // 0x141737d1d: mov r15, r8
    r15 = v12967;

    // 0x141737d20: shr r15, 0x20
    r15 = t338;

    // 0x141737d24: shr r15, cl
    r15 = t339;

    // 0x141737d32: xor r15, r8
    r15 = t340;

    // 0x141737d35: imul r15, rdi
    r15 = t341;

    // 0x141737d39: xor r15, rdx
    r15 = t342;

    // 0x141737d3c: mov rcx, r15
    rcx = v13027;

    // 0x141737d3f: sub rcx, r12
    rcx = t343;

    // 0x141737d42: sub rcx, rbx
    rcx = v13036;

    // 0x141737d45: sub rcx, rax
    rcx = v13044;

    // 0x141737d52: add rdx, rcx
    rdx = t344;

    // 0x141737d55: add r12, qword ptr [rbp - 0x60]
    r12 = t345;

    // 0x141737d59: add r12, rbx
    r12 = v13070;

    // 0x141737d5c: add r12, rax
    r12 = v13078;

    // 0x141737d63: add r12, rdx
    r12 = v13086;

    // 0x141737d70: mov r9, r13
    r9 = v11754;

    // 0x141737d73: and rax, r13
    rax = t346;

    // 0x141737d76: add rax, rax
    rax = t347;

    // 0x141737d83: add rcx, r13
    rcx = t348;

    // 0x141737d86: mov rdx, rcx
    rdx = v13127;

    // 0x141737d89: sub rcx, rax
    rcx = t349;

    // 0x141737d96: and rdx, rsi
    rdx = t350;

    // 0x141737d99: mov r10, r13
    r10 = v11754;

    // 0x141737d9c: shr r10, 0x28
    r10 = t351;

    // 0x141737da0: mov rdi, r13
    rdi = v11754;

    // 0x141737da3: shr rdi, 0x27
    rdi = t352;

    // 0x141737da7: and edi, 0xcd1d
    rdi = t353;

    // 0x141737dba: mov r8d, r10d
    r8 = t354;

    // 0x141737dbd: adc r8d, 0
    r8 = t355;

    // 0x141737dc1: and rcx, rsi
    rcx = t356;

    // 0x141737dc7: sbb r8d, edi
    r8 = t357;

    // 0x141737dca: add r8d, 0xff80668e
    r8 = t358;

    // 0x141737dd1: shl r8, 0x28
    r8 = t359;

    // 0x141737dd5: or r8, rcx
    r8 = t360;

    // 0x141737dd8: mov r11, qword ptr [rbp - 0x28]
    r11 = v10869;

    // 0x141737ddc: mov rdx, r11
    rdx = v13249;

    // 0x141737ddf: sub rdx, r8
    rdx = t361;

    // 0x141737de2: imul rdx, qword ptr [rbp - 0x50]
    rdx = t362;

    // 0x141737de7: add rdx, r8
    rdx = t363;

    // 0x141737df4: and rcx, r13
    rcx = t364;

    // 0x141737df7: add rcx, rcx
    rcx = t365;

    // 0x141737e04: add rsi, r13
    rsi = t366;

    // 0x141737e07: mov r8, rsi
    r8 = v13292;

    // 0x141737e0a: sub rsi, rcx
    rsi = t367;

    // 0x141737e0d: or r14, qword ptr [rbp - 0x18]
    r14 = v12338;

    // 0x141737e11: mov rbx, r14
    rbx = v13310;

    // 0x141737e14: mov r14, qword ptr [rbp - 0x40]
    r14 = v11702;

    // 0x141737e2b: mov rax, r9
    rax = v13108;

    // 0x141737e2e: and rax, r13
    rax = t368;

    // 0x141737e31: and r8, r13
    r8 = t369;

    // 0x141737e34: shr r9, 0x29
    r9 = t370;

    // 0x141737e38: and r10d, 0x7d7feb
    r10 = t371;

    // 0x141737e42: adc r9d, 0
    r9 = t372;

    // 0x141737e46: and rsi, r13
    rsi = t373;

    // 0x141737e4c: sbb r9d, r10d
    r9 = t374;

    // 0x141737e4f: add r9d, 0x7ebff5
    r9 = t375;

    // 0x141737e56: shl r9, 0x29
    r9 = t376;

    // 0x141737e5a: or r9, rsi
    r9 = t377;

    // 0x141737e67: imul r8, r11
    r8 = t378;

    // 0x141737e6b: shr r9, cl
    r9 = t379;

    // 0x141737e6e: sub r9, rdx
    r9 = t380;

    // 0x141737e71: mov rsi, rbx
    rsi = v13317;

    // 0x141737e7c: sub r8, rdx
    r8 = t381;

    // 0x141737e7f: add rdx, r9
    rdx = v13265;

    // 0x141737e82: sub r8, r9
    r8 = v13473;

    // 0x141737e85: mov rax, qword ptr [rbp - 8]
    rax = v12998;

    // 0x141737e89: or rax, qword ptr [rbp - 0x10]
    rax = v12839;

    // 0x141737e91: mov rcx, rax
    rcx = v13499;

    // 0x141737e94: add r8, rdx
    r8 = v13481;

    // 0x141737ea1: mov rax, qword ptr [rbp - 0x90]
    rax = v10882;

    // 0x141737eb4: add rbx, rax
    rbx = v13522;

    // 0x141737ec1: mov rax, qword ptr [rbp - 0x58]
    rax = v10589;

    // 0x141737ecd: add r11, rax
    r11 = v13553;

    // 0x141737eda: mov rax, qword ptr [rbp - 0x98]
    rax = v10908;

    // 0x141737ee1: imul r10, rax
    r10 = t382;

    // 0x141737ee9: add r10, rax
    r10 = v13573;

    // 0x141737eec: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10591;

    // 0x141737ef0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11527;

    // 0x141737ef4: sub rdx, rcx
    rdx = t383;

    // 0x141737f08: add rdx, rcx
    rdx = v13591;

    // 0x141737f31: mov rax, rdi
    rax = v13657;

    // 0x141737f3b: mov rcx, rax
    rcx = v13670;

    // 0x141737f42: mov rdx, rax
    rdx = v13670;

    // 0x141737f59: mov rsi, rdi
    rsi = v13657;

    // 0x141737f63: mov rcx, rsi
    rcx = v13717;

    // 0x141737f6a: mov rax, rsi
    rax = v13717;

    // 0x141737f8c: mov r14, rdi
    r14 = v13657;

    // 0x141737f96: mov rcx, r14
    rcx = v13779;

    // 0x141737f9d: mov r13, r14
    r13 = v13779;

    // 0x141737fdf: mov rcx, rdi
    rcx = v13860;

    // 0x141737fe6: mov r14, rdi
    r14 = v13860;

    // 0x141738007: mov r13, qword ptr [rbp - 8]
    r13 = v12998;

    // 0x14173800b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12824;

    // 0x14173800f: or rsi, r13
    rsi = v13916;

    // 0x141738021: lea r14, [rcx + r12 + 0x37257]
    r14 = t384;

    // 0x141738029: mov r12, qword ptr [rbp - 0xa0]
    r12 = v10470;

    // 0x141738051: mov rax, qword ptr [rbp - 0x30]
    rax = v10591;

    // 0x14173806c: add r9, qword ptr [rbp - 0x38]
    r9 = v13616;

    // 0x141738077: add rax, r9
    rax = v14026;

    // 0x14173809d: mov r11, qword ptr [rbp - 0xa8]
    r11 = v10921;

    // 0x1417380a4: lea rdx, [rsi + r11]
    rdx = t385;

    // 0x1417380a8: imul rdx, qword ptr [rbp - 0x50]
    rdx = t386;

    // 0x1417380ad: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10895;

    // 0x1417380b1: mov r8d, edi
    r8 = t387;

    // 0x1417380b4: and edi, 0xf1270d22
    rdi = t388;

    // 0x1417380ba: add rdi, rdi
    rdi = t389;

    // 0x1417380bd: sub r8, rdi
    r8 = t390;

    // 0x1417380c5: add rdi, r8
    rdi = t391;

    // 0x1417380d2: add r8, rdi
    r8 = t392;

    // 0x1417380d5: mov r9, r8
    r9 = v14133;

    // 0x1417380d8: or r8, 0x3ff
    r8 = t393;

    // 0x1417380df: mov r10, rdi
    r10 = v14123;

    // 0x1417380e2: sub rdi, r8
    rdi = t394;

    // 0x1417380ef: and r9, rbx
    r9 = t395;

    // 0x1417380f2: and r10, rbx
    r10 = t396;

    // 0x1417380fb: seta r8b
    r8 = t397;

    // 0x1417380ff: and rdi, rbx
    rdi = t398;

    // 0x141738105: sbb r8d, 0
    r8 = t399;

    // 0x141738109: shl r8, 0x29
    r8 = t400;

    // 0x14173810d: add rdi, rsi
    rdi = t401;

    // 0x141738110: sub rdi, rdx
    rdi = t402;

    // 0x141738113: add rdi, r8
    rdi = t403;

    // 0x141738125: imul r8, r11
    r8 = t404;

    // 0x141738129: add r8, rsi
    r8 = t405;

    // 0x14173812c: sub r8, rdx
    r8 = t406;

    // 0x14173812f: add rdx, rax
    rdx = t407;

    // 0x141738132: sub r8, rdi
    r8 = v14266;

    // 0x141738135: add rdx, rdi
    rdx = v14274;

    // 0x141738142: add rax, rdx
    rax = t408;

    // 0x141738145: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13510;

    // 0x14173814d: add rax, r8
    rax = v14300;

    // 0x141738162: mov rsi, qword ptr [rbp - 0x88]
    rsi = v12527;

    // 0x141738171: sub r15, rsi
    r15 = t409;

    // 0x141738174: sub r15, rax
    r15 = v14349;

    // 0x141738181: add rdx, r15
    rdx = t410;

    // 0x14173818c: add rsi, rax
    rsi = v14379;

    // 0x14173819c: add rax, rdx
    rax = v14397;

    // 0x1417381b1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12338;

    // 0x1417381ce: add rcx, rdx
    rcx = v13941;

    // 0x1417381d6: sub rdx, rcx
    rdx = v14442;

    // 0x1417381d9: mov rsi, rdx
    rsi = v14458;

    // 0x1417381e6: add rdx, rsi
    rdx = v14468;

    // 0x1417381ed: add rax, qword ptr [rbp - 0x68]
    rax = v10741;

    // 0x1417381f1: add rax, rcx
    rax = v14482;

    // 0x1417381f4: add rax, rdx
    rax = v14490;

    // 0x141738204: add rcx, r14
    rcx = t411;

    // 0x14173820e: pop rbp
    rbp = v9831;

    // 0x14044ded4: mov rsp, r12
    rsp = v13945;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13512;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13543;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9799;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9801;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9809;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13583;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14046;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9823;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9825;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9827;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9831;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9833;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10200;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9841;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14314;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14606;

    // 0x1401b0888: mov rdi, rcx
    rdi = v14550;

    // 0x1401b0895: mov rdx, rcx
    rdx = v14550;

    // 0x1401b0898: imul rdx, rax
    rdx = t412;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14680;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t413;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14680;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t414;

    // 0x1401b08aa: shr rbx, cl
    rbx = t415;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t416;

    // 0x1401b08b0: imul rbx, rax
    rbx = t417;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t418;

    // 0x1401b08c1: imul rax, rbx
    rax = t419;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t420;

    // 0x1401b08d2: xor rcx, rax
    rcx = t421;

    // 0x1401b08df: imul rax, rbx
    rax = t422;

    // 0x1401b08ed: xor r8, rax
    r8 = t423;

    // 0x1401b08fa: imul rax, rbx
    rax = t424;

    // 0x1401b0905: sub r9, rax
    r9 = t425;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t426;
    *(uint8_t*)0x7fff001fee4e = t427;
    *(uint8_t*)0x7fff001fee4d = t428;
    *(uint8_t*)0x7fff001fee4c = t429;
    *(uint8_t*)0x7fff001fee4b = t430;
    *(uint8_t*)0x7fff001fee4a = t431;
    *(uint8_t*)0x7fff001fee49 = t432;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t433;
    *(uint8_t*)0x7fff001fee76 = t434;
    *(uint8_t*)0x7fff001fee75 = t435;
    *(uint8_t*)0x7fff001fee74 = t436;
    *(uint8_t*)0x7fff001fee73 = t437;
    *(uint8_t*)0x7fff001fee72 = t438;
    *(uint8_t*)0x7fff001fee71 = t439;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t440;
    *(uint8_t*)0x7fff001fee96 = t441;
    *(uint8_t*)0x7fff001fee95 = t442;
    *(uint8_t*)0x7fff001fee94 = t443;
    *(uint8_t*)0x7fff001fee93 = t444;
    *(uint8_t*)0x7fff001fee92 = t445;
    *(uint8_t*)0x7fff001fee91 = t446;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t447;
    *(uint8_t*)0x7fff001feece = t448;
    *(uint8_t*)0x7fff001feecd = t449;
    *(uint8_t*)0x7fff001feecc = t450;
    *(uint8_t*)0x7fff001feecb = t451;
    *(uint8_t*)0x7fff001feeca = t452;
    *(uint8_t*)0x7fff001feec9 = t453;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t454;
    *(uint8_t*)0x7fff001fee26 = t455;
    *(uint8_t*)0x7fff001fee25 = t456;
    *(uint8_t*)0x7fff001fee24 = t457;
    *(uint8_t*)0x7fff001fee23 = t458;
    *(uint8_t*)0x7fff001fee22 = t459;
    *(uint8_t*)0x7fff001fee21 = t460;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t461;
    *(uint8_t*)0x7fff001fef2e = t462;
    *(uint8_t*)0x7fff001fef2d = t463;
    *(uint8_t*)0x7fff001fef2c = t464;
    *(uint8_t*)0x7fff001fef2b = t465;
    *(uint8_t*)0x7fff001fef2a = t466;
    *(uint8_t*)0x7fff001fef29 = t467;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t468;
    *(uint8_t*)0x7fff001fef3e = t469;
    *(uint8_t*)0x7fff001fef3d = t470;
    *(uint8_t*)0x7fff001fef3c = t471;
    *(uint8_t*)0x7fff001fef3b = t472;
    *(uint8_t*)0x7fff001fef3a = t473;
    *(uint8_t*)0x7fff001fef39 = t474;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t475;
    *(uint8_t*)0x7fff001fef46 = t476;
    *(uint8_t*)0x7fff001fef45 = t477;
    *(uint8_t*)0x7fff001fef44 = t478;
    *(uint8_t*)0x7fff001fef43 = t479;
    *(uint8_t*)0x7fff001fef42 = t480;
    *(uint8_t*)0x7fff001fef41 = t481;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t482;
    *(uint8_t*)0x7fff001fef66 = t483;
    *(uint8_t*)0x7fff001fef65 = t484;
    *(uint8_t*)0x7fff001fef64 = t485;
    *(uint8_t*)0x7fff001fef63 = t486;
    *(uint8_t*)0x7fff001fef62 = t487;
    *(uint8_t*)0x7fff001fef61 = t488;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t489;
    *(uint8_t*)0x7fff001fef96 = t490;
    *(uint8_t*)0x7fff001fef95 = t491;
    *(uint8_t*)0x7fff001fef94 = t492;
    *(uint8_t*)0x7fff001fef93 = t493;
    *(uint8_t*)0x7fff001fef92 = t494;
    *(uint8_t*)0x7fff001fef91 = t495;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t496;
    *(uint8_t*)0x7fff001fef9e = t497;
    *(uint8_t*)0x7fff001fef9d = t498;
    *(uint8_t*)0x7fff001fef9c = t499;
    *(uint8_t*)0x7fff001fef9b = t500;
    *(uint8_t*)0x7fff001fef9a = t501;
    *(uint8_t*)0x7fff001fef99 = t502;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t503;
    *(uint8_t*)0x7fff001fefb6 = t504;
    *(uint8_t*)0x7fff001fefb5 = t505;
    *(uint8_t*)0x7fff001fefb4 = t506;
    *(uint8_t*)0x7fff001fefb3 = t507;
    *(uint8_t*)0x7fff001fefb2 = t508;
    *(uint8_t*)0x7fff001fefb1 = t509;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14045a5a4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14223d46f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14223d480: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14173759b: push rbp
    *(uint8_t*)0x7fff001fee37 = t482;
    *(uint8_t*)0x7fff001fee36 = t483;
    *(uint8_t*)0x7fff001fee35 = t484;
    *(uint8_t*)0x7fff001fee34 = t485;
    *(uint8_t*)0x7fff001fee33 = t486;
    *(uint8_t*)0x7fff001fee32 = t487;
    *(uint8_t*)0x7fff001fee31 = t488;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417375b6: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1417375e4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x14173760c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe188aa425acb8310;

    // 0x141737615: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2887;

    // 0x141737625: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x2665796de2f4f9d8;

    // 0x14173762b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2919;

    // 0x141737639: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x2665796de2f4f9d7;

    // 0x141737657: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2944;

    // 0x141737668: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x14173768d: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3059;

    // 0x141737696: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t510;
    *(uint8_t*)0x7fff001fee0e = t511;
    *(uint8_t*)0x7fff001fee0d = t512;
    *(uint8_t*)0x7fff001fee0c = t513;
    *(uint8_t*)0x7fff001fee0b = t514;
    *(uint8_t*)0x7fff001fee0a = t515;
    *(uint8_t*)0x7fff001fee09 = t516;
    *(uint64_t*)0x7fff001fee08 = v3072;

    // 0x14173769f: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t517;
    *(uint8_t*)0x7fff001feda6 = t518;
    *(uint8_t*)0x7fff001feda5 = t519;
    *(uint8_t*)0x7fff001feda4 = t520;
    *(uint8_t*)0x7fff001feda3 = t521;
    *(uint8_t*)0x7fff001feda2 = t522;
    *(uint8_t*)0x7fff001feda1 = t523;
    *(uint64_t*)0x7fff001feda0 = v3085;

    // 0x1417376ae: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t524;
    *(uint8_t*)0x7fff001fedee = t525;
    *(uint8_t*)0x7fff001feded = t526;
    *(uint8_t*)0x7fff001fedec = t527;
    *(uint8_t*)0x7fff001fedeb = t528;
    *(uint8_t*)0x7fff001fedea = t529;
    *(uint8_t*)0x7fff001fede9 = t530;
    *(uint64_t*)0x7fff001fede8 = v3098;

    // 0x1417376ba: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t531;
    *(uint8_t*)0x7fff001fed9e = t532;
    *(uint8_t*)0x7fff001fed9d = t533;
    *(uint8_t*)0x7fff001fed9c = t534;
    *(uint8_t*)0x7fff001fed9b = t535;
    *(uint8_t*)0x7fff001fed9a = t536;
    *(uint8_t*)0x7fff001fed99 = t537;
    *(uint64_t*)0x7fff001fed98 = v3111;

    // 0x1417376c9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t538;
    *(uint8_t*)0x7fff001fed8e = t539;
    *(uint8_t*)0x7fff001fed8d = t540;
    *(uint8_t*)0x7fff001fed8c = t541;
    *(uint8_t*)0x7fff001fed8b = t542;
    *(uint8_t*)0x7fff001fed8a = t543;
    *(uint8_t*)0x7fff001fed89 = t544;
    *(uint64_t*)0x7fff001fed88 = v3124;

    // 0x1417376f5: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x141737724: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x141737762: cmp bx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173776a: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0x4e75;

    // 0x14173779a: cmp r12w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417377a8: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417377b9: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x6e2f;

    // 0x141737817: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x11fb;

    // 0x141737834: cmp di, r10w
    *(bytes<0>*)<sym> = 0xf9;

    // 0x14173784b: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3680;

    // 0x141737859: mov dword ptr [rdi + rsi], r11d
    *(uint8_t*)0x140329173 = 0x36;
    *(uint8_t*)0x140329172 = 0x3a;
    *(uint8_t*)0x140329171 = 0xaa;
    *(uint8_t*)0x140329170 = 0xf2;
    *(uint32_t*)0x140329170 = 0x363aaaf2;

    // 0x141737a3c: cmp r11, rcx
    *(bytes<0>*)<sym> = t545;

    // 0x141737a79: mov qword ptr [rcx + rsi], rdx
    *(uint64_t*)0x7fff001ff008 = v3897;

    // 0x141737a7d: and r11d, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x141737a80: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t547;
    *(uint8_t*)0x7fff001fede6 = t548;
    *(uint8_t*)0x7fff001fede5 = t549;
    *(uint8_t*)0x7fff001fede4 = t550;
    *(uint8_t*)0x7fff001fede3 = t551;
    *(uint8_t*)0x7fff001fede2 = t552;
    *(uint8_t*)0x7fff001fede1 = t553;
    *(uint64_t*)0x7fff001fede0 = v4311;

    // 0x141737b07: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3855;

    // 0x141737b11: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4491;

    // 0x141737b69: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8a77dc2afb9eecfb;

    // 0x141737bab: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4680;

    // 0x141737bd3: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4660;

    // 0x141737c99: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4964;

    // 0x141737ca1: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4977;

    // 0x141737cab: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4992;

    // 0x141737cf8: cmp r9, rcx
    *(bytes<0>*)<sym> = t554;

    // 0x141737d2e: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v5151;

    // 0x141737da7: and edi, 0xcd1d
    *(bytes<0>*)<sym> = t555;

    // 0x141737db7: cmp rdx, r8
    *(bytes<0>*)<sym> = t556;

    // 0x141737dba: mov r8d, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x141737dbd: adc r8d, 0
    *(bytes<0>*)<sym> = t558;

    // 0x141737dc4: cmp rdx, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x141737dc7: sbb r8d, edi
    *(bytes<0>*)<sym> = t560;

    // 0x141737dca: add r8d, 0xff80668e
    *(bytes<0>*)<sym> = t561;

    // 0x141737e38: and r10d, 0x7d7feb
    *(bytes<0>*)<sym> = t562;

    // 0x141737e3f: cmp r8, rax
    *(bytes<0>*)<sym> = t563;

    // 0x141737e42: adc r9d, 0
    *(bytes<0>*)<sym> = t564;

    // 0x141737e49: cmp r8, rsi
    *(bytes<0>*)<sym> = t565;

    // 0x141737e4c: sbb r9d, r10d
    *(bytes<0>*)<sym> = t566;

    // 0x141737e4f: add r9d, 0x7ebff5
    *(bytes<0>*)<sym> = t567;

    // 0x141737e74: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v5470;

    // 0x141737eac: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5663;

    // 0x141737f0b: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5769;

    // 0x141738030: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t568;
    *(uint8_t*)0x7fff001fee46 = t569;
    *(uint8_t*)0x7fff001fee45 = t570;
    *(uint8_t*)0x7fff001fee44 = t571;
    *(uint8_t*)0x7fff001fee43 = t572;
    *(uint8_t*)0x7fff001fee42 = t573;
    *(uint8_t*)0x7fff001fee41 = t574;
    *(uint64_t*)0x7fff001fee40 = v6096;

    // 0x141738034: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t575;
    *(uint8_t*)0x7fff001fee4e = t576;
    *(uint8_t*)0x7fff001fee4d = t577;
    *(uint8_t*)0x7fff001fee4c = t578;
    *(uint8_t*)0x7fff001fee4b = t579;
    *(uint8_t*)0x7fff001fee4a = t580;
    *(uint8_t*)0x7fff001fee49 = t581;
    *(uint64_t*)0x7fff001fee48 = v5665;

    // 0x141738039: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t582;
    *(uint8_t*)0x7fff001fee76 = t583;
    *(uint8_t*)0x7fff001fee75 = t584;
    *(uint8_t*)0x7fff001fee74 = t585;
    *(uint8_t*)0x7fff001fee73 = t586;
    *(uint8_t*)0x7fff001fee72 = t587;
    *(uint8_t*)0x7fff001fee71 = t588;
    *(uint64_t*)0x7fff001fee70 = v5696;

    // 0x14173803e: mov qword ptr [r12 + 0xa8], r11
    *(uint64_t*)0x7fff001feee8 = v5716;

    // 0x141738046: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t589;
    *(uint8_t*)0x7fff001fef2e = t590;
    *(uint8_t*)0x7fff001fef2d = t591;
    *(uint8_t*)0x7fff001fef2c = t592;
    *(uint8_t*)0x7fff001fef2b = t593;
    *(uint8_t*)0x7fff001fef2a = t594;
    *(uint8_t*)0x7fff001fef29 = t595;
    *(uint64_t*)0x7fff001fef28 = v5736;

    // 0x14173807a: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6199;

    // 0x1417380b1: mov r8d, edi
    *(bytes<0>*)<sym> = t596;

    // 0x1417380b4: and edi, 0xf1270d22
    *(bytes<0>*)<sym> = t597;

    // 0x1417380f8: cmp r9, r10
    *(bytes<0>*)<sym> = t598;

    // 0x141738102: cmp r10, rdi
    *(bytes<0>*)<sym> = t599;

    // 0x141738105: sbb r8d, 0
    *(bytes<0>*)<sym> = t600;

    // 0x141738150: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v6467;

    // 0x14173819f: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6558;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t608;
    *(uint8_t*)0x7fff001fee3e = t609;
    *(uint8_t*)0x7fff001fee3d = t610;
    *(uint8_t*)0x7fff001fee3c = t611;
    *(uint8_t*)0x7fff001fee3b = t612;
    *(uint8_t*)0x7fff001fee3a = t613;
    *(uint8_t*)0x7fff001fee39 = t614;
    *(uint64_t*)0x7fff001fee38 = v6703;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t615;
    *(uint8_t*)0x7fff001fee66 = t616;
    *(uint8_t*)0x7fff001fee65 = t617;
    *(uint8_t*)0x7fff001fee64 = t618;
    *(uint8_t*)0x7fff001fee63 = t619;
    *(uint8_t*)0x7fff001fee62 = t620;
    *(uint8_t*)0x7fff001fee61 = t621;
    *(uint64_t*)0x7fff001fee60 = v6709;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v6713;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t622;
    *(uint8_t*)0x7fff001fee86 = t623;
    *(uint8_t*)0x7fff001fee85 = t624;
    *(uint8_t*)0x7fff001fee84 = t625;
    *(uint8_t*)0x7fff001fee83 = t626;
    *(uint8_t*)0x7fff001fee82 = t627;
    *(uint8_t*)0x7fff001fee81 = t628;
    *(uint64_t*)0x7fff001fee80 = v6715;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t629;
    *(uint8_t*)0x7fff001feebe = t630;
    *(uint8_t*)0x7fff001feebd = t631;
    *(uint8_t*)0x7fff001feebc = t632;
    *(uint8_t*)0x7fff001feebb = t633;
    *(uint8_t*)0x7fff001feeba = t634;
    *(uint8_t*)0x7fff001feeb9 = t635;
    *(uint64_t*)0x7fff001feeb8 = v6723;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v6735;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v6989;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v7003;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v7037;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v7050;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t636;
    *(uint8_t*)0x7fff001fee1e = t637;
    *(uint8_t*)0x7fff001fee1d = t638;
    *(uint8_t*)0x7fff001fee1c = t639;
    *(uint8_t*)0x7fff001fee1b = t640;
    *(uint8_t*)0x7fff001fee1a = t641;
    *(uint8_t*)0x7fff001fee19 = t642;
    *(uint64_t*)0x7fff001fee18 = v6753;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v7112;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t643;
    *(uint8_t*)0x7fff001fef1e = t644;
    *(uint8_t*)0x7fff001fef1d = t645;
    *(uint8_t*)0x7fff001fef1c = t646;
    *(uint8_t*)0x7fff001fef1b = t647;
    *(uint8_t*)0x7fff001fef1a = t648;
    *(uint8_t*)0x7fff001fef19 = t649;
    *(uint64_t*)0x7fff001fef18 = v6733;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v7128;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t650;
    *(uint8_t*)0x7fff001fef2e = t651;
    *(uint8_t*)0x7fff001fef2d = t652;
    *(uint8_t*)0x7fff001fef2c = t653;
    *(uint8_t*)0x7fff001fef2b = t654;
    *(uint8_t*)0x7fff001fef2a = t655;
    *(uint8_t*)0x7fff001fef29 = t656;
    *(uint64_t*)0x7fff001fef28 = v6737;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t657;
    *(uint8_t*)0x7fff001fef36 = t658;
    *(uint8_t*)0x7fff001fef35 = t659;
    *(uint8_t*)0x7fff001fef34 = t660;
    *(uint8_t*)0x7fff001fef33 = t661;
    *(uint8_t*)0x7fff001fef32 = t662;
    *(uint8_t*)0x7fff001fef31 = t663;
    *(uint64_t*)0x7fff001fef30 = v6739;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v6741;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t664;
    *(uint8_t*)0x7fff001fef56 = t665;
    *(uint8_t*)0x7fff001fef55 = t666;
    *(uint8_t*)0x7fff001fef54 = t667;
    *(uint8_t*)0x7fff001fef53 = t668;
    *(uint8_t*)0x7fff001fef52 = t669;
    *(uint8_t*)0x7fff001fef51 = t670;
    *(uint64_t*)0x7fff001fef50 = v6745;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v6747;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t671;
    *(uint8_t*)0x7fff001fef86 = t672;
    *(uint8_t*)0x7fff001fef85 = t673;
    *(uint8_t*)0x7fff001fef84 = t674;
    *(uint8_t*)0x7fff001fef83 = t675;
    *(uint8_t*)0x7fff001fef82 = t676;
    *(uint8_t*)0x7fff001fef81 = t677;
    *(uint64_t*)0x7fff001fef80 = v7125;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t678;
    *(uint8_t*)0x7fff001fef8e = t679;
    *(uint8_t*)0x7fff001fef8d = t680;
    *(uint8_t*)0x7fff001fef8c = t681;
    *(uint8_t*)0x7fff001fef8b = t682;
    *(uint8_t*)0x7fff001fef8a = t683;
    *(uint8_t*)0x7fff001fef89 = t684;
    *(uint64_t*)0x7fff001fef88 = v6755;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t685;
    *(uint8_t*)0x7fff001fefa6 = t686;
    *(uint8_t*)0x7fff001fefa5 = t687;
    *(uint8_t*)0x7fff001fefa4 = t688;
    *(uint8_t*)0x7fff001fefa3 = t689;
    *(uint8_t*)0x7fff001fefa2 = t690;
    *(uint8_t*)0x7fff001fefa1 = t691;
    *(uint64_t*)0x7fff001fefa0 = v6759;

    // 0x141d847fb: mov qword ptr [r12 + 0x190], 0xfffffffffffffef8
    *(uint64_t*)0x7fff001fefc8 = 0xfffffffffffffef8;

    // 0x141d8480e: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v7428;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v7450;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t692;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = v6816;
    *(uint8_t*)0x7fff001fed3e = v6817;
    *(uint8_t*)0x7fff001fed3d = v6818;
    *(uint8_t*)0x7fff001fed3c = v6819;
    *(uint8_t*)0x7fff001fed3b = v6820;
    *(uint8_t*)0x7fff001fed3a = v6821;
    *(uint8_t*)0x7fff001fed39 = v6822;
    *(uint8_t*)0x7fff001fed38 = v6823;
    *(uint8_t*)0x7fff001fed37 = v6797;
    *(uint8_t*)0x7fff001fed36 = v6798;
    *(uint8_t*)0x7fff001fed35 = v6799;
    *(uint8_t*)0x7fff001fed34 = v6800;
    *(uint8_t*)0x7fff001fed33 = v6801;
    *(uint8_t*)0x7fff001fed32 = v6802;
    *(uint8_t*)0x7fff001fed31 = v6803;
    *(uint128_t*)0x7fff001fed30 = v7483;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t693;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v6846;
    *(uint8_t*)0x7fff001fed5e = v6847;
    *(uint8_t*)0x7fff001fed5d = v6848;
    *(uint8_t*)0x7fff001fed5c = v6849;
    *(uint8_t*)0x7fff001fed5b = v6850;
    *(uint8_t*)0x7fff001fed5a = v6851;
    *(uint8_t*)0x7fff001fed59 = v6852;
    *(uint8_t*)0x7fff001fed57 = v6827;
    *(uint8_t*)0x7fff001fed56 = v6828;
    *(uint8_t*)0x7fff001fed55 = v6829;
    *(uint8_t*)0x7fff001fed54 = v6830;
    *(uint8_t*)0x7fff001fed53 = v6831;
    *(uint8_t*)0x7fff001fed52 = v6832;
    *(uint8_t*)0x7fff001fed51 = v6833;
    *(uint128_t*)0x7fff001fed50 = v7560;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t694;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v6887;
    *(uint8_t*)0x7fff001fed7e = v6888;
    *(uint8_t*)0x7fff001fed7d = v6889;
    *(uint8_t*)0x7fff001fed7c = v6890;
    *(uint8_t*)0x7fff001fed7b = v6891;
    *(uint8_t*)0x7fff001fed7a = v6892;
    *(uint8_t*)0x7fff001fed79 = v6893;
    *(uint8_t*)0x7fff001fed78 = v6894;
    *(uint8_t*)0x7fff001fed77 = v6876;
    *(uint8_t*)0x7fff001fed76 = v6877;
    *(uint8_t*)0x7fff001fed75 = v6878;
    *(uint8_t*)0x7fff001fed74 = v6879;
    *(uint8_t*)0x7fff001fed73 = v6880;
    *(uint8_t*)0x7fff001fed72 = v6881;
    *(uint8_t*)0x7fff001fed71 = v6882;
    *(uint128_t*)0x7fff001fed70 = v7637;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t695;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v6993;
    *(uint8_t*)0x7fff001fedbe = v6994;
    *(uint8_t*)0x7fff001fedbd = v6995;
    *(uint8_t*)0x7fff001fedbc = v6996;
    *(uint8_t*)0x7fff001fedbb = v6997;
    *(uint8_t*)0x7fff001fedba = v6998;
    *(uint8_t*)0x7fff001fedb9 = v6999;
    *(uint8_t*)0x7fff001fedb7 = v6955;
    *(uint8_t*)0x7fff001fedb6 = v6956;
    *(uint8_t*)0x7fff001fedb5 = v6957;
    *(uint8_t*)0x7fff001fedb4 = v6958;
    *(uint8_t*)0x7fff001fedb3 = v6959;
    *(uint8_t*)0x7fff001fedb2 = v6960;
    *(uint8_t*)0x7fff001fedb1 = v6961;
    *(uint128_t*)0x7fff001fedb0 = v7790;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedd0 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fede0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t696;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v7183;
    *(uint8_t*)0x7fff001fee1e = v7184;
    *(uint8_t*)0x7fff001fee1d = v7185;
    *(uint8_t*)0x7fff001fee1c = v7186;
    *(uint8_t*)0x7fff001fee1b = v7187;
    *(uint8_t*)0x7fff001fee1a = v7188;
    *(uint8_t*)0x7fff001fee19 = v7189;
    *(uint8_t*)0x7fff001fee17 = v7172;
    *(uint8_t*)0x7fff001fee16 = v7173;
    *(uint8_t*)0x7fff001fee15 = v7174;
    *(uint8_t*)0x7fff001fee14 = v7175;
    *(uint8_t*)0x7fff001fee13 = v7176;
    *(uint8_t*)0x7fff001fee12 = v7177;
    *(uint8_t*)0x7fff001fee11 = v7178;
    *(uint128_t*)0x7fff001fee10 = v8019;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t697;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v7205;
    *(uint8_t*)0x7fff001fee2e = v7206;
    *(uint8_t*)0x7fff001fee2d = v7207;
    *(uint8_t*)0x7fff001fee2c = v7208;
    *(uint8_t*)0x7fff001fee2b = v7209;
    *(uint8_t*)0x7fff001fee2a = v7210;
    *(uint8_t*)0x7fff001fee29 = v7211;
    *(uint8_t*)0x7fff001fee27 = v7194;
    *(uint8_t*)0x7fff001fee26 = v7195;
    *(uint8_t*)0x7fff001fee25 = v7196;
    *(uint8_t*)0x7fff001fee24 = v7197;
    *(uint8_t*)0x7fff001fee23 = v7198;
    *(uint8_t*)0x7fff001fee22 = v7199;
    *(uint8_t*)0x7fff001fee21 = v7200;
    *(uint128_t*)0x7fff001fee20 = v8058;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t698;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v7246;
    *(uint8_t*)0x7fff001fee4e = v7247;
    *(uint8_t*)0x7fff001fee4d = v7248;
    *(uint8_t*)0x7fff001fee4c = v7249;
    *(uint8_t*)0x7fff001fee4b = v7250;
    *(uint8_t*)0x7fff001fee4a = v7251;
    *(uint8_t*)0x7fff001fee49 = v7252;
    *(uint8_t*)0x7fff001fee47 = v7227;
    *(uint8_t*)0x7fff001fee46 = v7228;
    *(uint8_t*)0x7fff001fee45 = v7229;
    *(uint8_t*)0x7fff001fee44 = v7230;
    *(uint8_t*)0x7fff001fee43 = v7231;
    *(uint8_t*)0x7fff001fee42 = v7232;
    *(uint8_t*)0x7fff001fee41 = v7233;
    *(uint128_t*)0x7fff001fee40 = v8135;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t699;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v7306;
    *(uint8_t*)0x7fff001fee7e = v7307;
    *(uint8_t*)0x7fff001fee7d = v7308;
    *(uint8_t*)0x7fff001fee7c = v7309;
    *(uint8_t*)0x7fff001fee7b = v7310;
    *(uint8_t*)0x7fff001fee7a = v7311;
    *(uint8_t*)0x7fff001fee79 = v7312;
    *(uint8_t*)0x7fff001fee77 = v7287;
    *(uint8_t*)0x7fff001fee76 = v7288;
    *(uint8_t*)0x7fff001fee75 = v7289;
    *(uint8_t*)0x7fff001fee74 = v7290;
    *(uint8_t*)0x7fff001fee73 = v7291;
    *(uint8_t*)0x7fff001fee72 = v7292;
    *(uint8_t*)0x7fff001fee71 = v7293;
    *(uint128_t*)0x7fff001fee70 = v8250;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t700;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v7336;
    *(uint8_t*)0x7fff001fee8e = v7337;
    *(uint8_t*)0x7fff001fee8d = v7338;
    *(uint8_t*)0x7fff001fee8c = v7339;
    *(uint8_t*)0x7fff001fee8b = v7340;
    *(uint8_t*)0x7fff001fee8a = v7341;
    *(uint8_t*)0x7fff001fee89 = v7342;
    *(uint8_t*)0x7fff001fee87 = v7317;
    *(uint8_t*)0x7fff001fee86 = v7318;
    *(uint8_t*)0x7fff001fee85 = v7319;
    *(uint8_t*)0x7fff001fee84 = v7320;
    *(uint8_t*)0x7fff001fee83 = v7321;
    *(uint8_t*)0x7fff001fee82 = v7322;
    *(uint8_t*)0x7fff001fee81 = v7323;
    *(uint128_t*)0x7fff001fee80 = v8289;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t701;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v7347;
    *(uint8_t*)0x7fff001fee9e = v7348;
    *(uint8_t*)0x7fff001fee9d = v7349;
    *(uint8_t*)0x7fff001fee9c = v7350;
    *(uint8_t*)0x7fff001fee9b = v7351;
    *(uint8_t*)0x7fff001fee9a = v7352;
    *(uint8_t*)0x7fff001fee99 = v7353;
    *(uint8_t*)0x7fff001fee97 = v7328;
    *(uint8_t*)0x7fff001fee96 = v7329;
    *(uint8_t*)0x7fff001fee95 = v7330;
    *(uint8_t*)0x7fff001fee94 = v7331;
    *(uint8_t*)0x7fff001fee93 = v7332;
    *(uint8_t*)0x7fff001fee92 = v7333;
    *(uint8_t*)0x7fff001fee91 = v7334;
    *(uint128_t*)0x7fff001fee90 = v8328;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416349ed: push rbp
    *(uint8_t*)0x7fff001fed27 = t664;
    *(uint8_t*)0x7fff001fed26 = t665;
    *(uint8_t*)0x7fff001fed25 = t666;
    *(uint8_t*)0x7fff001fed24 = t667;
    *(uint8_t*)0x7fff001fed23 = t668;
    *(uint8_t*)0x7fff001fed22 = t669;
    *(uint8_t*)0x7fff001fed21 = t670;
    *(uint64_t*)0x7fff001fed20 = v6745;

    // 0x1416349f1: push rax
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xfe;
    *(uint64_t*)0x7fff001fed18 = v7450;

    // 0x141634a30: mov qword ptr [rcx - 8], rdx
    *(uint8_t*)0x7fff001feff7 = t702;
    *(uint8_t*)0x7fff001feff6 = t703;
    *(uint8_t*)0x7fff001feff5 = t704;
    *(uint8_t*)0x7fff001feff4 = t705;
    *(uint8_t*)0x7fff001feff3 = t706;
    *(uint8_t*)0x7fff001feff2 = t707;
    *(uint8_t*)0x7fff001feff1 = t708;
    *(uint64_t*)0x7fff001feff0 = v8488;

    // 0x141634a34: mov qword ptr [rcx - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t709;
    *(uint8_t*)0x7fff001fefee = t710;
    *(uint8_t*)0x7fff001fefed = t711;
    *(uint8_t*)0x7fff001fefec = t712;
    *(uint8_t*)0x7fff001fefeb = t713;
    *(uint8_t*)0x7fff001fefea = t714;
    *(uint8_t*)0x7fff001fefe9 = t715;
    *(uint64_t*)0x7fff001fefe8 = v8490;

    // 0x141634a38: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t716;
    *(uint8_t*)0x7fff001fefe6 = t717;
    *(uint8_t*)0x7fff001fefe5 = t718;
    *(uint8_t*)0x7fff001fefe4 = t719;
    *(uint8_t*)0x7fff001fefe3 = t720;
    *(uint8_t*)0x7fff001fefe2 = t721;
    *(uint8_t*)0x7fff001fefe1 = t722;
    *(uint64_t*)0x7fff001fefe0 = v8502;

    // 0x141634a3c: mov qword ptr [rcx - 0x20], rdi
    *(uint8_t*)0x7fff001fefdf = t723;
    *(uint8_t*)0x7fff001fefde = t724;
    *(uint8_t*)0x7fff001fefdd = t725;
    *(uint8_t*)0x7fff001fefdc = t726;
    *(uint8_t*)0x7fff001fefdb = t727;
    *(uint8_t*)0x7fff001fefda = t728;
    *(uint8_t*)0x7fff001fefd9 = t729;
    *(uint64_t*)0x7fff001fefd8 = v8498;

    // 0x141634a40: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001fefd7 = t730;
    *(uint8_t*)0x7fff001fefd6 = t731;
    *(uint8_t*)0x7fff001fefd5 = t732;
    *(uint8_t*)0x7fff001fefd4 = t733;
    *(uint8_t*)0x7fff001fefd3 = t734;
    *(uint8_t*)0x7fff001fefd2 = t735;
    *(uint8_t*)0x7fff001fefd1 = t736;
    *(uint64_t*)0x7fff001fefd0 = v8500;

    // 0x141634a44: movups xmmword ptr [rcx - 0x38], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x141634a54: mov qword ptr [rax + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v8578;

    // 0x141634a7f: cmp r9b, 0x39
    *(bytes<0>*)<sym> = 0x0;

    // 0x141634a95: cmp r8, 2
    *(bytes<0>*)<sym> = 0xfffffffffffffef6;

    // 0x141634aa0: cmp r9b, 0x39
    *(bytes<0>*)<sym> = 0x0;

    // 0x141634aca: test r8b, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141634ad7: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3;
    *(uint64_t*)0x7fff001fed58 = v8702;

    // 0x141634adc: mov qword ptr [r12 + 0xa0], rcx
    *(uint64_t*)0x7fff001fedd0 = v8673;

    // 0x141634ae4: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001fee18 = v8664;

    // 0x141634aec: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fee7f = t737;
    *(uint8_t*)0x7fff001fee7e = t738;
    *(uint8_t*)0x7fff001fee7d = t739;
    *(uint8_t*)0x7fff001fee7c = t740;
    *(uint8_t*)0x7fff001fee7b = t741;
    *(uint8_t*)0x7fff001fee7a = t742;
    *(uint8_t*)0x7fff001fee79 = t743;
    *(uint64_t*)0x7fff001fee78 = v8631;

    // 0x141634af4: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001feec0 = v8604;

    // 0x141634afc: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001feec8 = v8681;

    // 0x1410f4bb6: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t744;
    *(uint8_t*)0x7fff001fedb6 = t745;
    *(uint8_t*)0x7fff001fedb5 = t746;
    *(uint8_t*)0x7fff001fedb4 = t747;
    *(uint8_t*)0x7fff001fedb3 = t748;
    *(uint8_t*)0x7fff001fedb2 = t749;
    *(uint8_t*)0x7fff001fedb1 = t750;
    *(uint64_t*)0x7fff001fedb0 = v8808;

    // 0x1410f4bbe: movups xmmword ptr [r12 + 0xd0], xmm0
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x1410f4bc7: mov qword ptr [r12 + 0x118], rsi
    *(uint8_t*)0x7fff001fee4f = t751;
    *(uint8_t*)0x7fff001fee4e = t752;
    *(uint8_t*)0x7fff001fee4d = t753;
    *(uint8_t*)0x7fff001fee4c = t754;
    *(uint8_t*)0x7fff001fee4b = t755;
    *(uint8_t*)0x7fff001fee4a = t756;
    *(uint8_t*)0x7fff001fee49 = t757;
    *(uint64_t*)0x7fff001fee48 = v8804;

    // 0x1410f4bcf: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fee7f = t758;
    *(uint8_t*)0x7fff001fee7e = t759;
    *(uint8_t*)0x7fff001fee7d = t760;
    *(uint8_t*)0x7fff001fee7c = t761;
    *(uint8_t*)0x7fff001fee7b = t762;
    *(uint8_t*)0x7fff001fee7a = t763;
    *(uint8_t*)0x7fff001fee79 = t764;
    *(uint64_t*)0x7fff001fee78 = v8802;

    // 0x1410f4bd7: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fee87 = t765;
    *(uint8_t*)0x7fff001fee86 = t766;
    *(uint8_t*)0x7fff001fee85 = t767;
    *(uint8_t*)0x7fff001fee84 = t768;
    *(uint8_t*)0x7fff001fee83 = t769;
    *(uint8_t*)0x7fff001fee82 = t770;
    *(uint8_t*)0x7fff001fee81 = t771;
    *(uint64_t*)0x7fff001fee80 = v8806;

    // 0x1410f4bdf: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001feec7 = t772;
    *(uint8_t*)0x7fff001feec6 = t773;
    *(uint8_t*)0x7fff001feec5 = t774;
    *(uint8_t*)0x7fff001feec4 = t775;
    *(uint8_t*)0x7fff001feec3 = t776;
    *(uint8_t*)0x7fff001feec2 = t777;
    *(uint8_t*)0x7fff001feec1 = t778;
    *(uint64_t*)0x7fff001feec0 = v8810;

    // 0x1410f4bfa: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001feed0 = v8897;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v8919;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t779;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v8887;
    *(uint8_t*)0x7fff001fefd6 = v8888;
    *(uint8_t*)0x7fff001fefd5 = v8889;
    *(uint8_t*)0x7fff001fefd4 = v8890;
    *(uint8_t*)0x7fff001fefd3 = v8891;
    *(uint8_t*)0x7fff001fefd2 = v8892;
    *(uint8_t*)0x7fff001fefd1 = v8893;
    *(uint8_t*)0x7fff001fefcf = v8876;
    *(uint8_t*)0x7fff001fefce = v8877;
    *(uint8_t*)0x7fff001fefcd = v8878;
    *(uint8_t*)0x7fff001fefcc = v8879;
    *(uint8_t*)0x7fff001fefcb = v8880;
    *(uint8_t*)0x7fff001fefca = v8881;
    *(uint8_t*)0x7fff001fefc9 = v8882;
    *(uint128_t*)0x7fff001fefc8 = v8945;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = v7347;
    *(uint8_t*)0x7fff001fefa6 = v7348;
    *(uint8_t*)0x7fff001fefa5 = v7349;
    *(uint8_t*)0x7fff001fefa4 = v7350;
    *(uint8_t*)0x7fff001fefa3 = v7351;
    *(uint8_t*)0x7fff001fefa2 = v7352;
    *(uint8_t*)0x7fff001fefa1 = v7353;
    *(uint8_t*)0x7fff001fef9f = v7328;
    *(uint8_t*)0x7fff001fef9e = v7329;
    *(uint8_t*)0x7fff001fef9d = v7330;
    *(uint8_t*)0x7fff001fef9c = v7331;
    *(uint8_t*)0x7fff001fef9b = v7332;
    *(uint8_t*)0x7fff001fef9a = v7333;
    *(uint8_t*)0x7fff001fef99 = v7334;
    *(uint128_t*)0x7fff001fef98 = v8328;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t780;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v8293;
    *(uint8_t*)0x7fff001fef96 = v8294;
    *(uint8_t*)0x7fff001fef95 = v8295;
    *(uint8_t*)0x7fff001fef94 = v8296;
    *(uint8_t*)0x7fff001fef93 = v8297;
    *(uint8_t*)0x7fff001fef92 = v8298;
    *(uint8_t*)0x7fff001fef91 = v8299;
    *(uint8_t*)0x7fff001fef8f = v8865;
    *(uint8_t*)0x7fff001fef8e = v8866;
    *(uint8_t*)0x7fff001fef8d = v8867;
    *(uint8_t*)0x7fff001fef8c = v8868;
    *(uint8_t*)0x7fff001fef8b = v8869;
    *(uint8_t*)0x7fff001fef8a = v8870;
    *(uint8_t*)0x7fff001fef89 = v8871;
    *(uint128_t*)0x7fff001fef88 = v9066;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t781;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v8854;
    *(uint8_t*)0x7fff001fef86 = v8855;
    *(uint8_t*)0x7fff001fef85 = v8856;
    *(uint8_t*)0x7fff001fef84 = v8857;
    *(uint8_t*)0x7fff001fef83 = v8858;
    *(uint8_t*)0x7fff001fef82 = v8859;
    *(uint8_t*)0x7fff001fef81 = v8860;
    *(uint8_t*)0x7fff001fef7f = v8262;
    *(uint8_t*)0x7fff001fef7e = v8263;
    *(uint8_t*)0x7fff001fef7d = v8264;
    *(uint8_t*)0x7fff001fef7c = v8265;
    *(uint8_t*)0x7fff001fef7b = v8266;
    *(uint8_t*)0x7fff001fef7a = v8267;
    *(uint8_t*)0x7fff001fef79 = v8268;
    *(uint128_t*)0x7fff001fef78 = v9097;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t782;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v8843;
    *(uint8_t*)0x7fff001fef56 = v8844;
    *(uint8_t*)0x7fff001fef55 = v8845;
    *(uint8_t*)0x7fff001fef54 = v8846;
    *(uint8_t*)0x7fff001fef53 = v8847;
    *(uint8_t*)0x7fff001fef52 = v8848;
    *(uint8_t*)0x7fff001fef51 = v8849;
    *(uint8_t*)0x7fff001fef4f = v8147;
    *(uint8_t*)0x7fff001fef4e = v8148;
    *(uint8_t*)0x7fff001fef4d = v8149;
    *(uint8_t*)0x7fff001fef4c = v8150;
    *(uint8_t*)0x7fff001fef4b = v8151;
    *(uint8_t*)0x7fff001fef4a = v8152;
    *(uint8_t*)0x7fff001fef49 = v8153;
    *(uint128_t*)0x7fff001fef48 = v9188;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = v7205;
    *(uint8_t*)0x7fff001fef36 = v7206;
    *(uint8_t*)0x7fff001fef35 = v7207;
    *(uint8_t*)0x7fff001fef34 = v7208;
    *(uint8_t*)0x7fff001fef33 = v7209;
    *(uint8_t*)0x7fff001fef32 = v7210;
    *(uint8_t*)0x7fff001fef31 = v7211;
    *(uint8_t*)0x7fff001fef2f = v7194;
    *(uint8_t*)0x7fff001fef2e = v7195;
    *(uint8_t*)0x7fff001fef2d = v7196;
    *(uint8_t*)0x7fff001fef2c = v7197;
    *(uint8_t*)0x7fff001fef2b = v7198;
    *(uint8_t*)0x7fff001fef2a = v7199;
    *(uint8_t*)0x7fff001fef29 = v7200;
    *(uint128_t*)0x7fff001fef28 = v8058;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t783;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v8727;
    *(uint8_t*)0x7fff001fef26 = v8728;
    *(uint8_t*)0x7fff001fef25 = v8729;
    *(uint8_t*)0x7fff001fef24 = v8730;
    *(uint8_t*)0x7fff001fef23 = v8731;
    *(uint8_t*)0x7fff001fef22 = v8732;
    *(uint8_t*)0x7fff001fef21 = v8733;
    *(uint8_t*)0x7fff001fef1f = v8031;
    *(uint8_t*)0x7fff001fef1e = v8032;
    *(uint8_t*)0x7fff001fef1d = v8033;
    *(uint8_t*)0x7fff001fef1c = v8034;
    *(uint8_t*)0x7fff001fef1b = v8035;
    *(uint8_t*)0x7fff001fef1a = v8036;
    *(uint8_t*)0x7fff001fef19 = v8037;
    *(uint128_t*)0x7fff001fef18 = v9279;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x140003dc30000000000000000;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t784;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v7794;
    *(uint8_t*)0x7fff001feec6 = v7795;
    *(uint8_t*)0x7fff001feec5 = v7796;
    *(uint8_t*)0x7fff001feec4 = v7797;
    *(uint8_t*)0x7fff001feec3 = v7798;
    *(uint8_t*)0x7fff001feec2 = v7799;
    *(uint8_t*)0x7fff001feec1 = v7800;
    *(uint8_t*)0x7fff001feebf = v8813;
    *(uint8_t*)0x7fff001feebe = v8814;
    *(uint8_t*)0x7fff001feebd = v8815;
    *(uint8_t*)0x7fff001feebc = v8816;
    *(uint8_t*)0x7fff001feebb = v8817;
    *(uint8_t*)0x7fff001feeba = v8818;
    *(uint8_t*)0x7fff001feeb9 = v8819;
    *(uint128_t*)0x7fff001feeb8 = v9460;
    *(uint128_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = v6887;
    *(uint8_t*)0x7fff001fee86 = v6888;
    *(uint8_t*)0x7fff001fee85 = v6889;
    *(uint8_t*)0x7fff001fee84 = v6890;
    *(uint8_t*)0x7fff001fee83 = v6891;
    *(uint8_t*)0x7fff001fee82 = v6892;
    *(uint8_t*)0x7fff001fee81 = v6893;
    *(uint8_t*)0x7fff001fee7f = v6876;
    *(uint8_t*)0x7fff001fee7e = v6877;
    *(uint8_t*)0x7fff001fee7d = v6878;
    *(uint8_t*)0x7fff001fee7c = v6879;
    *(uint8_t*)0x7fff001fee7b = v6880;
    *(uint8_t*)0x7fff001fee7a = v6881;
    *(uint8_t*)0x7fff001fee79 = v6882;
    *(uint128_t*)0x7fff001fee78 = v7637;
    *(uint128_t*)0x7fff001fee68 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x3f90000000000000000;
    *(uint128_t*)0x7fff001fee48 = 0x0;
    *(uint8_t*)0x7fff001fee47 = v6816;
    *(uint8_t*)0x7fff001fee46 = v6817;
    *(uint8_t*)0x7fff001fee45 = v6818;
    *(uint8_t*)0x7fff001fee44 = v6819;
    *(uint8_t*)0x7fff001fee43 = v6820;
    *(uint8_t*)0x7fff001fee42 = v6821;
    *(uint8_t*)0x7fff001fee41 = v6822;
    *(uint8_t*)0x7fff001fee3f = v6797;
    *(uint8_t*)0x7fff001fee3e = v6798;
    *(uint8_t*)0x7fff001fee3d = v6799;
    *(uint8_t*)0x7fff001fee3c = v6800;
    *(uint8_t*)0x7fff001fee3b = v6801;
    *(uint8_t*)0x7fff001fee3a = v6802;
    *(uint8_t*)0x7fff001fee39 = v6803;
    *(uint128_t*)0x7fff001fee38 = v7483;

    // 0x141b4b4ef: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee87 = t785;
    *(uint8_t*)0x7fff001fee86 = t786;
    *(uint8_t*)0x7fff001fee85 = t787;
    *(uint8_t*)0x7fff001fee84 = t788;
    *(uint8_t*)0x7fff001fee83 = t789;
    *(uint8_t*)0x7fff001fee82 = t790;
    *(uint8_t*)0x7fff001fee81 = t791;
    *(uint64_t*)0x7fff001fee80 = v9751;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t792;
    *(uint8_t*)0x7fff001fee4e = t793;
    *(uint8_t*)0x7fff001fee4d = t794;
    *(uint8_t*)0x7fff001fee4c = t795;
    *(uint8_t*)0x7fff001fee4b = t796;
    *(uint8_t*)0x7fff001fee4a = t797;
    *(uint8_t*)0x7fff001fee49 = t798;
    *(uint64_t*)0x7fff001fee48 = v9789;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint64_t*)0x7fff001fee70 = v9795;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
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
    *(uint64_t*)0x7fff001fee88 = v9799;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t799;
    *(uint8_t*)0x7fff001fee96 = t800;
    *(uint8_t*)0x7fff001fee95 = t801;
    *(uint8_t*)0x7fff001fee94 = t802;
    *(uint8_t*)0x7fff001fee93 = t803;
    *(uint8_t*)0x7fff001fee92 = t804;
    *(uint8_t*)0x7fff001fee91 = t805;
    *(uint64_t*)0x7fff001fee90 = v9801;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t806;
    *(uint8_t*)0x7fff001feece = t807;
    *(uint8_t*)0x7fff001feecd = t808;
    *(uint8_t*)0x7fff001feecc = t809;
    *(uint8_t*)0x7fff001feecb = t810;
    *(uint8_t*)0x7fff001feeca = t811;
    *(uint8_t*)0x7fff001feec9 = t812;
    *(uint64_t*)0x7fff001feec8 = v9809;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9821;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v10064;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v10078;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v10112;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v10125;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t813;
    *(uint8_t*)0x7fff001fee26 = t814;
    *(uint8_t*)0x7fff001fee25 = t815;
    *(uint8_t*)0x7fff001fee24 = t816;
    *(uint8_t*)0x7fff001fee23 = t817;
    *(uint8_t*)0x7fff001fee22 = t818;
    *(uint8_t*)0x7fff001fee21 = t819;
    *(uint64_t*)0x7fff001fee20 = v9839;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v10187;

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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t820;
    *(uint8_t*)0x7fff001fef2e = t821;
    *(uint8_t*)0x7fff001fef2d = t822;
    *(uint8_t*)0x7fff001fef2c = t823;
    *(uint8_t*)0x7fff001fef2b = t824;
    *(uint8_t*)0x7fff001fef2a = t825;
    *(uint8_t*)0x7fff001fef29 = t826;
    *(uint64_t*)0x7fff001fef28 = v9819;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v10203;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t827;
    *(uint8_t*)0x7fff001fef3e = t828;
    *(uint8_t*)0x7fff001fef3d = t829;
    *(uint8_t*)0x7fff001fef3c = t830;
    *(uint8_t*)0x7fff001fef3b = t831;
    *(uint8_t*)0x7fff001fef3a = t832;
    *(uint8_t*)0x7fff001fef39 = t833;
    *(uint64_t*)0x7fff001fef38 = v9823;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t834;
    *(uint8_t*)0x7fff001fef46 = t835;
    *(uint8_t*)0x7fff001fef45 = t836;
    *(uint8_t*)0x7fff001fef44 = t837;
    *(uint8_t*)0x7fff001fef43 = t838;
    *(uint8_t*)0x7fff001fef42 = t839;
    *(uint8_t*)0x7fff001fef41 = t840;
    *(uint64_t*)0x7fff001fef40 = v9825;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9827;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t841;
    *(uint8_t*)0x7fff001fef66 = t842;
    *(uint8_t*)0x7fff001fef65 = t843;
    *(uint8_t*)0x7fff001fef64 = t844;
    *(uint8_t*)0x7fff001fef63 = t845;
    *(uint8_t*)0x7fff001fef62 = t846;
    *(uint8_t*)0x7fff001fef61 = t847;
    *(uint64_t*)0x7fff001fef60 = v9831;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9833;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t848;
    *(uint8_t*)0x7fff001fef96 = t849;
    *(uint8_t*)0x7fff001fef95 = t850;
    *(uint8_t*)0x7fff001fef94 = t851;
    *(uint8_t*)0x7fff001fef93 = t852;
    *(uint8_t*)0x7fff001fef92 = t853;
    *(uint8_t*)0x7fff001fef91 = t854;
    *(uint64_t*)0x7fff001fef90 = v10200;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t855;
    *(uint8_t*)0x7fff001fef9e = t856;
    *(uint8_t*)0x7fff001fef9d = t857;
    *(uint8_t*)0x7fff001fef9c = t858;
    *(uint8_t*)0x7fff001fef9b = t859;
    *(uint8_t*)0x7fff001fef9a = t860;
    *(uint8_t*)0x7fff001fef99 = t861;
    *(uint64_t*)0x7fff001fef98 = v9841;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t862;
    *(uint8_t*)0x7fff001fefb6 = t863;
    *(uint8_t*)0x7fff001fefb5 = t864;
    *(uint8_t*)0x7fff001fefb4 = t865;
    *(uint8_t*)0x7fff001fefb3 = t866;
    *(uint8_t*)0x7fff001fefb2 = t867;
    *(uint8_t*)0x7fff001fefb1 = t868;
    *(uint64_t*)0x7fff001fefb0 = v9845;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140419bd4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v10474;

    // 0x140181d76: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v10507;

    // 0x140181d87: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10528;

    // 0x14173759b: push rbp
    *(uint8_t*)0x7fff001fee37 = t841;
    *(uint8_t*)0x7fff001fee36 = t842;
    *(uint8_t*)0x7fff001fee35 = t843;
    *(uint8_t*)0x7fff001fee34 = t844;
    *(uint8_t*)0x7fff001fee33 = t845;
    *(uint8_t*)0x7fff001fee32 = t846;
    *(uint8_t*)0x7fff001fee31 = t847;
    *(uint64_t*)0x7fff001fee30 = v9831;

    // 0x1417375b6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x20;
    *(uint64_t*)0x7fff001fee00 = v10591;

    // 0x1417375e4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10630;

    // 0x14173760c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7b26f4cce2bad4e0;

    // 0x141737615: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v10684;

    // 0x141737625: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xc003c3f86ae44ba8;

    // 0x14173762b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10716;

    // 0x141737639: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xc003c3f86ae44ba7;

    // 0x141737657: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v10741;

    // 0x141737668: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v10589;

    // 0x14173768d: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x56;
    *(uint8_t*)0x7fff001fedd6 = 0xfb;
    *(uint8_t*)0x7fff001fedd5 = 0xe9;
    *(uint8_t*)0x7fff001fedd4 = 0xa5;
    *(uint8_t*)0x7fff001fedd3 = 0x6c;
    *(uint8_t*)0x7fff001fedd2 = 0xaa;
    *(uint8_t*)0x7fff001fedd1 = 0x1c;
    *(uint64_t*)0x7fff001fedd0 = v10856;

    // 0x141737696: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t869;
    *(uint8_t*)0x7fff001fee0e = t870;
    *(uint8_t*)0x7fff001fee0d = t871;
    *(uint8_t*)0x7fff001fee0c = t872;
    *(uint8_t*)0x7fff001fee0b = t873;
    *(uint8_t*)0x7fff001fee0a = t874;
    *(uint8_t*)0x7fff001fee09 = t875;
    *(uint64_t*)0x7fff001fee08 = v10869;

    // 0x14173769f: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3;
    *(uint64_t*)0x7fff001feda0 = v10882;

    // 0x1417376ae: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t876;
    *(uint8_t*)0x7fff001fedee = t877;
    *(uint8_t*)0x7fff001feded = t878;
    *(uint8_t*)0x7fff001fedec = t879;
    *(uint8_t*)0x7fff001fedeb = t880;
    *(uint8_t*)0x7fff001fedea = t881;
    *(uint8_t*)0x7fff001fede9 = t882;
    *(uint64_t*)0x7fff001fede8 = v10895;

    // 0x1417376ba: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t883;
    *(uint8_t*)0x7fff001fed9e = t884;
    *(uint8_t*)0x7fff001fed9d = t885;
    *(uint8_t*)0x7fff001fed9c = t886;
    *(uint8_t*)0x7fff001fed9b = t887;
    *(uint8_t*)0x7fff001fed9a = t888;
    *(uint8_t*)0x7fff001fed99 = t889;
    *(uint64_t*)0x7fff001fed98 = v10908;

    // 0x1417376c9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t890;
    *(uint8_t*)0x7fff001fed8e = t891;
    *(uint8_t*)0x7fff001fed8d = t892;
    *(uint8_t*)0x7fff001fed8c = t893;
    *(uint8_t*)0x7fff001fed8b = t894;
    *(uint8_t*)0x7fff001fed8a = t895;
    *(uint8_t*)0x7fff001fed89 = t896;
    *(uint64_t*)0x7fff001fed88 = v10921;

    // 0x1417376da: mov r8d, dword ptr [r8 + rsi]
    *(bytes<0>*)<sym> = t897;

    // 0x1417376f5: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v10665;

    // 0x141737714: and r11d, edi
    *(bytes<0>*)<sym> = t898;

    // 0x14173771a: and r9d, 0xe75
    *(bytes<0>*)<sym> = t899;

    // 0x141737721: add r9d, r9d
    *(bytes<0>*)<sym> = t900;

    // 0x141737724: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v10470;

    // 0x14173772b: lea r12d, [r8 + 0x4e75]
    *(bytes<0>*)<sym> = t901;

    // 0x141737732: and r12d, edi
    *(bytes<0>*)<sym> = t902;

    // 0x141737735: neg r9d
    *(bytes<0>*)<sym> = t903;

    // 0x141737738: lea ebx, [r8 + r9]
    *(bytes<0>*)<sym> = t904;

    // 0x14173773c: add ebx, 0x4e75
    *(bytes<0>*)<sym> = t905;

    // 0x141737742: and ebx, edi
    *(bytes<0>*)<sym> = t906;

    // 0x141737747: shr r9d, 0xf
    *(bytes<0>*)<sym> = t907;

    // 0x14173774e: and r10d, edi
    *(bytes<0>*)<sym> = t908;

    // 0x141737754: shr r15d, 0xe
    *(bytes<0>*)<sym> = t909;

    // 0x141737758: and r15d, 0x5c5f
    *(bytes<0>*)<sym> = t910;

    // 0x141737762: cmp bx, r12w
    *(bytes<0>*)<sym> = t911;

    // 0x14173776a: cmp r12w, r11w
    *(bytes<0>*)<sym> = t912;

    // 0x141737773: add r9d, 0x6e2f
    *(bytes<0>*)<sym> = t913;

    // 0x14173777d: sub r11d, r15d
    *(bytes<0>*)<sym> = t914;

    // 0x141737780: sub r11d, r14d
    *(bytes<0>*)<sym> = t915;

    // 0x141737786: and r12d, edi
    *(bytes<0>*)<sym> = t916;

    // 0x141737789: shl r11d, 0xf
    *(bytes<0>*)<sym> = t917;

    // 0x14173778d: or ebx, r11d
    *(bytes<0>*)<sym> = t918;

    // 0x141737793: shr r13d, 0x1e
    *(bytes<0>*)<sym> = t919;

    // 0x141737797: and r9d, edi
    *(bytes<0>*)<sym> = t920;

    // 0x14173779a: cmp r12w, r9w
    *(bytes<0>*)<sym> = t921;

    // 0x1417377a2: add r15d, r14d
    *(bytes<0>*)<sym> = t922;

    // 0x1417377a5: neg r15d
    *(bytes<0>*)<sym> = t923;

    // 0x1417377a8: test r15d, 0x7fff
    *(bytes<0>*)<sym> = t924;

    // 0x1417377b9: cmp r9w, r10w
    *(bytes<0>*)<sym> = t925;

    // 0x1417377c9: movzx r8d, r13b
    *(bytes<0>*)<sym> = t926;
    *(bytes<0>*)<sym> = t927;

    // 0x1417377cd: shl r8d, 0x1e
    *(bytes<0>*)<sym> = t928;

    // 0x1417377d1: and r11d, 0x3ff00000
    *(bytes<0>*)<sym> = t929;

    // 0x1417377d8: or r11d, r8d
    *(bytes<0>*)<sym> = t930;

    // 0x1417377db: and ebx, 0xfffff
    *(bytes<0>*)<sym> = t931;

    // 0x1417377e1: shr r11d, 0x14
    *(bytes<0>*)<sym> = t932;

    // 0x1417377e5: imul r8d, r11d, 0x43b00000
    *(bytes<0>*)<sym> = t933;

    // 0x1417377ec: imul r9d, ebx, 0x4d52f43b
    *(bytes<0>*)<sym> = t934;

    // 0x1417377f3: lea ebx, [r9 + r8]
    *(bytes<0>*)<sym> = t935;

    // 0x1417377f7: add r8d, r9d
    *(bytes<0>*)<sym> = t936;

    // 0x1417377fa: add r8d, 0x11fb
    *(bytes<0>*)<sym> = t937;

    // 0x141737804: and r9d, edi
    *(bytes<0>*)<sym> = t938;

    // 0x141737807: and r8d, edi
    *(bytes<0>*)<sym> = t939;

    // 0x14173780d: shr r11d, 0xf
    *(bytes<0>*)<sym> = t940;

    // 0x141737814: and r10d, edi
    *(bytes<0>*)<sym> = t941;

    // 0x141737817: cmp r8w, r9w
    *(bytes<0>*)<sym> = t942;

    // 0x141737820: add r11d, 0xf9
    *(bytes<0>*)<sym> = t943;

    // 0x141737827: and edi, r11d
    *(bytes<0>*)<sym> = t944;

    // 0x14173782a: shl r11d, 0xf
    *(bytes<0>*)<sym> = t945;

    // 0x14173782e: or r11d, r8d
    *(bytes<0>*)<sym> = t946;

    // 0x141737831: shr ebx, 0x1e
    *(bytes<0>*)<sym> = t947;

    // 0x141737834: cmp di, r10w
    *(bytes<0>*)<sym> = t948;

    // 0x14173783b: movzx edi, bl
    *(bytes<0>*)<sym> = t949;
    *(bytes<0>*)<sym> = t950;

    // 0x14173783e: shl edi, 0x1e
    *(bytes<0>*)<sym> = t951;

    // 0x141737841: and r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t952;

    // 0x141737848: or r11d, edi
    *(bytes<0>*)<sym> = t953;

    // 0x14173784b: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t954;
    *(uint8_t*)0x7fff001fedfe = t955;
    *(uint8_t*)0x7fff001fedfd = t956;
    *(uint8_t*)0x7fff001fedfc = t957;
    *(uint8_t*)0x7fff001fedfb = t958;
    *(uint8_t*)0x7fff001fedfa = t959;
    *(uint8_t*)0x7fff001fedf9 = t960;
    *(uint64_t*)0x7fff001fedf8 = v11527;

    // 0x141737859: mov dword ptr [rdi + rsi], r11d
    *(uint8_t*)0x7fff001fed7b = t958;
    *(uint8_t*)0x7fff001fed7a = t959;
    *(uint8_t*)0x7fff001fed79 = t960;
    *(uint8_t*)0x7fff001fed78 = t961;
    *(uint32_t*)0x7fff001fed78 = v11526;

    // 0x141737a3c: cmp r11, rcx
    *(bytes<0>*)<sym> = t962;

    // 0x141737a79: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v11744;

    // 0x141737a7d: and r11d, ebx
    *(bytes<0>*)<sym> = t963;

    // 0x141737a80: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t964;
    *(uint8_t*)0x7fff001fede6 = t965;
    *(uint8_t*)0x7fff001fede5 = t966;
    *(uint8_t*)0x7fff001fede4 = t967;
    *(uint8_t*)0x7fff001fede3 = t968;
    *(uint8_t*)0x7fff001fede2 = t969;
    *(uint8_t*)0x7fff001fede1 = t970;
    *(uint64_t*)0x7fff001fede0 = v12158;

    // 0x141737b07: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x33;
    *(uint8_t*)0x7fff001fedf6 = 0x97;
    *(uint8_t*)0x7fff001fedf5 = 0xc9;
    *(uint8_t*)0x7fff001fedf4 = 0x96;
    *(uint8_t*)0x7fff001fedf3 = 0x3d;
    *(uint8_t*)0x7fff001fedf2 = 0x14;
    *(uint8_t*)0x7fff001fedf1 = 0x84;
    *(uint64_t*)0x7fff001fedf0 = v11702;

    // 0x141737b11: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12338;

    // 0x141737b69: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8b1d148d596d0ad8;

    // 0x141737bab: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x47;
    *(uint8_t*)0x7fff001fedae = 0xfc;
    *(uint8_t*)0x7fff001fedad = 0x30;
    *(uint8_t*)0x7fff001fedac = 0x6d;
    *(uint8_t*)0x7fff001fedab = 0xd8;
    *(uint8_t*)0x7fff001fedaa = 0xf6;
    *(uint8_t*)0x7fff001feda9 = 0x6a;
    *(uint64_t*)0x7fff001feda8 = v12527;

    // 0x141737bd3: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12507;

    // 0x141737c99: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12811;

    // 0x141737ca1: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12824;

    // 0x141737cab: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12839;

    // 0x141737cf8: cmp r9, rcx
    *(bytes<0>*)<sym> = t971;

    // 0x141737d2e: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12998;

    // 0x141737da7: and edi, 0xcd1d
    *(bytes<0>*)<sym> = t972;

    // 0x141737db7: cmp rdx, r8
    *(bytes<0>*)<sym> = t973;

    // 0x141737dba: mov r8d, r10d
    *(bytes<0>*)<sym> = t974;

    // 0x141737dbd: adc r8d, 0
    *(bytes<0>*)<sym> = t975;

    // 0x141737dc4: cmp rdx, rcx
    *(bytes<0>*)<sym> = t976;

    // 0x141737dc7: sbb r8d, edi
    *(bytes<0>*)<sym> = t977;

    // 0x141737dca: add r8d, 0xff80668e
    *(bytes<0>*)<sym> = t978;

    // 0x141737e38: and r10d, 0x7d7feb
    *(bytes<0>*)<sym> = t979;

    // 0x141737e3f: cmp r8, rax
    *(bytes<0>*)<sym> = t980;

    // 0x141737e42: adc r9d, 0
    *(bytes<0>*)<sym> = t981;

    // 0x141737e49: cmp r8, rsi
    *(bytes<0>*)<sym> = t982;

    // 0x141737e4c: sbb r9d, r10d
    *(bytes<0>*)<sym> = t983;

    // 0x141737e4f: add r9d, 0x7ebff5
    *(bytes<0>*)<sym> = t984;

    // 0x141737e74: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13317;

    // 0x141737eac: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13510;

    // 0x141737f0b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x20;
    *(uint64_t*)0x7fff001fedf8 = v13616;

    // 0x141738030: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t985;
    *(uint8_t*)0x7fff001fee46 = t986;
    *(uint8_t*)0x7fff001fee45 = t987;
    *(uint8_t*)0x7fff001fee44 = t988;
    *(uint8_t*)0x7fff001fee43 = t989;
    *(uint8_t*)0x7fff001fee42 = t990;
    *(uint8_t*)0x7fff001fee41 = t991;
    *(uint64_t*)0x7fff001fee40 = v13943;

    // 0x141738034: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t992;
    *(uint8_t*)0x7fff001fee4e = t993;
    *(uint8_t*)0x7fff001fee4d = t994;
    *(uint8_t*)0x7fff001fee4c = t995;
    *(uint8_t*)0x7fff001fee4b = t996;
    *(uint8_t*)0x7fff001fee4a = t997;
    *(uint8_t*)0x7fff001fee49 = t998;
    *(uint64_t*)0x7fff001fee48 = v13512;

    // 0x141738039: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x3;
    *(uint64_t*)0x7fff001fee70 = v13543;

    // 0x14173803e: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v13563;

    // 0x141738046: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t999;
    *(uint8_t*)0x7fff001fef2e = t1000;
    *(uint8_t*)0x7fff001fef2d = t1001;
    *(uint8_t*)0x7fff001fef2c = t1002;
    *(uint8_t*)0x7fff001fef2b = t1003;
    *(uint8_t*)0x7fff001fef2a = t1004;
    *(uint8_t*)0x7fff001fef29 = t1005;
    *(uint64_t*)0x7fff001fef28 = v13583;

    // 0x14173807a: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x20;
    *(uint64_t*)0x7fff001fef30 = v14046;

    // 0x1417380b1: mov r8d, edi
    *(bytes<0>*)<sym> = t1006;

    // 0x1417380b4: and edi, 0xf1270d22
    *(bytes<0>*)<sym> = t1007;

    // 0x1417380f8: cmp r9, r10
    *(bytes<0>*)<sym> = t1008;

    // 0x141738102: cmp r10, rdi
    *(bytes<0>*)<sym> = t1009;

    // 0x141738105: sbb r8d, 0
    *(bytes<0>*)<sym> = t1010;

    // 0x141738150: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1011;
    *(uint8_t*)0x7fff001fefb6 = t1012;
    *(uint8_t*)0x7fff001fefb5 = t1013;
    *(uint8_t*)0x7fff001fefb4 = t1014;
    *(uint8_t*)0x7fff001fefb3 = t1015;
    *(uint8_t*)0x7fff001fefb2 = t1016;
    *(uint8_t*)0x7fff001fefb1 = t1017;
    *(uint64_t*)0x7fff001fefb0 = v14314;

    // 0x14173819f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x1a;
    *(uint8_t*)0x7fff001fefde = 0x31;
    *(uint8_t*)0x7fff001fefdd = 0xd;
    *(uint8_t*)0x7fff001fefdc = 0xd0;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0xc5;
    *(uint8_t*)0x7fff001fefd9 = 0xea;
    *(uint64_t*)0x7fff001fefd8 = v14405;

    // 0x14044ded7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xde;
    *(uint64_t*)0x7fff001fee38 = 0x14044dedc;

    // 0x14044dee4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x14044dee8;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t1018;
    *(uint8_t*)0x7fff001feff6 = t1019;
    *(uint8_t*)0x7fff001feff5 = t1020;
    *(uint8_t*)0x7fff001feff4 = t1021;
    *(uint8_t*)0x7fff001feff3 = t1022;
    *(uint8_t*)0x7fff001feff2 = t1023;
    *(uint8_t*)0x7fff001feff1 = t1024;
    *(uint64_t*)0x7fff001feff0 = v14570;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t1025;
    *(uint8_t*)0x7fff001fefee = t1026;
    *(uint8_t*)0x7fff001fefed = t1027;
    *(uint8_t*)0x7fff001fefec = t1028;
    *(uint8_t*)0x7fff001fefeb = t1029;
    *(uint8_t*)0x7fff001fefea = t1030;
    *(uint8_t*)0x7fff001fefe9 = t1031;
    *(uint64_t*)0x7fff001fefe8 = v14602;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t1032;
    *(uint8_t*)0x7fff001fefe6 = t1033;
    *(uint8_t*)0x7fff001fefe5 = t1034;
    *(uint8_t*)0x7fff001fefe4 = t1035;
    *(uint8_t*)0x7fff001fefe3 = t1036;
    *(uint8_t*)0x7fff001fefe2 = t1037;
    *(uint8_t*)0x7fff001fefe1 = t1038;
    *(uint64_t*)0x7fff001fefe0 = v14600;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x997ba0c16493563a: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1039;
    *(uint8_t*)0xf5f4a397417984f8 = t1039;

    // 0x997ba0c16493563c: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1040;
    *(uint8_t*)0xf5f4a397417984f8 = t1040;

    // 0x997ba0c16493563e: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1041;
    *(uint8_t*)0xf5f4a397417984f8 = t1041;

    // 0x997ba0c164935640: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1042;
    *(uint8_t*)0xf5f4a397417984f8 = t1042;

    // 0x997ba0c164935642: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1043;
    *(uint8_t*)0xf5f4a397417984f8 = t1043;

    // 0x997ba0c164935644: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1044;
    *(uint8_t*)0xf5f4a397417984f8 = t1044;

    // 0x997ba0c164935646: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1045;
    *(uint8_t*)0xf5f4a397417984f8 = t1045;

    // 0x997ba0c164935648: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1046;
    *(uint8_t*)0xf5f4a397417984f8 = t1046;

    // 0x997ba0c16493564a: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1047;
    *(uint8_t*)0xf5f4a397417984f8 = t1047;

    // 0x997ba0c16493564c: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1048;
    *(uint8_t*)0xf5f4a397417984f8 = t1048;

    // 0x997ba0c16493564e: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1049;
    *(uint8_t*)0xf5f4a397417984f8 = t1049;

    // 0x997ba0c164935650: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1050;
    *(uint8_t*)0xf5f4a397417984f8 = t1050;

    // 0x997ba0c164935652: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1051;
    *(uint8_t*)0xf5f4a397417984f8 = t1051;

    // 0x997ba0c164935654: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1052;
    *(uint8_t*)0xf5f4a397417984f8 = t1052;

    // 0x997ba0c164935656: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1053;
    *(uint8_t*)0xf5f4a397417984f8 = t1053;

    // 0x997ba0c164935658: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1054;
    *(uint8_t*)0xf5f4a397417984f8 = t1054;

    // 0x997ba0c16493565a: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1055;
    *(uint8_t*)0xf5f4a397417984f8 = t1055;

    // 0x997ba0c16493565c: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1056;
    *(uint8_t*)0xf5f4a397417984f8 = t1056;

    // 0x997ba0c16493565e: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1057;
    *(uint8_t*)0xf5f4a397417984f8 = t1057;

    // 0x997ba0c164935660: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1058;
    *(uint8_t*)0xf5f4a397417984f8 = t1058;

    // 0x997ba0c164935662: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1059;
    *(uint8_t*)0xf5f4a397417984f8 = t1059;

    // 0x997ba0c164935664: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1060;
    *(uint8_t*)0xf5f4a397417984f8 = t1060;

    // 0x997ba0c164935666: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1061;
    *(uint8_t*)0xf5f4a397417984f8 = t1061;

    // 0x997ba0c164935668: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1062;
    *(uint8_t*)0xf5f4a397417984f8 = t1062;

    // 0x997ba0c16493566a: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1063;
    *(uint8_t*)0xf5f4a397417984f8 = t1063;

    // 0x997ba0c16493566c: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1064;
    *(uint8_t*)0xf5f4a397417984f8 = t1064;

    // 0x997ba0c16493566e: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1065;
    *(uint8_t*)0xf5f4a397417984f8 = t1065;

    // 0x997ba0c164935670: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1066;
    *(uint8_t*)0xf5f4a397417984f8 = t1066;

    // 0x997ba0c164935672: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1067;
    *(uint8_t*)0xf5f4a397417984f8 = t1067;

    // 0x997ba0c164935674: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1068;
    *(uint8_t*)0xf5f4a397417984f8 = t1068;

    // 0x997ba0c164935676: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1069;
    *(uint8_t*)0xf5f4a397417984f8 = t1069;

    // 0x997ba0c164935678: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1070;
    *(uint8_t*)0xf5f4a397417984f8 = t1070;

    // 0x997ba0c16493567a: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1071;
    *(uint8_t*)0xf5f4a397417984f8 = t1071;

    // 0x997ba0c16493567c: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1072;
    *(uint8_t*)0xf5f4a397417984f8 = t1072;

    // 0x997ba0c16493567e: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1073;
    *(uint8_t*)0xf5f4a397417984f8 = t1073;

    // 0x997ba0c164935680: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1074;
    *(uint8_t*)0xf5f4a397417984f8 = t1074;

    // 0x997ba0c164935682: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1075;
    *(uint8_t*)0xf5f4a397417984f8 = t1075;

    // 0x997ba0c164935684: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1076;
    *(uint8_t*)0xf5f4a397417984f8 = t1076;

    // 0x997ba0c164935686: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1077;
    *(uint8_t*)0xf5f4a397417984f8 = t1077;

    // 0x997ba0c164935688: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1078;
    *(uint8_t*)0xf5f4a397417984f8 = t1078;

    // 0x997ba0c16493568a: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t1079;
    *(uint8_t*)0xf5f4a397417984f8 = t1079;
```

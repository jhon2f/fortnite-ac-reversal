# Devirtualized pseudocode — chain driver_1403f2c28

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f2c28` |
| seed | `0x9b9cacb6c57f60e1` |
| insns_emulated | `4000` |
| expected_insns | `1849` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac14642704880b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1777 |
| raw mem_writes | 5940 |
| stmts after lifting | 3731 |
| constant-only writes before fold | 1841 |
| constant-only writes after fold  | 1841 |
| byte-stores coalesced | 194 |
| stmts killed by DCE | 1322 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.04 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac14642704880d
```

## CSE common sub-expressions

```
    t1 = (v3461 - v3422)
    t2 = (v3471 - v3052)
    t3 = (v3506 + v3463)
    t4 = (v4549 ^ v4547)
    t5 = (v4551 * v4547)
    t6 = (v4562 >> 0x3c)
    t7 = (v4571 >> 0x20)
    t8 = (v4573 >> (zext<64>(extract<7:0>(v4564)) & 0x3f))
    t9 = (v4580 ^ v4558)
   t10 = (v4595 * v4547)
   t11 = (v4608 ^ v4606)
   t12 = (v4610 * v4606)
   t13 = (v4621 >> 0x3c)
   t14 = (v4630 >> 0x20)
   t15 = (v4632 >> (zext<64>(extract<7:0>(v4623)) & 0x3f))
   t16 = (v4639 ^ v4617)
   t17 = (v4646 * v4606)
   t18 = (v4653 ^ v4602)
   t19 = (v4664 ^ v4657)
   t20 = (v4675 ^ v4673)
   t21 = (v4677 * v4673)
   t22 = (v4688 >> 0x3c)
   t23 = (v4697 >> 0x20)
   t24 = (v4699 >> (zext<64>(extract<7:0>(v4690)) & 0x3f))
   t25 = (v4706 ^ v4684)
   t26 = (v4713 * v4673)
   t27 = (v4720 ^ v4602)
   t28 = (v4733 ^ v4731)
   t29 = (v4735 * v4731)
   t30 = (v4746 >> 0x3c)
   t31 = (v4755 >> 0x20)
   t32 = (v4757 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
   t33 = (v4771 ^ v4724)
   t34 = (v4773 | v4666)
   t35 = (v4764 ^ v4742)
   t36 = (v4787 * v4731)
   t37 = (v4794 ^ v4602)
   t38 = (v4805 ^ v4798)
   t39 = (v4807 | v4780)
   t40 = concat(0x0, ((v4853 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4859)
   t42 = (v3020 ^ v4878)
   t43 = (v4880 * v4878)
   t44 = (v4891 >> 0x3c)
   t45 = (v4900 >> 0x20)
   t46 = (v4902 >> (zext<64>(extract<7:0>(v4893)) & 0x3f))
   t47 = (v4909 ^ v4887)
   t48 = (v4916 * v4878)
   t49 = (v4923 ^ v4602)
   t50 = (v4927 - v4587)
   t51 = (v4934 - v4844)
   t52 = (v4992 + v4942)
   t53 = (v4994 * v4860)
   t54 = (v4844 + v5173)
   t55 = (v5190 + v4587)
   t56 = (v5205 - v5203)
   t57 = (v5431 - v5173)
   t58 = (v5455 + v5447)
   t59 = (v5483 + v5190)
   t60 = (v5546 - v5530)
   t61 = (v5589 + v5581)
   t62 = -(v5573)
   t63 = (v5620 + v5612)
   t64 = (v5622 + 0x3b6e8)
   t65 = (v5661 * v5663)
   t66 = (v5665 + v5669)
   t67 = (v5723 | v5705)
   t68 = (v5669 - v5699)
   t69 = (v5663 + v5739)
   t70 = (v5758 * v5732)
   t71 = (v5783 - v5785)
   t72 = (v5795 + v5785)
   t73 = (v5812 | v5814)
   t74 = (v5810 + v5814)
   t75 = (v5823 - v5816)
   t76 = zext<?>(v5837)
   t77 = (v5838 + v5827)
   t78 = zext<?>(v5853)
   t79 = (v5851 - v5854)
   t80 = (v5880 >> 0x22)
   t81 = zext<?>(v5889)
   t82 = (v5925 & v5923)
   t83 = (v5825 & v5923)
   t84 = (v5835 & v5923)
   t85 = (v5861 & v5923)
   t86 = (v5814 >> 0x22)
   t87 = concat(0x0, (((~(v5971) & ~(v5975)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5979)
   t89 = zext<?>(v5990)
   t90 = concat(0x0, (((~(v6007) & ~(v6011)) == 1) ? 0x1 : 0x0))
   t91 = (v5863 & v5923)
   t92 = zext<?>(v6030)
   t93 = zext<?>(v6039)
   t94 = zext<?>(v6056)
   t95 = zext<?>(v6065)
   t96 = (v6015 + v5739)
   t97 = (v6066 << 0x22)
   t98 = (v6074 - v6089)
   t99 = (v6091 + v6082)
  t100 = (v5671 - v5699)
  t101 = (v6128 - v6089)
  t102 = (v5699 + v6109)
  t103 = (v6144 + v6089)
  t104 = (v6233 | v6240)
  t105 = (v6242 * v6221)
  t106 = (v6255 - v6253)
  t107 = (v6209 + v6257)
  t108 = (v5838 - v6253)
  t109 = (v6320 - v6312)
  t110 = (v6377 - v6370)
  t111 = (v6387 + v6379)
  t112 = (v6503 + v6497)
  t113 = (v6612 | v6614)
  t114 = (v6836 * v6832)
  t115 = (v6838 + v6588)
  t116 = (v6856 * v6834)
  t117 = (v6862 - v6852)
  t118 = (v6864 + v6834)
  t119 = (v6858 + v6588)
  t120 = (v6880 - v6852)
  t121 = (v6872 - v6896)
  t122 = (v6900 + v6568)
  t123 = (v6944 * v6946)
  t124 = (v6998 * v6946)
  t125 = (v7023 | v6929)
  t126 = (v3102 + v3955)
  t127 = (v7030 * v7037)
  t128 = (v7043 + v6842)
  t129 = (v7053 - v7039)
  t130 = (v7037 - v7039)
  t131 = (v7039 + v7085)
  t132 = (v7132 + v5795)
  t133 = (v7148 * v7150)
  t134 = (v7152 + v7130)
  t135 = (v7164 - v6852)
  t136 = (v7140 - v6852)
  t137 = (v7156 - v6852)
  t138 = (v6852 + v7085)
  t139 = (v7166 - v6896)
  t140 = (v7174 - v6896)
  t141 = (v7182 - v6896)
  t142 = (v7190 + v6896)
  t143 = (v7198 - v6948)
  t144 = (v7238 - v6948)
  t145 = (v7206 - v6948)
  t146 = (v7214 - v6948)
  t147 = (v7222 + v6948)
  t148 = (v7785 - v7787)
  t149 = (v7797 + v7789)
  t150 = (v7819 + v7811)
  t151 = (v7841 + v7833)
  t152 = (v7861 + v7855)
  t153 = (v7889 + v7787)
  t154 = (v7937 + v7929)
  t155 = (v7939 + v5642)
  t156 = (v8206 ^ v8204)
  t157 = (v8208 * v8204)
  t158 = (v8219 >> 0x3c)
  t159 = (v8228 >> 0x20)
  t160 = (v8230 >> (zext<64>(extract<7:0>(v8221)) & 0x3f))
  t161 = (v8237 ^ v8215)
  t162 = (v8254 * v8204)
  t163 = (v8267 ^ v8265)
  t164 = (v8269 * v8265)
  t165 = (v8280 >> 0x3c)
  t166 = (v8289 >> 0x20)
  t167 = (v8291 >> (zext<64>(extract<7:0>(v8282)) & 0x3f))
  t168 = (v8298 ^ v8276)
  t169 = (v8305 * v8265)
  t170 = (v8312 ^ v8261)
  t171 = (v8335 ^ v8328)
  t172 = concat(0x0, ((v8349 == 0) ? 0x1 : 0x0))
  t173 = (v8366 ^ v8364)
  t174 = (v8379 * v8364)
  t175 = (v8390 >> 0x3c)
  t176 = (v8399 >> 0x20)
  t177 = (v8401 >> (zext<64>(extract<7:0>(v8392)) & 0x3f))
  t178 = (v8408 ^ v8386)
  t179 = (v8415 * v8364)
  t180 = (v8422 ^ v8261)
  t181 = (v8433 ^ v8426)
  t182 = concat(0x0, ((v8447 == 0) ? 0x1 : 0x0))
  t183 = (v8475 ^ v8473)
  t184 = (v8477 * v8473)
  t185 = (v8488 >> 0x3c)
  t186 = (v8497 >> 0x20)
  t187 = (v8499 >> (zext<64>(extract<7:0>(v8490)) & 0x3f))
  t188 = (v8506 ^ v8484)
  t189 = (v8513 * v8473)
  t190 = (v8520 ^ v8261)
  t191 = concat(0x0, ((v8553 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, ((v8553 == 0) ? 0x1 : 0x0))
  t193 = (v8604 ^ v8602)
  t194 = (v8606 * v8602)
  t195 = (v8617 >> 0x3c)
  t196 = (v8626 >> 0x20)
  t197 = (v8628 >> (zext<64>(extract<7:0>(v8619)) & 0x3f))
  t198 = (v8635 ^ v8613)
  t199 = (v8651 ^ v8649)
  t200 = (v8653 * v8649)
  t201 = (v8664 >> 0x3c)
  t202 = (v8673 >> 0x20)
  t203 = (v8675 >> (zext<64>(extract<7:0>(v8666)) & 0x3f))
  t204 = (v8642 * v8602)
  t205 = (v8682 ^ v8660)
  t206 = (v8693 * v8649)
  t207 = (v8689 ^ v8700)
  t208 = (v8713 ^ v8711)
  t209 = (v8726 * v8711)
  t210 = (v8737 >> 0x3c)
  t211 = (v8746 >> 0x20)
  t212 = (v8748 >> (zext<64>(extract<7:0>(v8739)) & 0x3f))
  t213 = (v8762 ^ v8704)
  t214 = (v8755 ^ v8733)
  t215 = (v8771 * v8711)
  t216 = (v8778 ^ v8700)
  t217 = (v8789 ^ v8782)
  t218 = (v8791 | v8764)
  t219 = (v8589 ^ v8805)
  t220 = (v8807 * v8805)
  t221 = (v8818 >> 0x3c)
  t222 = (v8827 >> 0x20)
  t223 = (v8829 >> (zext<64>(extract<7:0>(v8820)) & 0x3f))
  t224 = (v8836 ^ v8814)
  t225 = (v8843 * v8805)
  t226 = (v8850 ^ v8700)
  t227 = (v8861 ^ v8854)
  t228 = (v8863 | v8798)
  t229 = concat(0x0, ((v8895 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v8901)
  t231 = (v8362 | v8568)
  t232 = (v8927 | v8920)
  t233 = (v8902 | v8872)
  t234 = (v8929 | v8936)
  t235 = (v8976 * v8974)
  t236 = (v9006 * v9004)
  t237 = (v9025 * v9023)
  t238 = (v9027 + v9008)
  t239 = (v9042 + v2059)
  t240 = (v9084 * v9069)
  t241 = (v9751 ^ v9747)
  t242 = (v9753 * v9747)
  t243 = (v9764 >> 0x3c)
  t244 = (v9773 >> 0x20)
  t245 = (v9775 >> (zext<64>(extract<7:0>(v9766)) & 0x3f))
  t246 = (v9782 ^ v9760)
  t247 = (v9808 * v9747)
  t248 = (v9815 ^ v8261)
  t249 = (v9920 + v9826)
  t250 = (v9937 | v8344)
  t251 = concat(0x0, ((v9944 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v9950)
  t253 = (v9971 ^ v9969)
  t254 = (v9973 * v9969)
  t255 = (v9984 >> 0x3c)
  t256 = (v9993 >> 0x20)
  t257 = (v9995 >> (zext<64>(extract<7:0>(v9986)) & 0x3f))
  t258 = (v10002 ^ v9980)
  t259 = (v10009 * v9969)
  t260 = (v10016 ^ v8700)
  t261 = (v9922 * v9951)
  t262 = (v10044 - v10040)
  t263 = (v10054 + v10040)
  t264 = (v10027 - v10058)
  t265 = (v10074 + v10066)
  t266 = (v10076 * v8902)
  t267 = (v10092 ^ v10088)
  t268 = (v10094 * v10088)
  t269 = (v10105 >> 0x3c)
  t270 = (v10114 >> 0x20)
  t271 = (v10116 >> (zext<64>(extract<7:0>(v10107)) & 0x3f))
  t272 = (v10084 + v10058)
  t273 = (v10123 ^ v10101)
  t274 = (v10138 * v10088)
  t275 = (v10151 ^ v10149)
  t276 = (v10153 * v10149)
  t277 = (v10164 >> 0x3c)
  t278 = (v10173 >> 0x20)
  t279 = (v10175 >> (zext<64>(extract<7:0>(v10166)) & 0x3f))
  t280 = (v10182 ^ v10160)
  t281 = (v10189 * v10149)
  t282 = (v10145 ^ v10196)
  t283 = (v10207 ^ v10200)
  t284 = (v10218 ^ v10216)
  t285 = (v10220 * v10216)
  t286 = (v10231 >> 0x3c)
  t287 = (v10240 >> 0x20)
  t288 = (v10242 >> (zext<64>(extract<7:0>(v10233)) & 0x3f))
  t289 = (v10249 ^ v10227)
  t290 = (v10256 * v10216)
  t291 = (v10263 ^ v10196)
  t292 = (v10276 ^ v10274)
  t293 = (v10278 * v10274)
  t294 = (v10289 >> 0x3c)
  t295 = (v10298 >> 0x20)
  t296 = (v10300 >> (zext<64>(extract<7:0>(v10291)) & 0x3f))
  t297 = (v10314 ^ v10267)
  t298 = (v10316 | v10209)
  t299 = (v10307 ^ v10285)
  t300 = (v10330 * v10274)
  t301 = (v10337 ^ v10196)
  t302 = (v10348 ^ v10341)
  t303 = (v10370 - v10130)
  t304 = (v10350 | v10323)
  t305 = concat(0x0, ((v10409 == 1) ? 0x1 : 0x0))
  t306 = (v10419 ^ v10417)
  t307 = (v10421 * v10417)
  t308 = (v10432 >> 0x3c)
  t309 = (v10441 >> 0x20)
  t310 = (v10443 >> (zext<64>(extract<7:0>(v10434)) & 0x3f))
  t311 = zext<?>(v10466)
  t312 = (v10450 ^ v10428)
  t313 = (v10487 * v10417)
  t314 = (v10494 ^ v10196)
  t315 = (v10516 - v10130)
  t316 = (v10531 - v10393)
  t317 = (v10589 + v10539)
  t318 = (v10591 * v10474)
  t319 = (v10393 + v10661)
  t320 = (v10676 + v10518)
  t321 = (v10686 - v10678)
  t322 = (v11013 - v10130)
  t323 = (v11015 - v10393)
  t324 = (v11023 - v10661)
  t325 = (v11031 - v10709)
  t326 = (v10678 + v9095)
  t327 = (v11047 + v10709)
  t328 = (v11063 + v11055)
  t329 = (v11039 + v11073)
  t330 = (v11172 * v11174)
  t331 = (v11176 + v11117)
  t332 = (v11117 - v8589)
  t333 = (v11108 + v11188)
  t334 = (v11204 + v11196)
  t335 = (v11216 * v11218)
  t336 = (v11293 * v11174)
  t337 = (v11299 + v11295)
  t338 = (v11301 * v8936)
  t339 = (v11295 - v11309)
  t340 = (v11332 + v11324)
  t341 = (v11287 | v10467)
  t342 = (v11232 | v11357)
  t343 = (v11364 * v11218)
  t344 = (v11375 * v11377)
  t345 = (v11379 + v11220)
  t346 = (v11371 * v11214)
  t347 = (v11218 * v11377)
  t348 = (v11399 + v11391)
  t349 = (v11395 + v11391)
  t350 = (v11383 + v11419)
  t351 = (v11417 - v11419)
  t352 = (v11479 + v11226)
  t353 = (v11489 - v11481)
  t354 = (v11499 + v11491)
  t355 = (v11513 + v11188)
  t356 = (v11501 * v10467)
  t357 = (v11520 - v11226)
  t358 = (v11532 - v11528)
  t359 = (v11548 + v11540)
  t360 = (v11481 + v11528)
  t361 = (v11528 + v11226)
  t362 = (v11558 + v11576)
  t363 = (v11566 + v11576)
  t364 = -(v11588)
  t365 = (v11633 - v11640)
  t366 = (v11650 + v11642)
  t367 = (v11652 * v11357)
  t368 = (v11666 - v11640)
  t369 = (v11673 - v11660)
  t370 = (v11689 + v11681)
  t371 = (v11699 + v11660)
  t372 = (v11640 + v11703)
  t373 = -(v11703)
  t374 = (v11837 * v11861)
  t375 = (v11845 - v11863)
  t376 = (v11829 - v11863)
  t377 = (v11853 + v11863)
  t378 = (v11875 - v11891)
  t379 = (v11883 + v11891)
  t380 = (v11938 * v8989)
  t381 = (v11951 * v11958)
  t382 = (v11945 + v11960)
  t383 = (v11357 * v9050)
  t384 = (v11988 * v11958)
  t385 = (v11980 - v11974)
  t386 = (v11994 + v12002)
  t387 = (v12002 - v11974)
  t388 = (v12012 + v11990)
  t389 = (v11974 + v11972)
  t390 = (v12020 - v12036)
  t391 = (v12028 + v12036)
  t392 = (v12079 + v12081)
  t393 = (v12083 + v9819)
  t394 = (v12091 * v9951)
  t395 = (v12105 - v12099)
  t396 = (v12120 + v12112)
  t397 = (v12122 * v8936)
  t398 = (v12130 + v12099)
  t399 = (v12142 - v12134)
  t400 = (v12144 * v11861)
  t401 = (v12154 + v12134)
  t402 = (v12166 + v12158)
  t403 = -(v12158)
  t404 = (v10020 + v11117)
  t405 = (v12213 - v12209)
  t406 = (v12223 + v12215)
  t407 = (v12225 * v8902)
  t408 = (v12209 + v12233)
  t409 = (v12241 - v12237)
  t410 = (v12251 + v12243)
  t411 = (v12263 - v12233)
  t412 = (v12253 * v12152)
  t413 = (v12271 - v12279)
  t414 = (v12283 + v12291)
  t415 = (v12237 + v12081)
  t416 = (v12301 + v12279)
  t417 = (v12317 + v12309)
  t418 = (v11324 - v12350)
  t419 = (v12360 * v12352)
  t420 = (v12352 - v12362)
  t421 = (v12376 + v12366)
  t422 = (v12366 - v12386)
  t423 = (v11180 + v11309)
  t424 = (v12402 + v12350)
  t425 = (v12410 + v12374)
  t426 = (v12418 + v12386)
  t427 = (v12442 + v12434)
  t428 = (v12444 + v11087)
  t429 = (v12697 * v12695)
  t430 = (v12703 >> 0x20)
  t431 = (v12712 >> 0x3c)
  t432 = (v12705 >> (zext<64>(extract<7:0>(v12714)) & 0x3f))
  t433 = (v12721 ^ v12699)
  t434 = (v12728 * v12695)
  t435 = (v12735 ^ v12689)
  t436 = (v12746 * v12739)
  t437 = (v12752 ^ v12748)
  t438 = (v12754 * v12687)
  t439 = (v12765 * v12739)
  t440 = -(v12767)
  t441 = (v12783 * v12739)
  t442 = -(v12785)
  t443 = (v12801 * v12739)
  t444 = (v12807 ^ v12689)
  t445 = (v12809 ^ v12803)
  t446 = (v12691 * v12739)
  t447 = (v12843 - v12839)
  t448 = extract<63:56>(v2048)
  t449 = extract<55:48>(v2048)
  t450 = extract<47:40>(v2048)
  t451 = extract<39:32>(v2048)
  t452 = extract<31:24>(v2048)
  t453 = extract<23:16>(v2048)
  t454 = extract<15:8>(v2048)
  t455 = extract<63:56>(v2050)
  t456 = extract<55:48>(v2050)
  t457 = extract<47:40>(v2050)
  t458 = extract<39:32>(v2050)
  t459 = extract<31:24>(v2050)
  t460 = extract<23:16>(v2050)
  t461 = extract<15:8>(v2050)
  t462 = extract<63:56>(v2054)
  t463 = extract<55:48>(v2054)
  t464 = extract<47:40>(v2054)
  t465 = extract<39:32>(v2054)
  t466 = extract<31:24>(v2054)
  t467 = extract<23:16>(v2054)
  t468 = extract<15:8>(v2054)
  t469 = extract<63:56>(v2058)
  t470 = extract<55:48>(v2058)
  t471 = extract<47:40>(v2058)
  t472 = extract<39:32>(v2058)
  t473 = extract<31:24>(v2058)
  t474 = extract<23:16>(v2058)
  t475 = extract<15:8>(v2058)
  t476 = extract<63:56>(v2056)
  t477 = extract<55:48>(v2056)
  t478 = extract<47:40>(v2056)
  t479 = extract<39:32>(v2056)
  t480 = extract<31:24>(v2056)
  t481 = extract<23:16>(v2056)
  t482 = extract<15:8>(v2056)
  t483 = extract<63:56>(v2051)
  t484 = extract<55:48>(v2051)
  t485 = extract<47:40>(v2051)
  t486 = extract<39:32>(v2051)
  t487 = extract<31:24>(v2051)
  t488 = extract<23:16>(v2051)
  t489 = extract<15:8>(v2051)
  t490 = extract<63:56>(v2053)
  t491 = extract<55:48>(v2053)
  t492 = extract<47:40>(v2053)
  t493 = extract<39:32>(v2053)
  t494 = extract<31:24>(v2053)
  t495 = extract<23:16>(v2053)
  t496 = extract<15:8>(v2053)
  t497 = extract<63:56>(v2055)
  t498 = extract<55:48>(v2055)
  t499 = extract<47:40>(v2055)
  t500 = extract<39:32>(v2055)
  t501 = extract<31:24>(v2055)
  t502 = extract<23:16>(v2055)
  t503 = extract<15:8>(v2055)
  t504 = extract<63:56>(v2057)
  t505 = extract<55:48>(v2057)
  t506 = extract<47:40>(v2057)
  t507 = extract<39:32>(v2057)
  t508 = extract<31:24>(v2057)
  t509 = extract<23:16>(v2057)
  t510 = extract<15:8>(v2057)
  t511 = extract<63:56>(v2403)
  t512 = extract<55:48>(v2403)
  t513 = extract<47:40>(v2403)
  t514 = extract<39:32>(v2403)
  t515 = extract<31:24>(v2403)
  t516 = extract<23:16>(v2403)
  t517 = extract<15:8>(v2403)
  t518 = extract<63:56>(v2059)
  t519 = extract<55:48>(v2059)
  t520 = extract<47:40>(v2059)
  t521 = extract<39:32>(v2059)
  t522 = extract<31:24>(v2059)
  t523 = extract<23:16>(v2059)
  t524 = extract<15:8>(v2059)
  t525 = extract<63:56>(v2049)
  t526 = extract<55:48>(v2049)
  t527 = extract<47:40>(v2049)
  t528 = extract<39:32>(v2049)
  t529 = extract<31:24>(v2049)
  t530 = extract<23:16>(v2049)
  t531 = extract<15:8>(v2049)
  t532 = extract<63:56>(v2936)
  t533 = extract<55:48>(v2936)
  t534 = extract<47:40>(v2936)
  t535 = extract<39:32>(v2936)
  t536 = extract<31:24>(v2936)
  t537 = extract<23:16>(v2936)
  t538 = extract<15:8>(v2936)
  t539 = extract<63:56>(v2994)
  t540 = extract<55:48>(v2994)
  t541 = extract<47:40>(v2994)
  t542 = extract<39:32>(v2994)
  t543 = extract<31:24>(v2994)
  t544 = extract<23:16>(v2994)
  t545 = extract<15:8>(v2994)
  t546 = extract<63:56>(v3007)
  t547 = extract<55:48>(v3007)
  t548 = extract<47:40>(v3007)
  t549 = extract<39:32>(v3007)
  t550 = extract<31:24>(v3007)
  t551 = extract<23:16>(v3007)
  t552 = extract<15:8>(v3007)
  t553 = extract<63:56>(v3024)
  t554 = extract<55:48>(v3024)
  t555 = extract<47:40>(v3024)
  t556 = extract<39:32>(v3024)
  t557 = extract<31:24>(v3024)
  t558 = extract<23:16>(v3024)
  t559 = extract<15:8>(v3024)
  t560 = extract<63:56>(v3054)
  t561 = extract<55:48>(v3054)
  t562 = extract<47:40>(v3054)
  t563 = extract<39:32>(v3054)
  t564 = extract<31:24>(v3054)
  t565 = extract<23:16>(v3054)
  t566 = extract<15:8>(v3054)
  t567 = extract<63:56>(v3102)
  t568 = extract<55:48>(v3102)
  t569 = extract<47:40>(v3102)
  t570 = extract<39:32>(v3102)
  t571 = extract<31:24>(v3102)
  t572 = extract<23:16>(v3102)
  t573 = extract<15:8>(v3102)
  t574 = extract<63:56>(v3050)
  t575 = extract<55:48>(v3050)
  t576 = extract<47:40>(v3050)
  t577 = extract<39:32>(v3050)
  t578 = extract<31:24>(v3050)
  t579 = extract<23:16>(v3050)
  t580 = extract<15:8>(v3050)
  t581 = extract<63:56>(v3052)
  t582 = extract<55:48>(v3052)
  t583 = extract<47:40>(v3052)
  t584 = extract<39:32>(v3052)
  t585 = extract<31:24>(v3052)
  t586 = extract<23:16>(v3052)
  t587 = extract<15:8>(v3052)
  t588 = extract<63:56>((v3102 + v3955))
  t589 = extract<55:48>((v3102 + v3955))
  t590 = extract<47:40>((v3102 + v3955))
  t591 = extract<39:32>((v3102 + v3955))
  t592 = extract<31:24>((v3102 + v3955))
  t593 = extract<23:16>((v3102 + v3955))
  t594 = extract<15:8>((v3102 + v3955))
  t595 = (extract<31:0>(v4857) & 0x1)
  t596 = extract<63:56>(v4860)
  t597 = extract<55:48>(v4860)
  t598 = extract<47:40>(v4860)
  t599 = extract<39:32>(v4860)
  t600 = extract<31:24>(v4859)
  t601 = extract<23:16>(v4859)
  t602 = extract<15:8>(v4859)
  t603 = extract<63:56>(v5190)
  t604 = extract<55:48>(v5190)
  t605 = extract<47:40>(v5190)
  t606 = extract<39:32>(v5190)
  t607 = extract<31:24>(v5190)
  t608 = extract<23:16>(v5190)
  t609 = extract<15:8>(v5190)
  t610 = extract<63:56>(v5642)
  t611 = extract<55:48>(v5642)
  t612 = extract<47:40>(v5642)
  t613 = extract<39:32>(v5642)
  t614 = extract<31:24>(v5642)
  t615 = extract<23:16>(v5642)
  t616 = extract<15:8>(v5642)
  t617 = extract<63:56>(v5739)
  t618 = extract<55:48>(v5739)
  t619 = extract<47:40>(v5739)
  t620 = extract<39:32>(v5739)
  t621 = extract<31:24>(v5739)
  t622 = extract<23:16>(v5739)
  t623 = extract<15:8>(v5739)
  t624 = extract<63:56>(v5766)
  t625 = extract<55:48>(v5766)
  t626 = extract<47:40>(v5766)
  t627 = extract<39:32>(v5766)
  t628 = extract<31:24>(v5766)
  t629 = extract<23:16>(v5766)
  t630 = extract<15:8>(v5766)
  t631 = extract<63:56>(v5795)
  t632 = extract<55:48>(v5795)
  t633 = extract<47:40>(v5795)
  t634 = extract<39:32>(v5795)
  t635 = extract<31:24>(v5795)
  t636 = extract<23:16>(v5795)
  t637 = extract<15:8>(v5795)
  t638 = extract<31:0>((0x1 + v5810))
  t639 = extract<63:56>(v5810)
  t640 = extract<55:48>(v5810)
  t641 = extract<47:40>(v5810)
  t642 = extract<39:32>(v5810)
  t643 = extract<31:24>(v5810)
  t644 = extract<23:16>(v5810)
  t645 = extract<15:8>(v5810)
  t646 = (extract<31:0>(v5827) & v5837)
  t647 = (extract<31:0>(v5882) - 0x232c1a7d)
  t648 = (v5927 - v5934)
  t649 = (v5889 + 0x232c1a7d)
  t650 = (v5979 | extract<31:0>(v5955))
  t651 = (v5941 - v5934)
  t652 = (v5948 - v6015)
  t653 = ((extract<31:0>(v6013) + v5990) + zext<?>(v6024))
  t654 = (v5979 + extract<31:0>(v5955))
  t655 = (v5948 - v5838)
  t656 = ((v6039 + extract<31:0>(v5977)) + zext<?>(v6050))
  t657 = (v6056 - v6030)
  t658 = extract<63:56>(v6437)
  t659 = extract<55:48>(v6437)
  t660 = extract<47:40>(v6437)
  t661 = extract<39:32>(v6437)
  t662 = extract<31:24>(v6437)
  t663 = extract<23:16>(v6437)
  t664 = extract<15:8>(v6437)
  t665 = extract<63:56>(v6188)
  t666 = extract<55:48>(v6188)
  t667 = extract<47:40>(v6188)
  t668 = extract<39:32>(v6188)
  t669 = extract<31:24>(v6188)
  t670 = extract<23:16>(v6188)
  t671 = extract<15:8>(v6188)
  t672 = extract<63:56>(v6364)
  t673 = extract<55:48>(v6364)
  t674 = extract<47:40>(v6364)
  t675 = extract<39:32>(v6364)
  t676 = extract<31:24>(v6364)
  t677 = extract<23:16>(v6364)
  t678 = extract<15:8>(v6364)
  t679 = extract<63:56>(v6511)
  t680 = extract<55:48>(v6511)
  t681 = extract<47:40>(v6511)
  t682 = extract<39:32>(v6511)
  t683 = extract<31:24>(v6511)
  t684 = extract<23:16>(v6511)
  t685 = extract<15:8>(v6511)
  t686 = extract<63:56>(v6908)
  t687 = extract<55:48>(v6908)
  t688 = extract<47:40>(v6908)
  t689 = extract<39:32>(v6908)
  t690 = extract<31:24>(v6908)
  t691 = extract<23:16>(v6908)
  t692 = extract<15:8>(v6908)
  t693 = extract<63:56>(v7006)
  t694 = extract<55:48>(v7006)
  t695 = extract<47:40>(v7006)
  t696 = extract<39:32>(v7006)
  t697 = extract<31:24>(v7006)
  t698 = extract<23:16>(v7006)
  t699 = extract<15:8>(v7006)
  t700 = extract<63:56>(v7109)
  t701 = extract<55:48>(v7109)
  t702 = extract<47:40>(v7109)
  t703 = extract<39:32>(v7109)
  t704 = extract<31:24>(v7109)
  t705 = extract<23:16>(v7109)
  t706 = extract<15:8>(v7109)
  t707 = extract<63:56>(v7364)
  t708 = extract<55:48>(v7364)
  t709 = extract<47:40>(v7364)
  t710 = extract<39:32>(v7364)
  t711 = extract<31:24>(v7364)
  t712 = extract<23:16>(v7364)
  t713 = extract<15:8>(v7364)
  t714 = extract<63:56>(v7965)
  t715 = extract<55:48>(v7965)
  t716 = extract<47:40>(v7965)
  t717 = extract<39:32>(v7965)
  t718 = extract<31:24>(v7965)
  t719 = extract<23:16>(v7965)
  t720 = extract<15:8>(v7965)
  t721 = extract<63:56>(v8344)
  t722 = extract<55:48>(v8344)
  t723 = extract<47:40>(v8344)
  t724 = extract<39:32>(v8344)
  t725 = extract<31:24>(v8344)
  t726 = extract<23:16>(v8344)
  t727 = extract<15:8>(v8344)
  t728 = extract<63:56>(v7992)
  t729 = extract<55:48>(v7992)
  t730 = extract<47:40>(v7992)
  t731 = extract<39:32>(v7992)
  t732 = extract<31:24>(v7992)
  t733 = extract<23:16>(v7992)
  t734 = extract<15:8>(v7992)
  t735 = extract<63:56>(v8442)
  t736 = extract<55:48>(v8442)
  t737 = extract<47:40>(v8442)
  t738 = extract<39:32>(v8442)
  t739 = extract<31:24>(v8442)
  t740 = extract<23:16>(v8442)
  t741 = extract<15:8>(v8442)
  t742 = (v8524 - v8531)
  t743 = extract<63:56>(v8589)
  t744 = extract<55:48>(v8589)
  t745 = extract<47:40>(v8589)
  t746 = extract<39:32>(v8589)
  t747 = extract<31:24>(v8589)
  t748 = extract<23:16>(v8589)
  t749 = extract<15:8>(v8589)
  t750 = (extract<31:0>(v8899) & 0x1)
  t751 = extract<63:56>(v8902)
  t752 = extract<55:48>(v8902)
  t753 = extract<47:40>(v8902)
  t754 = extract<39:32>(v8902)
  t755 = extract<31:24>(v8901)
  t756 = extract<23:16>(v8901)
  t757 = extract<15:8>(v8901)
  t758 = extract<63:56>(v8936)
  t759 = extract<55:48>(v8936)
  t760 = extract<47:40>(v8936)
  t761 = extract<39:32>(v8936)
  t762 = extract<31:24>(v8936)
  t763 = extract<23:16>(v8936)
  t764 = extract<15:8>(v8936)
  t765 = extract<63:56>(v8954)
  t766 = extract<55:48>(v8954)
  t767 = extract<47:40>(v8954)
  t768 = extract<39:32>(v8954)
  t769 = extract<31:24>(v8954)
  t770 = extract<23:16>(v8954)
  t771 = extract<15:8>(v8954)
  t772 = extract<63:56>(v8974)
  t773 = extract<55:48>(v8974)
  t774 = extract<47:40>(v8974)
  t775 = extract<39:32>(v8974)
  t776 = extract<31:24>(v8974)
  t777 = extract<23:16>(v8974)
  t778 = extract<15:8>(v8974)
  t779 = extract<63:56>(v8989)
  t780 = extract<55:48>(v8989)
  t781 = extract<47:40>(v8989)
  t782 = extract<39:32>(v8989)
  t783 = extract<31:24>(v8989)
  t784 = extract<23:16>(v8989)
  t785 = extract<15:8>(v8989)
  t786 = extract<63:56>(v9008)
  t787 = extract<55:48>(v9008)
  t788 = extract<47:40>(v9008)
  t789 = extract<39:32>(v9008)
  t790 = extract<31:24>(v9008)
  t791 = extract<23:16>(v9008)
  t792 = extract<15:8>(v9008)
  t793 = extract<63:56>(v9027)
  t794 = extract<55:48>(v9027)
  t795 = extract<47:40>(v9027)
  t796 = extract<39:32>(v9027)
  t797 = extract<31:24>(v9027)
  t798 = extract<23:16>(v9027)
  t799 = extract<15:8>(v9027)
  t800 = extract<63:56>(v9050)
  t801 = extract<55:48>(v9050)
  t802 = extract<47:40>(v9050)
  t803 = extract<39:32>(v9050)
  t804 = extract<31:24>(v9050)
  t805 = extract<23:16>(v9050)
  t806 = extract<15:8>(v9050)
  t807 = extract<63:56>(v9069)
  t808 = extract<55:48>(v9069)
  t809 = extract<47:40>(v9069)
  t810 = extract<39:32>(v9069)
  t811 = extract<31:24>(v9069)
  t812 = extract<23:16>(v9069)
  t813 = extract<15:8>(v9069)
  t814 = extract<63:56>(v9095)
  t815 = extract<55:48>(v9095)
  t816 = extract<47:40>(v9095)
  t817 = extract<39:32>(v9095)
  t818 = extract<31:24>(v9095)
  t819 = extract<23:16>(v9095)
  t820 = extract<15:8>(v9095)
  t821 = extract<63:56>(v9108)
  t822 = extract<55:48>(v9108)
  t823 = extract<47:40>(v9108)
  t824 = extract<39:32>(v9108)
  t825 = extract<31:24>(v9108)
  t826 = extract<23:16>(v9108)
  t827 = extract<15:8>(v9108)
  t828 = extract<63:56>(v9140)
  t829 = extract<55:48>(v9140)
  t830 = extract<47:40>(v9140)
  t831 = extract<39:32>(v9140)
  t832 = extract<31:24>(v9140)
  t833 = extract<23:16>(v9140)
  t834 = extract<15:8>(v9140)
  t835 = extract<63:56>(v9134)
  t836 = extract<55:48>(v9134)
  t837 = extract<47:40>(v9134)
  t838 = extract<39:32>(v9134)
  t839 = extract<31:24>(v9134)
  t840 = extract<23:16>(v9134)
  t841 = extract<15:8>(v9134)
  t842 = extract<63:56>(v9819)
  t843 = extract<55:48>(v9819)
  t844 = extract<47:40>(v9819)
  t845 = extract<39:32>(v9819)
  t846 = extract<31:24>(v9819)
  t847 = extract<23:16>(v9819)
  t848 = extract<15:8>(v9819)
  t849 = (extract<31:0>(v9948) & extract<31:0>(v9946))
  t850 = extract<63:56>(v9951)
  t851 = extract<55:48>(v9951)
  t852 = extract<47:40>(v9951)
  t853 = extract<39:32>(v9951)
  t854 = extract<31:24>(v9950)
  t855 = extract<23:16>(v9950)
  t856 = extract<15:8>(v9950)
  t857 = extract<63:56>(v10020)
  t858 = extract<55:48>(v10020)
  t859 = extract<47:40>(v10020)
  t860 = extract<39:32>(v10020)
  t861 = extract<31:24>(v10020)
  t862 = extract<23:16>(v10020)
  t863 = extract<15:8>(v10020)
  t864 = (extract<31:0>(v10415) & 0x1)
  t865 = extract<63:56>(v10467)
  t866 = extract<55:48>(v10467)
  t867 = extract<47:40>(v10467)
  t868 = extract<39:32>(v10467)
  t869 = extract<31:24>(v10466)
  t870 = extract<23:16>(v10466)
  t871 = extract<15:8>(v10466)
  t872 = extract<63:56>(v10498)
  t873 = extract<55:48>(v10498)
  t874 = extract<47:40>(v10498)
  t875 = extract<39:32>(v10498)
  t876 = extract<31:24>(v10498)
  t877 = extract<23:16>(v10498)
  t878 = extract<15:8>(v10498)
  t879 = extract<63:56>(v10130)
  t880 = extract<55:48>(v10130)
  t881 = extract<47:40>(v10130)
  t882 = extract<39:32>(v10130)
  t883 = extract<31:24>(v10130)
  t884 = extract<23:16>(v10130)
  t885 = extract<15:8>(v10130)
  t886 = extract<63:56>(v11087)
  t887 = extract<55:48>(v11087)
  t888 = extract<47:40>(v11087)
  t889 = extract<39:32>(v11087)
  t890 = extract<31:24>(v11087)
  t891 = extract<23:16>(v11087)
  t892 = extract<15:8>(v11087)
  t893 = extract<63:56>((v10020 + v11117))
  t894 = extract<55:48>((v10020 + v11117))
  t895 = extract<47:40>((v10020 + v11117))
  t896 = extract<39:32>((v10020 + v11117))
  t897 = extract<31:24>((v10020 + v11117))
  t898 = extract<23:16>((v10020 + v11117))
  t899 = extract<15:8>((v10020 + v11117))
  t900 = extract<63:56>(v11309)
  t901 = extract<55:48>(v11309)
  t902 = extract<47:40>(v11309)
  t903 = extract<39:32>(v11309)
  t904 = extract<31:24>(v11309)
  t905 = extract<23:16>(v11309)
  t906 = extract<15:8>(v11309)
  t907 = extract<63:56>(v11342)
  t908 = extract<55:48>(v11342)
  t909 = extract<47:40>(v11342)
  t910 = extract<39:32>(v11342)
  t911 = extract<31:24>(v11342)
  t912 = extract<23:16>(v11342)
  t913 = extract<15:8>(v11342)
  t914 = extract<63:56>(v11455)
  t915 = extract<55:48>(v11455)
  t916 = extract<47:40>(v11455)
  t917 = extract<39:32>(v11455)
  t918 = extract<31:24>(v11455)
  t919 = extract<23:16>(v11455)
  t920 = extract<15:8>(v11455)
  t921 = extract<63:56>(v11445)
  t922 = extract<55:48>(v11445)
  t923 = extract<47:40>(v11445)
  t924 = extract<39:32>(v11445)
  t925 = extract<31:24>(v11445)
  t926 = extract<23:16>(v11445)
  t927 = extract<15:8>(v11445)
  t928 = extract<63:56>(v11610)
  t929 = extract<55:48>(v11610)
  t930 = extract<47:40>(v11610)
  t931 = extract<39:32>(v11610)
  t932 = extract<31:24>(v11610)
  t933 = extract<23:16>(v11610)
  t934 = extract<15:8>(v11610)
  t935 = extract<63:56>(v11733)
  t936 = extract<55:48>(v11733)
  t937 = extract<47:40>(v11733)
  t938 = extract<39:32>(v11733)
  t939 = extract<31:24>(v11733)
  t940 = extract<23:16>(v11733)
  t941 = extract<15:8>(v11733)
  t942 = extract<63:56>(v11917)
  t943 = extract<55:48>(v11917)
  t944 = extract<47:40>(v11917)
  t945 = extract<39:32>(v11917)
  t946 = extract<31:24>(v11917)
  t947 = extract<23:16>(v11917)
  t948 = extract<15:8>(v11917)
  t949 = extract<63:56>(v12060)
  t950 = extract<55:48>(v12060)
  t951 = extract<47:40>(v12060)
  t952 = extract<39:32>(v12060)
  t953 = extract<31:24>(v12060)
  t954 = extract<23:16>(v12060)
  t955 = extract<15:8>(v12060)
  t956 = extract<63:56>(v12188)
  t957 = extract<55:48>(v12188)
  t958 = extract<47:40>(v12188)
  t959 = extract<39:32>(v12188)
  t960 = extract<31:24>(v12188)
  t961 = extract<23:16>(v12188)
  t962 = extract<15:8>(v12188)
  t963 = extract<63:56>(v12331)
  t964 = extract<55:48>(v12331)
  t965 = extract<47:40>(v12331)
  t966 = extract<39:32>(v12331)
  t967 = extract<31:24>(v12331)
  t968 = extract<23:16>(v12331)
  t969 = extract<15:8>(v12331)
  t970 = extract<63:56>(v12524)
  t971 = extract<55:48>(v12524)
  t972 = extract<47:40>(v12524)
  t973 = extract<39:32>(v12524)
  t974 = extract<31:24>(v12524)
  t975 = extract<23:16>(v12524)
  t976 = extract<15:8>(v12524)
  t977 = extract<63:56>(v12500)
  t978 = extract<55:48>(v12500)
  t979 = extract<47:40>(v12500)
  t980 = extract<39:32>(v12500)
  t981 = extract<31:24>(v12500)
  t982 = extract<23:16>(v12500)
  t983 = extract<15:8>(v12500)
  t984 = extract<63:56>(v12522)
  t985 = extract<55:48>(v12522)
  t986 = extract<47:40>(v12522)
  t987 = extract<39:32>(v12522)
  t988 = extract<31:24>(v12522)
  t989 = extract<23:16>(v12522)
  t990 = extract<15:8>(v12522)
  t991 = extract<63:56>(v12508)
  t992 = extract<55:48>(v12508)
  t993 = extract<47:40>(v12508)
  t994 = extract<39:32>(v12508)
  t995 = extract<31:24>(v12508)
  t996 = extract<23:16>(v12508)
  t997 = extract<15:8>(v12508)
  t998 = extract<63:56>(v12540)
  t999 = extract<55:48>(v12540)
  t1000 = extract<47:40>(v12540)
  t1001 = extract<39:32>(v12540)
  t1002 = extract<31:24>(v12540)
  t1003 = extract<23:16>(v12540)
  t1004 = extract<15:8>(v12540)
  t1005 = extract<63:56>(v12530)
  t1006 = extract<55:48>(v12530)
  t1007 = extract<47:40>(v12530)
  t1008 = extract<39:32>(v12530)
  t1009 = extract<31:24>(v12530)
  t1010 = extract<23:16>(v12530)
  t1011 = extract<15:8>(v12530)
  t1012 = extract<63:56>(v12538)
  t1013 = extract<55:48>(v12538)
  t1014 = extract<47:40>(v12538)
  t1015 = extract<39:32>(v12538)
  t1016 = extract<31:24>(v12538)
  t1017 = extract<23:16>(v12538)
  t1018 = extract<15:8>(v12538)
  t1019 = extract<63:56>(v12544)
  t1020 = extract<55:48>(v12544)
  t1021 = extract<47:40>(v12544)
  t1022 = extract<39:32>(v12544)
  t1023 = extract<31:24>(v12544)
  t1024 = extract<23:16>(v12544)
  t1025 = extract<15:8>(v12544)
  t1026 = extract<7:0>(v12845)
  t1027 = (0x2 * extract<7:0>(v12845))
  t1028 = (0x3 * extract<7:0>(v12845))
  t1029 = (0x4 * extract<7:0>(v12845))
  t1030 = (0x5 * extract<7:0>(v12845))
  t1031 = (0x6 * extract<7:0>(v12845))
  t1032 = (0x7 * extract<7:0>(v12845))
  t1033 = (0x8 * extract<7:0>(v12845))
  t1034 = (0x9 * extract<7:0>(v12845))
  t1035 = (0xa * extract<7:0>(v12845))
  t1036 = (0xb * extract<7:0>(v12845))
  t1037 = (0xc * extract<7:0>(v12845))
  t1038 = (0xd * extract<7:0>(v12845))
  t1039 = (0xe * extract<7:0>(v12845))
  t1040 = (0xf * extract<7:0>(v12845))
  t1041 = (0x10 * extract<7:0>(v12845))
  t1042 = (0x11 * extract<7:0>(v12845))
  t1043 = (0x12 * extract<7:0>(v12845))
  t1044 = (0x13 * extract<7:0>(v12845))
  t1045 = (0x14 * extract<7:0>(v12845))
  t1046 = (0x15 * extract<7:0>(v12845))
  t1047 = (0x16 * extract<7:0>(v12845))
  t1048 = (0x17 * extract<7:0>(v12845))
  t1049 = (0x18 * extract<7:0>(v12845))
  t1050 = (0x19 * extract<7:0>(v12845))
  t1051 = (0x1a * extract<7:0>(v12845))
  t1052 = (0x1b * extract<7:0>(v12845))
  t1053 = (0x1c * extract<7:0>(v12845))
  t1054 = (0x1d * extract<7:0>(v12845))
  t1055 = (0x1e * extract<7:0>(v12845))
  t1056 = (0x1f * extract<7:0>(v12845))
  t1057 = (0x20 * extract<7:0>(v12845))
  t1058 = (0x21 * extract<7:0>(v12845))
  t1059 = (0x22 * extract<7:0>(v12845))
  t1060 = (0x23 * extract<7:0>(v12845))
  t1061 = (0x24 * extract<7:0>(v12845))
  t1062 = (0x25 * extract<7:0>(v12845))
  t1063 = (0x26 * extract<7:0>(v12845))
  t1064 = (0x27 * extract<7:0>(v12845))
  t1065 = (0x28 * extract<7:0>(v12845))
  t1066 = (0x29 * extract<7:0>(v12845))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005ed2c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413107eb: mov rbp, rsp
    rbp = v2809;

    // 0x1413107f5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141310800: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141310808: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x141310827: mov rdx, rdi
    rdx = v2859;

    // 0x141310866: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141310889: imul r9, r8
    r9 = v2879;

    // 0x141310893: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14131089f: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1413108ab: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1413108b3: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x1413108bb: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1413108ca: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1413108d6: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1413108de: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1413108e6: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1413108f5: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x141310901: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2742;

    // 0x14131091b: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x141310945: mov rcx, rdi
    rcx = v2859;

    // 0x141310958: imul r9, r8
    r9 = v3149;

    // 0x141310988: mov rbx, r9
    rbx = v3196;

    // 0x1413109b0: mov r10, rdi
    r10 = v2859;

    // 0x1413109c3: imul rbx, r8
    rbx = v3275;

    // 0x141310a0a: imul r9, r8
    r9 = v3359;

    // 0x141310a5f: mov rdi, rax
    rdi = v3052;

    // 0x141310a62: sub rdi, r10
    rdi = t1;

    // 0x141310a6c: sub rsi, rax
    rsi = t2;

    // 0x141310a7f: imul rsi, r8
    rsi = v3473;

    // 0x141310a83: mov r9, r8
    r9 = v3499;

    // 0x141310a8a: add rsi, rdi
    rsi = t3;

    // 0x141310a91: lea rdi, [rcx + r10]
    rdi = v3422;

    // 0x141310a95: sub rsi, rcx
    rsi = v3523;

    // 0x141310aa5: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3037;

    // 0x141310aa9: mov r8, rbx
    r8 = v3554;

    // 0x141310aac: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3067;

    // 0x141310ab3: imul r8, r9
    r8 = v3560;

    // 0x141310afa: add r9, r8
    r9 = v3649;

    // 0x141310b0b: mov r10, rbx
    r10 = v3554;

    // 0x141310b0e: xor r10, r8
    r10 = v3684;

    // 0x141310b15: mov rcx, r10
    rcx = v3695;

    // 0x141310b1c: mov rax, r10
    rax = v3695;

    // 0x141310b3b: mov rdi, rbx
    rdi = v3554;

    // 0x141310b3e: xor rdi, rsi
    rdi = v3746;

    // 0x141310b45: mov rcx, rdi
    rcx = v3757;

    // 0x141310b4c: mov r8, rdi
    r8 = v3757;

    // 0x141310b59: mov r10, r8
    r10 = v3786;

    // 0x141310b66: mov r9, rbx
    r9 = v3554;

    // 0x141310b69: xor r9, r8
    r9 = v3795;

    // 0x141310b70: mov rcx, r9
    rcx = v3806;

    // 0x141310b77: mov rdi, r9
    rdi = v3806;

    // 0x141310b99: mov r8, rbx
    r8 = v3554;

    // 0x141310b9c: xor r8, rsi
    r8 = v3857;

    // 0x141310ba3: mov rcx, r8
    rcx = v3868;

    // 0x141310baa: mov r9, r8
    r9 = v3868;

    // 0x141310c1a: or r8, rcx
    r8 = v3899;

    // 0x141310c2b: mov r9, rbx
    r9 = v3554;

    // 0x141310c2e: xor r9, r8
    r9 = v4035;

    // 0x141310c35: mov rcx, r9
    rcx = v4046;

    // 0x141310c3c: mov r10, r9
    r10 = v4046;

    // 0x141310c67: mov r11, rax
    r11 = v4107;

    // 0x141310c7b: mov r8, rbx
    r8 = v3554;

    // 0x141310c7e: xor r8, rsi
    r8 = v4127;

    // 0x141310c85: mov rcx, r8
    rcx = v4138;

    // 0x141310c8c: mov rax, r8
    rax = v4138;

    // 0x141310ca3: mov r10, rbx
    r10 = v3554;

    // 0x141310ca6: xor r10, r9
    r10 = v4174;

    // 0x141310cad: mov rcx, r10
    rcx = v4185;

    // 0x141310cb4: mov r8, r10
    r8 = v4185;

    // 0x141310cd6: mov r9, rbx
    r9 = v3554;

    // 0x141310cd9: xor r9, rsi
    r9 = v4236;

    // 0x141310ce0: mov rcx, r9
    rcx = v4247;

    // 0x141310ce7: mov r10, r9
    r10 = v4247;

    // 0x141310cee: shr r10, cl
    r10 = v4262;

    // 0x141310d15: imul rdi, r11
    rdi = v4011;

    // 0x141310d2c: mov r9, rbx
    r9 = v3554;

    // 0x141310d2f: xor r9, r8
    r9 = v4332;

    // 0x141310d36: mov rcx, r9
    rcx = v4343;

    // 0x141310d3d: mov r10, r9
    r10 = v4343;

    // 0x141310d68: mov r9, rcx
    r9 = v4404;

    // 0x141310d7c: mov r8, rbx
    r8 = v3554;

    // 0x141310d7f: xor r8, rsi
    r8 = v4424;

    // 0x141310d86: mov rcx, r8
    rcx = v4435;

    // 0x141310d8d: mov r10, r8
    r10 = v4435;

    // 0x141310da8: mov rax, r10
    rax = v4475;

    // 0x141310ddf: mov r8, rdx
    r8 = v3020;

    // 0x141310de2: xor r8, rax
    r8 = t4;

    // 0x141310de5: imul r8, rax
    r8 = t5;

    // 0x141310de9: mov rcx, r8
    rcx = v4558;

    // 0x141310dec: shr rcx, 0x3c
    rcx = t6;

    // 0x141310df0: mov r9, r8
    r9 = v4558;

    // 0x141310df3: shr r9, 0x20
    r9 = t7;

    // 0x141310df7: shr r9, cl
    r9 = t8;

    // 0x141310dfa: add r14, rdi
    r14 = v4312;

    // 0x141310dfd: xor r9, r8
    r9 = t9;

    // 0x141310e00: imul r9, rax
    r9 = t10;

    // 0x141310e0e: mov rdi, rdx
    rdi = v3020;

    // 0x141310e11: xor rdi, rax
    rdi = t11;

    // 0x141310e14: imul rdi, rax
    rdi = t12;

    // 0x141310e18: mov rcx, rdi
    rcx = v4617;

    // 0x141310e1b: shr rcx, 0x3c
    rcx = t13;

    // 0x141310e1f: mov r8, rdi
    r8 = v4617;

    // 0x141310e22: shr r8, 0x20
    r8 = t14;

    // 0x141310e26: shr r8, cl
    r8 = t15;

    // 0x141310e29: xor r8, rdi
    r8 = t16;

    // 0x141310e2c: imul r8, rax
    r8 = t17;

    // 0x141310e30: xor r8, r9
    r8 = t18;

    // 0x141310e3d: xor rax, r8
    rax = t19;

    // 0x141310e4a: mov r10, rdx
    r10 = v3020;

    // 0x141310e4d: xor r10, r8
    r10 = t20;

    // 0x141310e50: imul r10, r8
    r10 = t21;

    // 0x141310e54: mov rcx, r10
    rcx = v4684;

    // 0x141310e57: shr rcx, 0x3c
    rcx = t22;

    // 0x141310e5b: mov rdi, r10
    rdi = v4684;

    // 0x141310e5e: shr rdi, 0x20
    rdi = t23;

    // 0x141310e62: shr rdi, cl
    rdi = t24;

    // 0x141310e65: xor rdi, r10
    rdi = t25;

    // 0x141310e68: imul rdi, r8
    rdi = t26;

    // 0x141310e6c: xor rdi, r9
    rdi = t27;

    // 0x141310e79: mov r10, rdx
    r10 = v3020;

    // 0x141310e7c: xor r10, r8
    r10 = t28;

    // 0x141310e7f: imul r10, r8
    r10 = t29;

    // 0x141310e83: mov rcx, r10
    rcx = v4742;

    // 0x141310e86: shr rcx, 0x3c
    rcx = t30;

    // 0x141310e8a: mov r15, r10
    r15 = v4742;

    // 0x141310e8d: shr r15, 0x20
    r15 = t31;

    // 0x141310e91: shr r15, cl
    r15 = t32;

    // 0x141310e9e: xor rcx, rdi
    rcx = t33;

    // 0x141310ea1: or rcx, rax
    rcx = t34;

    // 0x141310ea4: xor r15, r10
    r15 = t35;

    // 0x141310ea7: imul r15, r8
    r15 = t36;

    // 0x141310eab: xor r15, r9
    r15 = t37;

    // 0x141310eb8: xor rax, r15
    rax = t38;

    // 0x141310ed2: imul rdi, r8
    rdi = v4836;

    // 0x141310ed6: or rax, rcx
    rax = t39;

    // 0x141310edf: sete r15b
    r15 = t40;

    // 0x141310ee3: and r15d, ebx
    r15 = t41;

    // 0x141310ef4: xor rdx, r8
    rdx = t42;

    // 0x141310ef7: imul rdx, r8
    rdx = t43;

    // 0x141310efb: mov rcx, rdx
    rcx = v4887;

    // 0x141310efe: shr rcx, 0x3c
    rcx = t44;

    // 0x141310f02: mov rax, rdx
    rax = v4887;

    // 0x141310f05: shr rax, 0x20
    rax = t45;

    // 0x141310f09: shr rax, cl
    rax = t46;

    // 0x141310f0c: xor rax, rdx
    rax = t47;

    // 0x141310f0f: imul rax, r8
    rax = t48;

    // 0x141310f13: xor rax, r9
    rax = t49;

    // 0x141310f16: sub rax, r14
    rax = t50;

    // 0x141310f19: sub rax, rdi
    rax = t51;

    // 0x141310f26: mov r11, qword ptr [rbp - 0x40]
    r11 = v3067;

    // 0x141310f2a: mov r8, r11
    r8 = v4952;

    // 0x141310f34: mov rcx, r8
    rcx = v4963;

    // 0x141310f3b: mov r9, r8
    r9 = v4963;

    // 0x141310f4f: add r10, rax
    r10 = t52;

    // 0x141310f63: mov r8, r11
    r8 = v4952;

    // 0x141310f6d: mov rcx, r8
    rcx = v5024;

    // 0x141310f74: mov rax, r8
    rax = v5024;

    // 0x141310f92: mov r8, r11
    r8 = v4952;

    // 0x141310f95: mov r13, r11
    r13 = v4952;

    // 0x141310f9f: mov rcx, r8
    rcx = v5084;

    // 0x141310fa6: mov rbx, r8
    rbx = v5084;

    // 0x141310fdb: mov rbx, rax
    rbx = v5153;

    // 0x141310fe5: imul r10, r15
    r10 = t53;

    // 0x141310fe9: mov r11, qword ptr [rbp - 0x30]
    r11 = v2923;

    // 0x141310ff0: mov r8, qword ptr [rbp - 0x68]
    r8 = v2846;

    // 0x141310ff7: lea rax, [rdi + r10]
    rax = t54;

    // 0x141310fff: lea rdx, [rax + r14]
    rdx = t55;

    // 0x14131100d: sub rax, rdx
    rax = t56;

    // 0x14131102e: mov r15, r13
    r15 = v5075;

    // 0x141311038: mov rcx, r15
    rcx = v5259;

    // 0x141311046: mov r12, r15
    r12 = v5259;

    // 0x14131107e: mov r15, r11
    r15 = v5343;

    // 0x14131108b: mov rbx, r13
    rbx = v5075;

    // 0x141311095: mov rcx, rbx
    rcx = v5363;

    // 0x14131109c: mov r12, rbx
    r12 = v5363;

    // 0x1413110b7: mov r9, r12
    r9 = v5403;

    // 0x1413110c0: sub r9, r10
    r9 = t57;

    // 0x1413110c3: sub r9, rax
    r9 = v5439;

    // 0x1413110d0: add rcx, r9
    rcx = t58;

    // 0x1413110d6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2904;

    // 0x1413110e8: add r14, qword ptr [rbp - 0x28]
    r14 = t59;

    // 0x1413110ec: add rdx, rax
    rdx = v5203;

    // 0x1413110ef: add r14, rax
    r14 = v5491;

    // 0x1413110fa: add rdx, rcx
    rdx = v5499;

    // 0x1413110fd: add r14, rcx
    r14 = v5507;

    // 0x14131110a: sub rax, rdx
    rax = t60;

    // 0x141311118: add rdx, rax
    rdx = v5530;

    // 0x14131111b: add r14, rax
    r14 = v5538;

    // 0x141311128: add rcx, r14
    rcx = t61;

    // 0x141311133: neg rdx
    rdx = t62;

    // 0x141311140: add rax, rdx
    rax = t63;

    // 0x141311143: add rax, 0x3b6e8
    rax = t64;

    // 0x14131114d: add rcx, rax
    rcx = v5591;

    // 0x14131115e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2936;

    // 0x141311162: imul rsi, rcx
    rsi = t65;

    // 0x141311166: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3955;

    // 0x14131116a: add rsi, rdi
    rsi = t66;

    // 0x14131116d: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4107;

    // 0x141311174: or r13, qword ptr [rbp - 0x98]
    r13 = v5679;

    // 0x14131117f: imul r13, rsi
    r13 = v5671;

    // 0x141311183: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4816;

    // 0x141311187: or rdx, qword ptr [rbp - 0x50]
    rdx = v5703;

    // 0x141311192: mov rax, qword ptr [rbp - 0x60]
    rax = v4860;

    // 0x141311196: or rax, rdx
    rax = t67;

    // 0x141311199: or rax, r15
    rax = v5725;

    // 0x14131119c: sub rdi, r13
    rdi = t68;

    // 0x1413111a6: add rcx, rdi
    rcx = t69;

    // 0x1413111a9: imul rcx, rax
    rcx = t70;

    // 0x1413111b1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3054;

    // 0x1413111b8: mov rdx, rcx
    rdx = v5781;

    // 0x1413111bb: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3080;

    // 0x1413111c2: sub rdx, rbx
    rdx = t71;

    // 0x1413111c5: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5787;

    // 0x1413111d1: lea rdi, [rdx + rbx]
    rdi = t72;

    // 0x1413111d5: mov rax, rdi
    rax = v5810;

    // 0x1413111d8: mov r14, qword ptr [rbp - 0x108]
    r14 = v3007;

    // 0x1413111df: or rax, r14
    rax = t73;

    // 0x1413111e2: lea r12, [rdi + r14]
    r12 = t74;

    // 0x1413111e6: mov r11, r12
    r11 = v5823;

    // 0x1413111e9: sub r12, rax
    r12 = t75;

    // 0x1413111ec: mov r15, r12
    r15 = v5827;

    // 0x1413111ef: lea r10d, [rdi + 1]
    r10 = t76;

    // 0x1413111fa: lea r8, [r10 + r12]
    r8 = t77;

    // 0x1413111fe: and r12d, r10d
    r12 = t78;

    // 0x141311201: mov r9, r8
    r9 = v5851;

    // 0x141311204: sub r8, r12
    r8 = t79;

    // 0x141311207: mov rdx, rbx
    rdx = v5785;

    // 0x14131120e: mov rax, rcx
    rax = v5781;

    // 0x141311211: shr rax, 0x22
    rax = t80;

    // 0x141311215: sub eax, edx
    rax = t81;

    // 0x141311217: imul eax, dword ptr [rbp - 0x18]
    rax = t81;

    // 0x14131121b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3935;

    // 0x141311230: mov rcx, rdi
    rcx = v5810;

    // 0x141311233: and rcx, rbx
    rcx = t82;

    // 0x141311236: and r11, rbx
    r11 = t83;

    // 0x141311239: and r15, rbx
    r15 = t84;

    // 0x14131123c: and r9, rbx
    r9 = t85;

    // 0x14131123f: shr r14, 0x22
    r14 = t86;

    // 0x141311248: seta dil
    rdi = t87;

    // 0x14131124c: add eax, edx
    rax = t88;

    // 0x14131124e: mov ecx, eax
    rcx = t88;

    // 0x141311250: or ecx, r14d
    rcx = t89;

    // 0x141311258: seta dl
    rdx = t90;

    // 0x14131125b: and r8, rbx
    r8 = t91;

    // 0x141311261: adc edx, ecx
    rdx = t92;

    // 0x141311263: add eax, r14d
    rax = t93;

    // 0x141311269: adc eax, edi
    rax = t94;

    // 0x14131126b: sub eax, edx
    rax = t95;

    // 0x14131126d: add r8, qword ptr [rbp - 0xc0]
    r8 = t96;

    // 0x141311274: shl rax, 0x22
    rax = t97;

    // 0x141311278: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5766;

    // 0x14131127c: sub r8, rcx
    r8 = t98;

    // 0x14131127f: add r8, rax
    r8 = t99;

    // 0x141311294: sub rsi, r13
    rsi = t100;

    // 0x141311297: sub rsi, rcx
    rsi = t101;

    // 0x14131129a: add r13, rax
    r13 = t102;

    // 0x14131129d: add r13, rcx
    r13 = t103;

    // 0x1413112a0: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5556;

    // 0x1413112a8: sub rsi, r8
    rsi = v6136;

    // 0x1413112ab: add r13, r8
    r13 = v6152;

    // 0x1413112ae: mov r9, qword ptr [rbp - 0x10]
    r9 = v5599;

    // 0x1413112b6: add r13, rsi
    r13 = v6174;

    // 0x1413112c3: mov r15, qword ptr [rbp - 0x68]
    r15 = v2846;

    // 0x1413112d7: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3037;

    // 0x1413112db: mov r8, qword ptr [rbp - 0x120]
    r8 = v2994;

    // 0x1413112e2: sub r8, rdi
    r8 = v6219;

    // 0x1413112e5: mov r11, qword ptr [rbp - 0x28]
    r11 = v5681;

    // 0x1413112e9: mov rdx, r11
    rdx = v6229;

    // 0x1413112f0: mov r14, qword ptr [rbp - 0x60]
    r14 = v4860;

    // 0x1413112f4: or rdx, r14
    rdx = t104;

    // 0x1413112f7: imul rdx, r8
    rdx = t105;

    // 0x1413112fb: lea rcx, [rdx + rdi]
    rcx = v6249;

    // 0x1413112ff: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3022;

    // 0x141311306: sub rsi, rcx
    rsi = t106;

    // 0x141311309: add rax, rsi
    rax = t107;

    // 0x14131130c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5350;

    // 0x141311310: mov r12, qword ptr [rbp - 0x50]
    r12 = v5215;

    // 0x141311314: or rsi, r12
    rsi = v6275;

    // 0x14131131b: sub r10, rcx
    r10 = t108;

    // 0x14131131e: add rcx, rax
    rcx = v6253;

    // 0x141311321: sub r10, rax
    r10 = v6288;

    // 0x141311324: add rax, rdx
    rax = v6249;

    // 0x141311327: mov rdx, r8
    rdx = v6221;

    // 0x14131132a: sub rdx, rax
    rdx = t109;

    // 0x141311331: add rcx, r10
    rcx = v6296;

    // 0x141311334: sub rdx, r10
    rdx = v6322;

    // 0x141311337: mov r8, r9
    r8 = v6182;

    // 0x14131133e: add rdx, rcx
    rdx = v6334;

    // 0x141311341: mov r9, rdx
    r9 = v6356;

    // 0x14131134e: mov rsi, r15
    rsi = v6198;

    // 0x141311354: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3024;

    // 0x14131135b: sub rdx, rax
    rdx = t110;

    // 0x141311368: add rcx, rdx
    rcx = t111;

    // 0x14131136b: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5319;

    // 0x14131137d: mov rsi, r8
    rsi = v6350;

    // 0x141311380: or rsi, rbx
    rsi = v6160;

    // 0x141311391: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2673;

    // 0x141311398: mov r10, qword ptr [rbp - 0x80]
    r10 = v5642;

    // 0x1413113b2: or rdx, rsi
    rdx = v6488;

    // 0x1413113b5: imul rdx, rcx
    rdx = v6389;

    // 0x1413113c6: add rcx, rdx
    rcx = t112;

    // 0x1413113da: mov rsi, rdi
    rsi = v6217;

    // 0x1413113dd: mov rax, rdi
    rax = v6217;

    // 0x1413113e4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3955;

    // 0x1413113e8: add rax, rdi
    rax = v6540;

    // 0x1413113eb: imul rax, r11
    rax = v6542;

    // 0x1413113ef: mov rbx, r11
    rbx = v6229;

    // 0x1413113f2: mov r10, qword ptr [rbp - 0x18]
    r10 = v5904;

    // 0x1413113f6: mov rdx, r10
    rdx = v6556;

    // 0x141311406: add rsi, r9
    rsi = v6568;

    // 0x14131140c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3067;

    // 0x141311410: mov r11, rdi
    r11 = v6540;

    // 0x14131141d: mov r8, qword ptr [rbp - 0x118]
    r8 = v3583;

    // 0x141311428: mov rcx, r14
    rcx = v6240;

    // 0x14131142b: mov r13, qword ptr [rbp - 0x58]
    r13 = v4816;

    // 0x14131142f: or rcx, r13
    rcx = t113;

    // 0x141311436: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3223;

    // 0x141311443: sub rdi, rcx
    rdi = v6637;

    // 0x141311446: sub rsi, rcx
    rsi = v6578;

    // 0x14131144c: sub rdx, rcx
    rdx = v6661;

    // 0x14131144f: add r8, r11
    r8 = v6588;

    // 0x141311455: sub r8, rcx
    r8 = v6685;

    // 0x14131145c: add rax, rcx
    rax = v6623;

    // 0x141311463: mov rcx, rsi
    rcx = v6653;

    // 0x141311466: sub rcx, rdi
    rcx = v6721;

    // 0x141311469: sub rdx, rdi
    rdx = v6669;

    // 0x14131146c: sub r8, rdi
    r8 = v6693;

    // 0x14131146f: add rax, rdi
    rax = v6717;

    // 0x141311477: sub rdx, rcx
    rdx = v6731;

    // 0x14131147a: mov rsi, r8
    rsi = v6739;

    // 0x14131147d: sub rsi, rcx
    rsi = v6767;

    // 0x141311480: add rax, rcx
    rax = v6755;

    // 0x141311483: mov rcx, rdx
    rcx = v6759;

    // 0x14131148b: sub rsi, rcx
    rsi = v6769;

    // 0x14131148e: add rax, rcx
    rax = v6787;

    // 0x141311496: add rax, rsi
    rax = v6807;

    // 0x1413114a0: mov rsi, r15
    rsi = v6435;

    // 0x1413114ad: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3054;

    // 0x1413114b4: mov rdi, rcx
    rdi = v6834;

    // 0x1413114b7: imul rdi, rax
    rdi = t114;

    // 0x1413114bb: mov rax, r11
    rax = v6588;

    // 0x1413114be: add rdi, r11
    rdi = t115;

    // 0x1413114c1: imul rdi, rbx
    rdi = v6844;

    // 0x1413114cf: imul r8, rcx
    r8 = t116;

    // 0x1413114d3: mov r12, r10
    r12 = v6556;

    // 0x1413114d6: sub r12, rdi
    r12 = t117;

    // 0x1413114d9: add r12, rcx
    r12 = t118;

    // 0x1413114dc: add r8, r11
    r8 = t119;

    // 0x1413114df: sub r8, rdi
    r8 = t120;

    // 0x1413114e2: imul r8, r13
    r8 = v6888;

    // 0x1413114e6: sub r12, r8
    r12 = t121;

    // 0x1413114e9: add r12, r9
    r12 = t122;

    // 0x1413114f0: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5705;

    // 0x1413114fa: mov r14, rbx
    r14 = v6554;

    // 0x141311507: imul rbx, rcx
    rbx = v6938;

    // 0x14131150b: mov rdx, r12
    rdx = v6908;

    // 0x14131150e: mov r9, qword ptr [rbp - 0x60]
    r9 = v4860;

    // 0x141311512: imul rdx, r9
    rdx = t123;

    // 0x141311523: imul rcx, r13
    rcx = v6954;

    // 0x14131153f: imul rcx, r9
    rcx = t124;

    // 0x141311547: mov r12, qword ptr [rbp - 0x30]
    r12 = v5350;

    // 0x14131154b: or r9, r12
    r9 = v6946;

    // 0x14131154e: or r9, r11
    r9 = t125;

    // 0x141311551: mov rbx, qword ptr [rbp - 0xa8]
    rbx = t126;

    // 0x141311558: imul r9, rbx
    r9 = t127;

    // 0x14131155c: mov r11, qword ptr [rbp - 0x148]
    r11 = v3052;

    // 0x141311563: add r11, rax
    r11 = t128;

    // 0x141311566: mov r10, r11
    r10 = v7045;

    // 0x141311569: sub r10, r9
    r10 = t129;

    // 0x14131156c: mov r15, qword ptr [rbp - 0x38]
    r15 = v5556;

    // 0x141311574: sub rbx, r9
    rbx = t130;

    // 0x141311577: sub rbx, r10
    rbx = v7069;

    // 0x14131157a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6109;

    // 0x14131157e: add r9, rcx
    r9 = t131;

    // 0x141311581: add r9, r10
    r9 = v7087;

    // 0x141311584: mov r13, qword ptr [rbp - 0x10]
    r13 = v5599;

    // 0x14131158c: add r9, rbx
    r9 = v7095;

    // 0x141311596: mov r9, qword ptr [rbp - 0x88]
    r9 = v3080;

    // 0x14131159d: mov rbx, rax
    rbx = v6842;

    // 0x1413115a3: add r9, qword ptr [rbp - 0xf8]
    r9 = t132;

    // 0x1413115aa: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5810;

    // 0x1413115bb: imul r10, rax
    r10 = t133;

    // 0x1413115bf: add r10, rbx
    r10 = t134;

    // 0x1413115c2: mov rax, r11
    rax = v7045;

    // 0x1413115c5: sub rax, rdi
    rax = t135;

    // 0x1413115c8: sub r9, rdi
    r9 = t136;

    // 0x1413115cb: sub r10, rdi
    r10 = t137;

    // 0x1413115ce: add rdi, rcx
    rdi = t138;

    // 0x1413115d1: sub rax, r8
    rax = t139;

    // 0x1413115d4: sub r9, r8
    r9 = t140;

    // 0x1413115d7: sub r10, r8
    r10 = t141;

    // 0x1413115da: add rdi, r8
    rdi = t142;

    // 0x1413115dd: sub rax, rdx
    rax = t143;

    // 0x1413115e0: mov r8, qword ptr [rbp - 0x18]
    r8 = v6908;

    // 0x1413115e4: sub r8, rdx
    r8 = t144;

    // 0x1413115e7: sub r9, rdx
    r9 = t145;

    // 0x1413115ea: sub r10, rdx
    r10 = t146;

    // 0x1413115ed: add rdi, rdx
    rdi = t147;

    // 0x1413115f5: sub r8, rax
    r8 = v7240;

    // 0x1413115f8: sub r9, rax
    r9 = v7248;

    // 0x1413115fb: sub r10, rax
    r10 = v7256;

    // 0x1413115fe: add rdi, rax
    rdi = v7264;

    // 0x141311601: mov rcx, r12
    rcx = v7021;

    // 0x141311608: sub r9, r8
    r9 = v7284;

    // 0x14131160b: sub r10, r8
    r10 = v7292;

    // 0x14131160e: add rdi, r8
    rdi = v7300;

    // 0x141311611: mov rbx, r15
    rbx = v7063;

    // 0x141311618: sub r10, r9
    r10 = v7322;

    // 0x14131161b: add rdi, r9
    rdi = v7330;

    // 0x141311622: add rdi, r10
    rdi = v7352;

    // 0x14131162c: mov r13, rsi
    r13 = v6830;

    // 0x141311639: mov r11, qword ptr [rbp - 0x68]
    r11 = v2846;

    // 0x141311640: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3022;

    // 0x14131164b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2831;

    // 0x141311652: mov rdx, rsi
    rdx = v7400;

    // 0x14131166c: imul r8, qword ptr [rbp - 0xa0]
    r8 = v7422;

    // 0x141311685: mov r10, rdx
    r10 = v7404;

    // 0x141311696: add r9, r8
    r9 = v7430;

    // 0x1413116bc: mov r15, qword ptr [rbp - 0x58]
    r15 = v4816;

    // 0x1413116c0: imul rdi, r15
    rdi = v7509;

    // 0x1413116db: sub r8, r10
    r8 = v7545;

    // 0x1413116f5: sub rdx, r10
    rdx = v7579;

    // 0x1413116f8: sub rdx, r11
    rdx = v7591;

    // 0x141311708: add r10, rax
    r10 = v7523;

    // 0x14131170b: add r10, r11
    r10 = v7617;

    // 0x14131171b: mov r11, qword ptr [rbp - 0x10]
    r11 = v5599;

    // 0x141311723: add rax, rdi
    rax = v7635;

    // 0x14131173a: imul rax, r15
    rax = v7670;

    // 0x14131173e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5403;

    // 0x14131174b: mov rdi, rdx
    rdi = v7692;

    // 0x14131175f: add rdx, rax
    rdx = v7678;

    // 0x14131176a: mov rdi, rsi
    rdi = v7400;

    // 0x141311784: add rdx, rax
    rdx = v7754;

    // 0x14131178e: mov r10, qword ptr [rbp - 0x28]
    r10 = v6977;

    // 0x141311792: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7006;

    // 0x141311796: sub r10, rsi
    r10 = t148;

    // 0x1413117a3: add rax, r10
    rax = t149;

    // 0x1413117ab: sub r10, rax
    r10 = v7789;

    // 0x1413117b8: add rdx, r10
    rdx = t150;

    // 0x1413117bf: sub r10, rdx
    r10 = v7811;

    // 0x1413117cc: add rdi, r10
    rdi = t151;

    // 0x1413117dd: imul r14, r8
    r14 = v7855;

    // 0x1413117e1: sub r10, rdi
    r10 = v7833;

    // 0x1413117e4: add r10, r8
    r10 = t152;

    // 0x1413117f2: add r14, rsi
    r14 = t153;

    // 0x1413117f5: add r14, rax
    r14 = v7897;

    // 0x1413117f8: add r14, rdx
    r14 = v7905;

    // 0x1413117fb: add r14, rdi
    r14 = v7913;

    // 0x1413117fe: add r14, r10
    r14 = v7921;

    // 0x14131180b: add rax, r14
    rax = t154;

    // 0x14131180e: add rax, qword ptr [rbp - 0x80]
    rax = t155;

    // 0x141311812: mov r12, r13
    r12 = v7383;

    // 0x14131181c: pop rbp
    rbp = v2057;

    // 0x140a287c3: mov rbp, rsp
    rbp = v7970;

    // 0x140a287cd: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140a287d5: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140a287dd: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140a287e9: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v7766;

    // 0x140a28803: mov r10, rcx
    r10 = v8028;

    // 0x140a2881a: mov rcx, rdx
    rcx = v7996;

    // 0x140a28830: imul rax, r10
    rax = v8063;

    // 0x140a28838: mov rbx, r10
    rbx = v8030;

    // 0x140a28879: imul r10, rcx
    r10 = v8167;

    // 0x140a2889a: mov r11, rsi
    r11 = v7992;

    // 0x140a2889d: xor r11, r9
    r11 = t156;

    // 0x140a288a0: imul r11, r9
    r11 = t157;

    // 0x140a288a4: mov rcx, r11
    rcx = v8215;

    // 0x140a288a7: shr rcx, 0x3c
    rcx = t158;

    // 0x140a288ab: mov r14, r11
    r14 = v8215;

    // 0x140a288ae: shr r14, 0x20
    r14 = t159;

    // 0x140a288b2: shr r14, cl
    r14 = t160;

    // 0x140a288c2: xor r14, r11
    r14 = t161;

    // 0x140a288c5: imul r14, r9
    r14 = t162;

    // 0x140a288d3: mov r9, rsi
    r9 = v7992;

    // 0x140a288d6: xor r9, rax
    r9 = t163;

    // 0x140a288d9: imul r9, rax
    r9 = t164;

    // 0x140a288dd: mov rcx, r9
    rcx = v8276;

    // 0x140a288e0: shr rcx, 0x3c
    rcx = t165;

    // 0x140a288e4: mov r11, r9
    r11 = v8276;

    // 0x140a288e7: shr r11, 0x20
    r11 = t166;

    // 0x140a288eb: shr r11, cl
    r11 = t167;

    // 0x140a288ee: xor r11, r9
    r11 = t168;

    // 0x140a288f1: imul r11, rax
    r11 = t169;

    // 0x140a288f8: imul rdx, rbx
    rdx = v8246;

    // 0x140a288fc: xor r11, r14
    r11 = t170;

    // 0x140a2890c: xor rax, r11
    rax = t171;

    // 0x140a28913: setne r15b
    r15 = t172;

    // 0x140a28921: mov r9, rsi
    r9 = v7992;

    // 0x140a28928: xor r9, rax
    r9 = t173;

    // 0x140a2892b: imul r9, rax
    r9 = t174;

    // 0x140a2892f: mov rcx, r9
    rcx = v8386;

    // 0x140a28932: shr rcx, 0x3c
    rcx = t175;

    // 0x140a28936: mov r11, r9
    r11 = v8386;

    // 0x140a28939: shr r11, 0x20
    r11 = t176;

    // 0x140a2893d: shr r11, cl
    r11 = t177;

    // 0x140a28940: xor r11, r9
    r11 = t178;

    // 0x140a28943: imul r11, rax
    r11 = t179;

    // 0x140a28947: xor r11, r14
    r11 = t180;

    // 0x140a28956: xor rax, r11
    rax = t181;

    // 0x140a2895d: setne cl
    rcx = t182;

    // 0x140a2896e: mov r9, rsi
    r9 = v7992;

    // 0x140a28971: xor r9, rax
    r9 = t183;

    // 0x140a28974: imul r9, rax
    r9 = t184;

    // 0x140a28978: mov rcx, r9
    rcx = v8484;

    // 0x140a2897b: shr rcx, 0x3c
    rcx = t185;

    // 0x140a2897f: mov r11, r9
    r11 = v8484;

    // 0x140a28982: shr r11, 0x20
    r11 = t186;

    // 0x140a28986: shr r11, cl
    r11 = t187;

    // 0x140a28989: xor r11, r9
    r11 = t188;

    // 0x140a2898c: imul r11, rax
    r11 = t189;

    // 0x140a28990: xor r11, r14
    r11 = t190;

    // 0x140a289a5: sete cl
    rcx = t191;

    // 0x140a289ac: setne r9b
    r9 = t192;

    // 0x140a289c4: mov r8, qword ptr [r12 + 0x30]
    r8 = v6364;

    // 0x140a289da: mov rax, r8
    rax = v8589;

    // 0x140a289dd: xor rax, r12
    rax = t193;

    // 0x140a289e0: imul rax, r12
    rax = t194;

    // 0x140a289e4: mov rcx, rax
    rcx = v8613;

    // 0x140a289e7: shr rcx, 0x3c
    rcx = t195;

    // 0x140a289eb: mov r11, rax
    r11 = v8613;

    // 0x140a289ee: shr r11, 0x20
    r11 = t196;

    // 0x140a289f2: shr r11, cl
    r11 = t197;

    // 0x140a289f5: xor r11, rax
    r11 = t198;

    // 0x140a28a02: mov rsi, r8
    rsi = v8589;

    // 0x140a28a05: xor rsi, rax
    rsi = t199;

    // 0x140a28a08: imul rsi, rax
    rsi = t200;

    // 0x140a28a0c: mov rcx, rsi
    rcx = v8660;

    // 0x140a28a0f: shr rcx, 0x3c
    rcx = t201;

    // 0x140a28a13: mov rbx, rsi
    rbx = v8660;

    // 0x140a28a16: shr rbx, 0x20
    rbx = t202;

    // 0x140a28a1a: shr rbx, cl
    rbx = t203;

    // 0x140a28a1d: imul r11, r12
    r11 = t204;

    // 0x140a28a21: xor rbx, rsi
    rbx = t205;

    // 0x140a28a24: imul rbx, rax
    rbx = t206;

    // 0x140a28a28: xor r11, rbx
    r11 = t207;

    // 0x140a28a35: mov rsi, r8
    rsi = v8589;

    // 0x140a28a3f: xor rsi, rax
    rsi = t208;

    // 0x140a28a42: imul rsi, rax
    rsi = t209;

    // 0x140a28a46: mov rcx, rsi
    rcx = v8733;

    // 0x140a28a49: shr rcx, 0x3c
    rcx = t210;

    // 0x140a28a4d: mov r12, rsi
    r12 = v8733;

    // 0x140a28a50: shr r12, 0x20
    r12 = t211;

    // 0x140a28a54: shr r12, cl
    r12 = t212;

    // 0x140a28a61: xor rcx, r11
    rcx = t213;

    // 0x140a28a64: xor r12, rsi
    r12 = t214;

    // 0x140a28a67: imul r12, rax
    r12 = t215;

    // 0x140a28a6b: xor r12, rbx
    r12 = t216;

    // 0x140a28a78: xor r11, r12
    r11 = t217;

    // 0x140a28a7b: or r11, rcx
    r11 = t218;

    // 0x140a28a88: xor r8, rax
    r8 = t219;

    // 0x140a28a8b: imul r8, rax
    r8 = t220;

    // 0x140a28a8f: mov rcx, r8
    rcx = v8814;

    // 0x140a28a92: shr rcx, 0x3c
    rcx = t221;

    // 0x140a28a96: mov r12, r8
    r12 = v8814;

    // 0x140a28a99: shr r12, 0x20
    r12 = t222;

    // 0x140a28a9d: shr r12, cl
    r12 = t223;

    // 0x140a28aa0: xor r12, r8
    r12 = t224;

    // 0x140a28aa3: imul r12, rax
    r12 = t225;

    // 0x140a28aa7: xor r12, rbx
    r12 = t226;

    // 0x140a28ab4: xor rax, r12
    rax = t227;

    // 0x140a28ac3: or rax, r11
    rax = t228;

    // 0x140a28acb: sete al
    rax = t229;

    // 0x140a28ace: and eax, r13d
    rax = t230;

    // 0x140a28ad8: or r15, r9
    r15 = t231;

    // 0x140a28adb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8460;

    // 0x140a28adf: or rsi, r15
    rsi = t232;

    // 0x140a28ae2: or rax, rcx
    rax = t233;

    // 0x140a28aec: or rsi, rax
    rsi = t234;

    // 0x140a28af3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7955;

    // 0x140a28afa: mov rax, qword ptr [rcx + 0x170]
    rax = v7364;

    // 0x140a28b01: mov r9, rsi
    r9 = v8954;

    // 0x140a28b0b: imul r9, rax
    r9 = t235;

    // 0x140a28b20: mov rsi, rax
    rsi = v8974;

    // 0x140a28b23: imul rsi, r11
    rsi = t236;

    // 0x140a28b38: mov rax, r9
    rax = v8989;

    // 0x140a28b3b: imul rax, r11
    rax = t237;

    // 0x140a28b46: add rax, rsi
    rax = t238;

    // 0x140a28b49: add rax, qword ptr [rcx + 0x158]
    rax = t239;

    // 0x140a28b57: mov rax, qword ptr [rcx + 8]
    rax = v6188;

    // 0x140a28b6f: imul rsi, rax
    rsi = t240;

    // 0x140a28b73: mov rax, qword ptr [rcx]
    rax = v6437;

    // 0x140a28b7d: mov rax, qword ptr [rcx + 0xe8]
    rax = v6511;

    // 0x140a28b8b: mov rax, qword ptr [rcx + 0xf0]
    rax = v6811;

    // 0x140a28b99: mov rax, qword ptr [rcx + 0x100]
    rax = v2055;

    // 0x140a28ba7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8071;

    // 0x140a28bab: add rsi, qword ptr [rcx + r8]
    rsi = v9091;

    // 0x140a28bc7: mov r12, qword ptr [rbp - 0x80]
    r12 = v8129;

    // 0x140a28bdb: mov r11, qword ptr [rbp - 8]
    r11 = v8116;

    // 0x140a28bdf: imul r9, r11
    r9 = v9191;

    // 0x140a28c3e: mov r8, qword ptr [rbp - 0x10]
    r8 = v8030;

    // 0x140a28c42: imul r10, r8
    r10 = v9232;

    // 0x140a28c4e: mov r15, rdx
    r15 = v9259;

    // 0x140a28c58: mov rax, rsi
    rax = v9278;

    // 0x140a28c5b: mov r13, rsi
    r13 = v9278;

    // 0x140a28c68: imul rax, r8
    rax = v9352;

    // 0x140a28c9e: imul rdx, r11
    rdx = v9426;

    // 0x140a28cc2: mov rcx, r13
    rcx = v9339;

    // 0x140a28cc8: mov r15, r8
    r15 = v9294;

    // 0x140a28ccb: imul rcx, r8
    rcx = v9475;

    // 0x140a28cdc: imul rsi, r15
    rsi = v9465;

    // 0x140a28d01: imul r13, r11
    r13 = v9541;

    // 0x140a28d25: mov r10, rcx
    r10 = v9580;

    // 0x140a28d55: mov rdx, r8
    rdx = v9497;

    // 0x140a28d5b: imul rcx, r11
    rcx = v9609;

    // 0x140a28d76: mov r8, rcx
    r8 = v9677;

    // 0x140a28db4: mov r12, rcx
    r12 = v9733;

    // 0x140a28db7: imul rdx, r15
    rdx = v9715;

    // 0x140a28dc5: mov r11, qword ptr [rbp - 0x78]
    r11 = v7992;

    // 0x140a28dc9: mov rsi, r11
    rsi = v9749;

    // 0x140a28dcc: xor rsi, rax
    rsi = t241;

    // 0x140a28dcf: imul rsi, rax
    rsi = t242;

    // 0x140a28dd3: mov rcx, rsi
    rcx = v9760;

    // 0x140a28dd6: shr rcx, 0x3c
    rcx = t243;

    // 0x140a28dda: mov r9, rsi
    r9 = v9760;

    // 0x140a28ddd: shr r9, 0x20
    r9 = t244;

    // 0x140a28de1: shr r9, cl
    r9 = t245;

    // 0x140a28deb: xor r9, rsi
    r9 = t246;

    // 0x140a28dee: imul r9, rax
    r9 = t247;

    // 0x140a28df2: xor r9, r14
    r9 = t248;

    // 0x140a28df5: mov rcx, r9
    rcx = v9819;

    // 0x140a28dfc: mov rdx, r15
    rdx = v9483;

    // 0x140a28dff: imul r10, r15
    r10 = v9588;

    // 0x140a28e2d: imul r8, r15
    r8 = v9685;

    // 0x140a28e3f: add rdx, rcx
    rdx = t249;

    // 0x140a28e44: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8442;

    // 0x140a28e48: or rcx, qword ptr [rbp - 0x30]
    rcx = t250;

    // 0x140a28e4c: sete al
    rax = t251;

    // 0x140a28e4f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8555;

    // 0x140a28e53: and edi, eax
    rdi = t252;

    // 0x140a28e63: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8589;

    // 0x140a28e6a: xor rsi, rax
    rsi = t253;

    // 0x140a28e6d: imul rsi, rax
    rsi = t254;

    // 0x140a28e71: mov rcx, rsi
    rcx = v9980;

    // 0x140a28e74: shr rcx, 0x3c
    rcx = t255;

    // 0x140a28e78: mov r8, rsi
    r8 = v9980;

    // 0x140a28e7b: shr r8, 0x20
    r8 = t256;

    // 0x140a28e7f: shr r8, cl
    r8 = t257;

    // 0x140a28e82: xor r8, rsi
    r8 = t258;

    // 0x140a28e85: imul r8, rax
    r8 = t259;

    // 0x140a28e89: xor r8, rbx
    r8 = t260;

    // 0x140a28e8c: mov rcx, r8
    rcx = v10020;

    // 0x140a28e93: imul rdx, rdi
    rdx = t261;

    // 0x140a28ea1: sub rax, rdx
    rax = t262;

    // 0x140a28ea4: imul rax, qword ptr [rbp - 0xb0]
    rax = v10046;

    // 0x140a28eac: add rax, rdx
    rax = t263;

    // 0x140a28eaf: sub rcx, rax
    rcx = t264;

    // 0x140a28ebc: add r10, rcx
    r10 = t265;

    // 0x140a28ebf: imul r10, qword ptr [rbp - 0xb8]
    r10 = t266;

    // 0x140a28ed1: mov rsi, r11
    rsi = v9749;

    // 0x140a28ed4: mov rdi, r11
    rdi = v9749;

    // 0x140a28ed7: xor rdi, rdx
    rdi = t267;

    // 0x140a28eda: imul rdi, rdx
    rdi = t268;

    // 0x140a28ede: mov rcx, rdi
    rcx = v10101;

    // 0x140a28ee1: shr rcx, 0x3c
    rcx = t269;

    // 0x140a28ee5: mov r11, rdi
    r11 = v10101;

    // 0x140a28ee8: shr r11, 0x20
    r11 = t270;

    // 0x140a28eec: shr r11, cl
    r11 = t271;

    // 0x140a28eef: add r10, rax
    r10 = t272;

    // 0x140a28ef2: xor r11, rdi
    r11 = t273;

    // 0x140a28ef5: imul r11, rdx
    r11 = t274;

    // 0x140a28f03: mov rdi, rsi
    rdi = v10090;

    // 0x140a28f06: xor rdi, rdx
    rdi = t275;

    // 0x140a28f09: imul rdi, rdx
    rdi = t276;

    // 0x140a28f0d: mov rcx, rdi
    rcx = v10160;

    // 0x140a28f10: shr rcx, 0x3c
    rcx = t277;

    // 0x140a28f14: mov rax, rdi
    rax = v10160;

    // 0x140a28f17: shr rax, 0x20
    rax = t278;

    // 0x140a28f1b: shr rax, cl
    rax = t279;

    // 0x140a28f1e: xor rax, rdi
    rax = t280;

    // 0x140a28f21: imul rax, rdx
    rax = t281;

    // 0x140a28f25: xor r11, rax
    r11 = t282;

    // 0x140a28f32: xor rdx, r11
    rdx = t283;

    // 0x140a28f3f: mov rbx, rsi
    rbx = v10090;

    // 0x140a28f42: xor rbx, rdi
    rbx = t284;

    // 0x140a28f45: imul rbx, rdi
    rbx = t285;

    // 0x140a28f49: mov rcx, rbx
    rcx = v10227;

    // 0x140a28f4c: shr rcx, 0x3c
    rcx = t286;

    // 0x140a28f50: mov r11, rbx
    r11 = v10227;

    // 0x140a28f53: shr r11, 0x20
    r11 = t287;

    // 0x140a28f57: shr r11, cl
    r11 = t288;

    // 0x140a28f5a: xor r11, rbx
    r11 = t289;

    // 0x140a28f5d: imul r11, rdi
    r11 = t290;

    // 0x140a28f61: xor r11, rax
    r11 = t291;

    // 0x140a28f6e: mov rbx, rsi
    rbx = v10090;

    // 0x140a28f71: xor rbx, rdi
    rbx = t292;

    // 0x140a28f74: imul rbx, rdi
    rbx = t293;

    // 0x140a28f78: mov rcx, rbx
    rcx = v10285;

    // 0x140a28f7b: shr rcx, 0x3c
    rcx = t294;

    // 0x140a28f7f: mov r14, rbx
    r14 = v10285;

    // 0x140a28f82: shr r14, 0x20
    r14 = t295;

    // 0x140a28f86: shr r14, cl
    r14 = t296;

    // 0x140a28f93: xor rcx, r11
    rcx = t297;

    // 0x140a28f96: or rcx, rdx
    rcx = t298;

    // 0x140a28f99: xor r14, rbx
    r14 = t299;

    // 0x140a28f9c: imul r14, rdi
    r14 = t300;

    // 0x140a28fa0: xor r14, rax
    r14 = t301;

    // 0x140a28fad: xor rdi, r14
    rdi = t302;

    // 0x140a28fb0: mov r15, qword ptr [rbp - 8]
    r15 = v8116;

    // 0x140a28fb7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8009;

    // 0x140a28fc7: sub r14, r10
    r14 = t303;

    // 0x140a28fd5: imul r14, r8
    r14 = v10372;

    // 0x140a28fdc: or rdi, rcx
    rdi = t304;

    // 0x140a28fe7: sete r8b
    r8 = t305;

    // 0x140a28feb: mov r11, r8
    r11 = v10413;

    // 0x140a28ff8: mov r9, rsi
    r9 = v10090;

    // 0x140a28ffb: xor r9, r8
    r9 = t306;

    // 0x140a28ffe: imul r9, r8
    r9 = t307;

    // 0x140a29002: mov rcx, r9
    rcx = v10428;

    // 0x140a29005: shr rcx, 0x3c
    rcx = t308;

    // 0x140a29009: mov rsi, r9
    rsi = v10428;

    // 0x140a2900c: shr rsi, 0x20
    rsi = t309;

    // 0x140a29010: shr rsi, cl
    rsi = t310;

    // 0x140a29013: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9841;

    // 0x140a2901b: and r11d, r15d
    r11 = t311;

    // 0x140a2901e: mov rbx, r11
    rbx = v10467;

    // 0x140a29025: xor rsi, r9
    rsi = t312;

    // 0x140a29028: imul rsi, r8
    rsi = t313;

    // 0x140a2902c: xor rsi, rax
    rsi = t314;

    // 0x140a29033: mov rax, rsi
    rax = v10498;

    // 0x140a29036: mov rsi, r10
    rsi = v10130;

    // 0x140a2903d: sub rax, r10
    rax = t315;

    // 0x140a29040: sub rax, r14
    rax = t316;

    // 0x140a2904d: mov r11, qword ptr [rbp - 0x88]
    r11 = v9121;

    // 0x140a29054: mov r10, r11
    r10 = v10549;

    // 0x140a29057: xor r10, r8
    r10 = v10547;

    // 0x140a2905e: mov rcx, r10
    rcx = v10560;

    // 0x140a29065: mov r9, r10
    r9 = v10560;

    // 0x140a29079: add rdi, rax
    rdi = t317;

    // 0x140a2908d: mov r8, r11
    r8 = v10549;

    // 0x140a29090: xor r8, rax
    r8 = v10610;

    // 0x140a29097: mov rcx, r8
    rcx = v10621;

    // 0x140a2909e: mov r10, r8
    r10 = v10621;

    // 0x140a290af: imul rdi, rbx
    rdi = t318;

    // 0x140a290b3: mov rax, qword ptr [rbp - 0x10]
    rax = v8030;

    // 0x140a290bb: lea r13, [r14 + rdi]
    r13 = t319;

    // 0x140a290bf: add r13, rsi
    r13 = t320;

    // 0x140a290cc: sub rdx, r13
    rdx = t321;

    // 0x140a290d6: imul rdx, rcx
    rdx = v10688;

    // 0x140a290fb: mov r10, r11
    r10 = v10549;

    // 0x140a290fe: mov rsi, r11
    rsi = v10549;

    // 0x140a29101: xor r10, r8
    r10 = v10739;

    // 0x140a29108: mov rcx, r10
    rcx = v10752;

    // 0x140a2910f: mov r11, r10
    r11 = v10752;

    // 0x140a29142: mov r10, rsi
    r10 = v10743;

    // 0x140a29145: mov rax, rsi
    rax = v10743;

    // 0x140a29148: xor r10, r8
    r10 = v10825;

    // 0x140a2914f: mov rcx, r10
    rcx = v10838;

    // 0x140a29156: mov r11, r10
    r11 = v10838;

    // 0x140a29160: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9648;

    // 0x140a29164: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9789;

    // 0x140a29168: mov r15, qword ptr [rbp - 0x60]
    r15 = v9905;

    // 0x140a29197: xor rax, r8
    rax = v10921;

    // 0x140a2919e: mov rcx, rax
    rcx = v10930;

    // 0x140a291a5: mov r11, rax
    r11 = v10930;

    // 0x140a291c9: mov rcx, r11
    rcx = v10995;

    // 0x140a291cc: sub rcx, qword ptr [rbp - 0x50]
    rcx = t322;

    // 0x140a291d0: sub rcx, r14
    rcx = t323;

    // 0x140a291d3: sub rcx, rdi
    rcx = t324;

    // 0x140a291d6: sub rcx, rdx
    rcx = t325;

    // 0x140a291d9: add r13, qword ptr [rbp - 0xa0]
    r13 = t326;

    // 0x140a291e0: add r13, rdx
    r13 = t327;

    // 0x140a291ed: add rax, r13
    rax = t328;

    // 0x140a291fa: add rcx, rdx
    rcx = t329;

    // 0x140a29201: add rax, rcx
    rax = v11065;

    // 0x140a29220: mov r12, qword ptr [rbp - 0x18]
    r12 = v7996;

    // 0x140a2924b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9951;

    // 0x140a2924f: imul r13, rdx
    r13 = t330;

    // 0x140a29253: add r13, r12
    r13 = t331;

    // 0x140a29256: sub r12, qword ptr [rbp - 0x90]
    r12 = t332;

    // 0x140a2925d: add rax, r12
    rax = t333;

    // 0x140a2926a: add r8, rax
    r8 = t334;

    // 0x140a2927b: mov r15, qword ptr [rbp - 0xe0]
    r15 = v9069;

    // 0x140a29282: imul r10, r15
    r10 = t335;

    // 0x140a29286: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v10380;

    // 0x140a2928d: imul r8, rbx
    r8 = v11206;

    // 0x140a29291: mov r11, qword ptr [rbp - 0x20]
    r11 = v8954;

    // 0x140a29295: mov rcx, r11
    rcx = v11230;

    // 0x140a29298: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9121;

    // 0x140a292ce: mov rax, qword ptr [rbp - 0x38]
    rax = v9319;

    // 0x140a292d2: lea r9, [rdi + rax]
    r9 = v11283;

    // 0x140a292d6: mov rdi, rbx
    rdi = v11224;

    // 0x140a292d9: imul r9, rbx
    r9 = v11285;

    // 0x140a292e7: imul rbx, rdx
    rbx = t336;

    // 0x140a292f5: add rax, rbx
    rax = t337;

    // 0x140a292f8: imul rax, qword ptr [rbp - 0xa8]
    rax = t338;

    // 0x140a29304: sub rbx, rax
    rbx = t339;

    // 0x140a29311: add rax, rbx
    rax = t340;

    // 0x140a29314: imul rax, rdi
    rax = v11334;

    // 0x140a2931c: or rdi, qword ptr [rbp - 8]
    rdi = t341;

    // 0x140a29320: or rcx, rdi
    rcx = t342;

    // 0x140a29323: imul rcx, r15
    rcx = t343;

    // 0x140a29327: mov rax, rcx
    rax = v11371;

    // 0x140a29334: imul rax, rdx
    rax = t344;

    // 0x140a29338: add rax, r10
    rax = t345;

    // 0x140a2933b: imul rcx, r14
    rcx = t346;

    // 0x140a2933f: imul r15, rdx
    r15 = t347;

    // 0x140a29343: mov r10, qword ptr [rbp - 0xe8]
    r10 = v9140;

    // 0x140a2934a: add r10, rcx
    r10 = t348;

    // 0x140a2934d: add r15, rcx
    r15 = t349;

    // 0x140a29350: mov rcx, r15
    rcx = v11409;

    // 0x140a29353: imul r10, qword ptr [rbp - 0x28]
    r10 = v11401;

    // 0x140a29358: add rax, r10
    rax = t350;

    // 0x140a2935b: sub rcx, r10
    rcx = t351;

    // 0x140a2935e: mov r14, qword ptr [rbp - 0xc8]
    r14 = v10966;

    // 0x140a29369: add rcx, rax
    rcx = v11423;

    // 0x140a2936c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7955;

    // 0x140a29373: mov rax, qword ptr [rbp - 0x10]
    rax = v11087;

    // 0x140a2937e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8589;

    // 0x140a29385: add rdx, r8
    rdx = t352;

    // 0x140a29388: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11119;

    // 0x140a2938c: sub rcx, rdx
    rcx = t353;

    // 0x140a29399: add rax, rcx
    rax = t354;

    // 0x140a293a6: mov r15, qword ptr [rbp - 0x40]
    r15 = v8009;

    // 0x140a293ad: add rcx, r12
    rcx = t355;

    // 0x140a293b0: imul rax, qword ptr [rbp - 8]
    rax = t356;

    // 0x140a293b5: sub rcx, r8
    rcx = t357;

    // 0x140a293b8: sub rcx, rax
    rcx = t358;

    // 0x140a293c5: add r10, rcx
    r10 = t359;

    // 0x140a293c8: add rdx, rax
    rdx = t360;

    // 0x140a293cb: add rax, r8
    rax = t361;

    // 0x140a293ce: mov r12, qword ptr [rbp - 0x28]
    r12 = v10696;

    // 0x140a293d2: imul r10, r12
    r10 = v11550;

    // 0x140a293d6: add rdx, r10
    rdx = t362;

    // 0x140a293d9: add rax, r10
    rax = t363;

    // 0x140a293dc: neg rax
    rax = t364;

    // 0x140a293e3: mov r10, r14
    r10 = v11439;

    // 0x140a293e6: add rax, rdx
    rax = v11580;

    // 0x140a293e9: mov r14, qword ptr [rbp - 0x98]
    r14 = v7955;

    // 0x140a29401: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v9108;

    // 0x140a29408: sub rax, rdx
    rax = t365;

    // 0x140a29415: add rcx, rax
    rcx = t366;

    // 0x140a29418: imul rcx, rdi
    rcx = t367;

    // 0x140a29429: sub rax, rdx
    rax = t368;

    // 0x140a2942c: sub rax, rcx
    rax = t369;

    // 0x140a29439: add r8, rax
    r8 = t370;

    // 0x140a2943c: imul r8, r12
    r8 = v11691;

    // 0x140a29440: add r8, rcx
    r8 = t371;

    // 0x140a29443: add rdx, r8
    rdx = t372;

    // 0x140a29446: neg r8
    r8 = t373;

    // 0x140a29449: mov rcx, r10
    rcx = v11608;

    // 0x140a29450: add r8, rdx
    r8 = v11711;

    // 0x140a29467: mov r8, qword ptr [rbp - 0x88]
    r8 = v9121;

    // 0x140a29472: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11236;

    // 0x140a29484: add rdx, rax
    rdx = v11763;

    // 0x140a29496: add rax, qword ptr [rbp - 0x58]
    rax = v11785;

    // 0x140a2949e: mov r10, r8
    r10 = v11797;

    // 0x140a294a1: mov r8, qword ptr [rbp - 0xd8]
    r8 = v9278;

    // 0x140a294a8: add rsi, r8
    rsi = v11803;

    // 0x140a294ab: add rsi, r11
    rsi = v11266;

    // 0x140a294b1: add r11, r10
    r11 = v11821;

    // 0x140a294ba: add r9, rdx
    r9 = v11289;

    // 0x140a294bd: mov r10, qword ptr [rbp - 8]
    r10 = v10467;

    // 0x140a294c1: imul rax, r10
    rax = t374;

    // 0x140a294c5: sub rsi, rax
    rsi = t375;

    // 0x140a294c8: sub r11, rax
    r11 = t376;

    // 0x140a294cb: add r9, rax
    r9 = t377;

    // 0x140a294ce: imul rsi, r12
    rsi = v11867;

    // 0x140a294d2: sub r11, rsi
    r11 = t378;

    // 0x140a294d5: add r9, rsi
    r9 = t379;

    // 0x140a294dc: mov r15, rcx
    r15 = v11727;

    // 0x140a294df: add r9, r11
    r9 = v11903;

    // 0x140a294f6: imul rax, qword ptr [rbp - 0x100]
    rax = t380;

    // 0x140a2950b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8974;

    // 0x140a29512: imul rdx, rcx
    rdx = t381;

    // 0x140a29516: add rax, rdx
    rax = t382;

    // 0x140a29519: mov rdx, rax
    rdx = v11964;

    // 0x140a2951c: imul rdi, qword ptr [rbp - 0xf8]
    rdi = t383;

    // 0x140a29524: mov rsi, r8
    rsi = v11803;

    // 0x140a29527: add rsi, qword ptr [rbp - 0x108]
    rsi = v9008;

    // 0x140a29538: imul rax, rcx
    rax = t384;

    // 0x140a2953c: sub rsi, rdi
    rsi = t385;

    // 0x140a2953f: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9027;

    // 0x140a29546: add rsi, rcx
    rsi = t386;

    // 0x140a29549: sub rcx, rdi
    rcx = t387;

    // 0x140a2954c: add rcx, rax
    rcx = t388;

    // 0x140a2954f: add rdi, rdx
    rdi = t389;

    // 0x140a29552: imul rsi, r12
    rsi = v12004;

    // 0x140a29556: sub rcx, rsi
    rcx = t390;

    // 0x140a29559: add rdi, rsi
    rdi = t391;

    // 0x140a29560: add rdi, rcx
    rdi = v12048;

    // 0x140a29574: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9095;

    // 0x140a2957b: add rax, rsi
    rax = t392;

    // 0x140a2957e: add rax, qword ptr [rbp - 0x80]
    rax = t393;

    // 0x140a29582: imul rax, qword ptr [rbp - 0x48]
    rax = t394;

    // 0x140a29595: sub rcx, rax
    rcx = t395;

    // 0x140a295a2: add rdx, rcx
    rdx = t396;

    // 0x140a295a5: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t397;

    // 0x140a295ad: add rdx, rax
    rdx = t398;

    // 0x140a295ba: sub rax, rdx
    rax = t399;

    // 0x140a295bd: mov rdi, r10
    rdi = v11861;

    // 0x140a295c0: imul rax, r10
    rax = t400;

    // 0x140a295c4: add rax, rdx
    rax = t401;

    // 0x140a295d1: add rcx, rax
    rcx = t402;

    // 0x140a295d4: neg rax
    rax = t403;

    // 0x140a295db: add rcx, rax
    rcx = v12168;

    // 0x140a295e5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11136;

    // 0x140a295e9: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v12207;

    // 0x140a295f1: mov rcx, qword ptr [rbp - 0x30]
    rcx = t404;

    // 0x140a295f5: sub rcx, rdx
    rcx = t405;

    // 0x140a29602: add rax, rcx
    rax = t406;

    // 0x140a29605: imul rax, qword ptr [rbp - 0xb8]
    rax = t407;

    // 0x140a2960d: lea rcx, [rdx + rax]
    rcx = t408;

    // 0x140a29611: mov r10, rdx
    r10 = v12209;

    // 0x140a29614: mov r8, qword ptr [rbp - 0x78]
    r8 = v10498;

    // 0x140a29618: sub r8, rcx
    r8 = t409;

    // 0x140a29625: add rdx, r8
    rdx = t410;

    // 0x140a29628: mov r8, qword ptr [rbp - 0x70]
    r8 = v10995;

    // 0x140a2962f: sub r8, rax
    r8 = t411;

    // 0x140a29632: imul rdx, rdi
    rdx = t412;

    // 0x140a29636: sub r8, rdx
    r8 = t413;

    // 0x140a29643: add r8, rax
    r8 = t414;

    // 0x140a29646: add rcx, rsi
    rcx = t415;

    // 0x140a29649: add rcx, rdx
    rcx = t416;

    // 0x140a29656: add rax, rcx
    rax = t417;

    // 0x140a2965d: add rax, r8
    rax = v12319;

    // 0x140a29667: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11342;

    // 0x140a2966b: sub rbx, rsi
    rbx = t418;

    // 0x140a2966e: mov rax, rdi
    rax = v12152;

    // 0x140a29671: imul rax, rbx
    rax = t419;

    // 0x140a29675: sub rbx, rax
    rbx = t420;

    // 0x140a29678: mov rcx, rax
    rcx = v12362;

    // 0x140a29685: add rax, rbx
    rax = t421;

    // 0x140a29688: imul rax, r12
    rax = v12378;

    // 0x140a2968c: sub rbx, rax
    rbx = t422;

    // 0x140a29693: add r13, qword ptr [rbp - 0x20]
    r13 = t423;

    // 0x140a29697: add r13, rsi
    r13 = t424;

    // 0x140a2969a: add r13, rcx
    r13 = t425;

    // 0x140a2969d: add r13, rax
    r13 = t426;

    // 0x140a296a0: add r13, rbx
    r13 = v12426;

    // 0x140a296ad: add rax, r13
    rax = t427;

    // 0x140a296b0: add rax, qword ptr [rbp - 0x10]
    rax = t428;

    // 0x140a296b4: mov r12, r14
    r12 = v11618;

    // 0x140a296be: pop rbp
    rbp = v7965;

    // 0x1403fe836: mov rsp, r12
    rsp = v12460;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11445;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11610;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v11733;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11917;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = v7109;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12060;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v12518;

    // 0x1401c07ec: mov rsi, r8
    rsi = v12494;

    // 0x1401c07f4: mov r15, rcx
    r15 = v12488;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9134;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v12689;

    // 0x1401c0827: imul r8, rdx
    r8 = t429;

    // 0x1401c082b: mov r13, r8
    r13 = v12699;

    // 0x1401c082e: shr r13, 0x20
    r13 = t430;

    // 0x1401c0832: mov rcx, r8
    rcx = v12699;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t431;

    // 0x1401c0839: shr r13, cl
    r13 = t432;

    // 0x1401c083c: xor r13, r8
    r13 = t433;

    // 0x1401c083f: imul r13, rdx
    r13 = t434;

    // 0x1401c0843: xor r13, rbx
    r13 = t435;

    // 0x1401c0850: imul rcx, r13
    rcx = t436;

    // 0x1401c085e: xor r14, rcx
    r14 = t437;

    // 0x1401c0861: imul r14, rax
    r14 = t438;

    // 0x1401c086f: imul rax, r13
    rax = t439;

    // 0x1401c087a: neg rax
    rax = t440;

    // 0x1401c088b: imul rax, r13
    rax = t441;

    // 0x1401c0896: neg rax
    rax = t442;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t443;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t444;

    // 0x1401c08b8: xor rbp, rax
    rbp = t445;

    // 0x1401c08bb: mov r9, rcx
    r9 = v12781;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t446;

    // 0x1401c08d0: sub rax, r12
    rax = t447;

    // 0x1401c08d3: mov r8, rbp
    r8 = v12816;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t448;
    *(uint8_t*)0x7fff001fee4e = t449;
    *(uint8_t*)0x7fff001fee4d = t450;
    *(uint8_t*)0x7fff001fee4c = t451;
    *(uint8_t*)0x7fff001fee4b = t452;
    *(uint8_t*)0x7fff001fee4a = t453;
    *(uint8_t*)0x7fff001fee49 = t454;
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
    *(uint8_t*)0x7fff001fee77 = t455;
    *(uint8_t*)0x7fff001fee76 = t456;
    *(uint8_t*)0x7fff001fee75 = t457;
    *(uint8_t*)0x7fff001fee74 = t458;
    *(uint8_t*)0x7fff001fee73 = t459;
    *(uint8_t*)0x7fff001fee72 = t460;
    *(uint8_t*)0x7fff001fee71 = t461;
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
    *(uint8_t*)0x7fff001fee97 = t462;
    *(uint8_t*)0x7fff001fee96 = t463;
    *(uint8_t*)0x7fff001fee95 = t464;
    *(uint8_t*)0x7fff001fee94 = t465;
    *(uint8_t*)0x7fff001fee93 = t466;
    *(uint8_t*)0x7fff001fee92 = t467;
    *(uint8_t*)0x7fff001fee91 = t468;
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
    *(uint8_t*)0x7fff001feecf = t469;
    *(uint8_t*)0x7fff001feece = t470;
    *(uint8_t*)0x7fff001feecd = t471;
    *(uint8_t*)0x7fff001feecc = t472;
    *(uint8_t*)0x7fff001feecb = t473;
    *(uint8_t*)0x7fff001feeca = t474;
    *(uint8_t*)0x7fff001feec9 = t475;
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
    *(uint8_t*)0x7fff001fee27 = t476;
    *(uint8_t*)0x7fff001fee26 = t477;
    *(uint8_t*)0x7fff001fee25 = t478;
    *(uint8_t*)0x7fff001fee24 = t479;
    *(uint8_t*)0x7fff001fee23 = t480;
    *(uint8_t*)0x7fff001fee22 = t481;
    *(uint8_t*)0x7fff001fee21 = t482;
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
    *(uint8_t*)0x7fff001fef2f = t483;
    *(uint8_t*)0x7fff001fef2e = t484;
    *(uint8_t*)0x7fff001fef2d = t485;
    *(uint8_t*)0x7fff001fef2c = t486;
    *(uint8_t*)0x7fff001fef2b = t487;
    *(uint8_t*)0x7fff001fef2a = t488;
    *(uint8_t*)0x7fff001fef29 = t489;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t490;
    *(uint8_t*)0x7fff001fef3e = t491;
    *(uint8_t*)0x7fff001fef3d = t492;
    *(uint8_t*)0x7fff001fef3c = t493;
    *(uint8_t*)0x7fff001fef3b = t494;
    *(uint8_t*)0x7fff001fef3a = t495;
    *(uint8_t*)0x7fff001fef39 = t496;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t497;
    *(uint8_t*)0x7fff001fef46 = t498;
    *(uint8_t*)0x7fff001fef45 = t499;
    *(uint8_t*)0x7fff001fef44 = t500;
    *(uint8_t*)0x7fff001fef43 = t501;
    *(uint8_t*)0x7fff001fef42 = t502;
    *(uint8_t*)0x7fff001fef41 = t503;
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
    *(uint8_t*)0x7fff001fef67 = t504;
    *(uint8_t*)0x7fff001fef66 = t505;
    *(uint8_t*)0x7fff001fef65 = t506;
    *(uint8_t*)0x7fff001fef64 = t507;
    *(uint8_t*)0x7fff001fef63 = t508;
    *(uint8_t*)0x7fff001fef62 = t509;
    *(uint8_t*)0x7fff001fef61 = t510;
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
    *(uint8_t*)0x7fff001fef97 = t511;
    *(uint8_t*)0x7fff001fef96 = t512;
    *(uint8_t*)0x7fff001fef95 = t513;
    *(uint8_t*)0x7fff001fef94 = t514;
    *(uint8_t*)0x7fff001fef93 = t515;
    *(uint8_t*)0x7fff001fef92 = t516;
    *(uint8_t*)0x7fff001fef91 = t517;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t518;
    *(uint8_t*)0x7fff001fef9e = t519;
    *(uint8_t*)0x7fff001fef9d = t520;
    *(uint8_t*)0x7fff001fef9c = t521;
    *(uint8_t*)0x7fff001fef9b = t522;
    *(uint8_t*)0x7fff001fef9a = t523;
    *(uint8_t*)0x7fff001fef99 = t524;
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
    *(uint8_t*)0x7fff001fefb7 = t525;
    *(uint8_t*)0x7fff001fefb6 = t526;
    *(uint8_t*)0x7fff001fefb5 = t527;
    *(uint8_t*)0x7fff001fefb4 = t528;
    *(uint8_t*)0x7fff001fefb3 = t529;
    *(uint8_t*)0x7fff001fefb2 = t530;
    *(uint8_t*)0x7fff001fefb1 = t531;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f2c3f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005ed3d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005ed4b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14005ed5d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14005ed6f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14005ed84: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1413107ea: push rbp
    *(uint8_t*)0x7fff001fee37 = t504;
    *(uint8_t*)0x7fff001fee36 = t505;
    *(uint8_t*)0x7fff001fee35 = t506;
    *(uint8_t*)0x7fff001fee34 = t507;
    *(uint8_t*)0x7fff001fee33 = t508;
    *(uint8_t*)0x7fff001fee32 = t509;
    *(uint8_t*)0x7fff001fee31 = t510;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413107f9: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x141310847: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x98c31ea53aa2d6e4;

    // 0x14131085b: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf1d66b4f8734870a;

    // 0x141310862: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2923;

    // 0x14131086b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t532;
    *(uint8_t*)0x7fff001fedee = t533;
    *(uint8_t*)0x7fff001feded = t534;
    *(uint8_t*)0x7fff001fedec = t535;
    *(uint8_t*)0x7fff001fedeb = t536;
    *(uint8_t*)0x7fff001fedea = t537;
    *(uint8_t*)0x7fff001fede9 = t538;
    *(uint64_t*)0x7fff001fede8 = v2936;

    // 0x141310879: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf1d66b4f87348709;

    // 0x141310898: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t539;
    *(uint8_t*)0x7fff001fed16 = t540;
    *(uint8_t*)0x7fff001fed15 = t541;
    *(uint8_t*)0x7fff001fed14 = t542;
    *(uint8_t*)0x7fff001fed13 = t543;
    *(uint8_t*)0x7fff001fed12 = t544;
    *(uint8_t*)0x7fff001fed11 = t545;
    *(uint64_t*)0x7fff001fed10 = v2994;

    // 0x1413108a4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t546;
    *(uint8_t*)0x7fff001fed2e = t547;
    *(uint8_t*)0x7fff001fed2d = t548;
    *(uint8_t*)0x7fff001fed2c = t549;
    *(uint8_t*)0x7fff001fed2b = t550;
    *(uint8_t*)0x7fff001fed2a = t551;
    *(uint8_t*)0x7fff001fed29 = t552;
    *(uint64_t*)0x7fff001fed28 = v3007;

    // 0x1413108c3: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t553;
    *(uint8_t*)0x7fff001fed0e = t554;
    *(uint8_t*)0x7fff001fed0d = t555;
    *(uint8_t*)0x7fff001fed0c = t556;
    *(uint8_t*)0x7fff001fed0b = t557;
    *(uint8_t*)0x7fff001fed0a = t558;
    *(uint8_t*)0x7fff001fed09 = t559;
    *(uint64_t*)0x7fff001fed08 = v3024;

    // 0x1413108d2: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3037;

    // 0x1413108ee: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t560;
    *(uint8_t*)0x7fff001feda6 = t561;
    *(uint8_t*)0x7fff001feda5 = t562;
    *(uint8_t*)0x7fff001feda4 = t563;
    *(uint8_t*)0x7fff001feda3 = t564;
    *(uint8_t*)0x7fff001feda2 = t565;
    *(uint8_t*)0x7fff001feda1 = t566;
    *(uint64_t*)0x7fff001feda0 = v3054;

    // 0x1413108fd: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3067;

    // 0x141310909: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3080;

    // 0x141310923: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t567;
    *(uint8_t*)0x7fff001fed8e = t568;
    *(uint8_t*)0x7fff001fed8d = t569;
    *(uint8_t*)0x7fff001fed8c = t570;
    *(uint8_t*)0x7fff001fed8b = t571;
    *(uint8_t*)0x7fff001fed8a = t572;
    *(uint8_t*)0x7fff001fed89 = t573;
    *(uint64_t*)0x7fff001fed88 = v3102;

    // 0x141310934: mov qword ptr [r10 + rcx], r9
    *(uint8_t*)0x7fff001fece7 = t574;
    *(uint8_t*)0x7fff001fece6 = t575;
    *(uint8_t*)0x7fff001fece5 = t576;
    *(uint8_t*)0x7fff001fece4 = t577;
    *(uint8_t*)0x7fff001fece3 = t578;
    *(uint8_t*)0x7fff001fece2 = t579;
    *(uint8_t*)0x7fff001fece1 = t580;
    *(uint64_t*)0x7fff001fece0 = v3050;

    // 0x14131098e: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x1b;
    *(uint8_t*)0x7fff001fecfc = 0x51;
    *(uint8_t*)0x7fff001fecfb = 0x77;
    *(uint8_t*)0x7fff001fecfa = 0x9c;
    *(uint8_t*)0x7fff001fecf9 = 0xc2;
    *(uint64_t*)0x7fff001fecf8 = v3223;

    // 0x14131099f: mov qword ptr [rcx + r10], rbx
    *(uint64_t*)0x7fff001fece0 = v3223;

    // 0x1413109e9: mov qword ptr [r10 + rcx], r9
    *(uint64_t*)0x7fff001fece0 = v3320;

    // 0x141310a2d: mov dword ptr [r8 + rcx], edi
    *(uint32_t*)0x7fff001fece0 = 0xd2418838;

    // 0x141310a58: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t581;
    *(uint8_t*)0x7fff001fecee = t582;
    *(uint8_t*)0x7fff001feced = t583;
    *(uint8_t*)0x7fff001fecec = t584;
    *(uint8_t*)0x7fff001feceb = t585;
    *(uint8_t*)0x7fff001fecea = t586;
    *(uint8_t*)0x7fff001fece9 = t587;
    *(uint64_t*)0x7fff001fece8 = v3052;

    // 0x141310a75: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x118fdb9;

    // 0x141310a86: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3499;

    // 0x141310ab7: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v3568;

    // 0x141310ac1: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3583;

    // 0x141310ac8: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3022;

    // 0x141310af2: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2904;

    // 0x141310b26: mov qword ptr [rsi + rdi], r9
    *(uint8_t*)0x7fff001fece7 = 0x39;
    *(uint8_t*)0x7fff001fece6 = 0x77;
    *(uint8_t*)0x7fff001fece5 = 0xbd;
    *(uint8_t*)0x7fff001fece4 = 0x1d;
    *(uint8_t*)0x7fff001fece3 = 0x22;
    *(uint8_t*)0x7fff001fece2 = 0x5d;
    *(uint8_t*)0x7fff001fece1 = 0x64;
    *(uint64_t*)0x7fff001fece0 = v3672;

    // 0x141310be5: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3935;

    // 0x141310bf6: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3955;

    // 0x141310bfa: add qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t588;
    *(uint8_t*)0x7fff001fed8e = t589;
    *(uint8_t*)0x7fff001fed8d = t590;
    *(uint8_t*)0x7fff001fed8c = t591;
    *(uint8_t*)0x7fff001fed8b = t592;
    *(uint8_t*)0x7fff001fed8a = t593;
    *(uint8_t*)0x7fff001fed89 = t594;
    *(uint64_t*)0x7fff001fed88 = t126;

    // 0x141310c04: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x53;
    *(uint8_t*)0x7fff001fecf6 = 0x4e;
    *(uint8_t*)0x7fff001fecf5 = 0x90;
    *(uint8_t*)0x7fff001fecf4 = 0x32;
    *(uint8_t*)0x7fff001fecf3 = 0xb7;
    *(uint8_t*)0x7fff001fecf2 = 0x49;
    *(uint8_t*)0x7fff001fecf1 = 0xe8;
    *(uint64_t*)0x7fff001fecf0 = v3991;

    // 0x141310c5a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141310c6a: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4107;

    // 0x141310d5b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5c213aa7de391193;

    // 0x141310d6b: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4404;

    // 0x141310da1: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x91;
    *(uint8_t*)0x7fff001fed06 = 0xf3;
    *(uint8_t*)0x7fff001fed05 = 0x80;
    *(uint8_t*)0x7fff001fed04 = 0xcd;
    *(uint8_t*)0x7fff001fed03 = 0x10;
    *(uint8_t*)0x7fff001fed02 = 0x35;
    *(uint8_t*)0x7fff001fed01 = 0x7f;
    *(uint64_t*)0x7fff001fed00 = v4475;

    // 0x141310dcb: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2846;

    // 0x141310dcf: cmp r13, rax
    *(bytes<0>*)<sym> = 0x166e040c062f1028;

    // 0x141310ec1: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4816;

    // 0x141310ee3: and r15d, ebx
    *(bytes<0>*)<sym> = t595;

    // 0x141310ee6: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t596;
    *(uint8_t*)0x7fff001fedd6 = t597;
    *(uint8_t*)0x7fff001fedd5 = t598;
    *(uint8_t*)0x7fff001fedd4 = t599;
    *(uint8_t*)0x7fff001fedd3 = t600;
    *(uint8_t*)0x7fff001fedd2 = t601;
    *(uint8_t*)0x7fff001fedd1 = t602;
    *(uint64_t*)0x7fff001fedd0 = v4860;

    // 0x141310fbd: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v5115;

    // 0x141310fde: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5153;

    // 0x141310ffb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t603;
    *(uint8_t*)0x7fff001fee0e = t604;
    *(uint8_t*)0x7fff001fee0d = t605;
    *(uint8_t*)0x7fff001fee0c = t606;
    *(uint8_t*)0x7fff001fee0b = t607;
    *(uint8_t*)0x7fff001fee0a = t608;
    *(uint8_t*)0x7fff001fee09 = t609;
    *(uint64_t*)0x7fff001fee08 = v5190;

    // 0x141311013: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5215;

    // 0x14131103f: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x141311067: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5319;

    // 0x1413110b0: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v5403;

    // 0x1413110f2: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v5350;

    // 0x141311110: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5556;

    // 0x14131112f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5599;

    // 0x141311150: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t610;
    *(uint8_t*)0x7fff001fedb6 = t611;
    *(uint8_t*)0x7fff001fedb5 = t612;
    *(uint8_t*)0x7fff001fedb4 = t613;
    *(uint8_t*)0x7fff001fedb3 = t614;
    *(uint8_t*)0x7fff001fedb2 = t615;
    *(uint8_t*)0x7fff001fedb1 = t616;
    *(uint64_t*)0x7fff001fedb0 = v5642;

    // 0x14131117b: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v5681;

    // 0x14131118b: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5705;

    // 0x14131119f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t617;
    *(uint8_t*)0x7fff001fed76 = t618;
    *(uint8_t*)0x7fff001fed75 = t619;
    *(uint8_t*)0x7fff001fed74 = t620;
    *(uint8_t*)0x7fff001fed73 = t621;
    *(uint8_t*)0x7fff001fed72 = t622;
    *(uint8_t*)0x7fff001fed71 = t623;
    *(uint64_t*)0x7fff001fed70 = v5739;

    // 0x1413111ad: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t624;
    *(uint8_t*)0x7fff001fedee = t625;
    *(uint8_t*)0x7fff001feded = t626;
    *(uint8_t*)0x7fff001fedec = t627;
    *(uint8_t*)0x7fff001fedeb = t628;
    *(uint8_t*)0x7fff001fedea = t629;
    *(uint8_t*)0x7fff001fede9 = t630;
    *(uint64_t*)0x7fff001fede8 = v5766;

    // 0x1413111ca: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t631;
    *(uint8_t*)0x7fff001fed3e = t632;
    *(uint8_t*)0x7fff001fed3d = t633;
    *(uint8_t*)0x7fff001fed3c = t634;
    *(uint8_t*)0x7fff001fed3b = t635;
    *(uint8_t*)0x7fff001fed3a = t636;
    *(uint8_t*)0x7fff001fed39 = t637;
    *(uint64_t*)0x7fff001fed38 = v5795;

    // 0x1413111ef: lea r10d, [rdi + 1]
    *(bytes<0>*)<sym> = t638;

    // 0x1413111f3: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t639;
    *(uint8_t*)0x7fff001fed46 = t640;
    *(uint8_t*)0x7fff001fed45 = t641;
    *(uint8_t*)0x7fff001fed44 = t642;
    *(uint8_t*)0x7fff001fed43 = t643;
    *(uint8_t*)0x7fff001fed42 = t644;
    *(uint8_t*)0x7fff001fed41 = t645;
    *(uint64_t*)0x7fff001fed40 = v5810;

    // 0x1413111fe: and r12d, r10d
    *(bytes<0>*)<sym> = t646;

    // 0x141311215: sub eax, edx
    *(bytes<0>*)<sym> = t647;

    // 0x141311222: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5904;

    // 0x141311245: cmp rcx, r11
    *(bytes<0>*)<sym> = t648;

    // 0x14131124c: add eax, edx
    *(bytes<0>*)<sym> = t649;

    // 0x141311250: or ecx, r14d
    *(bytes<0>*)<sym> = t650;

    // 0x141311255: cmp r15, r11
    *(bytes<0>*)<sym> = t651;

    // 0x14131125e: cmp r9, r8
    *(bytes<0>*)<sym> = t652;

    // 0x141311261: adc edx, ecx
    *(bytes<0>*)<sym> = t653;

    // 0x141311263: add eax, r14d
    *(bytes<0>*)<sym> = t654;

    // 0x141311266: cmp r9, r10
    *(bytes<0>*)<sym> = t655;

    // 0x141311269: adc eax, edi
    *(bytes<0>*)<sym> = t656;

    // 0x14131126b: sub eax, edx
    *(bytes<0>*)<sym> = t657;

    // 0x141311290: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6109;

    // 0x14131139c: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee47 = t658;
    *(uint8_t*)0x7fff001fee46 = t659;
    *(uint8_t*)0x7fff001fee45 = t660;
    *(uint8_t*)0x7fff001fee44 = t661;
    *(uint8_t*)0x7fff001fee43 = t662;
    *(uint8_t*)0x7fff001fee42 = t663;
    *(uint8_t*)0x7fff001fee41 = t664;
    *(uint64_t*)0x7fff001fee40 = v6437;

    // 0x14131139f: mov qword ptr [r15 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t665;
    *(uint8_t*)0x7fff001fee4e = t666;
    *(uint8_t*)0x7fff001fee4d = t667;
    *(uint8_t*)0x7fff001fee4c = t668;
    *(uint8_t*)0x7fff001fee4b = t669;
    *(uint8_t*)0x7fff001fee4a = t670;
    *(uint8_t*)0x7fff001fee49 = t671;
    *(uint64_t*)0x7fff001fee48 = v6188;

    // 0x1413113a3: mov qword ptr [r15 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t672;
    *(uint8_t*)0x7fff001fee76 = t673;
    *(uint8_t*)0x7fff001fee75 = t674;
    *(uint8_t*)0x7fff001fee74 = t675;
    *(uint8_t*)0x7fff001fee73 = t676;
    *(uint8_t*)0x7fff001fee72 = t677;
    *(uint8_t*)0x7fff001fee71 = t678;
    *(uint64_t*)0x7fff001fee70 = v6364;

    // 0x1413113c9: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t679;
    *(uint8_t*)0x7fff001fef2e = t680;
    *(uint8_t*)0x7fff001fef2d = t681;
    *(uint8_t*)0x7fff001fef2c = t682;
    *(uint8_t*)0x7fff001fef2b = t683;
    *(uint8_t*)0x7fff001fef2a = t684;
    *(uint8_t*)0x7fff001fef29 = t685;
    *(uint64_t*)0x7fff001fef28 = v6511;

    // 0x141311499: mov qword ptr [r15 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6811;

    // 0x1413114ec: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t686;
    *(uint8_t*)0x7fff001fee1e = t687;
    *(uint8_t*)0x7fff001fee1d = t688;
    *(uint8_t*)0x7fff001fee1c = t689;
    *(uint8_t*)0x7fff001fee1b = t690;
    *(uint8_t*)0x7fff001fee1a = t691;
    *(uint8_t*)0x7fff001fee19 = t692;
    *(uint64_t*)0x7fff001fee18 = v6908;

    // 0x141311527: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6962;

    // 0x14131152e: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v6977;

    // 0x141311543: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t693;
    *(uint8_t*)0x7fff001fedf6 = t694;
    *(uint8_t*)0x7fff001fedf5 = t695;
    *(uint8_t*)0x7fff001fedf4 = t696;
    *(uint8_t*)0x7fff001fedf3 = t697;
    *(uint8_t*)0x7fff001fedf2 = t698;
    *(uint8_t*)0x7fff001fedf1 = t699;
    *(uint64_t*)0x7fff001fedf0 = v7006;

    // 0x14131158f: mov qword ptr [rsi + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t700;
    *(uint8_t*)0x7fff001fef96 = t701;
    *(uint8_t*)0x7fff001fef95 = t702;
    *(uint8_t*)0x7fff001fef94 = t703;
    *(uint8_t*)0x7fff001fef93 = t704;
    *(uint8_t*)0x7fff001fef92 = t705;
    *(uint8_t*)0x7fff001fef91 = t706;
    *(uint64_t*)0x7fff001fef90 = v7109;

    // 0x141311625: mov qword ptr [rsi + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t707;
    *(uint8_t*)0x7fff001fefb6 = t708;
    *(uint8_t*)0x7fff001fefb5 = t709;
    *(uint8_t*)0x7fff001fefb4 = t710;
    *(uint8_t*)0x7fff001fefb3 = t711;
    *(uint8_t*)0x7fff001fefb2 = t712;
    *(uint8_t*)0x7fff001fefb1 = t713;
    *(uint64_t*)0x7fff001fefb0 = v7364;

    // 0x141311726: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7649;

    // 0x141311787: mov qword ptr [r13 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7766;

    // 0x140a287c2: push rbp
    *(uint8_t*)0x7fff001fee37 = t714;
    *(uint8_t*)0x7fff001fee36 = t715;
    *(uint8_t*)0x7fff001fee35 = t716;
    *(uint8_t*)0x7fff001fee34 = t717;
    *(uint8_t*)0x7fff001fee33 = t718;
    *(uint8_t*)0x7fff001fee32 = t719;
    *(uint8_t*)0x7fff001fee31 = t720;
    *(uint64_t*)0x7fff001fee30 = v7965;

    // 0x140a287e5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7996;

    // 0x140a287fd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd11534369598e88;

    // 0x140a28834: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8071;

    // 0x140a2883b: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v8030;

    // 0x140a2884b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6c61e43588735a76;

    // 0x140a28851: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8116;

    // 0x140a28868: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v8129;

    // 0x140a2890f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t721;
    *(uint8_t*)0x7fff001fee06 = t722;
    *(uint8_t*)0x7fff001fee05 = t723;
    *(uint8_t*)0x7fff001fee04 = t724;
    *(uint8_t*)0x7fff001fee03 = t725;
    *(uint8_t*)0x7fff001fee02 = t726;
    *(uint8_t*)0x7fff001fee01 = t727;
    *(uint64_t*)0x7fff001fee00 = v8344;

    // 0x140a28924: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t728;
    *(uint8_t*)0x7fff001fedbe = t729;
    *(uint8_t*)0x7fff001fedbd = t730;
    *(uint8_t*)0x7fff001fedbc = t731;
    *(uint8_t*)0x7fff001fedbb = t732;
    *(uint8_t*)0x7fff001fedba = t733;
    *(uint8_t*)0x7fff001fedb9 = t734;
    *(uint64_t*)0x7fff001fedb8 = v7992;

    // 0x140a28959: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t735;
    *(uint8_t*)0x7fff001fee0e = t736;
    *(uint8_t*)0x7fff001fee0d = t737;
    *(uint8_t*)0x7fff001fee0c = t738;
    *(uint8_t*)0x7fff001fee0b = t739;
    *(uint8_t*)0x7fff001fee0a = t740;
    *(uint8_t*)0x7fff001fee09 = t741;
    *(uint64_t*)0x7fff001fee08 = v8442;

    // 0x140a28960: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8460;

    // 0x140a289a2: cmp r11, rax
    *(bytes<0>*)<sym> = t742;

    // 0x140a289a8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8555;

    // 0x140a289bd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xae0c7bb6c295bcb2;

    // 0x140a289c9: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v7955;

    // 0x140a28a38: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t743;
    *(uint8_t*)0x7fff001feda6 = t744;
    *(uint8_t*)0x7fff001feda5 = t745;
    *(uint8_t*)0x7fff001feda4 = t746;
    *(uint8_t*)0x7fff001feda3 = t747;
    *(uint8_t*)0x7fff001feda2 = t748;
    *(uint8_t*)0x7fff001feda1 = t749;
    *(uint64_t*)0x7fff001feda0 = v8589;

    // 0x140a28abc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8872;

    // 0x140a28ace: and eax, r13d
    *(bytes<0>*)<sym> = t750;

    // 0x140a28ad1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t751;
    *(uint8_t*)0x7fff001fed7e = t752;
    *(uint8_t*)0x7fff001fed7d = t753;
    *(uint8_t*)0x7fff001fed7c = t754;
    *(uint8_t*)0x7fff001fed7b = t755;
    *(uint8_t*)0x7fff001fed7a = t756;
    *(uint8_t*)0x7fff001fed79 = t757;
    *(uint64_t*)0x7fff001fed78 = v8902;

    // 0x140a28ae5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t758;
    *(uint8_t*)0x7fff001fed8e = t759;
    *(uint8_t*)0x7fff001fed8d = t760;
    *(uint8_t*)0x7fff001fed8c = t761;
    *(uint8_t*)0x7fff001fed8b = t762;
    *(uint8_t*)0x7fff001fed8a = t763;
    *(uint8_t*)0x7fff001fed89 = t764;
    *(uint64_t*)0x7fff001fed88 = v8936;

    // 0x140a28aef: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t765;
    *(uint8_t*)0x7fff001fee16 = t766;
    *(uint8_t*)0x7fff001fee15 = t767;
    *(uint8_t*)0x7fff001fee14 = t768;
    *(uint8_t*)0x7fff001fee13 = t769;
    *(uint8_t*)0x7fff001fee12 = t770;
    *(uint8_t*)0x7fff001fee11 = t771;
    *(uint64_t*)0x7fff001fee10 = v8954;

    // 0x140a28b04: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t772;
    *(uint8_t*)0x7fff001fed26 = t773;
    *(uint8_t*)0x7fff001fed25 = t774;
    *(uint8_t*)0x7fff001fed24 = t775;
    *(uint8_t*)0x7fff001fed23 = t776;
    *(uint8_t*)0x7fff001fed22 = t777;
    *(uint8_t*)0x7fff001fed21 = t778;
    *(uint64_t*)0x7fff001fed20 = v8974;

    // 0x140a28b0f: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t779;
    *(uint8_t*)0x7fff001fed36 = t780;
    *(uint8_t*)0x7fff001fed35 = t781;
    *(uint8_t*)0x7fff001fed34 = t782;
    *(uint8_t*)0x7fff001fed33 = t783;
    *(uint8_t*)0x7fff001fed32 = t784;
    *(uint8_t*)0x7fff001fed31 = t785;
    *(uint64_t*)0x7fff001fed30 = v8989;

    // 0x140a28b27: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t786;
    *(uint8_t*)0x7fff001fed2e = t787;
    *(uint8_t*)0x7fff001fed2d = t788;
    *(uint8_t*)0x7fff001fed2c = t789;
    *(uint8_t*)0x7fff001fed2b = t790;
    *(uint8_t*)0x7fff001fed2a = t791;
    *(uint8_t*)0x7fff001fed29 = t792;
    *(uint64_t*)0x7fff001fed28 = v9008;

    // 0x140a28b3f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t793;
    *(uint8_t*)0x7fff001fed1e = t794;
    *(uint8_t*)0x7fff001fed1d = t795;
    *(uint8_t*)0x7fff001fed1c = t796;
    *(uint8_t*)0x7fff001fed1b = t797;
    *(uint8_t*)0x7fff001fed1a = t798;
    *(uint8_t*)0x7fff001fed19 = t799;
    *(uint64_t*)0x7fff001fed18 = v9027;

    // 0x140a28b50: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t800;
    *(uint8_t*)0x7fff001fed3e = t801;
    *(uint8_t*)0x7fff001fed3d = t802;
    *(uint8_t*)0x7fff001fed3c = t803;
    *(uint8_t*)0x7fff001fed3b = t804;
    *(uint8_t*)0x7fff001fed3a = t805;
    *(uint8_t*)0x7fff001fed39 = t806;
    *(uint64_t*)0x7fff001fed38 = v9050;

    // 0x140a28b5b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t807;
    *(uint8_t*)0x7fff001fed56 = t808;
    *(uint8_t*)0x7fff001fed55 = t809;
    *(uint8_t*)0x7fff001fed54 = t810;
    *(uint8_t*)0x7fff001fed53 = t811;
    *(uint8_t*)0x7fff001fed52 = t812;
    *(uint8_t*)0x7fff001fed51 = t813;
    *(uint64_t*)0x7fff001fed50 = v9069;

    // 0x140a28b76: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t814;
    *(uint8_t*)0x7fff001fed96 = t815;
    *(uint8_t*)0x7fff001fed95 = t816;
    *(uint8_t*)0x7fff001fed94 = t817;
    *(uint8_t*)0x7fff001fed93 = t818;
    *(uint8_t*)0x7fff001fed92 = t819;
    *(uint8_t*)0x7fff001fed91 = t820;
    *(uint64_t*)0x7fff001fed90 = v9095;

    // 0x140a28b84: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t821;
    *(uint8_t*)0x7fff001fed46 = t822;
    *(uint8_t*)0x7fff001fed45 = t823;
    *(uint8_t*)0x7fff001fed44 = t824;
    *(uint8_t*)0x7fff001fed43 = t825;
    *(uint8_t*)0x7fff001fed42 = t826;
    *(uint8_t*)0x7fff001fed41 = t827;
    *(uint64_t*)0x7fff001fed40 = v9108;

    // 0x140a28b92: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9121;

    // 0x140a28baf: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t828;
    *(uint8_t*)0x7fff001fed4e = t829;
    *(uint8_t*)0x7fff001fed4d = t830;
    *(uint8_t*)0x7fff001fed4c = t831;
    *(uint8_t*)0x7fff001fed4b = t832;
    *(uint8_t*)0x7fff001fed4a = t833;
    *(uint8_t*)0x7fff001fed49 = t834;
    *(uint64_t*)0x7fff001fed48 = v9140;

    // 0x140a28bb6: mov qword ptr [rdx + r10], rax
    *(uint8_t*)0x7fff001ff03f = t835;
    *(uint8_t*)0x7fff001ff03e = t836;
    *(uint8_t*)0x7fff001ff03d = t837;
    *(uint8_t*)0x7fff001ff03c = t838;
    *(uint8_t*)0x7fff001ff03b = t839;
    *(uint8_t*)0x7fff001ff03a = t840;
    *(uint8_t*)0x7fff001ff039 = t841;
    *(uint64_t*)0x7fff001ff038 = v9134;

    // 0x140a28c54: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x66;
    *(uint8_t*)0x7fff001fedfb = 0x53;
    *(uint8_t*)0x7fff001fedfa = 0x8b;
    *(uint8_t*)0x7fff001fedf9 = 0xec;
    *(uint64_t*)0x7fff001fedf8 = v9319;

    // 0x140a28c5e: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9278;

    // 0x140a28c6f: mov qword ptr [r10 + r9], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v9364;

    // 0x140a28ce0: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v9489;

    // 0x140a28d62: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v9648;

    // 0x140a28de7: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v9789;

    // 0x140a28df8: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t842;
    *(uint8_t*)0x7fff001fedb6 = t843;
    *(uint8_t*)0x7fff001fedb5 = t844;
    *(uint8_t*)0x7fff001fedb4 = t845;
    *(uint8_t*)0x7fff001fedb3 = t846;
    *(uint8_t*)0x7fff001fedb2 = t847;
    *(uint8_t*)0x7fff001fedb1 = t848;
    *(uint64_t*)0x7fff001fedb0 = v9819;

    // 0x140a28e03: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v9841;

    // 0x140a28e07: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xfd;
    *(uint8_t*)0x7fff001fedf6 = 0x61;
    *(uint8_t*)0x7fff001fedf5 = 0x3d;
    *(uint8_t*)0x7fff001fedf4 = 0x2f;
    *(uint8_t*)0x7fff001fedf3 = 0x4f;
    *(uint8_t*)0x7fff001fedf2 = 0x1b;
    *(uint8_t*)0x7fff001fedf1 = 0x6;
    *(uint64_t*)0x7fff001fedf0 = v8009;

    // 0x140a28e31: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v9905;

    // 0x140a28e53: and edi, eax
    *(bytes<0>*)<sym> = t849;

    // 0x140a28e55: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t850;
    *(uint8_t*)0x7fff001fedee = t851;
    *(uint8_t*)0x7fff001feded = t852;
    *(uint8_t*)0x7fff001fedec = t853;
    *(uint8_t*)0x7fff001fedeb = t854;
    *(uint8_t*)0x7fff001fedea = t855;
    *(uint8_t*)0x7fff001fede9 = t856;
    *(uint64_t*)0x7fff001fede8 = v9951;

    // 0x140a28e8f: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t857;
    *(uint8_t*)0x7fff001fee06 = t858;
    *(uint8_t*)0x7fff001fee05 = t859;
    *(uint8_t*)0x7fff001fee04 = t860;
    *(uint8_t*)0x7fff001fee03 = t861;
    *(uint8_t*)0x7fff001fee02 = t862;
    *(uint8_t*)0x7fff001fee01 = t863;
    *(uint64_t*)0x7fff001fee00 = v10020;

    // 0x140a28fce: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10380;

    // 0x140a29017: mov dword ptr [rcx + r13], edi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x75;
    *(uint8_t*)0x7fff001ff020 = 0x30;
    *(uint32_t*)0x7fff001ff020 = 0x7530;

    // 0x140a2901b: and r11d, r15d
    *(bytes<0>*)<sym> = t864;

    // 0x140a29021: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t865;
    *(uint8_t*)0x7fff001fee2e = t866;
    *(uint8_t*)0x7fff001fee2d = t867;
    *(uint8_t*)0x7fff001fee2c = t868;
    *(uint8_t*)0x7fff001fee2b = t869;
    *(uint8_t*)0x7fff001fee2a = t870;
    *(uint8_t*)0x7fff001fee29 = t871;
    *(uint64_t*)0x7fff001fee28 = v10467;

    // 0x140a2902f: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t872;
    *(uint8_t*)0x7fff001fedbe = t873;
    *(uint8_t*)0x7fff001fedbd = t874;
    *(uint8_t*)0x7fff001fedbc = t875;
    *(uint8_t*)0x7fff001fedbb = t876;
    *(uint8_t*)0x7fff001fedba = t877;
    *(uint8_t*)0x7fff001fedb9 = t878;
    *(uint64_t*)0x7fff001fedb8 = v10498;

    // 0x140a29039: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t879;
    *(uint8_t*)0x7fff001fede6 = t880;
    *(uint8_t*)0x7fff001fede5 = t881;
    *(uint8_t*)0x7fff001fede4 = t882;
    *(uint8_t*)0x7fff001fede3 = t883;
    *(uint8_t*)0x7fff001fede2 = t884;
    *(uint8_t*)0x7fff001fede1 = t885;
    *(uint64_t*)0x7fff001fede0 = v10130;

    // 0x140a290d2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10696;

    // 0x140a290ea: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd84e051f24bb3fa;

    // 0x140a29132: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd530d1888bd7a06b;

    // 0x140a2916c: mov qword ptr [r15 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v10869;

    // 0x140a29186: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x55296acd7d460125;

    // 0x140a291b4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10966;

    // 0x140a291c5: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x78;
    *(uint8_t*)0x7fff001fedc6 = 0x55;
    *(uint8_t*)0x7fff001fedc5 = 0x7b;
    *(uint8_t*)0x7fff001fedc4 = 0x3d;
    *(uint8_t*)0x7fff001fedc3 = 0x47;
    *(uint8_t*)0x7fff001fedc2 = 0x9d;
    *(uint8_t*)0x7fff001fedc1 = 0x40;
    *(uint64_t*)0x7fff001fedc0 = v10995;

    // 0x140a29204: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t886;
    *(uint8_t*)0x7fff001fee26 = t887;
    *(uint8_t*)0x7fff001fee25 = t888;
    *(uint8_t*)0x7fff001fee24 = t889;
    *(uint8_t*)0x7fff001fee23 = t890;
    *(uint8_t*)0x7fff001fee22 = t891;
    *(uint8_t*)0x7fff001fee21 = t892;
    *(uint64_t*)0x7fff001fee20 = v11087;

    // 0x140a29228: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xb7;
    *(uint8_t*)0x7fff001fedce = 0xc0;
    *(uint8_t*)0x7fff001fedcd = 0xbd;
    *(uint8_t*)0x7fff001fedcc = 0x74;
    *(uint8_t*)0x7fff001fedcb = 0x77;
    *(uint8_t*)0x7fff001fedca = 0xfe;
    *(uint8_t*)0x7fff001fedc9 = 0x92;
    *(uint64_t*)0x7fff001fedc8 = v11119;

    // 0x140a29239: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xa9;
    *(uint8_t*)0x7fff001fedd6 = 0x10;
    *(uint8_t*)0x7fff001fedd5 = 0x21;
    *(uint8_t*)0x7fff001fedd4 = 0xa4;
    *(uint8_t*)0x7fff001fedd3 = 0x86;
    *(uint8_t*)0x7fff001fedd2 = 0x5d;
    *(uint8_t*)0x7fff001fedd1 = 0xec;
    *(uint64_t*)0x7fff001fedd0 = v11136;

    // 0x140a2923d: add qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t893;
    *(uint8_t*)0x7fff001fee06 = t894;
    *(uint8_t*)0x7fff001fee05 = t895;
    *(uint8_t*)0x7fff001fee04 = t896;
    *(uint8_t*)0x7fff001fee03 = t897;
    *(uint8_t*)0x7fff001fee02 = t898;
    *(uint8_t*)0x7fff001fee01 = t899;
    *(uint64_t*)0x7fff001fee00 = t404;

    // 0x140a292be: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11236;

    // 0x140a292ca: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11270;

    // 0x140a29300: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t900;
    *(uint8_t*)0x7fff001fee16 = t901;
    *(uint8_t*)0x7fff001fee15 = t902;
    *(uint8_t*)0x7fff001fee14 = t903;
    *(uint8_t*)0x7fff001fee13 = t904;
    *(uint8_t*)0x7fff001fee12 = t905;
    *(uint8_t*)0x7fff001fee11 = t906;
    *(uint64_t*)0x7fff001fee10 = v11309;

    // 0x140a29318: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t907;
    *(uint8_t*)0x7fff001fee1e = t908;
    *(uint8_t*)0x7fff001fee1d = t909;
    *(uint8_t*)0x7fff001fee1c = t910;
    *(uint8_t*)0x7fff001fee1b = t911;
    *(uint8_t*)0x7fff001fee1a = t912;
    *(uint8_t*)0x7fff001fee19 = t913;
    *(uint64_t*)0x7fff001fee18 = v11342;

    // 0x140a29377: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t914;
    *(uint8_t*)0x7fff001fee46 = t915;
    *(uint8_t*)0x7fff001fee45 = t916;
    *(uint8_t*)0x7fff001fee44 = t917;
    *(uint8_t*)0x7fff001fee43 = t918;
    *(uint8_t*)0x7fff001fee42 = t919;
    *(uint8_t*)0x7fff001fee41 = t920;
    *(uint64_t*)0x7fff001fee40 = v11455;

    // 0x140a2937a: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t921;
    *(uint8_t*)0x7fff001fee4e = t922;
    *(uint8_t*)0x7fff001fee4d = t923;
    *(uint8_t*)0x7fff001fee4c = t924;
    *(uint8_t*)0x7fff001fee4b = t925;
    *(uint8_t*)0x7fff001fee4a = t926;
    *(uint8_t*)0x7fff001fee49 = t927;
    *(uint64_t*)0x7fff001fee48 = v11445;

    // 0x140a293f0: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t928;
    *(uint8_t*)0x7fff001fee76 = t929;
    *(uint8_t*)0x7fff001fee75 = t930;
    *(uint8_t*)0x7fff001fee74 = t931;
    *(uint8_t*)0x7fff001fee73 = t932;
    *(uint8_t*)0x7fff001fee72 = t933;
    *(uint8_t*)0x7fff001fee71 = t934;
    *(uint64_t*)0x7fff001fee70 = v11610;

    // 0x140a29453: mov qword ptr [r14 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t935;
    *(uint8_t*)0x7fff001fef2e = t936;
    *(uint8_t*)0x7fff001fef2d = t937;
    *(uint8_t*)0x7fff001fef2c = t938;
    *(uint8_t*)0x7fff001fef2b = t939;
    *(uint8_t*)0x7fff001fef2a = t940;
    *(uint8_t*)0x7fff001fef29 = t941;
    *(uint64_t*)0x7fff001fef28 = v11733;

    // 0x140a294e2: mov qword ptr [r14 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t942;
    *(uint8_t*)0x7fff001fef36 = t943;
    *(uint8_t*)0x7fff001fef35 = t944;
    *(uint8_t*)0x7fff001fef34 = t945;
    *(uint8_t*)0x7fff001fef33 = t946;
    *(uint8_t*)0x7fff001fef32 = t947;
    *(uint8_t*)0x7fff001fef31 = t948;
    *(uint64_t*)0x7fff001fef30 = v11917;

    // 0x140a29563: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t949;
    *(uint8_t*)0x7fff001fefb6 = t950;
    *(uint8_t*)0x7fff001fefb5 = t951;
    *(uint8_t*)0x7fff001fefb4 = t952;
    *(uint8_t*)0x7fff001fefb3 = t953;
    *(uint8_t*)0x7fff001fefb2 = t954;
    *(uint8_t*)0x7fff001fefb1 = t955;
    *(uint64_t*)0x7fff001fefb0 = v12060;

    // 0x140a295de: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t956;
    *(uint8_t*)0x7fff001fefde = t957;
    *(uint8_t*)0x7fff001fefdd = t958;
    *(uint8_t*)0x7fff001fefdc = t959;
    *(uint8_t*)0x7fff001fefdb = t960;
    *(uint8_t*)0x7fff001fefda = t961;
    *(uint8_t*)0x7fff001fefd9 = t962;
    *(uint64_t*)0x7fff001fefd8 = v12188;

    // 0x140a29660: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t963;
    *(uint8_t*)0x7fff001fefe6 = t964;
    *(uint8_t*)0x7fff001fefe5 = t965;
    *(uint8_t*)0x7fff001fefe4 = t966;
    *(uint8_t*)0x7fff001fefe3 = t967;
    *(uint8_t*)0x7fff001fefe2 = t968;
    *(uint8_t*)0x7fff001fefe1 = t969;
    *(uint64_t*)0x7fff001fefe0 = v12331;

    // 0x1403fe839: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe8;
    *(uint64_t*)0x7fff001fee38 = 0x1403fe83e;

    // 0x1403fe846: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xe8;
    *(uint64_t*)0x7fff001feff8 = 0x1403fe84a;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t970;
    *(uint8_t*)0x7fff001feff6 = t971;
    *(uint8_t*)0x7fff001feff5 = t972;
    *(uint8_t*)0x7fff001feff4 = t973;
    *(uint8_t*)0x7fff001feff3 = t974;
    *(uint8_t*)0x7fff001feff2 = t975;
    *(uint8_t*)0x7fff001feff1 = t976;
    *(uint64_t*)0x7fff001feff0 = v12524;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t977;
    *(uint8_t*)0x7fff001fefee = t978;
    *(uint8_t*)0x7fff001fefed = t979;
    *(uint8_t*)0x7fff001fefec = t980;
    *(uint8_t*)0x7fff001fefeb = t981;
    *(uint8_t*)0x7fff001fefea = t982;
    *(uint8_t*)0x7fff001fefe9 = t983;
    *(uint64_t*)0x7fff001fefe8 = v12500;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t984;
    *(uint8_t*)0x7fff001fefe6 = t985;
    *(uint8_t*)0x7fff001fefe5 = t986;
    *(uint8_t*)0x7fff001fefe4 = t987;
    *(uint8_t*)0x7fff001fefe3 = t988;
    *(uint8_t*)0x7fff001fefe2 = t989;
    *(uint8_t*)0x7fff001fefe1 = t990;
    *(uint64_t*)0x7fff001fefe0 = v12522;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12498;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t991;
    *(uint8_t*)0x7fff001fefd6 = t992;
    *(uint8_t*)0x7fff001fefd5 = t993;
    *(uint8_t*)0x7fff001fefd4 = t994;
    *(uint8_t*)0x7fff001fefd3 = t995;
    *(uint8_t*)0x7fff001fefd2 = t996;
    *(uint8_t*)0x7fff001fefd1 = t997;
    *(uint64_t*)0x7fff001fefd0 = v12508;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t998;
    *(uint8_t*)0x7fff001fefce = t999;
    *(uint8_t*)0x7fff001fefcd = t1000;
    *(uint8_t*)0x7fff001fefcc = t1001;
    *(uint8_t*)0x7fff001fefcb = t1002;
    *(uint8_t*)0x7fff001fefca = t1003;
    *(uint8_t*)0x7fff001fefc9 = t1004;
    *(uint64_t*)0x7fff001fefc8 = v12540;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1005;
    *(uint8_t*)0x7fff001fefc6 = t1006;
    *(uint8_t*)0x7fff001fefc5 = t1007;
    *(uint8_t*)0x7fff001fefc4 = t1008;
    *(uint8_t*)0x7fff001fefc3 = t1009;
    *(uint8_t*)0x7fff001fefc2 = t1010;
    *(uint8_t*)0x7fff001fefc1 = t1011;
    *(uint64_t*)0x7fff001fefc0 = v12530;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t1012;
    *(uint8_t*)0x7fff001fefbe = t1013;
    *(uint8_t*)0x7fff001fefbd = t1014;
    *(uint8_t*)0x7fff001fefbc = t1015;
    *(uint8_t*)0x7fff001fefbb = t1016;
    *(uint8_t*)0x7fff001fefba = t1017;
    *(uint8_t*)0x7fff001fefb9 = t1018;
    *(uint64_t*)0x7fff001fefb8 = v12538;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t1019;
    *(uint8_t*)0x7fff001fef16 = t1020;
    *(uint8_t*)0x7fff001fef15 = t1021;
    *(uint8_t*)0x7fff001fef14 = t1022;
    *(uint8_t*)0x7fff001fef13 = t1023;
    *(uint8_t*)0x7fff001fef12 = t1024;
    *(uint8_t*)0x7fff001fef11 = t1025;
    *(uint64_t*)0x7fff001fef10 = v12544;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1026;
    *(uint8_t*)0xc7ac146427047829 = t1026;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1027;
    *(uint8_t*)0xc7ac146427047829 = t1027;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1028;
    *(uint8_t*)0xc7ac146427047829 = t1028;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1029;
    *(uint8_t*)0xc7ac146427047829 = t1029;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1030;
    *(uint8_t*)0xc7ac146427047829 = t1030;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1031;
    *(uint8_t*)0xc7ac146427047829 = t1031;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1032;
    *(uint8_t*)0xc7ac146427047829 = t1032;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1033;
    *(uint8_t*)0xc7ac146427047829 = t1033;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1034;
    *(uint8_t*)0xc7ac146427047829 = t1034;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1035;
    *(uint8_t*)0xc7ac146427047829 = t1035;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1036;
    *(uint8_t*)0xc7ac146427047829 = t1036;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1037;
    *(uint8_t*)0xc7ac146427047829 = t1037;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1038;
    *(uint8_t*)0xc7ac146427047829 = t1038;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1039;
    *(uint8_t*)0xc7ac146427047829 = t1039;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1040;
    *(uint8_t*)0xc7ac146427047829 = t1040;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1041;
    *(uint8_t*)0xc7ac146427047829 = t1041;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1042;
    *(uint8_t*)0xc7ac146427047829 = t1042;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1043;
    *(uint8_t*)0xc7ac146427047829 = t1043;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1044;
    *(uint8_t*)0xc7ac146427047829 = t1044;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1045;
    *(uint8_t*)0xc7ac146427047829 = t1045;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1046;
    *(uint8_t*)0xc7ac146427047829 = t1046;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1047;
    *(uint8_t*)0xc7ac146427047829 = t1047;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1048;
    *(uint8_t*)0xc7ac146427047829 = t1048;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1049;
    *(uint8_t*)0xc7ac146427047829 = t1049;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1050;
    *(uint8_t*)0xc7ac146427047829 = t1050;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1051;
    *(uint8_t*)0xc7ac146427047829 = t1051;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1052;
    *(uint8_t*)0xc7ac146427047829 = t1052;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1053;
    *(uint8_t*)0xc7ac146427047829 = t1053;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1054;
    *(uint8_t*)0xc7ac146427047829 = t1054;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1055;
    *(uint8_t*)0xc7ac146427047829 = t1055;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1056;
    *(uint8_t*)0xc7ac146427047829 = t1056;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1057;
    *(uint8_t*)0xc7ac146427047829 = t1057;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1058;
    *(uint8_t*)0xc7ac146427047829 = t1058;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1059;
    *(uint8_t*)0xc7ac146427047829 = t1059;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1060;
    *(uint8_t*)0xc7ac146427047829 = t1060;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1061;
    *(uint8_t*)0xc7ac146427047829 = t1061;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1062;
    *(uint8_t*)0xc7ac146427047829 = t1062;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1063;
    *(uint8_t*)0xc7ac146427047829 = t1063;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1064;
    *(uint8_t*)0xc7ac146427047829 = t1064;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1065;
    *(uint8_t*)0xc7ac146427047829 = t1065;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1066;
    *(uint8_t*)0xc7ac146427047829 = t1066;
```

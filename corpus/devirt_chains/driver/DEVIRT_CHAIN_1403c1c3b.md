# Devirtualized pseudocode — chain driver_1403c1c3b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c1c3b` |
| seed | `0x6c4a52f5485bd1d1` |
| insns_emulated | `4000` |
| expected_insns | `4248` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142ac911e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3464 |
| raw mem_writes | 3271 |
| stmts after lifting | 6735 |
| constant-only writes before fold | 4588 |
| constant-only writes after fold  | 4588 |
| byte-stores coalesced | 367 |
| stmts killed by DCE | 3652 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdf6d82a7deacc626
   rdx = 0x1deacc626
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001febd0
   rip = 0x142ac9121
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = zext<?>(v3684)
    t3 = (v3689 ^ v3687)
    t4 = (v3691 * v3687)
    t5 = (v3702 >> 0x3c)
    t6 = (v3711 >> 0x20)
    t7 = (v3713 >> (zext<64>(extract<7:0>(v3704)) & 0x3f))
    t8 = (v3720 ^ v3698)
    t9 = (v3727 * v3687)
   t10 = (v3751 ^ v3749)
   t11 = (v3753 * v3749)
   t12 = (v3764 >> 0x3c)
   t13 = (v3773 >> 0x20)
   t14 = (v3775 >> (zext<64>(extract<7:0>(v3766)) & 0x3f))
   t15 = (v3782 ^ v3760)
   t16 = (v3798 ^ v3796)
   t17 = (v3811 * v3796)
   t18 = (v3822 >> 0x3c)
   t19 = (v3831 >> 0x20)
   t20 = (v3833 >> (zext<64>(extract<7:0>(v3824)) & 0x3f))
   t21 = (v3789 * v3749)
   t22 = (v3840 ^ v3818)
   t23 = (v3851 * v3796)
   t24 = (v3875 ^ v3873)
   t25 = (v3877 * v3873)
   t26 = (v3888 >> 0x3c)
   t27 = (v3897 >> 0x20)
   t28 = (v3899 >> (zext<64>(extract<7:0>(v3890)) & 0x3f))
   t29 = (v3906 ^ v3884)
   t30 = (v3913 * v3873)
   t31 = (v4398 ^ v3847)
   t32 = (v3960 ^ v3847)
   t33 = concat(0x0, ((v4707 == 1) ? 0x1 : 0x0))
   t34 = (v4717 ^ (v3858 ^ v3847))
   t35 = (v4730 ^ v4400)
   t36 = (v4732 | v4719)
   t37 = concat(0x0, ((v4755 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4759)
   t39 = (v5188 ^ v5186)
   t40 = (v5192 * v5186)
   t41 = (v5203 >> 0x3c)
   t42 = (v5212 >> 0x20)
   t43 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t44 = (v5221 ^ v5199)
   t45 = (v5228 * v5186)
   t46 = (v5241 ^ v5239)
   t47 = (v5243 * v5239)
   t48 = (v5254 >> 0x3c)
   t49 = (v5263 >> 0x20)
   t50 = (v5265 >> (zext<64>(extract<7:0>(v5256)) & 0x3f))
   t51 = (v5272 ^ v5250)
   t52 = (v5279 * v5239)
   t53 = (v5235 ^ v5286)
   t54 = concat(0x769906aa1faa4, ((v5354 == 1) ? 0x1 : 0x0))
   t55 = (v5364 ^ v5362)
   t56 = (v5379 * v5362)
   t57 = (v5390 >> 0x3c)
   t58 = (v5399 >> 0x20)
   t59 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t60 = (v5408 ^ v5386)
   t61 = (v5415 * v5362)
   t62 = (v5422 ^ v5286)
   t63 = concat(extract<63:8>(v5190), ((v5441 == 1) ? 0x1 : 0x0))
   t64 = (v5451 ^ v5449)
   t65 = (v5453 * v5449)
   t66 = (v5464 >> 0x3c)
   t67 = (v5473 >> 0x20)
   t68 = (v5475 >> (zext<64>(extract<7:0>(v5466)) & 0x3f))
   t69 = (v5482 ^ v5460)
   t70 = (v5489 * v5449)
   t71 = (v5496 ^ v5286)
   t72 = zext<?>(v5507)
   t73 = concat(extract<63:8>(v5508), (((v5441 == 1) ? 0x1 : 0x0) & ((v5354 == 1) ? 0x1 : 0x0)))
   t74 = concat(0xcbe3ede91df55b, ((v5525 == 1) ? 0x1 : 0x0))
   t75 = concat(extract<63:8>(v5508), ((((v5441 == 1) ? 0x1 : 0x0) & ((v5354 == 1) ? 0x1 : 0x0)) & ((v5525 == 1) ? 0x1 : 0x0)))
   t76 = zext<?>(v5541)
   t77 = zext<?>(v5544)
   t78 = (v5685 * v5670)
   t79 = (v5687 + v2053)
   t80 = (v6364 - v6171)
   t81 = (v6374 - v5818)
   t82 = (v6390 + v6366)
   t83 = concat(v6210, v6211, v6212, v6213, v6214, v6215, v6360, v6361)
   t84 = (v6378 - v6521)
   t85 = (v6536 + v6528)
   t86 = (v6521 + v6366)
   t87 = (v6554 + v6546)
   t88 = (v6556 + v6564)
   t89 = zext<?>(v6582)
   t90 = zext<?>(v6587)
   t91 = zext<?>(v6595)
   t92 = zext<?>(v6598)
   t93 = (v6606 >> 0x1f)
   t94 = zext<?>(v6626)
   t95 = zext<?>(v6629)
   t96 = zext<?>(v6645)
   t97 = (v6646 << 0x1f)
   t98 = (v6656 | v6599)
   t99 = zext<?>(v6670)
  t100 = (v5818 >> 0x3e)
  t101 = concat(extract<63:8>(v6678), (extract<7:0>(v6678) + zext<?>(v6687)))
  t102 = zext<?>(v6702)
  t103 = (v6703 << 0x3e)
  t104 = (v6663 & v6712)
  t105 = (v6714 | v6705)
  t106 = zext<?>(v6730)
  t107 = (v6740 - v6721)
  t108 = (v6721 - v6331)
  t109 = (v6742 * v6731)
  t110 = (v6758 + v6750)
  t111 = zext<?>(v6770)
  t112 = (v6822 * v6731)
  t113 = (v6854 + v6830)
  t114 = (v6981 & v6878)
  t115 = (v6771 + v6799)
  t116 = (v6990 & v6878)
  t117 = (v6799 >> 0x23)
  t118 = zext<?>(v7020)
  t119 = (v7021 << 0x23)
  t120 = (v7029 | v6998)
  t121 = (v7062 - v7054)
  t122 = (v7072 + v7064)
  t123 = (v7305 ^ v7303)
  t124 = (v7307 * v7303)
  t125 = (v7318 >> 0x3c)
  t126 = (v7327 >> 0x20)
  t127 = (v7329 >> (zext<64>(extract<7:0>(v7320)) & 0x3f))
  t128 = (v7336 ^ v7314)
  t129 = (v7343 * v7303)
  t130 = (v7350 ^ v3847)
  t131 = (v7386 - v7295)
  t132 = (v7444 + v7396)
  t133 = (v7745 * v7752)
  t134 = (v7786 * v7784)
  t135 = (v7788 + v7754)
  t136 = (v7826 * v7782)
  t137 = (v7901 + v7828)
  t138 = (v7778 * v7933)
  t139 = (v7939 * v7784)
  t140 = (v7925 + v7935)
  t141 = (v7941 + v7935)
  t142 = (v8063 * v8065)
  t143 = (v8075 * v8077)
  t144 = (v8079 + v8067)
  t145 = (v8071 * v8061)
  t146 = (v8095 * v8077)
  t147 = (v8101 + v8091)
  t148 = (v8097 + v8091)
  t149 = concat(0x0, ((v4724 == 0) ? 0x1 : 0x0))
  t150 = concat(0x0, (((v4724 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0)))
  t151 = concat(extract<63:8>(v8143), 0x1)
  t152 = concat(0x0, ((v4737 == 0) ? 0x1 : 0x0))
  t153 = concat(0x0, (((v4737 == 0) ? 0x1 : 0x0) | 0x1))
  t154 = concat(0x0, ((((v4737 == 0) ? 0x1 : 0x0) | 0x1) | (((v4724 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0))))
  t155 = concat(extract<63:8>(v8143), 0x69)
  t156 = concat(extract<63:8>(v8143), (0x69 & ((((v4737 == 0) ? 0x1 : 0x0) | 0x1) | (((v4724 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0)))))
  t157 = zext<?>(v8216)
  t158 = (v8230 * v8207)
  t159 = (v8280 * v8282)
  t160 = (0x20 + v8337)
  t161 = (v8339 & v8341)
  t162 = (v8337 >> 0x23)
  t163 = zext<?>(v8365)
  t164 = (v8366 << 0x23)
  t165 = (v8374 | v8343)
  t166 = (v8392 - v8381)
  t167 = (v8402 * v8394)
  t168 = (v8282 * v8321)
  t169 = (v8707 * v7036)
  t170 = (v8990 * v8986)
  t171 = (v8381 - v8988)
  t172 = (v9022 * v8986)
  t173 = (v8988 * v9008)
  t174 = concat(extract<63:8>(v9058), ((v5441 == 1) ? 0x1 : 0x0))
  t175 = concat(extract<63:8>(v9058), (((v5441 == 1) ? 0x1 : 0x0) & ((v5525 == 1) ? 0x1 : 0x0)))
  t176 = concat(extract<63:8>(v9058), ((((v5441 == 1) ? 0x1 : 0x0) & ((v5525 == 1) ? 0x1 : 0x0)) & ((v5354 == 1) ? 0x1 : 0x0)))
  t177 = concat(0x0, (0x1 | ((((v5441 == 1) ? 0x1 : 0x0) & ((v5525 == 1) ? 0x1 : 0x0)) & ((v5354 == 1) ? 0x1 : 0x0))))
  t178 = zext<?>(v9156)
  t179 = zext<?>(v9159)
  t180 = (v9288 * v9290)
  t181 = (v9304 * v9302)
  t182 = (v9306 + v9292)
  t183 = (v9298 * v9286)
  t184 = (v9322 * v9290)
  t185 = (v9326 + v9318)
  t186 = (v9330 + v6799)
  t187 = (v9324 * v9302)
  t188 = (v9346 + v9318)
  t189 = (v9411 + v7354)
  t190 = (v9413 + v9463)
  t191 = (v10024 * v10009)
  t192 = (v10009 * v10041)
  t193 = (v10043 + v10058)
  t194 = (v18047 + v2057)
  t195 = (v18303 * v18124)
  t196 = (v18305 >> 0x21)
  t197 = (v18322 & v18294)
  t198 = zext<?>(v18359)
  t199 = zext<?>(v18376)
  t200 = (v18385 << 0x21)
  t201 = (v18393 | v18344)
  t202 = (v18409 ^ v18407)
  t203 = (v18411 * v18407)
  t204 = (v18422 >> 0x3c)
  t205 = (v18431 >> 0x20)
  t206 = (v18433 >> (zext<64>(extract<7:0>(v18424)) & 0x3f))
  t207 = (v18440 ^ v18418)
  t208 = (v18456 ^ v18454)
  t209 = (v18458 * v18454)
  t210 = (v18469 >> 0x3c)
  t211 = (v18478 >> 0x20)
  t212 = (v18480 >> (zext<64>(extract<7:0>(v18471)) & 0x3f))
  t213 = (v18447 * v18407)
  t214 = (v18487 ^ v18465)
  t215 = (v18498 * v18454)
  t216 = (v18494 ^ v18505)
  t217 = concat(0x0, ((v18533 == 1) ? 0x1 : 0x0))
  t218 = (v18539 ^ v18537)
  t219 = (v18541 * v18537)
  t220 = (v18552 >> 0x3c)
  t221 = (v18561 >> 0x20)
  t222 = (v18563 >> (zext<64>(extract<7:0>(v18554)) & 0x3f))
  t223 = (v18570 ^ v18548)
  t224 = (v18577 * v18537)
  t225 = (v18584 ^ v18516)
  t226 = concat(0x0, ((v18614 == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v18620)
  t228 = (v18639 ^ v18637)
  t229 = (v18641 * v18637)
  t230 = (v18652 >> 0x3c)
  t231 = (v18661 >> 0x20)
  t232 = (v18663 >> (zext<64>(extract<7:0>(v18654)) & 0x3f))
  t233 = (v18670 ^ v18648)
  t234 = (v18677 * v18637)
  t235 = (v18684 ^ v18516)
  t236 = concat(0x0, ((v18703 == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v18718)
  t238 = (v18276 * v18719)
  t239 = (v18751 - v18737)
  t240 = (v18767 + v18737)
  t241 = (v18824 * v18204)
  t242 = (v18830 & v18294)
  t243 = (v18826 + v18852)
  t244 = (v18858 + v18854)
  t245 = (v18854 & v18294)
  t246 = (v18860 & v18294)
  t247 = (v18852 >> 0x21)
  t248 = (v18889 >> 0x21)
  t249 = concat(0x0, (((~(v18918) & ~(v18922)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v18926)
  t251 = zext<?>(v18954)
  t252 = zext<?>(v18963)
  t253 = (v18964 << 0x21)
  t254 = (v18971 | v18875)
  t255 = (v19050 - v18978)
  t256 = (v19092 & v18294)
  t257 = (v18856 + v19090)
  t258 = (v19101 & v18294)
  t259 = (v19090 >> 0x21)
  t260 = zext<?>(v19125)
  t261 = (v19126 << 0x21)
  t262 = (v19134 | v19103)
  t263 = (v19159 - v19141)
  t264 = (v20967 ^ v20963)
  t265 = (v20969 * v20963)
  t266 = (v20980 >> 0x3c)
  t267 = (v20989 >> 0x20)
  t268 = (v20991 >> (zext<64>(extract<7:0>(v20982)) & 0x3f))
  t269 = (v20998 ^ v20976)
  t270 = (v21012 * v20963)
  t271 = (v21025 ^ v21023)
  t272 = (v21027 * v21023)
  t273 = (v21038 >> 0x3c)
  t274 = (v21047 >> 0x20)
  t275 = (v21049 >> (zext<64>(extract<7:0>(v21040)) & 0x3f))
  t276 = (v21056 ^ v21034)
  t277 = (v21063 * v21023)
  t278 = (v21070 ^ v21019)
  t279 = (v21081 + v21074)
  t280 = (v21093 ^ v21091)
  t281 = (v21095 * v21091)
  t282 = (v21106 >> 0x3c)
  t283 = (v21115 >> 0x20)
  t284 = (v21117 >> (zext<64>(extract<7:0>(v21108)) & 0x3f))
  t285 = (v21124 ^ v21102)
  t286 = (v21131 * v21091)
  t287 = (v21138 ^ v21019)
  t288 = (v21151 ^ v21149)
  t289 = (v21153 * v21149)
  t290 = (v21164 >> 0x3c)
  t291 = (v21173 >> 0x20)
  t292 = (v21175 >> (zext<64>(extract<7:0>(v21166)) & 0x3f))
  t293 = (v21189 ^ v21142)
  t294 = (v21182 ^ v21160)
  t295 = (v21198 * v21149)
  t296 = (v21205 ^ v21019)
  t297 = (v21216 ^ v21209)
  t298 = (v21218 | v21191)
  t299 = concat(0x0, ((v21237 == 1) ? 0x1 : 0x0))
  t300 = (v21254 ^ v21252)
  t301 = (v21256 * v21252)
  t302 = (v21267 >> 0x3c)
  t303 = (v21276 >> 0x20)
  t304 = (v21278 >> (zext<64>(extract<7:0>(v21269)) & 0x3f))
  t305 = (v21285 ^ v21263)
  t306 = (v21292 * v21252)
  t307 = (v21299 ^ v21019)
  t308 = (v21310 ^ v21303)
  t309 = concat(0x0, ((v21317 == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v21334)
  t311 = (v18400 ^ v21355)
  t312 = (v21357 * v21355)
  t313 = (v21368 >> 0x3c)
  t314 = (v21377 >> 0x20)
  t315 = (v21379 >> (zext<64>(extract<7:0>(v21370)) & 0x3f))
  t316 = (v21386 ^ v21364)
  t317 = (v21393 * v21355)
  t318 = (v21400 ^ v18516)
  t319 = (v21083 * v21342)
  t320 = (v21426 - v21422)
  t321 = (v21436 + v21428)
  t322 = (v21450 ^ v21446)
  t323 = (v21452 * v21446)
  t324 = (v21463 >> 0x3c)
  t325 = (v21472 >> 0x20)
  t326 = (v21474 >> (zext<64>(extract<7:0>(v21465)) & 0x3f))
  t327 = (v21438 * v18719)
  t328 = (v21488 + v21422)
  t329 = (v21481 ^ v21459)
  t330 = (v21500 * v21446)
  t331 = (v21513 ^ v21511)
  t332 = (v21515 * v21511)
  t333 = (v21526 >> 0x3c)
  t334 = (v21535 >> 0x20)
  t335 = (v21537 >> (zext<64>(extract<7:0>(v21528)) & 0x3f))
  t336 = (v21544 ^ v21522)
  t337 = (v21551 * v21511)
  t338 = (v21558 ^ v21507)
  t339 = (v21571 ^ v21569)
  t340 = (v21573 * v21569)
  t341 = (v21584 >> 0x3c)
  t342 = (v21593 >> 0x20)
  t343 = (v21595 >> (zext<64>(extract<7:0>(v21586)) & 0x3f))
  t344 = (v21609 ^ v21562)
  t345 = (v21602 ^ v21580)
  t346 = (v21629 * v21569)
  t347 = (v21636 ^ v21507)
  t348 = (v21647 ^ v21640)
  t349 = (v21678 - v21492)
  t350 = (v21705 | v21649)
  t351 = concat(extract<63:8>(v21707), ((v21712 == 1) ? 0x1 : 0x0))
  t352 = (v21718 ^ v21716)
  t353 = (v21722 * v21716)
  t354 = (v21733 >> 0x3c)
  t355 = (v21742 >> 0x20)
  t356 = (v21744 >> (zext<64>(extract<7:0>(v21735)) & 0x3f))
  t357 = (v21751 ^ v21729)
  t358 = (v21758 * v21716)
  t359 = concat(extract<63:8>(v21707), 0x0)
  t360 = (v21765 ^ v21507)
  t361 = (v21783 ^ v21776)
  t362 = concat(0x0, ((v21797 == 1) ? 0x1 : 0x0))
  t363 = (v21816 ^ v21814)
  t364 = (v21818 * v21814)
  t365 = (v21829 >> 0x3c)
  t366 = (v21838 >> 0x20)
  t367 = (v21840 >> (zext<64>(extract<7:0>(v21831)) & 0x3f))
  t368 = (v21847 ^ v21825)
  t369 = (v21876 * v21814)
  t370 = (v21883 ^ v21507)
  t371 = (v21905 - v21492)
  t372 = (v21965 + v21915)
  t373 = (v22369 - v21492)
  t374 = (v22395 + v22387)
  t375 = (v22438 - v22430)
  t376 = (v22452 ^ v22448)
  t377 = (v22454 * v22448)
  t378 = (v22465 >> 0x3c)
  t379 = (v22474 >> 0x20)
  t380 = (v22476 >> (zext<64>(extract<7:0>(v22467)) & 0x3f))
  t381 = (v22483 ^ v22461)
  t382 = (v22499 ^ v22497)
  t383 = (v22501 * v22497)
  t384 = (v22512 >> 0x3c)
  t385 = (v22521 >> 0x20)
  t386 = (v22523 >> (zext<64>(extract<7:0>(v22514)) & 0x3f))
  t387 = (v22490 * v22448)
  t388 = (v22530 ^ v22508)
  t389 = (v22541 * v22497)
  t390 = (v22537 ^ v22548)
  t391 = (v22561 ^ v22559)
  t392 = (v22563 * v22559)
  t393 = (v22574 >> 0x3c)
  t394 = (v22583 >> 0x20)
  t395 = (v22585 >> (zext<64>(extract<7:0>(v22576)) & 0x3f))
  t396 = (v22599 ^ v22552)
  t397 = (v22592 ^ v22570)
  t398 = (v22608 * v22559)
  t399 = (v22615 ^ v22548)
  t400 = (v22626 ^ v22619)
  t401 = (v22628 | v22601)
  t402 = (v22644 ^ v22642)
  t403 = (v22646 * v22642)
  t404 = (v22657 >> 0x3c)
  t405 = (v22666 >> 0x20)
  t406 = (v22668 >> (zext<64>(extract<7:0>(v22659)) & 0x3f))
  t407 = (v22675 ^ v22653)
  t408 = (v22682 * v22642)
  t409 = (v22689 ^ v22548)
  t410 = (v22700 ^ v22693)
  t411 = (v22702 | v22635)
  t412 = concat(0x0, ((v22749 == 1) ? 0x1 : 0x0))
  t413 = (v22762 ^ v22760)
  t414 = (v22764 * v22760)
  t415 = (v22775 >> 0x3c)
  t416 = (v22784 >> 0x20)
  t417 = (v22786 >> (zext<64>(extract<7:0>(v22777)) & 0x3f))
  t418 = (v22793 ^ v22771)
  t419 = (v22800 * v22760)
  t420 = (v22807 ^ v22548)
  t421 = (v22829 - v21492)
  t422 = (v22871 + v22863)
  t423 = (v21492 + v18072)
  t424 = (v22905 + v22917)
  t425 = (v22946 * v22948)
  t426 = (v22964 * v21335)
  t427 = (v22970 - v22966)
  t428 = (v22956 - v22966)
  t429 = (v23002 * v22978)
  t430 = (v22994 + v23004)
  t431 = (v22986 - v23004)
  t432 = (v22978 - v23004)
  t433 = (v23093 | v21611)
  t434 = concat(extract<63:8>(v23004), 0x1)
  t435 = concat(extract<63:8>(v23004), 0xb)
  t436 = (v23095 | v21649)
  t437 = concat(extract<63:8>(v23136), ((v23134 == 0) ? 0x1 : 0x0))
  t438 = concat(extract<63:8>(v23136), (((v23134 == 0) ? 0x1 : 0x0) | 0x1))
  t439 = zext<?>(v23152)
  t440 = zext<?>(v23166)
  t441 = zext<?>(v23183)
  t442 = zext<?>(v23218)
  t443 = zext<?>(v23226)
  t444 = zext<?>(v23234)
  t445 = (v23249 * v23251)
  t446 = (v23253 * v23242)
  t447 = (v23257 + v23251)
  t448 = (v23280 * v18124)
  t449 = (v23345 * v23338)
  t450 = (v23351 + v23347)
  t451 = (v23353 * v18150)
  t452 = (v23376 * v23378)
  t453 = (v23380 * v23242)
  t454 = (v23384 + v23378)
  t455 = extract<63:56>(v2048)
  t456 = extract<55:48>(v2048)
  t457 = extract<47:40>(v2048)
  t458 = extract<39:32>(v2048)
  t459 = extract<31:24>(v2048)
  t460 = extract<23:16>(v2048)
  t461 = extract<15:8>(v2048)
  t462 = extract<63:56>(v2050)
  t463 = extract<55:48>(v2050)
  t464 = extract<47:40>(v2050)
  t465 = extract<39:32>(v2050)
  t466 = extract<31:24>(v2050)
  t467 = extract<23:16>(v2050)
  t468 = extract<15:8>(v2050)
  t469 = extract<63:56>(v2054)
  t470 = extract<55:48>(v2054)
  t471 = extract<47:40>(v2054)
  t472 = extract<39:32>(v2054)
  t473 = extract<31:24>(v2054)
  t474 = extract<23:16>(v2054)
  t475 = extract<15:8>(v2054)
  t476 = extract<63:56>(v2058)
  t477 = extract<55:48>(v2058)
  t478 = extract<47:40>(v2058)
  t479 = extract<39:32>(v2058)
  t480 = extract<31:24>(v2058)
  t481 = extract<23:16>(v2058)
  t482 = extract<15:8>(v2058)
  t483 = extract<63:56>(v2056)
  t484 = extract<55:48>(v2056)
  t485 = extract<47:40>(v2056)
  t486 = extract<39:32>(v2056)
  t487 = extract<31:24>(v2056)
  t488 = extract<23:16>(v2056)
  t489 = extract<15:8>(v2056)
  t490 = extract<63:56>(v2051)
  t491 = extract<55:48>(v2051)
  t492 = extract<47:40>(v2051)
  t493 = extract<39:32>(v2051)
  t494 = extract<31:24>(v2051)
  t495 = extract<23:16>(v2051)
  t496 = extract<15:8>(v2051)
  t497 = extract<63:56>(v2053)
  t498 = extract<55:48>(v2053)
  t499 = extract<47:40>(v2053)
  t500 = extract<39:32>(v2053)
  t501 = extract<31:24>(v2053)
  t502 = extract<23:16>(v2053)
  t503 = extract<15:8>(v2053)
  t504 = extract<63:56>(v2055)
  t505 = extract<55:48>(v2055)
  t506 = extract<47:40>(v2055)
  t507 = extract<39:32>(v2055)
  t508 = extract<31:24>(v2055)
  t509 = extract<23:16>(v2055)
  t510 = extract<15:8>(v2055)
  t511 = extract<63:56>(v2057)
  t512 = extract<55:48>(v2057)
  t513 = extract<47:40>(v2057)
  t514 = extract<39:32>(v2057)
  t515 = extract<31:24>(v2057)
  t516 = extract<23:16>(v2057)
  t517 = extract<15:8>(v2057)
  t518 = extract<63:56>(v2403)
  t519 = extract<55:48>(v2403)
  t520 = extract<47:40>(v2403)
  t521 = extract<39:32>(v2403)
  t522 = extract<31:24>(v2403)
  t523 = extract<23:16>(v2403)
  t524 = extract<15:8>(v2403)
  t525 = extract<63:56>(v2059)
  t526 = extract<55:48>(v2059)
  t527 = extract<47:40>(v2059)
  t528 = extract<39:32>(v2059)
  t529 = extract<31:24>(v2059)
  t530 = extract<23:16>(v2059)
  t531 = extract<15:8>(v2059)
  t532 = extract<63:56>(v2049)
  t533 = extract<55:48>(v2049)
  t534 = extract<47:40>(v2049)
  t535 = extract<39:32>(v2049)
  t536 = extract<31:24>(v2049)
  t537 = extract<23:16>(v2049)
  t538 = extract<15:8>(v2049)
  t539 = extract<15:0>(v2057)
  t540 = zext<?>(v3683)
  t541 = extract<63:56>(v3734)
  t542 = extract<55:48>(v3734)
  t543 = extract<47:40>(v3734)
  t544 = extract<39:32>(v3734)
  t545 = extract<31:24>(v3734)
  t546 = extract<23:16>(v3734)
  t547 = extract<15:8>(v3734)
  t548 = extract<63:56>(v3685)
  t549 = extract<55:48>(v3685)
  t550 = extract<47:40>(v3685)
  t551 = extract<39:32>(v3685)
  t552 = extract<31:24>(v3684)
  t553 = extract<23:16>(v3684)
  t554 = extract<63:56>(v3858)
  t555 = extract<55:48>(v3858)
  t556 = extract<47:40>(v3858)
  t557 = extract<39:32>(v3858)
  t558 = extract<31:24>(v3858)
  t559 = extract<23:16>(v3858)
  t560 = extract<15:8>(v3858)
  t561 = extract<63:56>(v3847)
  t562 = extract<55:48>(v3847)
  t563 = extract<47:40>(v3847)
  t564 = extract<39:32>(v3847)
  t565 = extract<31:24>(v3847)
  t566 = extract<23:16>(v3847)
  t567 = extract<15:8>(v3847)
  t568 = extract<63:56>((v3858 ^ v3847))
  t569 = extract<55:48>((v3858 ^ v3847))
  t570 = extract<47:40>((v3858 ^ v3847))
  t571 = extract<39:32>((v3858 ^ v3847))
  t572 = extract<31:24>((v3858 ^ v3847))
  t573 = extract<23:16>((v3858 ^ v3847))
  t574 = extract<15:8>((v3858 ^ v3847))
  t575 = (v3858 ^ v3847)
  t576 = (v4423 - v4692)
  t577 = ((v4707 == 0) ? 0x1 : 0x0)
  t578 = ((v4724 == 0) ? 0x1 : 0x0)
  t579 = ((v4737 == 0) ? 0x1 : 0x0)
  t580 = (extract<31:0>(v4711) & extract<31:0>(v4757))
  t581 = extract<63:56>(v4760)
  t582 = extract<55:48>(v4760)
  t583 = extract<47:40>(v4760)
  t584 = extract<39:32>(v4760)
  t585 = extract<31:24>(v4759)
  t586 = extract<23:16>(v4759)
  t587 = extract<15:8>(v4759)
  t588 = (v5339 - v5346)
  t589 = ((v5354 == 1) ? 0x1 : 0x0)
  t590 = extract<63:56>(v5190)
  t591 = extract<55:48>(v5190)
  t592 = extract<47:40>(v5190)
  t593 = extract<39:32>(v5190)
  t594 = extract<31:24>(v5190)
  t595 = extract<23:16>(v5190)
  t596 = extract<15:8>(v5190)
  t597 = (v5426 - v5433)
  t598 = ((v5441 == 1) ? 0x1 : 0x0)
  t599 = extract<31:0>(v5443)
  t600 = (v5500 - v5517)
  t601 = ((v5525 == 1) ? 0x1 : 0x0)
  t602 = ((((v5441 == 1) ? 0x1 : 0x0) & ((v5354 == 1) ? 0x1 : 0x0)) & ((v5525 == 1) ? 0x1 : 0x0))
  t603 = zext<?>(v5540)
  t604 = (v5541 | 0x1)
  t605 = extract<63:56>(v5670)
  t606 = extract<55:48>(v5670)
  t607 = extract<47:40>(v5670)
  t608 = extract<39:32>(v5670)
  t609 = extract<31:24>(v5670)
  t610 = extract<23:16>(v5670)
  t611 = extract<15:8>(v5670)
  t612 = extract<63:56>(v5691)
  t613 = extract<55:48>(v5691)
  t614 = extract<47:40>(v5691)
  t615 = extract<39:32>(v5691)
  t616 = extract<31:24>(v5691)
  t617 = extract<23:16>(v5691)
  t618 = extract<15:8>(v5691)
  t619 = extract<63:56>(v5710)
  t620 = extract<55:48>(v5710)
  t621 = extract<47:40>(v5710)
  t622 = extract<39:32>(v5710)
  t623 = extract<31:24>(v5710)
  t624 = extract<23:16>(v5710)
  t625 = extract<15:8>(v5710)
  t626 = extract<63:56>(v5753)
  t627 = extract<55:48>(v5753)
  t628 = extract<47:40>(v5753)
  t629 = extract<39:32>(v5753)
  t630 = extract<31:24>(v5753)
  t631 = extract<23:16>(v5753)
  t632 = extract<15:8>(v5753)
  t633 = extract<63:56>(v5779)
  t634 = extract<55:48>(v5779)
  t635 = extract<47:40>(v5779)
  t636 = extract<39:32>(v5779)
  t637 = extract<31:24>(v5779)
  t638 = extract<23:16>(v5779)
  t639 = extract<15:8>(v5779)
  t640 = extract<63:56>(v5805)
  t641 = extract<55:48>(v5805)
  t642 = extract<47:40>(v5805)
  t643 = extract<39:32>(v5805)
  t644 = extract<31:24>(v5805)
  t645 = extract<23:16>(v5805)
  t646 = extract<15:8>(v5805)
  t647 = extract<63:56>(v5846)
  t648 = extract<55:48>(v5846)
  t649 = extract<47:40>(v5846)
  t650 = extract<39:32>(v5846)
  t651 = extract<31:24>(v5846)
  t652 = extract<23:16>(v5846)
  t653 = extract<15:8>(v5846)
  t654 = extract<31:0>(v5818)
  t655 = (v6582 & 0x7fffffff)
  t656 = extract<31:0>((0x18 + v5818))
  t657 = (v6595 & 0x7fffffff)
  t658 = extract<63:56>(v5818)
  t659 = extract<55:48>(v5818)
  t660 = extract<47:40>(v5818)
  t661 = extract<39:32>(v5818)
  t662 = extract<31:24>(v5818)
  t663 = extract<23:16>(v5818)
  t664 = extract<15:8>(v5818)
  t665 = extract<31:0>(v6619)
  t666 = (v6626 & 0x7fffffff)
  t667 = (v6598 - v6587)
  t668 = (extract<31:0>(v6619) + zext<?>(v6639))
  t669 = (v6645 & 0x7fffffff)
  t670 = (v6670 - v6629)
  t671 = (extract<7:0>(v6678) + zext<?>(v6687))
  t672 = zext<?>(v6701)
  t673 = (v4759 | 0x1)
  t674 = concat(v6511, v6512, v6513, v6514)
  t675 = (v6998 - v6983)
  t676 = (extract<31:0>(v7005) + zext<?>(v7014))
  t677 = extract<63:56>(v7036)
  t678 = extract<55:48>(v7036)
  t679 = extract<47:40>(v7036)
  t680 = extract<39:32>(v7036)
  t681 = extract<31:24>(v7036)
  t682 = extract<23:16>(v7036)
  t683 = extract<15:8>(v7036)
  t684 = extract<63:56>(v7354)
  t685 = extract<55:48>(v7354)
  t686 = extract<47:40>(v7354)
  t687 = extract<39:32>(v7354)
  t688 = extract<31:24>(v7354)
  t689 = extract<23:16>(v7354)
  t690 = extract<15:8>(v7354)
  t691 = extract<63:56>(v8029)
  t692 = extract<55:48>(v8029)
  t693 = extract<47:40>(v8029)
  t694 = extract<39:32>(v8029)
  t695 = extract<31:24>(v8029)
  t696 = extract<23:16>(v8029)
  t697 = extract<15:8>(v8029)
  t698 = extract<63:56>(v8143)
  t699 = extract<55:48>(v8143)
  t700 = extract<47:40>(v8143)
  t701 = extract<39:32>(v8143)
  t702 = extract<31:24>(v8143)
  t703 = extract<23:16>(v8143)
  t704 = extract<15:8>(v8143)
  t705 = (0x69 & ((((v4737 == 0) ? 0x1 : 0x0) | 0x1) | (((v4724 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0))))
  t706 = zext<?>(v8215)
  t707 = extract<63:56>(v8217)
  t708 = extract<55:48>(v8217)
  t709 = extract<47:40>(v8217)
  t710 = extract<39:32>(v8217)
  t711 = extract<31:24>(v8216)
  t712 = extract<23:16>(v8216)
  t713 = extract<15:8>(v8216)
  t714 = extract<63:56>(v8241)
  t715 = extract<55:48>(v8241)
  t716 = extract<47:40>(v8241)
  t717 = extract<39:32>(v8241)
  t718 = extract<31:24>(v8241)
  t719 = extract<23:16>(v8241)
  t720 = extract<15:8>(v8241)
  t721 = (v8343 - 0x20)
  t722 = (extract<31:0>(v8350) + zext<?>(v8359))
  t723 = extract<63:56>(v8452)
  t724 = extract<55:48>(v8452)
  t725 = extract<47:40>(v8452)
  t726 = extract<39:32>(v8452)
  t727 = extract<31:24>(v8452)
  t728 = extract<23:16>(v8452)
  t729 = extract<15:8>(v8452)
  t730 = extract<63:56>(v8630)
  t731 = extract<55:48>(v8630)
  t732 = extract<47:40>(v8630)
  t733 = extract<39:32>(v8630)
  t734 = extract<31:24>(v8630)
  t735 = extract<23:16>(v8630)
  t736 = extract<15:8>(v8630)
  t737 = extract<63:56>(v8967)
  t738 = extract<55:48>(v8967)
  t739 = extract<47:40>(v8967)
  t740 = extract<39:32>(v8967)
  t741 = extract<31:24>(v8967)
  t742 = extract<23:16>(v8967)
  t743 = extract<15:8>(v8967)
  t744 = extract<63:56>(v9078)
  t745 = extract<55:48>(v9078)
  t746 = extract<47:40>(v9078)
  t747 = extract<39:32>(v9078)
  t748 = extract<31:24>(v9078)
  t749 = extract<23:16>(v9078)
  t750 = extract<15:8>(v9078)
  t751 = (0x1 | ((((v5441 == 1) ? 0x1 : 0x0) & ((v5525 == 1) ? 0x1 : 0x0)) & ((v5354 == 1) ? 0x1 : 0x0)))
  t752 = zext<?>(v9155)
  t753 = (v9156 | 0x268dce69)
  t754 = extract<63:56>(v9382)
  t755 = extract<55:48>(v9382)
  t756 = extract<47:40>(v9382)
  t757 = extract<39:32>(v9382)
  t758 = extract<31:24>(v9382)
  t759 = extract<23:16>(v9382)
  t760 = extract<15:8>(v9382)
  t761 = extract<63:56>(v9969)
  t762 = extract<55:48>(v9969)
  t763 = extract<47:40>(v9969)
  t764 = extract<39:32>(v9969)
  t765 = extract<31:24>(v9969)
  t766 = extract<23:16>(v9969)
  t767 = extract<15:8>(v9969)
  t768 = extract<63:56>(v10009)
  t769 = extract<55:48>(v10009)
  t770 = extract<47:40>(v10009)
  t771 = extract<39:32>(v10009)
  t772 = extract<31:24>(v10009)
  t773 = extract<23:16>(v10009)
  t774 = extract<15:8>(v10009)
  t775 = extract<63:56>(v10026)
  t776 = extract<55:48>(v10026)
  t777 = extract<47:40>(v10026)
  t778 = extract<39:32>(v10026)
  t779 = extract<31:24>(v10026)
  t780 = extract<23:16>(v10026)
  t781 = extract<15:8>(v10026)
  t782 = extract<63:56>(v10043)
  t783 = extract<55:48>(v10043)
  t784 = extract<47:40>(v10043)
  t785 = extract<39:32>(v10043)
  t786 = extract<31:24>(v10043)
  t787 = extract<23:16>(v10043)
  t788 = extract<15:8>(v10043)
  t789 = extract<63:56>(v18053)
  t790 = extract<55:48>(v18053)
  t791 = extract<47:40>(v18053)
  t792 = extract<39:32>(v18053)
  t793 = extract<31:24>(v18053)
  t794 = extract<23:16>(v18053)
  t795 = extract<15:8>(v18053)
  t796 = extract<63:56>(v18085)
  t797 = extract<55:48>(v18085)
  t798 = extract<47:40>(v18085)
  t799 = extract<39:32>(v18085)
  t800 = extract<31:24>(v18085)
  t801 = extract<23:16>(v18085)
  t802 = extract<15:8>(v18085)
  t803 = extract<63:56>(v18098)
  t804 = extract<55:48>(v18098)
  t805 = extract<47:40>(v18098)
  t806 = extract<39:32>(v18098)
  t807 = extract<31:24>(v18098)
  t808 = extract<23:16>(v18098)
  t809 = extract<15:8>(v18098)
  t810 = extract<63:56>(v18111)
  t811 = extract<55:48>(v18111)
  t812 = extract<47:40>(v18111)
  t813 = extract<39:32>(v18111)
  t814 = extract<31:24>(v18111)
  t815 = extract<23:16>(v18111)
  t816 = extract<15:8>(v18111)
  t817 = extract<63:56>(v18124)
  t818 = extract<55:48>(v18124)
  t819 = extract<47:40>(v18124)
  t820 = extract<39:32>(v18124)
  t821 = extract<31:24>(v18124)
  t822 = extract<23:16>(v18124)
  t823 = extract<15:8>(v18124)
  t824 = extract<63:56>(v18137)
  t825 = extract<55:48>(v18137)
  t826 = extract<47:40>(v18137)
  t827 = extract<39:32>(v18137)
  t828 = extract<31:24>(v18137)
  t829 = extract<23:16>(v18137)
  t830 = extract<15:8>(v18137)
  t831 = extract<63:56>(v18165)
  t832 = extract<55:48>(v18165)
  t833 = extract<47:40>(v18165)
  t834 = extract<39:32>(v18165)
  t835 = extract<31:24>(v18165)
  t836 = extract<23:16>(v18165)
  t837 = extract<15:8>(v18165)
  t838 = extract<63:56>(v18178)
  t839 = extract<55:48>(v18178)
  t840 = extract<47:40>(v18178)
  t841 = extract<39:32>(v18178)
  t842 = extract<31:24>(v18178)
  t843 = extract<23:16>(v18178)
  t844 = extract<15:8>(v18178)
  t845 = extract<63:56>(v18191)
  t846 = extract<55:48>(v18191)
  t847 = extract<47:40>(v18191)
  t848 = extract<39:32>(v18191)
  t849 = extract<31:24>(v18191)
  t850 = extract<23:16>(v18191)
  t851 = extract<15:8>(v18191)
  t852 = extract<63:56>(v18204)
  t853 = extract<55:48>(v18204)
  t854 = extract<47:40>(v18204)
  t855 = extract<39:32>(v18204)
  t856 = extract<31:24>(v18204)
  t857 = extract<23:16>(v18204)
  t858 = extract<15:8>(v18204)
  t859 = extract<63:56>(v18305)
  t860 = extract<55:48>(v18305)
  t861 = extract<47:40>(v18305)
  t862 = extract<39:32>(v18305)
  t863 = extract<31:24>(v18305)
  t864 = extract<23:16>(v18305)
  t865 = extract<15:8>(v18305)
  t866 = (extract<31:0>(v18337) + zext<?>(v18353))
  t867 = ((v18359 + 0xffffffff) + 0x1)
  t868 = (v18509 - v18518)
  t869 = extract<63:56>(v18516)
  t870 = extract<55:48>(v18516)
  t871 = extract<47:40>(v18516)
  t872 = extract<39:32>(v18516)
  t873 = extract<31:24>(v18516)
  t874 = extract<23:16>(v18516)
  t875 = extract<15:8>(v18516)
  t876 = (v18588 - v18606)
  t877 = (extract<31:0>(v18618) & extract<31:0>(v18535))
  t878 = extract<31:24>(v18620)
  t879 = extract<23:16>(v18620)
  t880 = extract<15:8>(v18620)
  t881 = extract<7:0>(v18620)
  t882 = (v18688 - v18695)
  t883 = ((v18703 == 1) ? 0x1 : 0x0)
  t884 = extract<31:0>(v18707)
  t885 = (v18620 & extract<31:0>(v18707))
  t886 = extract<63:56>(v18719)
  t887 = extract<55:48>(v18719)
  t888 = extract<47:40>(v18719)
  t889 = extract<39:32>(v18719)
  t890 = extract<31:24>(v18718)
  t891 = extract<23:16>(v18718)
  t892 = extract<15:8>(v18718)
  t893 = extract<63:56>(v18832)
  t894 = extract<55:48>(v18832)
  t895 = extract<47:40>(v18832)
  t896 = extract<39:32>(v18832)
  t897 = extract<31:24>(v18832)
  t898 = extract<23:16>(v18832)
  t899 = extract<15:8>(v18832)
  t900 = extract<63:56>(v18856)
  t901 = extract<55:48>(v18856)
  t902 = extract<47:40>(v18856)
  t903 = extract<39:32>(v18856)
  t904 = extract<31:24>(v18856)
  t905 = extract<23:16>(v18856)
  t906 = extract<15:8>(v18856)
  t907 = (v18839 - v18868)
  t908 = (extract<31:0>(v18882) + extract<31:0>(v18902))
  t909 = extract<63:56>(v18902)
  t910 = extract<55:48>(v18902)
  t911 = extract<47:40>(v18902)
  t912 = extract<39:32>(v18902)
  t913 = extract<31:24>(v18902)
  t914 = extract<23:16>(v18902)
  t915 = extract<15:8>(v18902)
  t916 = (v18875 - v18868)
  t917 = ((v18926 + extract<31:0>(v18924)) + zext<?>(v18948))
  t918 = (v18954 - 0x1)
  t919 = extract<63:56>(v18978)
  t920 = extract<55:48>(v18978)
  t921 = extract<47:40>(v18978)
  t922 = extract<39:32>(v18978)
  t923 = extract<31:24>(v18978)
  t924 = extract<23:16>(v18978)
  t925 = extract<15:8>(v18978)
  t926 = extract<63:56>(v19073)
  t927 = extract<55:48>(v19073)
  t928 = extract<47:40>(v19073)
  t929 = extract<39:32>(v19073)
  t930 = extract<31:24>(v19073)
  t931 = extract<23:16>(v19073)
  t932 = extract<15:8>(v19073)
  t933 = (v19103 - v19094)
  t934 = ((extract<31:0>(v19110) + extract<31:0>(v18902)) + zext<?>(v19119))
  t935 = extract<63:56>(v19141)
  t936 = extract<55:48>(v19141)
  t937 = extract<47:40>(v19141)
  t938 = extract<39:32>(v19141)
  t939 = extract<31:24>(v19141)
  t940 = extract<23:16>(v19141)
  t941 = extract<15:8>(v19141)
  t942 = extract<63:56>(v19169)
  t943 = extract<55:48>(v19169)
  t944 = extract<47:40>(v19169)
  t945 = extract<39:32>(v19169)
  t946 = extract<31:24>(v19169)
  t947 = extract<23:16>(v19169)
  t948 = extract<15:8>(v19169)
  t949 = extract<63:56>(v21232)
  t950 = extract<55:48>(v21232)
  t951 = extract<47:40>(v21232)
  t952 = extract<39:32>(v21232)
  t953 = extract<31:24>(v21232)
  t954 = extract<23:16>(v21232)
  t955 = extract<15:8>(v21232)
  t956 = extract<63:56>(v21312)
  t957 = extract<55:48>(v21312)
  t958 = extract<47:40>(v21312)
  t959 = extract<39:32>(v21312)
  t960 = extract<31:24>(v21312)
  t961 = extract<23:16>(v21312)
  t962 = extract<15:8>(v21312)
  t963 = (extract<31:0>(v21332) & extract<31:0>(v21250))
  t964 = extract<63:56>(v21335)
  t965 = extract<55:48>(v21335)
  t966 = extract<47:40>(v21335)
  t967 = extract<39:32>(v21335)
  t968 = extract<31:24>(v21334)
  t969 = extract<23:16>(v21334)
  t970 = extract<15:8>(v21334)
  t971 = extract<63:56>(v21404)
  t972 = extract<55:48>(v21404)
  t973 = extract<47:40>(v21404)
  t974 = extract<39:32>(v21404)
  t975 = extract<31:24>(v21404)
  t976 = extract<23:16>(v21404)
  t977 = extract<15:8>(v21404)
  t978 = extract<63:56>(v21611)
  t979 = extract<55:48>(v21611)
  t980 = extract<47:40>(v21611)
  t981 = extract<39:32>(v21611)
  t982 = extract<31:24>(v21611)
  t983 = extract<23:16>(v21611)
  t984 = extract<15:8>(v21611)
  t985 = extract<63:56>(v21649)
  t986 = extract<55:48>(v21649)
  t987 = extract<47:40>(v21649)
  t988 = extract<39:32>(v21649)
  t989 = extract<31:24>(v21649)
  t990 = extract<23:16>(v21649)
  t991 = extract<15:8>(v21649)
  t992 = extract<63:56>(v21792)
  t993 = extract<55:48>(v21792)
  t994 = extract<47:40>(v21792)
  t995 = extract<39:32>(v21792)
  t996 = extract<31:24>(v21792)
  t997 = extract<23:16>(v21792)
  t998 = extract<15:8>(v21792)
  t999 = extract<63:56>(v21887)
  t1000 = extract<55:48>(v21887)
  t1001 = extract<47:40>(v21887)
  t1002 = extract<39:32>(v21887)
  t1003 = extract<31:24>(v21887)
  t1004 = extract<23:16>(v21887)
  t1005 = extract<15:8>(v21887)
  t1006 = extract<63:56>(v22811)
  t1007 = extract<55:48>(v22811)
  t1008 = extract<47:40>(v22811)
  t1009 = extract<39:32>(v22811)
  t1010 = extract<31:24>(v22811)
  t1011 = extract<23:16>(v22811)
  t1012 = extract<15:8>(v22811)
  t1013 = extract<63:56>(v22927)
  t1014 = extract<55:48>(v22927)
  t1015 = extract<47:40>(v22927)
  t1016 = extract<39:32>(v22927)
  t1017 = extract<31:24>(v22927)
  t1018 = extract<23:16>(v22927)
  t1019 = extract<15:8>(v22927)
  t1020 = (((v23134 == 0) ? 0x1 : 0x0) | 0x1)
  t1021 = zext<?>(v23151)
  t1022 = (v23152 & 0xb)
  t1023 = (0xb & v23152)
  t1024 = (0x1 & v23183)
  t1025 = (v23218 & extract<31:0>(v18707))
  t1026 = (v23226 & v18620)
  t1027 = extract<63:56>(v23261)
  t1028 = extract<55:48>(v23261)
  t1029 = extract<47:40>(v23261)
  t1030 = extract<39:32>(v23261)
  t1031 = extract<31:24>(v23261)
  t1032 = extract<23:16>(v23261)
  t1033 = extract<15:8>(v23261)
  t1034 = extract<63:56>(v23319)
  t1035 = extract<55:48>(v23319)
  t1036 = extract<47:40>(v23319)
  t1037 = extract<39:32>(v23319)
  t1038 = extract<31:24>(v23319)
  t1039 = extract<23:16>(v23319)
  t1040 = extract<15:8>(v23319)
  t1041 = extract<63:56>(v23361)
  t1042 = extract<55:48>(v23361)
  t1043 = extract<47:40>(v23361)
  t1044 = extract<39:32>(v23361)
  t1045 = extract<31:24>(v23361)
  t1046 = extract<23:16>(v23361)
  t1047 = extract<15:8>(v23361)
  t1048 = extract<63:56>(v23388)
  t1049 = extract<55:48>(v23388)
  t1050 = extract<47:40>(v23388)
  t1051 = extract<39:32>(v23388)
  t1052 = extract<31:24>(v23388)
  t1053 = extract<23:16>(v23388)
  t1054 = extract<15:8>(v23388)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14019f17d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417a92ea: mov rbp, rsp
    rbp = v2770;

    // 0x1417a92f4: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1417a92fc: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1417a9304: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1417a932a: mov rax, r13
    rax = v2794;

    // 0x1417a932d: xor rax, rdx
    rax = v2809;

    // 0x1417a9334: mov rcx, rax
    rcx = v2820;

    // 0x1417a933b: mov rsi, rax
    rsi = v2820;

    // 0x1417a9345: mov rcx, rdi
    rcx = v2807;

    // 0x1417a934b: mov r14, rcx
    r14 = v2851;

    // 0x1417a9355: mov r11, rsi
    r11 = v2872;

    // 0x1417a9362: mov rdi, r13
    rdi = v2794;

    // 0x1417a9365: xor rdi, rsi
    rdi = v2881;

    // 0x1417a936c: mov rcx, rdi
    rcx = v2892;

    // 0x1417a9373: mov r8, rdi
    r8 = v2892;

    // 0x1417a93b7: mov rsi, r13
    rsi = v2794;

    // 0x1417a93ba: xor rsi, rdx
    rsi = v2969;

    // 0x1417a93c1: mov rcx, rsi
    rcx = v2980;

    // 0x1417a93c8: mov rdi, rsi
    rdi = v2980;

    // 0x1417a93f0: sete bl
    rbx = t1;

    // 0x1417a9400: mov rsi, r13
    rsi = v2794;

    // 0x1417a9403: xor rsi, rdx
    rsi = v3054;

    // 0x1417a940a: mov rcx, rsi
    rcx = v3065;

    // 0x1417a9411: mov rdi, rsi
    rdi = v3065;

    // 0x1417a941e: and bl, r8b
    rbx = t1;

    // 0x1417a9450: imul rcx, rsi
    rcx = v3129;

    // 0x1417a94e0: imul rax, rcx
    rax = v3307;

    // 0x1417a94ee: mov rsi, r13
    rsi = v2794;

    // 0x1417a94f1: xor rsi, rdx
    rsi = v3357;

    // 0x1417a94f8: mov rcx, rsi
    rcx = v3368;

    // 0x1417a94ff: mov rdi, rsi
    rdi = v3368;

    // 0x1417a9524: mov rdx, r13
    rdx = v2794;

    // 0x1417a9527: mov r9, r13
    r9 = v2794;

    // 0x1417a952a: xor rdx, rax
    rdx = v3427;

    // 0x1417a9531: mov rcx, rdx
    rcx = v3440;

    // 0x1417a9538: mov rsi, rdx
    rsi = v3440;

    // 0x1417a954c: mov r8, rdi
    r8 = v3423;

    // 0x1417a9566: mov rsi, r13
    rsi = v2794;

    // 0x1417a9569: xor rsi, rdx
    rsi = v3498;

    // 0x1417a9570: mov rcx, rsi
    rcx = v3509;

    // 0x1417a9577: mov rdi, rsi
    rdi = v3509;

    // 0x1417a95a1: or rcx, rax
    rcx = v3491;

    // 0x1417a95b4: mov rdx, r13
    rdx = v2794;

    // 0x1417a95b7: xor rdx, rax
    rdx = v3599;

    // 0x1417a95be: mov rcx, rdx
    rcx = v3610;

    // 0x1417a95c5: mov rsi, rdx
    rsi = v3610;

    // 0x1417a95ee: movzx eax, word ptr [r12 + 0x120]
    rax = t2;

    // 0x1417a9601: mov rsi, rax
    rsi = v3685;

    // 0x1417a9604: xor rsi, rdx
    rsi = t3;

    // 0x1417a9607: imul rsi, rdx
    rsi = t4;

    // 0x1417a960b: mov rcx, rsi
    rcx = v3698;

    // 0x1417a960e: shr rcx, 0x3c
    rcx = t5;

    // 0x1417a9612: mov rdi, rsi
    rdi = v3698;

    // 0x1417a9615: shr rdi, 0x20
    rdi = t6;

    // 0x1417a9619: shr rdi, cl
    rdi = t7;

    // 0x1417a961c: xor rdi, rsi
    rdi = t8;

    // 0x1417a961f: imul rdi, rdx
    rdi = t9;

    // 0x1417a9631: mov rdx, rax
    rdx = v3685;

    // 0x1417a9634: xor rdx, rsi
    rdx = t10;

    // 0x1417a9637: imul rdx, rsi
    rdx = t11;

    // 0x1417a963b: mov rcx, rdx
    rcx = v3760;

    // 0x1417a963e: shr rcx, 0x3c
    rcx = t12;

    // 0x1417a9642: mov r14, rdx
    r14 = v3760;

    // 0x1417a9645: shr r14, 0x20
    r14 = t13;

    // 0x1417a9649: shr r14, cl
    r14 = t14;

    // 0x1417a964c: xor r14, rdx
    r14 = t15;

    // 0x1417a9659: mov r8, rax
    r8 = v3685;

    // 0x1417a9660: xor r8, rdi
    r8 = t16;

    // 0x1417a9663: imul r8, rdi
    r8 = t17;

    // 0x1417a9667: mov rcx, r8
    rcx = v3818;

    // 0x1417a966a: shr rcx, 0x3c
    rcx = t18;

    // 0x1417a966e: mov rdx, r8
    rdx = v3818;

    // 0x1417a9671: shr rdx, 0x20
    rdx = t19;

    // 0x1417a9675: shr rdx, cl
    rdx = t20;

    // 0x1417a9678: imul r14, rsi
    r14 = t21;

    // 0x1417a967c: xor rdx, r8
    rdx = t22;

    // 0x1417a967f: imul rdx, rdi
    rdx = t23;

    // 0x1417a9691: mov rdi, rax
    rdi = v3685;

    // 0x1417a9694: xor rdi, rsi
    rdi = t24;

    // 0x1417a9697: imul rdi, rsi
    rdi = t25;

    // 0x1417a969b: mov rcx, rdi
    rcx = v3884;

    // 0x1417a969e: shr rcx, 0x3c
    rcx = t26;

    // 0x1417a96a2: mov r13, rdi
    r13 = v3884;

    // 0x1417a96a5: shr r13, 0x20
    r13 = t27;

    // 0x1417a96a9: shr r13, cl
    r13 = t28;

    // 0x1417a96ac: xor r13, rdi
    r13 = t29;

    // 0x1417a96b9: mov rax, r9
    rax = v3431;

    // 0x1417a96bc: xor r9, rdi
    r9 = v3920;

    // 0x1417a96c3: mov rcx, r9
    rcx = v3931;

    // 0x1417a96ca: mov r8, r9
    r8 = v3931;

    // 0x1417a96d4: imul r13, rsi
    r13 = t30;

    // 0x1417a96e9: mov rdi, rax
    rdi = v3922;

    // 0x1417a96ec: xor rdi, rsi
    rdi = v3975;

    // 0x1417a96f3: mov rcx, rdi
    rcx = v3986;

    // 0x1417a96fa: mov r9, rdi
    r9 = v3986;

    // 0x1417a9711: mov r11, rax
    r11 = v3922;

    // 0x1417a9714: xor r11, rdi
    r11 = v4022;

    // 0x1417a971b: mov rcx, r11
    rcx = v4033;

    // 0x1417a9722: mov r10, r11
    r10 = v4033;

    // 0x1417a9745: mov rbx, rax
    rbx = v3922;

    // 0x1417a9748: xor rbx, rsi
    rbx = v4077;

    // 0x1417a974f: mov rcx, rbx
    rcx = v4099;

    // 0x1417a9756: mov rdi, rbx
    rdi = v4099;

    // 0x1417a9774: mov r12, rdx
    r12 = v4128;

    // 0x1417a9777: xor r12, r15
    r12 = v4130;

    // 0x1417a977e: mov rcx, r12
    rcx = v4152;

    // 0x1417a9785: mov r11, r12
    r11 = v4152;

    // 0x1417a97a7: mov r15, rdx
    r15 = v4128;

    // 0x1417a97aa: xor r15, rcx
    r15 = v4203;

    // 0x1417a97b1: mov rcx, r15
    rcx = v4214;

    // 0x1417a97b8: mov rsi, r15
    rsi = v4214;

    // 0x1417a97cc: mov rbx, rdx
    rbx = v4128;

    // 0x1417a97d3: xor rbx, r12
    rbx = v4243;

    // 0x1417a97da: mov rcx, rbx
    rcx = v4265;

    // 0x1417a97e1: mov rax, rbx
    rax = v4265;

    // 0x1417a980d: xor rdx, r12
    rdx = v4318;

    // 0x1417a9814: mov rcx, rdx
    rcx = v4327;

    // 0x1417a981b: mov r15, rdx
    r15 = v4327;

    // 0x1417a983d: mov r12, qword ptr [rbp - 0x28]
    r12 = v3734;

    // 0x1417a9841: xor r12, r14
    r12 = t31;

    // 0x1417a9848: xor r13, r14
    r13 = t32;

    // 0x1417a9887: mov r15, rsi
    r15 = v4531;

    // 0x1417a98dc: mov r11, rsi
    r11 = v4630;

    // 0x1417a9920: sete dl
    rdx = t33;

    // 0x1417a9923: mov r9, rdx
    r9 = v4709;

    // 0x1417a9934: xor rax, qword ptr [rbp - 0x18]
    rax = t34;

    // 0x1417a9946: xor rdx, r12
    rdx = t35;

    // 0x1417a9950: or rdx, rax
    rdx = t36;

    // 0x1417a9953: sete r8b
    r8 = t37;

    // 0x1417a9957: and r9d, r8d
    r9 = t38;

    // 0x1417a995a: mov r14, r9
    r14 = v4760;

    // 0x1417a9975: or rbx, rcx
    rbx = v4544;

    // 0x1417a998c: mov r11, qword ptr [rbp - 0x48]
    r11 = v3922;

    // 0x1417a9990: mov rsi, r11
    rsi = v4850;

    // 0x1417a9993: xor rsi, rdx
    rsi = v4848;

    // 0x1417a999a: mov rcx, rsi
    rcx = v4861;

    // 0x1417a99a1: mov rax, rsi
    rax = v4861;

    // 0x1417a99a8: shr rax, cl
    rax = v4876;

    // 0x1417a99b5: mov r8, r11
    r8 = v4850;

    // 0x1417a99b8: mov rbx, r11
    rbx = v4850;

    // 0x1417a99bb: xor r8, rdi
    r8 = v4890;

    // 0x1417a99c2: mov rcx, r8
    rcx = v4903;

    // 0x1417a99c9: mov r10, r8
    r10 = v4903;

    // 0x1417a99e1: mov r9, qword ptr [rbp - 0x58]
    r9 = v2796;

    // 0x1417a99e8: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3238;

    // 0x1417a99f5: mov edx, r14d
    rdx = t38;

    // 0x1417a99fa: mov r12, rdx
    r12 = v4980;

    // 0x1417a9a04: mov r11, rcx
    r11 = v4958;

    // 0x1417a9a29: mov rsi, rbx
    rsi = v4894;

    // 0x1417a9a2c: xor rsi, rdx
    rsi = v5025;

    // 0x1417a9a33: mov rcx, rsi
    rcx = v5036;

    // 0x1417a9a3a: mov rdi, rsi
    rdi = v5036;

    // 0x1417a9a6d: mov rsi, rbx
    rsi = v4894;

    // 0x1417a9a70: xor rsi, rdx
    rsi = v5099;

    // 0x1417a9a77: mov rcx, rsi
    rcx = v5110;

    // 0x1417a9a7e: mov rdi, rsi
    rdi = v5110;

    // 0x1417a9a85: shr rdi, cl
    rdi = v5125;

    // 0x1417a9aad: mov rbx, qword ptr [rbp - 0x100]
    rbx = v2673;

    // 0x1417a9ab4: mov rcx, qword ptr [rbx + 0x88]
    rcx = v2058;

    // 0x1417a9ac5: mov rdi, rcx
    rdi = v5184;

    // 0x1417a9ac8: mov r14, rcx
    r14 = v5184;

    // 0x1417a9acb: xor rdi, rdx
    rdi = t39;

    // 0x1417a9ace: imul rdi, rdx
    rdi = t40;

    // 0x1417a9ad2: mov rcx, rdi
    rcx = v5199;

    // 0x1417a9ad5: shr rcx, 0x3c
    rcx = t41;

    // 0x1417a9ad9: mov rsi, rdi
    rsi = v5199;

    // 0x1417a9adc: shr rsi, 0x20
    rsi = t42;

    // 0x1417a9ae0: shr rsi, cl
    rsi = t43;

    // 0x1417a9ae3: xor rsi, rdi
    rsi = t44;

    // 0x1417a9ae6: imul rsi, rdx
    rsi = t45;

    // 0x1417a9af4: mov r8, r14
    r8 = v5190;

    // 0x1417a9af7: xor r8, rdi
    r8 = t46;

    // 0x1417a9afa: imul r8, rdi
    r8 = t47;

    // 0x1417a9afe: mov rcx, r8
    rcx = v5250;

    // 0x1417a9b01: shr rcx, 0x3c
    rcx = t48;

    // 0x1417a9b05: mov rdx, r8
    rdx = v5250;

    // 0x1417a9b08: shr rdx, 0x20
    rdx = t49;

    // 0x1417a9b0c: shr rdx, cl
    rdx = t50;

    // 0x1417a9b0f: xor rdx, r8
    rdx = t51;

    // 0x1417a9b12: imul rdx, rdi
    rdx = t52;

    // 0x1417a9b1c: mov r15, qword ptr [rbp - 0x60]
    r15 = v3144;

    // 0x1417a9b26: mov r11, rax
    r11 = v5308;

    // 0x1417a9b30: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3208;

    // 0x1417a9b3d: xor rsi, rdx
    rsi = t53;

    // 0x1417a9b4d: sete r10b
    r10 = t54;

    // 0x1417a9b5f: mov rdi, r14
    rdi = v5190;

    // 0x1417a9b62: mov r9, r14
    r9 = v5190;

    // 0x1417a9b6c: xor rdi, rsi
    rdi = t55;

    // 0x1417a9b6f: imul rdi, rsi
    rdi = t56;

    // 0x1417a9b73: mov rcx, rdi
    rcx = v5386;

    // 0x1417a9b76: shr rcx, 0x3c
    rcx = t57;

    // 0x1417a9b7a: mov r8, rdi
    r8 = v5386;

    // 0x1417a9b7d: shr r8, 0x20
    r8 = t58;

    // 0x1417a9b81: shr r8, cl
    r8 = t59;

    // 0x1417a9b84: xor r8, rdi
    r8 = t60;

    // 0x1417a9b87: imul r8, rsi
    r8 = t61;

    // 0x1417a9b8b: xor r8, rdx
    r8 = t62;

    // 0x1417a9b9b: sete r14b
    r14 = t63;

    // 0x1417a9bad: mov rdi, r9
    rdi = v5366;

    // 0x1417a9bb0: xor rdi, rsi
    rdi = t64;

    // 0x1417a9bb3: imul rdi, rsi
    rdi = t65;

    // 0x1417a9bb7: mov rcx, rdi
    rcx = v5460;

    // 0x1417a9bba: shr rcx, 0x3c
    rcx = t66;

    // 0x1417a9bbe: mov r8, rdi
    r8 = v5460;

    // 0x1417a9bc1: shr r8, 0x20
    r8 = t67;

    // 0x1417a9bc5: shr r8, cl
    r8 = t68;

    // 0x1417a9bc8: xor r8, rdi
    r8 = t69;

    // 0x1417a9bcb: imul r8, rsi
    r8 = t70;

    // 0x1417a9bcf: xor r8, rdx
    r8 = t71;

    // 0x1417a9bd2: mov ecx, r14d
    rcx = t72;

    // 0x1417a9bd5: and cl, r10b
    rcx = t73;

    // 0x1417a9be5: sete dl
    rdx = t74;

    // 0x1417a9beb: and cl, dl
    rcx = t75;

    // 0x1417a9bed: movzx ecx, cl
    rcx = t76;

    // 0x1417a9bf0: or ecx, dword ptr [rbp - 0x20]
    rcx = t77;

    // 0x1417a9bfd: mov rsi, r12
    rsi = v4987;

    // 0x1417a9c00: or rsi, qword ptr [rbp - 0x18]
    rsi = v4960;

    // 0x1417a9c15: or rax, qword ptr [rbp - 0x28]
    rax = v4796;

    // 0x1417a9c19: or rax, rsi
    rax = v5572;

    // 0x1417a9c1c: or rcx, r11
    rcx = v5315;

    // 0x1417a9c1f: or rcx, rax
    rcx = v5610;

    // 0x1417a9c22: or rcx, qword ptr [rbp - 0x50]
    rcx = v4830;

    // 0x1417a9c30: imul rax, rcx
    rax = v5638;

    // 0x1417a9c4b: imul rax, rcx
    rax = v5654;

    // 0x1417a9c5c: mov r9, qword ptr [rbx + 0x30]
    r9 = v2050;

    // 0x1417a9c75: imul rdi, r9
    rdi = t78;

    // 0x1417a9c79: add rdi, qword ptr [rbx + 0xf8]
    rdi = t79;

    // 0x1417a9c87: imul rdx, qword ptr [rbx + 0xe8]
    rdx = v2051;

    // 0x1417a9ca5: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x1417a9caf: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x1417a9cc5: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x1417a9cd0: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x1417a9cde: mov rcx, qword ptr [rbx + 0x150]
    rcx = v2403;

    // 0x1417a9cec: mov r12, qword ptr [rbx + 0x158]
    r12 = v2059;

    // 0x1417a9d0f: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x1417a9d27: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3397;

    // 0x1417a9d39: mov r13, qword ptr [rbp - 0x48]
    r13 = v3922;

    // 0x1417a9d48: mov r9, r13
    r9 = v5876;

    // 0x1417a9d62: mov rax, rsi
    rax = v5915;

    // 0x1417a9d69: or rax, rcx
    rax = v5882;

    // 0x1417a9d6c: mov r8, r13
    r8 = v5876;

    // 0x1417a9d9c: or rax, rcx
    rax = v5999;

    // 0x1417a9da6: mov rcx, r11
    rcx = v6013;

    // 0x1417a9dac: mov r10, r15
    r10 = v5299;

    // 0x1417a9daf: imul rcx, r15
    rcx = v6017;

    // 0x1417a9dba: mov rdx, rbx
    rdx = v6031;

    // 0x1417a9dc6: mov r14, qword ptr [rbp - 0x70]
    r14 = v3340;

    // 0x1417a9dca: imul rdx, r14
    rdx = v6051;

    // 0x1417a9ddc: mov r15, qword ptr [rbp - 0x58]
    r15 = v2796;

    // 0x1417a9df0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2851;

    // 0x1417a9dfb: imul rdx, r10
    rdx = v6093;

    // 0x1417a9e02: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2792;

    // 0x1417a9e0f: imul rcx, r14
    rcx = v6113;

    // 0x1417a9e20: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x1417a9e25: mov rax, r11
    rax = v6013;

    // 0x1417a9e28: sub rax, r13
    rax = v6155;

    // 0x1417a9e2b: imul rax, r10
    rax = v6157;

    // 0x1417a9e2f: mov rcx, rbx
    rcx = v6031;

    // 0x1417a9e32: mov rdi, rbx
    rdi = v6031;

    // 0x1417a9e35: sub rcx, r13
    rcx = v6169;

    // 0x1417a9e3b: add rax, r13
    rax = v6165;

    // 0x1417a9e3e: imul rcx, r14
    rcx = v6181;

    // 0x1417a9e4b: mov rbx, r13
    rbx = v5876;

    // 0x1417a9e61: mov rsi, rdx
    rsi = v6250;

    // 0x1417a9e68: or rsi, rax
    rsi = v6226;

    // 0x1417a9e8d: or rsi, rax
    rsi = v6303;

    // 0x1417a9e90: mov rax, r11
    rax = v6013;

    // 0x1417a9e96: imul rax, r10
    rax = v6319;

    // 0x1417a9e9a: mov r13, rdi
    r13 = v6171;

    // 0x1417a9e9d: mov rcx, rdi
    rcx = v6171;

    // 0x1417a9eaa: imul rcx, r14
    rcx = v6345;

    // 0x1417a9eae: mov rax, qword ptr [rbp - 0x38]
    rax = v3685;

    // 0x1417a9eb6: mov rdx, r12
    rdx = v5818;

    // 0x1417a9eb9: sub rdx, rdi
    rdx = t80;

    // 0x1417a9ebc: mov rsi, r11
    rsi = v6013;

    // 0x1417a9ebf: mov r9, r11
    r9 = v6013;

    // 0x1417a9ec2: sub rsi, r12
    rsi = t81;

    // 0x1417a9ec5: mov r11, qword ptr [rbp - 0x20]
    r11 = v4369;

    // 0x1417a9ec9: mov rax, r11
    rax = v6386;

    // 0x1417a9ecc: imul rax, rsi
    rax = v6378;

    // 0x1417a9ed0: add rax, rdx
    rax = t82;

    // 0x1417a9ed3: mov rdi, rax
    rdi = v6394;

    // 0x1417a9ed6: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3208;

    // 0x1417a9ee1: mov rcx, rbx
    rcx = v6222;

    // 0x1417a9f08: or r14, rbx
    r14 = v6429;

    // 0x1417a9f0b: mov rbx, r9
    rbx = v6376;

    // 0x1417a9f14: imul rbx, r11
    rbx = v6470;

    // 0x1417a9f18: mov r9, r11
    r9 = v6386;

    // 0x1417a9f1e: mov rdi, qword ptr [rdi + r13]
    rdi = t83;

    // 0x1417a9f34: mov r11, r15
    r11 = v6072;

    // 0x1417a9f3a: sub rsi, rdi
    rsi = t84;

    // 0x1417a9f47: add rbx, rsi
    rbx = t85;

    // 0x1417a9f4a: add rdi, rdx
    rdi = t86;

    // 0x1417a9f57: add rdx, rdi
    rdx = t87;

    // 0x1417a9f5a: imul rbx, r9
    rbx = v6538;

    // 0x1417a9f5e: add rdx, rbx
    rdx = t88;

    // 0x1417a9f65: mov r15, r8
    r15 = v6404;

    // 0x1417a9f68: mov edi, r12d
    rdi = t89;

    // 0x1417a9f71: and edi, r8d
    rdi = t90;

    // 0x1417a9f74: lea ebx, [r12 + 0x18]
    rbx = t91;

    // 0x1417a9f79: and ebx, r8d
    rbx = t92;

    // 0x1417a9f7c: mov rsi, r12
    rsi = v5818;

    // 0x1417a9f86: shr rsi, 0x1f
    rsi = t93;

    // 0x1417a9f8a: mov r14d, esi
    r14 = t94;

    // 0x1417a9f8d: and r14d, r8d
    r14 = t95;

    // 0x1417a9f92: adc esi, 0
    rsi = t96;

    // 0x1417a9f95: mov edi, esi
    rdi = t96;

    // 0x1417a9f97: shl rsi, 0x1f
    rsi = t97;

    // 0x1417a9f9b: or rsi, rbx
    rsi = t98;

    // 0x1417a9f9e: and edi, r8d
    rdi = t99;

    // 0x1417a9fa1: shr r12, 0x3e
    r12 = t100;

    // 0x1417a9fa8: adc r12b, 0
    r12 = t101;

    // 0x1417a9fac: movzx edi, r12b
    rdi = t102;

    // 0x1417a9fb0: shl rdi, 0x3e
    rdi = t103;

    // 0x1417a9fbe: and rsi, r8
    rsi = t104;

    // 0x1417a9fc1: or rsi, rdi
    rsi = t105;

    // 0x1417a9fc4: mov r8, qword ptr [rbp - 0x128]
    r8 = v4760;

    // 0x1417a9fcb: or r8d, r10d
    r8 = t106;

    // 0x1417a9fd5: mov rdi, r12
    rdi = v6738;

    // 0x1417a9fd8: sub rdi, rsi
    rdi = t107;

    // 0x1417a9fdb: sub rsi, r13
    rsi = t108;

    // 0x1417a9fde: imul rdi, r8
    rdi = t109;

    // 0x1417a9fe2: add rdi, rsi
    rdi = t110;

    // 0x1417a9fe5: mov edx, dword ptr [rdx + r13]
    rdx = t111;

    // 0x1417a9fe9: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3238;

    // 0x1417a9ff4: sub rax, rdi
    rax = v6394;

    // 0x1417a9ff7: add rdi, r13
    rdi = v6331;

    // 0x1417a9ffe: mov r14, qword ptr [rax + rdi]
    r14 = v6500;

    // 0x1417aa00f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2851;

    // 0x1417aa023: imul rdi, r8
    rdi = t112;

    // 0x1417aa027: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2792;

    // 0x1417aa041: add rsi, rdi
    rsi = t113;

    // 0x1417aa048: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3922;

    // 0x1417aa068: or rcx, rax
    rcx = v6880;

    // 0x1417aa06b: mov r10, r12
    r10 = v6738;

    // 0x1417aa071: imul r10, qword ptr [rbp - 0x20]
    r10 = v6919;

    // 0x1417aa07c: lea rax, [rsi + r13]
    rax = v6331;

    // 0x1417aa080: sub r10, rsi
    r10 = v6939;

    // 0x1417aa098: mov rsi, r14
    rsi = v6799;

    // 0x1417aa09b: and rsi, rdi
    rsi = t114;

    // 0x1417aa09e: add rdx, r14
    rdx = t115;

    // 0x1417aa0a1: and rdx, rdi
    rdx = t116;

    // 0x1417aa0a4: shr r14, 0x23
    r14 = t117;

    // 0x1417aa0ab: adc r14d, 0
    r14 = t118;

    // 0x1417aa0af: shl r14, 0x23
    r14 = t119;

    // 0x1417aa0b3: or r14, rdx
    r14 = t120;

    // 0x1417aa0c1: mov rdx, r14
    rdx = v7036;

    // 0x1417aa0c4: sub rdx, rcx
    rdx = t121;

    // 0x1417aa0d1: add rsi, rdx
    rsi = t122;

    // 0x1417aa0ef: mov r9, rbx
    r9 = v6874;

    // 0x1417aa0f2: xor r9, rdi
    r9 = v7096;

    // 0x1417aa0f9: mov rcx, r9
    rcx = v7107;

    // 0x1417aa100: mov r8, r9
    r8 = v7107;

    // 0x1417aa10a: add rdx, rsi
    rdx = v7084;

    // 0x1417aa12d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4128;

    // 0x1417aa131: xor rdx, rax
    rdx = v7184;

    // 0x1417aa138: mov rcx, rdx
    rcx = v7195;

    // 0x1417aa13f: mov rsi, rdx
    rsi = v7195;

    // 0x1417aa165: mov r12, qword ptr [rbp - 0x28]
    r12 = v4796;

    // 0x1417aa16d: mov rdx, rsi
    rdx = v7235;

    // 0x1417aa170: sub rdx, rcx
    rdx = v7269;

    // 0x1417aa180: mov r15, qword ptr [rbp - 0x50]
    r15 = v4830;

    // 0x1417aa184: imul rdi, r15
    rdi = v7281;

    // 0x1417aa188: add rdi, rcx
    rdi = v7291;

    // 0x1417aa195: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3685;

    // 0x1417aa199: xor rsi, rdx
    rsi = t123;

    // 0x1417aa19c: imul rsi, rdx
    rsi = t124;

    // 0x1417aa1a0: mov rcx, rsi
    rcx = v7314;

    // 0x1417aa1a3: shr rcx, 0x3c
    rcx = t125;

    // 0x1417aa1a7: mov rax, rsi
    rax = v7314;

    // 0x1417aa1aa: shr rax, 0x20
    rax = t126;

    // 0x1417aa1ae: shr rax, cl
    rax = t127;

    // 0x1417aa1b1: xor rax, rsi
    rax = t128;

    // 0x1417aa1b4: imul rax, rdx
    rax = t129;

    // 0x1417aa1b8: xor rax, qword ptr [rbp - 0x88]
    rax = t130;

    // 0x1417aa1d8: mov rsi, rax
    rsi = v7354;

    // 0x1417aa1db: sub rsi, rdi
    rsi = t131;

    // 0x1417aa1de: sub rsi, rdx
    rsi = v7388;

    // 0x1417aa1eb: mov r10, rbx
    r10 = v6874;

    // 0x1417aa1ee: xor rbx, rax
    rbx = v7404;

    // 0x1417aa1f5: mov rcx, rbx
    rcx = v7415;

    // 0x1417aa1fc: mov r8, rbx
    r8 = v7415;

    // 0x1417aa210: add r9, rsi
    r9 = t132;

    // 0x1417aa22d: mov rcx, r8
    rcx = v7465;

    // 0x1417aa233: sub rcx, rdx
    rcx = v7489;

    // 0x1417aa236: sub rcx, r9
    rcx = v7497;

    // 0x1417aa252: lea rsi, [r14 + rdi]
    rsi = v7295;

    // 0x1417aa256: add rsi, r8
    rsi = v7529;

    // 0x1417aa263: mov rax, r10
    rax = v7406;

    // 0x1417aa266: xor rax, r11
    rax = v7539;

    // 0x1417aa26d: mov rcx, rax
    rcx = v7550;

    // 0x1417aa274: mov rbx, rax
    rbx = v7550;

    // 0x1417aa2a0: sub rbx, rdx
    rbx = v7618;

    // 0x1417aa2a3: sub rbx, r9
    rbx = v7626;

    // 0x1417aa2a6: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5590;

    // 0x1417aa2b1: sub rbx, r8
    rbx = v7634;

    // 0x1417aa2b4: sub rbx, rcx
    rbx = v7648;

    // 0x1417aa2cb: add rdi, r14
    rdi = v7674;

    // 0x1417aa2ce: add rdi, r8
    rdi = v7682;

    // 0x1417aa2d1: add rdi, rcx
    rdi = v7690;

    // 0x1417aa2e1: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5552;

    // 0x1417aa2ec: add rcx, rdx
    rcx = v7708;

    // 0x1417aa2ef: mov rdi, rcx
    rdi = v7722;

    // 0x1417aa306: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5753;

    // 0x1417aa30d: imul rax, rsi
    rax = t133;

    // 0x1417aa311: or r15, r12
    r15 = v7289;

    // 0x1417aa314: mov rdx, r15
    rdx = v7758;

    // 0x1417aa31b: imul rdx, rsi
    rdx = v7752;

    // 0x1417aa31f: mov r12, rsi
    r12 = v7752;

    // 0x1417aa32c: mov rcx, rdx
    rcx = v7778;

    // 0x1417aa32f: imul rcx, r13
    rcx = t134;

    // 0x1417aa333: add rcx, rax
    rcx = t135;

    // 0x1417aa341: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2796;

    // 0x1417aa351: imul rsi, r12
    rsi = t136;

    // 0x1417aa35d: mov r14, qword ptr [rbp - 0x118]
    r14 = v5891;

    // 0x1417aa367: mov r8, r14
    r8 = v7851;

    // 0x1417aa36e: or rax, r8
    rax = v7804;

    // 0x1417aa392: add rax, rsi
    rax = t137;

    // 0x1417aa39c: add rax, rsi
    rax = v7908;

    // 0x1417aa3a9: imul rdx, rsi
    rdx = t138;

    // 0x1417aa3ad: mov rsi, r12
    rsi = v7782;

    // 0x1417aa3b0: imul rsi, r13
    rsi = t139;

    // 0x1417aa3b4: add rax, rdx
    rax = t140;

    // 0x1417aa3b7: add rsi, rdx
    rsi = t141;

    // 0x1417aa3ba: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4960;

    // 0x1417aa3c2: add rcx, rax
    rcx = v7792;

    // 0x1417aa3c5: sub rsi, rax
    rsi = v7953;

    // 0x1417aa3c8: mov rdx, r9
    rdx = v7716;

    // 0x1417aa3cb: mov r13, r9
    r13 = v7716;

    // 0x1417aa3ce: or rdx, r11
    rdx = v7642;

    // 0x1417aa3d1: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5308;

    // 0x1417aa3d8: or rdx, r10
    rdx = v7994;

    // 0x1417aa3db: mov rax, qword ptr [rbp - 0xb0]
    rax = v4980;

    // 0x1417aa3e2: or rax, rdx
    rax = v7996;

    // 0x1417aa3e9: mov r14, rax
    r14 = v8005;

    // 0x1417aa3f3: add rsi, rcx
    rsi = v7967;

    // 0x1417aa3f6: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x1417aa414: mov r8, qword ptr [rbp - 0x130]
    r8 = v5670;

    // 0x1417aa41b: imul rcx, r8
    rcx = t142;

    // 0x1417aa41f: imul r15, r8
    r15 = v8065;

    // 0x1417aa423: mov rdi, r15
    rdi = v8071;

    // 0x1417aa430: imul rdi, r9
    rdi = t143;

    // 0x1417aa434: add rdi, rcx
    rdi = t144;

    // 0x1417aa437: imul r15, rax
    r15 = t145;

    // 0x1417aa43b: mov rax, r8
    rax = v8065;

    // 0x1417aa43e: imul rax, r9
    rax = t146;

    // 0x1417aa442: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5691;

    // 0x1417aa449: add rcx, r15
    rcx = t147;

    // 0x1417aa44c: add rax, r15
    rax = t148;

    // 0x1417aa453: add rdi, rcx
    rdi = v8083;

    // 0x1417aa456: sub rax, rcx
    rax = v8111;

    // 0x1417aa45d: add rax, rdi
    rax = v8123;

    // 0x1417aa465: mov cl, byte ptr [rbp - 2]
    rcx = t149;

    // 0x1417aa468: or cl, byte ptr [rbp - 3]
    rcx = t150;

    // 0x1417aa46b: mov al, byte ptr [rbp - 0xa8]
    rax = t151;

    // 0x1417aa471: mov bl, byte ptr [rbp - 1]
    rbx = t152;

    // 0x1417aa474: or bl, al
    rbx = t153;

    // 0x1417aa476: or bl, cl
    rbx = t154;

    // 0x1417aa478: or al, byte ptr [rbp - 0x20]
    rax = t155;

    // 0x1417aa47b: and al, bl
    rax = t156;

    // 0x1417aa47d: mov r9, qword ptr [rbp - 0x48]
    r9 = v3922;

    // 0x1417aa481: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5766;

    // 0x1417aa488: sub rsi, r9
    rsi = v8205;

    // 0x1417aa48b: movzx eax, al
    rax = t157;

    // 0x1417aa495: or rdx, rax
    rdx = v8217;

    // 0x1417aa498: imul rdx, rsi
    rdx = t158;

    // 0x1417aa49c: add rdx, r9
    rdx = v8237;

    // 0x1417aa4a4: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4518;

    // 0x1417aa4ab: or rcx, qword ptr [rbp - 0x1a0]
    rcx = v4551;

    // 0x1417aa4b2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4580;

    // 0x1417aa4b9: or rdx, rcx
    rdx = v8262;

    // 0x1417aa4ca: mov rax, qword ptr [rbp - 0x148]
    rax = v5779;

    // 0x1417aa4d1: imul r8, rax
    r8 = t159;

    // 0x1417aa4d5: mov r14, qword ptr [rbp - 0x160]
    r14 = v5572;

    // 0x1417aa4dc: or rdx, r14
    rdx = v8288;

    // 0x1417aa4df: or rdx, r10
    rdx = v7994;

    // 0x1417aa4e9: mov rbx, r10
    rbx = v7994;

    // 0x1417aa4fa: mov rcx, rdx
    rcx = v8317;

    // 0x1417aa501: add rcx, r8
    rcx = v8284;

    // 0x1417aa504: mov r15, qword ptr [rbp - 0x170]
    r15 = v5190;

    // 0x1417aa50b: lea r8, [r15 + 0x20]
    r8 = t160;

    // 0x1417aa519: and r8, r10
    r8 = t161;

    // 0x1417aa51c: shr r15, 0x23
    r15 = t162;

    // 0x1417aa524: adc r15d, 0
    r15 = t163;

    // 0x1417aa528: shl r15, 0x23
    r15 = t164;

    // 0x1417aa52c: or r15, r8
    r15 = t165;

    // 0x1417aa533: mov rdi, rax
    rdi = v8282;

    // 0x1417aa536: sub rdi, r15
    rdi = t166;

    // 0x1417aa53d: imul r8, rdi
    r8 = t167;

    // 0x1417aa541: imul rax, rsi
    rax = t168;

    // 0x1417aa545: add r8, rdx
    r8 = v8404;

    // 0x1417aa548: add rax, rdx
    rax = v8408;

    // 0x1417aa54f: add rcx, r8
    rcx = v8329;

    // 0x1417aa552: sub rax, r8
    rax = v8420;

    // 0x1417aa559: add rax, rcx
    rax = v8432;

    // 0x1417aa561: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v4650;

    // 0x1417aa56f: mov rax, qword ptr [rbp - 0x168]
    rax = v4617;

    // 0x1417aa579: mov r10, qword ptr [rbp - 0x50]
    r10 = v4830;

    // 0x1417aa580: or rax, r14
    rax = v8491;

    // 0x1417aa591: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2792;

    // 0x1417aa59c: imul rax, r8
    rax = v8509;

    // 0x1417aa5aa: mov rcx, rax
    rcx = v8515;

    // 0x1417aa5d1: add rcx, rdx
    rcx = v8527;

    // 0x1417aa5d4: sub rax, rdx
    rax = v8535;

    // 0x1417aa5d7: mov rdx, r8
    rdx = v8545;

    // 0x1417aa5e1: add rcx, rdx
    rcx = v8561;

    // 0x1417aa5e4: sub rax, rdx
    rax = v8569;

    // 0x1417aa5eb: add rax, rcx
    rax = v8591;

    // 0x1417aa5f6: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5710;

    // 0x1417aa605: mov r13, r12
    r13 = v8037;

    // 0x1417aa608: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4796;

    // 0x1417aa62c: add rdx, r9
    rdx = v8203;

    // 0x1417aa639: mov rcx, r9
    rcx = v8203;

    // 0x1417aa640: add rcx, rdi
    rcx = v8653;

    // 0x1417aa647: add rdx, rcx
    rdx = v8687;

    // 0x1417aa64a: sub rdi, rcx
    rdi = v8653;

    // 0x1417aa650: imul r11, qword ptr [rbp - 0x60]
    r11 = t169;

    // 0x1417aa655: mov rcx, rdi
    rcx = v8699;

    // 0x1417aa658: sub rcx, r9
    rcx = v8718;

    // 0x1417aa65b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5863;

    // 0x1417aa662: add rsi, rcx
    rsi = v8720;

    // 0x1417aa665: mov r10, qword ptr [rbp - 0x18]
    r10 = v4960;

    // 0x1417aa66d: add rdx, rsi
    rdx = v8740;

    // 0x1417aa670: sub rdi, rsi
    rdi = v8699;

    // 0x1417aa673: sub rcx, rsi
    rcx = v8720;

    // 0x1417aa684: add rsi, rdi
    rsi = v8752;

    // 0x1417aa68b: add r8, rdi
    r8 = v8752;

    // 0x1417aa68e: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4980;

    // 0x1417aa699: sub rsi, rdi
    rsi = v8774;

    // 0x1417aa6a0: sub rcx, rdi
    rcx = v8760;

    // 0x1417aa6a3: sub rcx, rsi
    rcx = v8812;

    // 0x1417aa6a6: add rcx, r11
    rcx = v8714;

    // 0x1417aa6a9: add rdx, rdi
    rdx = v8796;

    // 0x1417aa6ac: sub r8, rdi
    r8 = v8786;

    // 0x1417aa6af: add rdx, rsi
    rdx = v8808;

    // 0x1417aa6b2: sub r8, rsi
    r8 = v8844;

    // 0x1417aa6b5: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5590;

    // 0x1417aa6c0: add rdx, rcx
    rdx = v8870;

    // 0x1417aa6c3: sub r8, rcx
    r8 = v8860;

    // 0x1417aa6c6: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5552;

    // 0x1417aa6d1: add r8, rdx
    r8 = v8874;

    // 0x1417aa6db: mov rcx, qword ptr [rbp - 0x188]
    rcx = v5725;

    // 0x1417aa6ef: mov rdx, qword ptr [rbp - 0x180]
    rdx = v5805;

    // 0x1417aa6f6: sub rdx, r9
    rdx = v8937;

    // 0x1417aa6ff: or rcx, r12
    rcx = v8949;

    // 0x1417aa702: imul rcx, rdx
    rcx = v8939;

    // 0x1417aa706: add rcx, r9
    rcx = v8963;

    // 0x1417aa71a: mov rax, qword ptr [rbp - 0x150]
    rax = v5818;

    // 0x1417aa721: mov rdx, rax
    rdx = v8988;

    // 0x1417aa724: imul rdx, rcx
    rdx = t170;

    // 0x1417aa728: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8297;

    // 0x1417aa749: add rdi, rdx
    rdi = v8992;

    // 0x1417aa74c: sub r15, rax
    r15 = t171;

    // 0x1417aa74f: imul r15, rcx
    r15 = t172;

    // 0x1417aa753: imul rax, r8
    rax = t173;

    // 0x1417aa757: add r15, rsi
    r15 = v9030;

    // 0x1417aa75a: add rax, rsi
    rax = v9034;

    // 0x1417aa761: add rdi, r15
    rdi = v9014;

    // 0x1417aa764: sub rax, r15
    rax = v9046;

    // 0x1417aa76b: add rax, rdi
    rax = v9058;

    // 0x1417aa76e: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x1417aa778: mov r11, qword ptr [rbp - 0x190]
    r11 = v5833;

    // 0x1417aa77f: sub r11, rcx
    r11 = v9090;

    // 0x1417aa787: mov r15, qword ptr [rbp - 0x198]
    r15 = v5820;

    // 0x1417aa78e: sbb r15, rdx
    r15 = v9102;

    // 0x1417aa79f: mov dil, byte ptr [rbp - 5]
    rdi = t174;

    // 0x1417aa7a3: and dil, byte ptr [rbp - 4]
    rdi = t175;

    // 0x1417aa7a7: and dil, byte ptr [rbp - 6]
    rdi = t176;

    // 0x1417aa7ab: or sil, dil
    rsi = t177;

    // 0x1417aa7ae: movzx esi, sil
    rsi = t178;

    // 0x1417aa7b2: or esi, dword ptr [rbp - 0x58]
    rsi = t179;

    // 0x1417aa7e4: mov rax, qword ptr [rbp - 0xa8]
    rax = v8217;

    // 0x1417aa7eb: or rax, rdi
    rax = v9229;

    // 0x1417aa7ee: mov rsi, r15
    rsi = v9104;

    // 0x1417aa7f9: add rax, rcx
    rax = v9088;

    // 0x1417aa81b: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v5846;

    // 0x1417aa822: imul rdx, rdi
    rdx = t180;

    // 0x1417aa826: mov r8, qword ptr [rbp - 0x68]
    r8 = v7758;

    // 0x1417aa82a: imul r8, rdi
    r8 = v9290;

    // 0x1417aa838: mov rax, r8
    rax = v9298;

    // 0x1417aa83b: imul rax, rsi
    rax = t181;

    // 0x1417aa83f: add rax, rdx
    rax = t182;

    // 0x1417aa842: imul r8, rcx
    r8 = t183;

    // 0x1417aa84a: mov rdx, rdi
    rdx = v9290;

    // 0x1417aa84d: imul rcx, rdi
    rcx = t184;

    // 0x1417aa851: add rcx, r8
    rcx = t185;

    // 0x1417aa854: add rcx, qword ptr [rbp - 0x80]
    rcx = t186;

    // 0x1417aa858: imul rdx, rsi
    rdx = t187;

    // 0x1417aa85c: add rdx, r8
    rdx = t188;

    // 0x1417aa863: add rax, rcx
    rax = v9310;

    // 0x1417aa866: sub rdx, rcx
    rdx = v9350;

    // 0x1417aa871: add rdx, rax
    rdx = v9362;

    // 0x1417aa893: add rcx, qword ptr [rbp - 0x88]
    rcx = t189;

    // 0x1417aa8b2: mov r15, qword ptr [rbp - 0x28]
    r15 = v4796;

    // 0x1417aa8ba: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5740;

    // 0x1417aa8c1: add rdi, rdx
    rdi = v9439;

    // 0x1417aa8c7: mov r11, qword ptr [rbp - 0x50]
    r11 = v4830;

    // 0x1417aa8cb: imul rax, r11
    rax = v9449;

    // 0x1417aa8d2: add rcx, rdi
    rcx = t190;

    // 0x1417aa8d5: mov r10, r14
    r10 = v8794;

    // 0x1417aa8dc: sub rdi, rcx
    rdi = v9463;

    // 0x1417aa8e6: sub rdi, rsi
    rdi = v9485;

    // 0x1417aa900: mov r9, r15
    r9 = v9433;

    // 0x1417aa907: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5590;

    // 0x1417aa915: sub rdx, rcx
    rdx = v9537;

    // 0x1417aa918: sub rdx, rsi
    rdx = v9545;

    // 0x1417aa91b: sub rdx, r8
    rdx = v9553;

    // 0x1417aa921: add rax, r9
    rax = v9459;

    // 0x1417aa924: add rax, rcx
    rax = v9577;

    // 0x1417aa927: add rax, rsi
    rax = v9585;

    // 0x1417aa92a: add rax, r8
    rax = v9593;

    // 0x1417aa93e: add rcx, rdx
    rcx = v9611;

    // 0x1417aa95a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7600;

    // 0x1417aa95e: sub rdx, rax
    rdx = v9656;

    // 0x1417aa986: lea rdi, [rdx + rsi]
    rdi = v9682;

    // 0x1417aa98a: imul rdi, r11
    rdi = v9684;

    // 0x1417aa9a3: or r10, rbx
    r10 = v8315;

    // 0x1417aa9a6: sub rdx, r8
    rdx = v9690;

    // 0x1417aa9ba: sub rdx, r9
    rdx = v9719;

    // 0x1417aa9c8: sub rdx, rsi
    rdx = v9741;

    // 0x1417aa9dc: mov r11, r12
    r11 = v8890;

    // 0x1417aa9df: or r11, r15
    r11 = v9433;

    // 0x1417aa9fa: add r14, rbx
    r14 = v9802;

    // 0x1417aaa1c: add r11, rbx
    r11 = v9829;

    // 0x1417aaa26: add rax, qword ptr [rbp - 0xe0]
    rax = v5740;

    // 0x1417aaa3a: add r11, rcx
    r11 = v9860;

    // 0x1417aaa44: mov rax, r15
    rax = v9433;

    // 0x1417aaa4b: add rax, qword ptr [rbp - 0x108]
    rax = v5792;

    // 0x1417aaa55: add rax, r8
    rax = v9901;

    // 0x1417aaa58: add rax, r9
    rax = v9909;

    // 0x1417aaa5b: add rax, rsi
    rax = v9917;

    // 0x1417aaa5e: add rax, rdx
    rax = v9925;

    // 0x1417aaa75: mov r12, r13
    r12 = v8643;

    // 0x1417aaa7f: pop rbp
    rbp = v2057;

    // 0x142ac6a33: mov rbp, rsp
    rbp = v9974;

    // 0x142ac6a36: sub rsp, 0x260
    rsp = 0x7fff001febd0;

    // 0x142ac6a3d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v8896;

    // 0x142ac6a4c: mov rdx, qword ptr [r12 + 0x158]
    rdx = v9078;

    // 0x142ac6a5b: mov rdi, qword ptr [r12 + 0x198]
    rdi = v9623;

    // 0x142ac6a6d: imul rax, rdx
    rax = t191;

    // 0x142ac6a82: imul rdx, rax
    rdx = t192;

    // 0x142ac6a94: add rdx, rax
    rdx = t193;

    // 0x142ac6af7: mov r10, rax
    r10 = v10178;

    // 0x142ac6b31: mov r14, rdx
    r14 = v10154;

    // 0x142ac6b3d: mov rcx, qword ptr [r12 + 0x108]
    rcx = v8915;

    // 0x142ac6b85: mov rcx, rdi
    rcx = v10318;

    // 0x142ac6ba3: or rdi, rdx
    rdi = v10335;

    // 0x142ac6bb0: mov rsi, rdi
    rsi = v10379;

    // 0x142ac6bb3: mov r8, rdi
    r8 = v10379;

    // 0x142ac6bbd: xor rsi, rdx
    rsi = v10386;

    // 0x142ac6bc4: mov rcx, rsi
    rcx = v10410;

    // 0x142ac6bcb: mov rax, rsi
    rax = v10410;

    // 0x142ac6bdf: xor r8, rdi
    r8 = v10439;

    // 0x142ac6be6: mov rcx, r8
    rcx = v10448;

    // 0x142ac6bed: mov r9, r8
    r9 = v10448;

    // 0x142ac6bf4: shr r9, cl
    r9 = v10463;

    // 0x142ac6c08: mov rdx, r9
    rdx = v10495;

    // 0x142ac6d38: mov rcx, qword ptr [rbp - 0x160]
    rcx = v10200;

    // 0x142ac6e32: mov r14, rax
    r14 = v11347;

    // 0x142ac6e5a: mov rsi, r14
    rsi = v11356;

    // 0x142ac6e70: mov r14, r10
    r14 = v11388;

    // 0x142ac6f60: mov r10, rsi
    r10 = v11878;

    // 0x142ac701e: mov rcx, qword ptr [rbp - 8]
    rcx = v11356;

    // 0x142ac7025: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11466;

    // 0x142ac70a8: mov rbx, rsi
    rbx = v12376;

    // 0x142ac70f4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11832;

    // 0x142ac712c: mov rsi, rax
    rsi = v12592;

    // 0x142ac7176: mov rcx, rax
    rcx = v12705;

    // 0x142ac71c9: mov rax, qword ptr [rbp - 0x60]
    rax = v11965;

    // 0x142ac71d4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12088;

    // 0x142ac7205: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11878;

    // 0x142ac729f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v12376;

    // 0x142ac72c2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12429;

    // 0x142ac72db: mov rcx, qword ptr [rbp - 0x150]
    rcx = v11487;

    // 0x142ac72e5: mov rax, qword ptr [rbp - 0x30]
    rax = v11566;

    // 0x142ac72f6: mov r8, qword ptr [rbp - 8]
    r8 = v12556;

    // 0x142ac7317: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11466;

    // 0x142ac73b4: mov rcx, rax
    rcx = v13536;

    // 0x142ac7406: mov rbx, rax
    rbx = v13645;

    // 0x142ac7421: mov r15, rax
    r15 = v13682;

    // 0x142ac7431: mov rax, qword ptr [rbp - 0x88]
    rax = v12996;

    // 0x142ac7438: mov rdi, qword ptr [rbp - 0x138]
    rdi = v13055;

    // 0x142ac744c: mov r8, qword ptr [rbp - 0x238]
    r8 = v13097;

    // 0x142ac7574: mov rax, qword ptr [rbp - 0x1a8]
    rax = v12742;

    // 0x142ac75d6: mov rax, qword ptr [rbp - 0x138]
    rax = v13055;

    // 0x142ac75fc: mov rax, qword ptr [rbp - 0x70]
    rax = v13447;

    // 0x142ac763d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12846;

    // 0x142ac7663: mov r11, qword ptr [rbp - 0x188]
    r11 = v13645;

    // 0x142ac768a: mov rdx, qword ptr [rbp - 0x198]
    rdx = v13584;

    // 0x142ac7726: mov rdx, qword ptr [rbp - 8]
    rdx = v12556;

    // 0x142ac772d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v13447;

    // 0x142ac7768: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12511;

    // 0x142ac777a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12592;

    // 0x142ac7784: mov r15, qword ptr [rbp - 0x150]
    r15 = v13901;

    // 0x142ac77dc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13924;

    // 0x142ac7886: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10608;

    // 0x142ac7a06: mov r8, qword ptr [rbp - 0x20]
    r8 = v15477;

    // 0x142ac7a35: mov rdx, rax
    rdx = v16049;

    // 0x142ac7a59: mov r13, r8
    r13 = v15995;

    // 0x142ac7a67: mov r14, r13
    r14 = v16112;

    // 0x142ac7a87: mov r15, qword ptr [rbp - 0x28]
    r15 = v15633;

    // 0x142ac7bcb: mov r15, rcx
    r15 = v16616;

    // 0x142ac7bee: mov r14, rcx
    r14 = v16676;

    // 0x142ac7bf1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v16074;

    // 0x142ac7c5c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15498;

    // 0x142ac7c63: mov rax, qword ptr [rbp - 0x60]
    rax = v15572;

    // 0x142ac7c8c: mov r12, r14
    r12 = v16901;

    // 0x142ac7c96: mov r10, qword ptr [rbp - 0xb8]
    r10 = v16049;

    // 0x142ac7cc5: mov rdi, rax
    rdi = v16985;

    // 0x142ac7d1c: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v16257;

    // 0x142ac7d23: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v16290;

    // 0x142ac7d6b: mov rax, qword ptr [rbp - 0x28]
    rax = v15633;

    // 0x142ac7ddd: mov rax, qword ptr [rbp - 0x20]
    rax = v16121;

    // 0x142ac7e10: mov rax, qword ptr [rbp - 0x60]
    rax = v15572;

    // 0x142ac7e25: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v16726;

    // 0x142ac7e5e: mov r12, qword ptr [rbp - 0xf8]
    r12 = v16616;

    // 0x142ac7f1d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v17469;

    // 0x142ac7f52: mov rax, qword ptr [rbp - 0x28]
    rax = v17211;

    // 0x142ac7f67: mov rax, qword ptr [rbp - 0x68]
    rax = v17156;

    // 0x142ac7f86: mov rax, qword ptr [rbp - 0x210]
    rax = v9959;

    // 0x142ac7f8d: add rcx, qword ptr [rax + 0x120]
    rcx = t194;

    // 0x142ac7f98: mov rcx, qword ptr [rax]
    rcx = v7730;

    // 0x142ac7f9f: mov rcx, qword ptr [rax + 8]
    rcx = v8029;

    // 0x142ac7faa: mov rcx, qword ptr [rax + 0x30]
    rcx = v8143;

    // 0x142ac7fb5: mov rcx, qword ptr [rax + 0x48]
    rcx = v8241;

    // 0x142ac7fbd: mov rdi, qword ptr [rax + 0x50]
    rdi = v8452;

    // 0x142ac7fc8: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x142ac7fd3: mov r11, qword ptr [rax + 0xa8]
    r11 = v8611;

    // 0x142ac7fda: mov r12, qword ptr [rax + 0xc0]
    r12 = v2390;

    // 0x142ac7fe8: mov rcx, qword ptr [rax + 0xe8]
    rcx = v8630;

    // 0x142ac7ff3: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x142ac7ffe: mov rcx, qword ptr [rax + 0x150]
    rcx = v8967;

    // 0x142ac800c: mov rax, qword ptr [rax + 0x170]
    rax = v9382;

    // 0x142ac8017: mov rax, qword ptr [rbp - 0x228]
    rax = v10026;

    // 0x142ac801e: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v10139;

    // 0x142ac8037: mov r15, qword ptr [rbp - 0x148]
    r15 = v10022;

    // 0x142ac8062: mov rcx, r8
    rcx = v18221;

    // 0x142ac807f: imul r13, rdi
    r13 = t195;

    // 0x142ac808a: mov rdi, r13
    rdi = v18305;

    // 0x142ac808d: sub rdi, r8
    rdi = v18320;

    // 0x142ac8094: shr r13, 0x21
    r13 = t196;

    // 0x142ac8098: and rdi, r14
    rdi = t197;

    // 0x142ac809e: adc r13d, 0
    r13 = t198;

    // 0x142ac80a6: adc r13d, -1
    r13 = t199;

    // 0x142ac80aa: sub r13d, r8d
    r13 = t199;

    // 0x142ac80ad: shl r13, 0x21
    r13 = t200;

    // 0x142ac80b1: or r13, rdi
    r13 = t201;

    // 0x142ac80be: mov r9, r13
    r9 = v18400;

    // 0x142ac80c1: xor r9, r8
    r9 = t202;

    // 0x142ac80c4: imul r9, r8
    r9 = t203;

    // 0x142ac80c8: mov rcx, r9
    rcx = v18418;

    // 0x142ac80cb: shr rcx, 0x3c
    rcx = t204;

    // 0x142ac80cf: mov rdi, r9
    rdi = v18418;

    // 0x142ac80d2: shr rdi, 0x20
    rdi = t205;

    // 0x142ac80d6: shr rdi, cl
    rdi = t206;

    // 0x142ac80d9: xor rdi, r9
    rdi = t207;

    // 0x142ac80e6: mov r10, r13
    r10 = v18400;

    // 0x142ac80e9: xor r10, r9
    r10 = t208;

    // 0x142ac80ec: imul r10, r9
    r10 = t209;

    // 0x142ac80f0: mov rcx, r10
    rcx = v18465;

    // 0x142ac80f3: shr rcx, 0x3c
    rcx = t210;

    // 0x142ac80f7: mov rbx, r10
    rbx = v18465;

    // 0x142ac80fa: shr rbx, 0x20
    rbx = t211;

    // 0x142ac80fe: shr rbx, cl
    rbx = t212;

    // 0x142ac8101: imul rdi, r8
    rdi = t213;

    // 0x142ac8105: xor rbx, r10
    rbx = t214;

    // 0x142ac8108: imul rbx, r9
    rbx = t215;

    // 0x142ac810c: xor rdi, rbx
    rdi = t216;

    // 0x142ac810f: mov r10, rbx
    r10 = v18505;

    // 0x142ac8121: sete bl
    rbx = t217;

    // 0x142ac812e: mov r8, r13
    r8 = v18400;

    // 0x142ac8131: xor r8, rdi
    r8 = t218;

    // 0x142ac8134: imul r8, rdi
    r8 = t219;

    // 0x142ac8138: mov rcx, r8
    rcx = v18548;

    // 0x142ac813b: shr rcx, 0x3c
    rcx = t220;

    // 0x142ac813f: mov r9, r8
    r9 = v18548;

    // 0x142ac8142: shr r9, 0x20
    r9 = t221;

    // 0x142ac8146: shr r9, cl
    r9 = t222;

    // 0x142ac8149: xor r9, r8
    r9 = t223;

    // 0x142ac814c: imul r9, rdi
    r9 = t224;

    // 0x142ac8150: xor r9, r10
    r9 = t225;

    // 0x142ac816c: sete cl
    rcx = t226;

    // 0x142ac816f: and ecx, ebx
    rcx = t227;

    // 0x142ac8171: mov ebx, ecx
    rbx = t227;

    // 0x142ac8180: mov r8, r13
    r8 = v18400;

    // 0x142ac8183: xor r8, rdi
    r8 = t228;

    // 0x142ac8186: imul r8, rdi
    r8 = t229;

    // 0x142ac818a: mov rcx, r8
    rcx = v18648;

    // 0x142ac818d: shr rcx, 0x3c
    rcx = t230;

    // 0x142ac8191: mov r9, r8
    r9 = v18648;

    // 0x142ac8194: shr r9, 0x20
    r9 = t231;

    // 0x142ac8198: shr r9, cl
    r9 = t232;

    // 0x142ac819b: xor r9, r8
    r9 = t233;

    // 0x142ac819e: imul r9, rdi
    r9 = t234;

    // 0x142ac81a2: xor r9, r10
    r9 = t235;

    // 0x142ac81b7: sete dil
    rdi = t236;

    // 0x142ac81be: mov ecx, ebx
    rcx = t227;

    // 0x142ac81c0: and ecx, edi
    rcx = t237;

    // 0x142ac81c6: imul rsi, rcx
    rsi = t238;

    // 0x142ac81d7: sub rdx, rsi
    rdx = t239;

    // 0x142ac81dd: add rax, rsi
    rax = t240;

    // 0x142ac81e8: add rax, rdx
    rax = v18775;

    // 0x142ac81f5: mov r9, r15
    r9 = v18236;

    // 0x142ac8215: imul rdx, qword ptr [rbp - 0x50]
    rdx = t241;

    // 0x142ac821a: mov rsi, rdx
    rsi = v18826;

    // 0x142ac821d: and rsi, r14
    rsi = t242;

    // 0x142ac8220: mov r11, rsi
    r11 = v18832;

    // 0x142ac8227: mov r15, qword ptr [rbp - 0x18]
    r15 = v18111;

    // 0x142ac822b: lea rsi, [rdx + r15]
    rsi = t243;

    // 0x142ac822f: mov rbx, rdx
    rbx = v18826;

    // 0x142ac823c: add rdx, rsi
    rdx = t244;

    // 0x142ac823f: and rsi, r14
    rsi = t245;

    // 0x142ac8242: and rdx, r14
    rdx = t246;

    // 0x142ac8245: shr r15, 0x21
    r15 = t247;

    // 0x142ac8249: mov r10, rbx
    r10 = v18856;

    // 0x142ac8250: shr r10, 0x21
    r10 = t248;

    // 0x142ac8259: seta dil
    rdi = t249;

    // 0x142ac825d: add r15d, r10d
    r15 = t250;

    // 0x142ac826a: adc r15d, edi
    r15 = t251;

    // 0x142ac826d: dec r15d
    r15 = t252;

    // 0x142ac8270: shl r15, 0x21
    r15 = t253;

    // 0x142ac8274: or r15, rdx
    r15 = t254;

    // 0x142ac8298: mov rdi, r9
    rdi = v18797;

    // 0x142ac82b6: mov rax, qword ptr [rbp - 0x1e0]
    rax = v10096;

    // 0x142ac82c0: mov rsi, r8
    rsi = v18741;

    // 0x142ac82c3: mov rcx, r8
    rcx = v18741;

    // 0x142ac82c6: sub rcx, r15
    rcx = t255;

    // 0x142ac82d3: imul rcx, rax
    rcx = v19052;

    // 0x142ac82d7: mov r8, rcx
    r8 = v19073;

    // 0x142ac82e1: mov r9, qword ptr [rbp - 8]
    r9 = v18178;

    // 0x142ac82e5: mov rcx, r9
    rcx = v19090;

    // 0x142ac82e8: and rcx, r14
    rcx = t256;

    // 0x142ac82eb: lea rdx, [rbx + r9]
    rdx = t257;

    // 0x142ac82ef: and rdx, r14
    rdx = t258;

    // 0x142ac82f2: shr r9, 0x21
    r9 = t259;

    // 0x142ac82f9: adc r9d, r10d
    r9 = t260;

    // 0x142ac82fc: shl r9, 0x21
    r9 = t261;

    // 0x142ac8300: or r9, rdx
    r9 = t262;

    // 0x142ac8307: mov rcx, rsi
    rcx = v19048;

    // 0x142ac830a: sub rcx, r9
    rcx = t263;

    // 0x142ac830d: imul rcx, rax
    rcx = v19161;

    // 0x142ac8354: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v10178;

    // 0x142ac8364: mov rdx, rcx
    rdx = v19264;

    // 0x142ac8374: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v10266;

    // 0x142ac83a5: mov r10, qword ptr [rbp - 0x160]
    r10 = v10200;

    // 0x142ac8703: mov r9, rdi
    r9 = v20759;

    // 0x142ac8722: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v19184;

    // 0x142ac872f: mov rdi, rdx
    rdi = v20864;

    // 0x142ac8763: mov rbx, qword ptr [rbp - 0x18]
    rbx = v18111;

    // 0x142ac8767: mov r8, rbx
    r8 = v20965;

    // 0x142ac876a: xor r8, rsi
    r8 = t264;

    // 0x142ac876d: imul r8, rsi
    r8 = t265;

    // 0x142ac8771: mov rcx, r8
    rcx = v20976;

    // 0x142ac8774: shr rcx, 0x3c
    rcx = t266;

    // 0x142ac8778: mov rdx, r8
    rdx = v20976;

    // 0x142ac877b: shr rdx, 0x20
    rdx = t267;

    // 0x142ac877f: shr rdx, cl
    rdx = t268;

    // 0x142ac8785: xor rdx, r8
    rdx = t269;

    // 0x142ac8788: imul rdx, rsi
    rdx = t270;

    // 0x142ac8796: mov rsi, rbx
    rsi = v20965;

    // 0x142ac8799: xor rsi, rax
    rsi = t271;

    // 0x142ac879c: imul rsi, rax
    rsi = t272;

    // 0x142ac87a0: mov rcx, rsi
    rcx = v21034;

    // 0x142ac87a3: shr rcx, 0x3c
    rcx = t273;

    // 0x142ac87a7: mov r8, rsi
    r8 = v21034;

    // 0x142ac87aa: shr r8, 0x20
    r8 = t274;

    // 0x142ac87ae: shr r8, cl
    r8 = t275;

    // 0x142ac87b1: xor r8, rsi
    r8 = t276;

    // 0x142ac87b4: imul r8, rax
    r8 = t277;

    // 0x142ac87b8: xor r8, rdx
    r8 = t278;

    // 0x142ac87c5: add rax, r8
    rax = t279;

    // 0x142ac87d2: mov r10, rbx
    r10 = v20965;

    // 0x142ac87d5: xor r10, r8
    r10 = t280;

    // 0x142ac87d8: imul r10, r8
    r10 = t281;

    // 0x142ac87dc: mov rcx, r10
    rcx = v21102;

    // 0x142ac87df: shr rcx, 0x3c
    rcx = t282;

    // 0x142ac87e3: mov rsi, r10
    rsi = v21102;

    // 0x142ac87e6: shr rsi, 0x20
    rsi = t283;

    // 0x142ac87ea: shr rsi, cl
    rsi = t284;

    // 0x142ac87ed: xor rsi, r10
    rsi = t285;

    // 0x142ac87f0: imul rsi, r8
    rsi = t286;

    // 0x142ac87f4: xor rsi, rdx
    rsi = t287;

    // 0x142ac8801: mov r10, rbx
    r10 = v20965;

    // 0x142ac8804: xor r10, r8
    r10 = t288;

    // 0x142ac8807: imul r10, r8
    r10 = t289;

    // 0x142ac880b: mov rcx, r10
    rcx = v21160;

    // 0x142ac880e: shr rcx, 0x3c
    rcx = t290;

    // 0x142ac8812: mov r11, r10
    r11 = v21160;

    // 0x142ac8815: shr r11, 0x20
    r11 = t291;

    // 0x142ac8819: shr r11, cl
    r11 = t292;

    // 0x142ac8826: xor rcx, rsi
    rcx = t293;

    // 0x142ac8829: xor r11, r10
    r11 = t294;

    // 0x142ac882c: imul r11, r8
    r11 = t295;

    // 0x142ac8830: xor r11, rdx
    r11 = t296;

    // 0x142ac883d: xor rdi, r11
    rdi = t297;

    // 0x142ac8842: or rdi, rcx
    rdi = t298;

    // 0x142ac884c: sete sil
    rsi = t299;

    // 0x142ac885a: mov rdi, rbx
    rdi = v20965;

    // 0x142ac885d: xor rdi, r8
    rdi = t300;

    // 0x142ac8860: imul rdi, r8
    rdi = t301;

    // 0x142ac8864: mov rcx, rdi
    rcx = v21263;

    // 0x142ac8867: shr rcx, 0x3c
    rcx = t302;

    // 0x142ac886b: mov r10, rdi
    r10 = v21263;

    // 0x142ac886e: shr r10, 0x20
    r10 = t303;

    // 0x142ac8872: shr r10, cl
    r10 = t304;

    // 0x142ac8875: xor r10, rdi
    r10 = t305;

    // 0x142ac8878: imul r10, r8
    r10 = t306;

    // 0x142ac887c: xor r10, rdx
    r10 = t307;

    // 0x142ac8889: xor rcx, r10
    rcx = t308;

    // 0x142ac8898: sete cl
    rcx = t309;

    // 0x142ac889b: and ecx, esi
    rcx = t310;

    // 0x142ac889d: mov rdi, rcx
    rdi = v21335;

    // 0x142ac88ae: xor r13, rdx
    r13 = t311;

    // 0x142ac88b1: imul r13, rdx
    r13 = t312;

    // 0x142ac88b5: mov rcx, r13
    rcx = v21364;

    // 0x142ac88b8: shr rcx, 0x3c
    rcx = t313;

    // 0x142ac88bc: mov rsi, r13
    rsi = v21364;

    // 0x142ac88bf: shr rsi, 0x20
    rsi = t314;

    // 0x142ac88c3: shr rsi, cl
    rsi = t315;

    // 0x142ac88c6: xor rsi, r13
    rsi = t316;

    // 0x142ac88c9: imul rsi, rdx
    rsi = t317;

    // 0x142ac88cd: xor rsi, qword ptr [rbp - 0xe8]
    rsi = t318;

    // 0x142ac88db: imul rax, rdi
    rax = t319;

    // 0x142ac88df: mov rcx, rsi
    rcx = v21404;

    // 0x142ac88e2: sub rcx, rax
    rcx = t320;

    // 0x142ac88ef: add r12, rcx
    r12 = t321;

    // 0x142ac88fc: mov rdi, qword ptr [rbp - 0x218]
    rdi = v10009;

    // 0x142ac8903: mov r8, rdi
    r8 = v21448;

    // 0x142ac8906: xor r8, rsi
    r8 = t322;

    // 0x142ac8909: imul r8, rsi
    r8 = t323;

    // 0x142ac890d: mov rcx, r8
    rcx = v21459;

    // 0x142ac8910: shr rcx, 0x3c
    rcx = t324;

    // 0x142ac8914: mov rdx, r8
    rdx = v21459;

    // 0x142ac8917: shr rdx, 0x20
    rdx = t325;

    // 0x142ac891b: shr rdx, cl
    rdx = t326;

    // 0x142ac891e: imul r12, qword ptr [rbp - 0x20]
    r12 = t327;

    // 0x142ac8923: add r12, rax
    r12 = t328;

    // 0x142ac8926: xor rdx, r8
    rdx = t329;

    // 0x142ac8929: imul rdx, rsi
    rdx = t330;

    // 0x142ac8937: mov r8, rdi
    r8 = v21448;

    // 0x142ac893a: xor r8, rsi
    r8 = t331;

    // 0x142ac893d: imul r8, rsi
    r8 = t332;

    // 0x142ac8941: mov rcx, r8
    rcx = v21522;

    // 0x142ac8944: shr rcx, 0x3c
    rcx = t333;

    // 0x142ac8948: mov rax, r8
    rax = v21522;

    // 0x142ac894b: shr rax, 0x20
    rax = t334;

    // 0x142ac894f: shr rax, cl
    rax = t335;

    // 0x142ac8952: xor rax, r8
    rax = t336;

    // 0x142ac8955: imul rax, rsi
    rax = t337;

    // 0x142ac8959: xor rax, rdx
    rax = t338;

    // 0x142ac8966: mov r8, rdi
    r8 = v21448;

    // 0x142ac8969: xor r8, rsi
    r8 = t339;

    // 0x142ac896c: imul r8, rsi
    r8 = t340;

    // 0x142ac8970: mov rcx, r8
    rcx = v21580;

    // 0x142ac8973: shr rcx, 0x3c
    rcx = t341;

    // 0x142ac8977: mov r11, r8
    r11 = v21580;

    // 0x142ac897a: shr r11, 0x20
    r11 = t342;

    // 0x142ac897e: shr r11, cl
    r11 = t343;

    // 0x142ac898b: xor rcx, rax
    rcx = t344;

    // 0x142ac8995: xor r11, r8
    r11 = t345;

    // 0x142ac8998: imul r11, rsi
    r11 = t346;

    // 0x142ac899c: xor r11, rdx
    r11 = t347;

    // 0x142ac89a9: xor rsi, r11
    rsi = t348;

    // 0x142ac89b3: mov r10, qword ptr [rbp - 0x180]
    r10 = v10126;

    // 0x142ac89cd: sub r11, r12
    r11 = t349;

    // 0x142ac89db: mov rax, rcx
    rax = v21611;

    // 0x142ac89de: or rax, rsi
    rax = t350;

    // 0x142ac89e1: sete al
    rax = t351;

    // 0x142ac89ee: mov r8, rdi
    r8 = v21448;

    // 0x142ac89f1: mov r14, rdi
    r14 = v21448;

    // 0x142ac89f4: xor r8, rsi
    r8 = t352;

    // 0x142ac89f7: imul r8, rsi
    r8 = t353;

    // 0x142ac89fb: mov rcx, r8
    rcx = v21729;

    // 0x142ac89fe: shr rcx, 0x3c
    rcx = t354;

    // 0x142ac8a02: mov rbx, r8
    rbx = v21729;

    // 0x142ac8a05: shr rbx, 0x20
    rbx = t355;

    // 0x142ac8a09: shr rbx, cl
    rbx = t356;

    // 0x142ac8a0c: xor rbx, r8
    rbx = t357;

    // 0x142ac8a0f: imul rbx, rsi
    rbx = t358;

    // 0x142ac8a13: and al, r10b
    rax = t359;

    // 0x142ac8a16: xor rbx, rdx
    rbx = t360;

    // 0x142ac8a25: xor rsi, rbx
    rsi = t361;

    // 0x142ac8a2f: sete cl
    rcx = t362;

    // 0x142ac8a32: mov rdi, rcx
    rdi = v21810;

    // 0x142ac8a3f: mov r8, r14
    r8 = v21720;

    // 0x142ac8a42: xor r8, rsi
    r8 = t363;

    // 0x142ac8a45: imul r8, rsi
    r8 = t364;

    // 0x142ac8a49: mov rcx, r8
    rcx = v21825;

    // 0x142ac8a4c: shr rcx, 0x3c
    rcx = t365;

    // 0x142ac8a50: mov rbx, r8
    rbx = v21825;

    // 0x142ac8a53: shr rbx, 0x20
    rbx = t366;

    // 0x142ac8a57: shr rbx, cl
    rbx = t367;

    // 0x142ac8a5f: mov r14, rdi
    r14 = v21856;

    // 0x142ac8a69: xor rbx, r8
    rbx = t368;

    // 0x142ac8a6c: imul rbx, rsi
    rbx = t369;

    // 0x142ac8a70: xor rbx, rdx
    rbx = t370;

    // 0x142ac8a7a: mov rdx, rbx
    rdx = v21887;

    // 0x142ac8a7d: sub rdx, r12
    rdx = t371;

    // 0x142ac8a80: sub rdx, r11
    rdx = v21907;

    // 0x142ac8a8d: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v10379;

    // 0x142ac8a94: mov rbx, rsi
    rbx = v21925;

    // 0x142ac8a97: xor rbx, r8
    rbx = v21923;

    // 0x142ac8a9e: mov rcx, rbx
    rcx = v21936;

    // 0x142ac8aa5: mov rax, rbx
    rax = v21936;

    // 0x142ac8ab9: add rdi, rdx
    rdi = t372;

    // 0x142ac8acd: mov r8, rsi
    r8 = v21925;

    // 0x142ac8ad0: xor r8, rdx
    r8 = v21986;

    // 0x142ac8ad7: mov rcx, r8
    rcx = v21997;

    // 0x142ac8ade: mov rbx, r8
    rbx = v21997;

    // 0x142ac8b19: mov rbx, rsi
    rbx = v21925;

    // 0x142ac8b1c: xor rbx, r8
    rbx = v22077;

    // 0x142ac8b23: mov rcx, rbx
    rcx = v22088;

    // 0x142ac8b2a: mov r14, rbx
    r14 = v22088;

    // 0x142ac8b69: mov rbx, rsi
    rbx = v21925;

    // 0x142ac8b6c: xor rbx, r8
    rbx = v22173;

    // 0x142ac8b73: mov rcx, rbx
    rcx = v22184;

    // 0x142ac8b7a: mov r14, rbx
    r14 = v22184;

    // 0x142ac8b84: mov rcx, qword ptr [rbp - 8]
    rcx = v19141;

    // 0x142ac8b88: mov r15, qword ptr [rbp - 0x158]
    r15 = v19169;

    // 0x142ac8bcb: mov r10, r8
    r10 = v22282;

    // 0x142ac8bdf: xor rsi, rdx
    rsi = v22302;

    // 0x142ac8be6: mov rcx, rsi
    rcx = v22311;

    // 0x142ac8bed: mov r8, rsi
    r8 = v22311;

    // 0x142ac8c08: mov rax, r8
    rax = v22351;

    // 0x142ac8c0b: sub rax, r12
    rax = t373;

    // 0x142ac8c0e: sub rax, r11
    rax = v22371;

    // 0x142ac8c11: sub rax, rdi
    rax = v22379;

    // 0x142ac8c1e: add r9, rax
    r9 = t374;

    // 0x142ac8c2d: add rax, r12
    rax = v21492;

    // 0x142ac8c30: add rax, r9
    rax = v22422;

    // 0x142ac8c3d: sub rsi, rax
    rsi = t375;

    // 0x142ac8c4a: mov r13, qword ptr [rbp - 0x70]
    r13 = v18137;

    // 0x142ac8c4e: mov rax, r13
    rax = v22450;

    // 0x142ac8c51: xor rax, r14
    rax = t376;

    // 0x142ac8c54: imul rax, r14
    rax = t377;

    // 0x142ac8c58: mov rcx, rax
    rcx = v22461;

    // 0x142ac8c5b: shr rcx, 0x3c
    rcx = t378;

    // 0x142ac8c5f: mov rbx, rax
    rbx = v22461;

    // 0x142ac8c62: shr rbx, 0x20
    rbx = t379;

    // 0x142ac8c66: shr rbx, cl
    rbx = t380;

    // 0x142ac8c69: xor rbx, rax
    rbx = t381;

    // 0x142ac8c76: mov rax, r13
    rax = v22450;

    // 0x142ac8c79: xor rax, r15
    rax = t382;

    // 0x142ac8c7c: imul rax, r15
    rax = t383;

    // 0x142ac8c80: mov rcx, rax
    rcx = v22508;

    // 0x142ac8c83: shr rcx, 0x3c
    rcx = t384;

    // 0x142ac8c87: mov rdx, rax
    rdx = v22508;

    // 0x142ac8c8a: shr rdx, 0x20
    rdx = t385;

    // 0x142ac8c8e: shr rdx, cl
    rdx = t386;

    // 0x142ac8c91: imul rbx, r14
    rbx = t387;

    // 0x142ac8c95: xor rdx, rax
    rdx = t388;

    // 0x142ac8c98: imul rdx, r15
    rdx = t389;

    // 0x142ac8c9c: xor rbx, rdx
    rbx = t390;

    // 0x142ac8ca9: mov r14, r13
    r14 = v22450;

    // 0x142ac8cac: xor r14, rax
    r14 = t391;

    // 0x142ac8caf: imul r14, rax
    r14 = t392;

    // 0x142ac8cb3: mov rcx, r14
    rcx = v22570;

    // 0x142ac8cb6: shr rcx, 0x3c
    rcx = t393;

    // 0x142ac8cba: mov r15, r14
    r15 = v22570;

    // 0x142ac8cbd: shr r15, 0x20
    r15 = t394;

    // 0x142ac8cc1: shr r15, cl
    r15 = t395;

    // 0x142ac8cce: xor rcx, rbx
    rcx = t396;

    // 0x142ac8cd1: xor r15, r14
    r15 = t397;

    // 0x142ac8cd4: imul r15, rax
    r15 = t398;

    // 0x142ac8cd8: xor r15, rdx
    r15 = t399;

    // 0x142ac8ce5: xor rbx, r15
    rbx = t400;

    // 0x142ac8ce8: or rbx, rcx
    rbx = t401;

    // 0x142ac8cf5: mov r14, r13
    r14 = v22450;

    // 0x142ac8cf8: xor r14, rax
    r14 = t402;

    // 0x142ac8cfb: imul r14, rax
    r14 = t403;

    // 0x142ac8cff: mov rcx, r14
    rcx = v22653;

    // 0x142ac8d02: shr rcx, 0x3c
    rcx = t404;

    // 0x142ac8d06: mov r15, r14
    r15 = v22653;

    // 0x142ac8d09: shr r15, 0x20
    r15 = t405;

    // 0x142ac8d0d: shr r15, cl
    r15 = t406;

    // 0x142ac8d10: xor r15, r14
    r15 = t407;

    // 0x142ac8d13: imul r15, rax
    r15 = t408;

    // 0x142ac8d17: xor r15, rdx
    r15 = t409;

    // 0x142ac8d24: xor rax, r15
    rax = t410;

    // 0x142ac8d27: mov rcx, qword ptr [rbp - 0x148]
    rcx = v10022;

    // 0x142ac8d2e: mov r14, qword ptr [rbp - 0x28]
    r14 = v19013;

    // 0x142ac8d46: or rax, rbx
    rax = t411;

    // 0x142ac8d49: sete cl
    rcx = t412;

    // 0x142ac8d59: mov r10, r13
    r10 = v22450;

    // 0x142ac8d5c: xor r10, rax
    r10 = t413;

    // 0x142ac8d5f: imul r10, rax
    r10 = t414;

    // 0x142ac8d63: mov rcx, r10
    rcx = v22771;

    // 0x142ac8d66: shr rcx, 0x3c
    rcx = t415;

    // 0x142ac8d6a: mov rbx, r10
    rbx = v22771;

    // 0x142ac8d6d: shr rbx, 0x20
    rbx = t416;

    // 0x142ac8d71: shr rbx, cl
    rbx = t417;

    // 0x142ac8d74: xor rbx, r10
    rbx = t418;

    // 0x142ac8d77: imul rbx, rax
    rbx = t419;

    // 0x142ac8d7b: xor rbx, rdx
    rbx = t420;

    // 0x142ac8d82: mov rax, rbx
    rax = v22811;

    // 0x142ac8d85: sub rax, r12
    rax = t421;

    // 0x142ac8d88: sub rax, r11
    rax = v22831;

    // 0x142ac8d8b: sub rax, rdi
    rax = v22839;

    // 0x142ac8d8e: sub rax, r9
    rax = v22847;

    // 0x142ac8d91: sub rax, rsi
    rax = v22855;

    // 0x142ac8d9e: add rcx, rax
    rcx = t422;

    // 0x142ac8da1: add r12, qword ptr [rbp - 0x58]
    r12 = t423;

    // 0x142ac8da5: add r12, qword ptr [rbp - 8]
    r12 = v22881;

    // 0x142ac8da9: add r12, r9
    r12 = v22889;

    // 0x142ac8dac: add r12, rsi
    r12 = v22897;

    // 0x142ac8dbd: add r12, rax
    r12 = t424;

    // 0x142ac8dc0: add r12, rcx
    r12 = v22919;

    // 0x142ac8dd1: mov rax, qword ptr [rbp - 0xc0]
    rax = v18085;

    // 0x142ac8dd8: imul r15, rax
    r15 = t425;

    // 0x142ac8ddc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v18221;

    // 0x142ac8de0: sub rax, rdx
    rax = v22948;

    // 0x142ac8de3: mov rcx, rax
    rcx = v22956;

    // 0x142ac8de6: imul rcx, qword ptr [rbp - 0x38]
    rcx = t426;

    // 0x142ac8deb: sub r15, rdx
    r15 = v22950;

    // 0x142ac8dee: sub r15, rcx
    r15 = t427;

    // 0x142ac8df1: sub rax, rcx
    rax = t428;

    // 0x142ac8df4: add rcx, rdx
    rcx = v22966;

    // 0x142ac8df7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v18719;

    // 0x142ac8dfb: imul rdx, r15
    rdx = t429;

    // 0x142ac8dff: add rcx, rdx
    rcx = t430;

    // 0x142ac8e02: sub rax, rdx
    rax = t431;

    // 0x142ac8e05: sub r15, rdx
    r15 = t432;

    // 0x142ac8e08: mov r10, qword ptr [rbp - 0x18]
    r10 = v21688;

    // 0x142ac8e0c: or r8, r10
    r8 = v23032;

    // 0x142ac8e0f: mov r13, qword ptr [rbp - 0x170]
    r13 = v21856;

    // 0x142ac8e16: or r8, r13
    r8 = v23041;

    // 0x142ac8e19: mov r12, qword ptr [rbp - 0x160]
    r12 = v22282;

    // 0x142ac8e20: or r8, r12
    r8 = v23050;

    // 0x142ac8e27: mov r9, r8
    r9 = v23052;

    // 0x142ac8e2a: add rcx, rax
    rcx = v23008;

    // 0x142ac8e2d: sub r15, rax
    r15 = v23024;

    // 0x142ac8e34: add r15, rcx
    r15 = v23065;

    // 0x142ac8e37: mov rax, qword ptr [rbp - 0xd8]
    rax = v21792;

    // 0x142ac8e3e: or rax, qword ptr [rbp - 0xe0]
    rax = t433;

    // 0x142ac8e45: mov rsi, qword ptr [rbp - 0x148]
    rsi = v10022;

    // 0x142ac8e50: mov dl, byte ptr [rbp - 0xa0]
    rdx = t434;

    // 0x142ac8e56: or dl, sil
    rdx = t435;

    // 0x142ac8e59: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v10096;

    // 0x142ac8e63: or rax, qword ptr [rbp - 0xe8]
    rax = t436;

    // 0x142ac8e6a: mov rax, qword ptr [rbp - 0x138]
    rax = v19073;

    // 0x142ac8e71: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v18978;

    // 0x142ac8e7d: setne al
    rax = t437;

    // 0x142ac8e80: or al, r8b
    rax = t438;

    // 0x142ac8e83: movzx ecx, al
    rcx = t439;

    // 0x142ac8e89: or eax, ecx
    rax = t439;

    // 0x142ac8e8e: and eax, edx
    rax = t440;

    // 0x142ac8e96: and esi, ecx
    rsi = t441;

    // 0x142ac8e98: mov rcx, qword ptr [rbp - 0x180]
    rcx = v22263;

    // 0x142ac8ea5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v22064;

    // 0x142ac8eb4: and edx, esi
    rdx = t442;

    // 0x142ac8eb6: and edx, dword ptr [rbp - 0xc]
    rdx = t443;

    // 0x142ac8eb9: and edx, dword ptr [rbp - 0x3c]
    rdx = t444;

    // 0x142ac8ebc: or edx, r14d
    rdx = t444;

    // 0x142ac8ec9: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v18098;

    // 0x142ac8ed0: imul rsi, rcx
    rsi = t445;

    // 0x142ac8ed4: imul rsi, rdx
    rsi = t446;

    // 0x142ac8ed8: add rsi, rcx
    rsi = t447;

    // 0x142ac8eec: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t448;

    // 0x142ac8ef8: or r9, r14
    r9 = v22753;

    // 0x142ac8f06: add rcx, qword ptr [rbp - 0x108]
    rcx = v18305;

    // 0x142ac8f14: or eax, r14d
    rax = t440;

    // 0x142ac8f21: imul rcx, rax
    rcx = t449;

    // 0x142ac8f2f: add rax, rcx
    rax = t450;

    // 0x142ac8f32: imul rax, qword ptr [rbp - 0x140]
    rax = t451;

    // 0x142ac8f4b: mov rax, qword ptr [rbp - 0x78]
    rax = v18165;

    // 0x142ac8f4f: imul rcx, rax
    rcx = t452;

    // 0x142ac8f53: imul rcx, rdx
    rcx = t453;

    // 0x142ac8f57: add rcx, rax
    rcx = t454;

    // 0x142ac8f5e: mov rax, qword ptr [rbp - 0xf0]
    rax = v20835;

    // 0x142ac8f6f: mov rcx, rdx
    rcx = v23409;

    // 0x142ac8f7f: mov rax, qword ptr [rbp - 0x240]
    rax = v9996;

    // 0x142ac8f94: mov rdi, rax
    rdi = v23438;

    // 0x142ac8f97: mov r9, rax
    r9 = v23438;

    // 0x142ac8fbd: or rax, rcx
    rax = v23473;

    // 0x142ac8fce: add rcx, rdi
    rcx = v23512;

    // 0x142ac8fe3: sub rax, rcx
    rax = v23530;

    // 0x142ac8fea: add rax, rcx
    rax = v23524;

    // 0x142ac8fed: mov r8, qword ptr [rbp - 0x68]
    r8 = v18027;

    // 0x142ac8ffe: mov r11, rdx
    r11 = v23565;

    // 0x142ac9004: add rsi, rax
    rsi = v23546;

    // 0x142ac901c: or rcx, r11
    rcx = v23610;

    // 0x142ac902d: sub rdi, rax
    rdi = v23450;

    // 0x142ac9030: add rdi, rdx
    rdi = v23649;

    // 0x142ac9048: sub rcx, rax
    rcx = v23671;

    // 0x142ac904b: sub r14, rax
    r14 = v23682;

    // 0x142ac9052: add rsi, rdi
    rsi = v23702;

    // 0x142ac9055: sub rcx, rdi
    rcx = v23686;

    // 0x142ac9058: sub r14, rdi
    r14 = v23694;

    // 0x142ac9063: add rsi, rcx
    rsi = v23730;

    // 0x142ac9066: sub r14, rcx
    r14 = v23722;

    // 0x142ac906e: add r14, rsi
    r14 = v23734;

    // 0x142ac9071: mov rsi, qword ptr [rbp - 0x20]
    rsi = v18719;

    // 0x142ac9075: mov r11, qword ptr [rbp - 0x220]
    r11 = v10282;

    // 0x142ac909c: add rsi, r11
    rsi = v23764;

    // 0x142ac90a9: add rax, rdi
    rax = v23790;

    // 0x142ac90b0: add rsi, rax
    rsi = v23800;

    // 0x142ac90b3: sub rdi, rax
    rdi = v23772;

    // 0x142ac90e2: add r10, rdi
    r10 = v23812;

    // 0x142ac90e5: imul r10, r13
    r10 = 0x0;

    // 0x142ac90e9: mov rbx, r13
    rbx = v23041;

    // 0x142ac90ec: add rsi, r10
    rsi = v23853;

    // 0x142ac90ef: mov r8, rcx
    r8 = v23831;

    // 0x142ac90f2: movabs r9, 0x1ffffffff
    r9 = 0x1ffffffff;

    // 0x142ac90fc: and r8, r9
    r8 = 0x1deacc626;

    // 0x142ac90ff: mov rax, qword ptr [rbp - 0x100]
    rax = v19217;

    // 0x142ac9106: lea rdx, [rcx + rax]
    rdx = v23831;

    // 0x142ac910a: and rdx, r9
    rdx = 0x1deacc626;

    // 0x142ac910d: shr rax, 0x21
    rax = 0x0;

    // 0x142ac911e: or rcx, rdx
    rcx = 0xdf6d82a7deacc626;

    // 0x1403c1c43: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x1403c1c48;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t455;
    *(uint8_t*)0x7fff001fee4e = t456;
    *(uint8_t*)0x7fff001fee4d = t457;
    *(uint8_t*)0x7fff001fee4c = t458;
    *(uint8_t*)0x7fff001fee4b = t459;
    *(uint8_t*)0x7fff001fee4a = t460;
    *(uint8_t*)0x7fff001fee49 = t461;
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
    *(uint8_t*)0x7fff001fee77 = t462;
    *(uint8_t*)0x7fff001fee76 = t463;
    *(uint8_t*)0x7fff001fee75 = t464;
    *(uint8_t*)0x7fff001fee74 = t465;
    *(uint8_t*)0x7fff001fee73 = t466;
    *(uint8_t*)0x7fff001fee72 = t467;
    *(uint8_t*)0x7fff001fee71 = t468;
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
    *(uint8_t*)0x7fff001fee97 = t469;
    *(uint8_t*)0x7fff001fee96 = t470;
    *(uint8_t*)0x7fff001fee95 = t471;
    *(uint8_t*)0x7fff001fee94 = t472;
    *(uint8_t*)0x7fff001fee93 = t473;
    *(uint8_t*)0x7fff001fee92 = t474;
    *(uint8_t*)0x7fff001fee91 = t475;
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
    *(uint8_t*)0x7fff001feecf = t476;
    *(uint8_t*)0x7fff001feece = t477;
    *(uint8_t*)0x7fff001feecd = t478;
    *(uint8_t*)0x7fff001feecc = t479;
    *(uint8_t*)0x7fff001feecb = t480;
    *(uint8_t*)0x7fff001feeca = t481;
    *(uint8_t*)0x7fff001feec9 = t482;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t483;
    *(uint8_t*)0x7fff001fee26 = t484;
    *(uint8_t*)0x7fff001fee25 = t485;
    *(uint8_t*)0x7fff001fee24 = t486;
    *(uint8_t*)0x7fff001fee23 = t487;
    *(uint8_t*)0x7fff001fee22 = t488;
    *(uint8_t*)0x7fff001fee21 = t489;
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
    *(uint8_t*)0x7fff001fef2f = t490;
    *(uint8_t*)0x7fff001fef2e = t491;
    *(uint8_t*)0x7fff001fef2d = t492;
    *(uint8_t*)0x7fff001fef2c = t493;
    *(uint8_t*)0x7fff001fef2b = t494;
    *(uint8_t*)0x7fff001fef2a = t495;
    *(uint8_t*)0x7fff001fef29 = t496;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t497;
    *(uint8_t*)0x7fff001fef3e = t498;
    *(uint8_t*)0x7fff001fef3d = t499;
    *(uint8_t*)0x7fff001fef3c = t500;
    *(uint8_t*)0x7fff001fef3b = t501;
    *(uint8_t*)0x7fff001fef3a = t502;
    *(uint8_t*)0x7fff001fef39 = t503;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t504;
    *(uint8_t*)0x7fff001fef46 = t505;
    *(uint8_t*)0x7fff001fef45 = t506;
    *(uint8_t*)0x7fff001fef44 = t507;
    *(uint8_t*)0x7fff001fef43 = t508;
    *(uint8_t*)0x7fff001fef42 = t509;
    *(uint8_t*)0x7fff001fef41 = t510;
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
    *(uint8_t*)0x7fff001fef67 = t511;
    *(uint8_t*)0x7fff001fef66 = t512;
    *(uint8_t*)0x7fff001fef65 = t513;
    *(uint8_t*)0x7fff001fef64 = t514;
    *(uint8_t*)0x7fff001fef63 = t515;
    *(uint8_t*)0x7fff001fef62 = t516;
    *(uint8_t*)0x7fff001fef61 = t517;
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
    *(uint8_t*)0x7fff001fef97 = t518;
    *(uint8_t*)0x7fff001fef96 = t519;
    *(uint8_t*)0x7fff001fef95 = t520;
    *(uint8_t*)0x7fff001fef94 = t521;
    *(uint8_t*)0x7fff001fef93 = t522;
    *(uint8_t*)0x7fff001fef92 = t523;
    *(uint8_t*)0x7fff001fef91 = t524;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t525;
    *(uint8_t*)0x7fff001fef9e = t526;
    *(uint8_t*)0x7fff001fef9d = t527;
    *(uint8_t*)0x7fff001fef9c = t528;
    *(uint8_t*)0x7fff001fef9b = t529;
    *(uint8_t*)0x7fff001fef9a = t530;
    *(uint8_t*)0x7fff001fef99 = t531;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t532;
    *(uint8_t*)0x7fff001fefb6 = t533;
    *(uint8_t*)0x7fff001fefb5 = t534;
    *(uint8_t*)0x7fff001fefb4 = t535;
    *(uint8_t*)0x7fff001fefb3 = t536;
    *(uint8_t*)0x7fff001fefb2 = t537;
    *(uint8_t*)0x7fff001fefb1 = t538;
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

    // 0x1403c1c52: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019f18e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14019f19f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417a92e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t511;
    *(uint8_t*)0x7fff001fee36 = t512;
    *(uint8_t*)0x7fff001fee35 = t513;
    *(uint8_t*)0x7fff001fee34 = t514;
    *(uint8_t*)0x7fff001fee33 = t515;
    *(uint8_t*)0x7fff001fee32 = t516;
    *(uint8_t*)0x7fff001fee31 = t517;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417a934e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2851;

    // 0x1417a93a2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a93dc: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v2931;

    // 0x1417a93ed: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a9432: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a9441: mov dword ptr [rbp - 0xe4], edx
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x1417a944c: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3144;

    // 0x1417a945e: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x1417a9462: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x8055272764daaec3;

    // 0x1417a9475: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x8055272764daaec4;

    // 0x1417a947c: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v3208;

    // 0x1417a948f: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xb4e522517592436e;

    // 0x1417a9496: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v3238;

    // 0x1417a94a7: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xb4e522517592436d;

    // 0x1417a94ba: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1417a94c4: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3280;

    // 0x1417a94dc: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3340;

    // 0x1417a950c: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v3397;

    // 0x1417a958b: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3487;

    // 0x1417a95e5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a95eb: mov dword ptr [rbp - 0x2c], ecx
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x1417a95ee: movzx eax, word ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x1417a9623: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t541;
    *(uint8_t*)0x7fff001fee0e = t542;
    *(uint8_t*)0x7fff001fee0d = t543;
    *(uint8_t*)0x7fff001fee0c = t544;
    *(uint8_t*)0x7fff001fee0b = t545;
    *(uint8_t*)0x7fff001fee0a = t546;
    *(uint8_t*)0x7fff001fee09 = t547;
    *(uint64_t*)0x7fff001fee08 = v3734;

    // 0x1417a965c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t548;
    *(uint8_t*)0x7fff001fedfe = t549;
    *(uint8_t*)0x7fff001fedfd = t550;
    *(uint8_t*)0x7fff001fedfc = t551;
    *(uint8_t*)0x7fff001fedfb = t552;
    *(uint8_t*)0x7fff001fedfa = t553;
    *(uint8_t*)0x7fff001fedf9 = t517;
    *(uint64_t*)0x7fff001fedf8 = v3685;

    // 0x1417a9683: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t554;
    *(uint8_t*)0x7fff001fee1e = t555;
    *(uint8_t*)0x7fff001fee1d = t556;
    *(uint8_t*)0x7fff001fee1c = t557;
    *(uint8_t*)0x7fff001fee1b = t558;
    *(uint8_t*)0x7fff001fee1a = t559;
    *(uint8_t*)0x7fff001fee19 = t560;
    *(uint64_t*)0x7fff001fee18 = v3858;

    // 0x1417a9741: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3922;

    // 0x1417a976d: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1417a97cf: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4128;

    // 0x1417a9832: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4369;

    // 0x1417a9836: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t561;
    *(uint8_t*)0x7fff001fedae = t562;
    *(uint8_t*)0x7fff001fedad = t563;
    *(uint8_t*)0x7fff001fedac = t564;
    *(uint8_t*)0x7fff001fedab = t565;
    *(uint8_t*)0x7fff001fedaa = t566;
    *(uint8_t*)0x7fff001feda9 = t567;
    *(uint64_t*)0x7fff001feda8 = v3847;

    // 0x1417a9844: xor qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t568;
    *(uint8_t*)0x7fff001fee1e = t569;
    *(uint8_t*)0x7fff001fee1d = t570;
    *(uint8_t*)0x7fff001fee1c = t571;
    *(uint8_t*)0x7fff001fee1b = t572;
    *(uint8_t*)0x7fff001fee1a = t573;
    *(uint8_t*)0x7fff001fee19 = t574;
    *(uint64_t*)0x7fff001fee18 = t575;

    // 0x1417a984b: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v3971;

    // 0x1417a985b: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4303;

    // 0x1417a9876: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a987c: mov qword ptr [rbp - 0x1a8], rbx
    *(uint64_t*)0x7fff001fec88 = v4518;

    // 0x1417a989d: mov qword ptr [rbp - 0x1a0], rsi
    *(uint64_t*)0x7fff001fec90 = v4551;

    // 0x1417a98b6: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4580;

    // 0x1417a98cb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1fd24d84e0ee4736;

    // 0x1417a98d1: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v4617;

    // 0x1417a98f1: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v4650;

    // 0x1417a990a: mov qword ptr [rbp - 0x1b8], rax
    *(uint64_t*)0x7fff001fec78 = v4679;

    // 0x1417a991d: cmp r13, rax
    *(bytes<0>*)<sym> = t576;

    // 0x1417a9926: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t577;
    *(uint8_t*)0x7fff001fee2d = t577;

    // 0x1417a9938: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t578;
    *(uint8_t*)0x7fff001fee2e = t578;

    // 0x1417a9949: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t579;
    *(uint8_t*)0x7fff001fee2f = t579;

    // 0x1417a9957: and r9d, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x1417a995d: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t581;
    *(uint8_t*)0x7fff001fed0e = t582;
    *(uint8_t*)0x7fff001fed0d = t583;
    *(uint8_t*)0x7fff001fed0c = t584;
    *(uint8_t*)0x7fff001fed0b = t585;
    *(uint8_t*)0x7fff001fed0a = t586;
    *(uint8_t*)0x7fff001fed09 = t587;
    *(uint64_t*)0x7fff001fed08 = v4760;

    // 0x1417a996f: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4796;

    // 0x1417a997e: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4830;

    // 0x1417a99f1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4960;

    // 0x1417a99fd: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4980;

    // 0x1417a9a14: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3d4ffdf14fa96fef;

    // 0x1417a9a58: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb409ec9442cea239;

    // 0x1417a9aa2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7dbff59f6aa129d4;

    // 0x1417a9b29: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v5308;

    // 0x1417a9b4a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t588;

    // 0x1417a9b51: mov byte ptr [rbp - 6], r10b
    *(uint8_t*)0x7fff001fee2a = t589;
    *(uint8_t*)0x7fff001fee2a = t589;

    // 0x1417a9b65: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t590;
    *(uint8_t*)0x7fff001fecc6 = t591;
    *(uint8_t*)0x7fff001fecc5 = t592;
    *(uint8_t*)0x7fff001fecc4 = t593;
    *(uint8_t*)0x7fff001fecc3 = t594;
    *(uint8_t*)0x7fff001fecc2 = t595;
    *(uint8_t*)0x7fff001fecc1 = t596;
    *(uint64_t*)0x7fff001fecc0 = v5190;

    // 0x1417a9b98: cmp r8, rcx
    *(bytes<0>*)<sym> = t597;

    // 0x1417a9b9f: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = t598;
    *(uint8_t*)0x7fff001fee2b = t598;

    // 0x1417a9bd2: mov ecx, r14d
    *(bytes<0>*)<sym> = t599;

    // 0x1417a9be2: cmp r8, rdx
    *(bytes<0>*)<sym> = t600;

    // 0x1417a9be8: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = t601;
    *(uint8_t*)0x7fff001fee2c = t601;

    // 0x1417a9bed: movzx ecx, cl
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x1417a9bf0: or ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t604;

    // 0x1417a9bf6: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5552;

    // 0x1417a9c04: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v5572;

    // 0x1417a9c0e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5590;

    // 0x1417a9c60: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t605;
    *(uint8_t*)0x7fff001fed06 = t606;
    *(uint8_t*)0x7fff001fed05 = t607;
    *(uint8_t*)0x7fff001fed04 = t608;
    *(uint8_t*)0x7fff001fed03 = t609;
    *(uint8_t*)0x7fff001fed02 = t610;
    *(uint8_t*)0x7fff001fed01 = t611;
    *(uint64_t*)0x7fff001fed00 = v5670;

    // 0x1417a9c80: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t612;
    *(uint8_t*)0x7fff001fecfe = t613;
    *(uint8_t*)0x7fff001fecfd = t614;
    *(uint8_t*)0x7fff001fecfc = t615;
    *(uint8_t*)0x7fff001fecfb = t616;
    *(uint8_t*)0x7fff001fecfa = t617;
    *(uint8_t*)0x7fff001fecf9 = t618;
    *(uint64_t*)0x7fff001fecf8 = v5691;

    // 0x1417a9c8f: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t619;
    *(uint8_t*)0x7fff001fecbe = t620;
    *(uint8_t*)0x7fff001fecbd = t621;
    *(uint8_t*)0x7fff001fecbc = t622;
    *(uint8_t*)0x7fff001fecbb = t623;
    *(uint8_t*)0x7fff001fecba = t624;
    *(uint8_t*)0x7fff001fecb9 = t625;
    *(uint64_t*)0x7fff001fecb8 = v5710;

    // 0x1417a9c9e: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v5725;

    // 0x1417a9ca8: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5740;

    // 0x1417a9cb3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t626;
    *(uint8_t*)0x7fff001fed26 = t627;
    *(uint8_t*)0x7fff001fed25 = t628;
    *(uint8_t*)0x7fff001fed24 = t629;
    *(uint8_t*)0x7fff001fed23 = t630;
    *(uint8_t*)0x7fff001fed22 = t631;
    *(uint8_t*)0x7fff001fed21 = t632;
    *(uint64_t*)0x7fff001fed20 = v5753;

    // 0x1417a9cbe: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v5766;

    // 0x1417a9cc9: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t633;
    *(uint8_t*)0x7fff001fecee = t634;
    *(uint8_t*)0x7fff001feced = t635;
    *(uint8_t*)0x7fff001fecec = t636;
    *(uint8_t*)0x7fff001feceb = t637;
    *(uint8_t*)0x7fff001fecea = t638;
    *(uint8_t*)0x7fff001fece9 = t639;
    *(uint64_t*)0x7fff001fece8 = v5779;

    // 0x1417a9cd7: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5792;

    // 0x1417a9ce5: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t640;
    *(uint8_t*)0x7fff001fecb6 = t641;
    *(uint8_t*)0x7fff001fecb5 = t642;
    *(uint8_t*)0x7fff001fecb4 = t643;
    *(uint8_t*)0x7fff001fecb3 = t644;
    *(uint8_t*)0x7fff001fecb2 = t645;
    *(uint8_t*)0x7fff001fecb1 = t646;
    *(uint64_t*)0x7fff001fecb0 = v5805;

    // 0x1417a9cfa: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v5820;

    // 0x1417a9d08: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v5833;

    // 0x1417a9d16: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t647;
    *(uint8_t*)0x7fff001fec86 = t648;
    *(uint8_t*)0x7fff001fec85 = t649;
    *(uint8_t*)0x7fff001fec84 = t650;
    *(uint8_t*)0x7fff001fec83 = t651;
    *(uint8_t*)0x7fff001fec82 = t652;
    *(uint8_t*)0x7fff001fec81 = t653;
    *(uint64_t*)0x7fff001fec80 = v5846;

    // 0x1417a9d32: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5863;

    // 0x1417a9d51: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a9d5b: mov qword ptr [rbp - 0x118], r9
    *(uint64_t*)0x7fff001fed18 = v5891;

    // 0x1417a9d73: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a9d81: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v5946;

    // 0x1417a9e42: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001fec50 = 0x0;

    // 0x1417a9e57: cmp eax, 0x12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a9e6b: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a9eb2: mov word ptr [rcx + rdx], ax
    *(uint8_t*)0x7fff001fec51 = t517;
    *(uint16_t*)0x7fff001fec50 = v3683;

    // 0x1417a9ef9: cmp rbx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a9f26: mov qword ptr [rbx + r13], rdi
    *(uint8_t*)0x7fff001fec57 = v6210;
    *(uint8_t*)0x7fff001fec56 = v6211;
    *(uint8_t*)0x7fff001fec55 = v6212;
    *(uint8_t*)0x7fff001fec54 = v6213;
    *(uint8_t*)0x7fff001fec53 = v6214;
    *(uint8_t*)0x7fff001fec52 = v6215;
    *(uint8_t*)0x7fff001fec51 = v6360;
    *(uint64_t*)0x7fff001fec50 = v6500;

    // 0x1417a9f68: mov edi, r12d
    *(bytes<0>*)<sym> = t654;

    // 0x1417a9f71: and edi, r8d
    *(bytes<0>*)<sym> = t655;

    // 0x1417a9f74: lea ebx, [r12 + 0x18]
    *(bytes<0>*)<sym> = t656;

    // 0x1417a9f79: and ebx, r8d
    *(bytes<0>*)<sym> = t657;

    // 0x1417a9f7f: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = t658;
    *(uint8_t*)0x7fff001fece6 = t659;
    *(uint8_t*)0x7fff001fece5 = t660;
    *(uint8_t*)0x7fff001fece4 = t661;
    *(uint8_t*)0x7fff001fece3 = t662;
    *(uint8_t*)0x7fff001fece2 = t663;
    *(uint8_t*)0x7fff001fece1 = t664;
    *(uint64_t*)0x7fff001fece0 = v5818;

    // 0x1417a9f8a: mov r14d, esi
    *(bytes<0>*)<sym> = t665;

    // 0x1417a9f8d: and r14d, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x1417a9f90: cmp ebx, edi
    *(bytes<0>*)<sym> = t667;

    // 0x1417a9f92: adc esi, 0
    *(bytes<0>*)<sym> = t668;

    // 0x1417a9f9e: and edi, r8d
    *(bytes<0>*)<sym> = t669;

    // 0x1417a9fa5: cmp edi, r14d
    *(bytes<0>*)<sym> = t670;

    // 0x1417a9fac: movzx edi, r12b
    *(bytes<0>*)<sym> = t671;
    *(bytes<0>*)<sym> = t672;

    // 0x1417a9fcb: or r8d, r10d
    *(bytes<0>*)<sym> = t673;

    // 0x1417a9fe5: mov edx, dword ptr [rdx + r13]
    *(bytes<0>*)<sym> = t674;

    // 0x1417aa05d: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417aa094: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = v6210;
    *(uint8_t*)0x7fff001fedb6 = v6211;
    *(uint8_t*)0x7fff001fedb5 = v6212;
    *(uint8_t*)0x7fff001fedb4 = v6213;
    *(uint8_t*)0x7fff001fedb3 = v6214;
    *(uint8_t*)0x7fff001fedb2 = v6215;
    *(uint8_t*)0x7fff001fedb1 = v6360;
    *(uint64_t*)0x7fff001fedb0 = v6799;

    // 0x1417aa0a8: cmp rdx, rsi
    *(bytes<0>*)<sym> = t675;

    // 0x1417aa0ab: adc r14d, 0
    *(bytes<0>*)<sym> = t676;

    // 0x1417aa0b6: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t677;
    *(uint8_t*)0x7fff001fedd6 = t678;
    *(uint8_t*)0x7fff001fedd5 = t679;
    *(uint8_t*)0x7fff001fedd4 = t680;
    *(uint8_t*)0x7fff001fedd3 = t681;
    *(uint8_t*)0x7fff001fedd2 = t682;
    *(uint8_t*)0x7fff001fedd1 = t683;
    *(uint64_t*)0x7fff001fedd0 = v7036;

    // 0x1417aa10d: mov qword ptr [r10 + rax], rdx
    *(uint64_t*)0x7fff001fec50 = v7136;

    // 0x1417aa11f: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf3 = 0x4f;
    *(uint8_t*)0x7fff001fedf2 = 0x8b;
    *(uint8_t*)0x7fff001fedf1 = 0xf1;
    *(uint64_t*)0x7fff001fedf0 = v7166;

    // 0x1417aa154: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7235;

    // 0x1417aa1bf: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t684;
    *(uint8_t*)0x7fff001fedae = t685;
    *(uint8_t*)0x7fff001fedad = t686;
    *(uint8_t*)0x7fff001fedac = t687;
    *(uint8_t*)0x7fff001fedab = t688;
    *(uint8_t*)0x7fff001fedaa = t689;
    *(uint8_t*)0x7fff001feda9 = t690;
    *(uint64_t*)0x7fff001feda8 = v7354;

    // 0x1417aa221: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v7465;

    // 0x1417aa299: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v7600;

    // 0x1417aa2f2: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v7722;

    // 0x1417aa317: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v7758;

    // 0x1417aa357: cmp eax, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417aa371: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417aa3ec: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v8005;

    // 0x1417aa3fd: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x28;
    *(uint8_t*)0x7fff001fee46 = 0x91;
    *(uint8_t*)0x7fff001fee45 = 0x98;
    *(uint8_t*)0x7fff001fee44 = 0x79;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0x64;
    *(uint8_t*)0x7fff001fee41 = 0xca;
    *(uint64_t*)0x7fff001fee40 = v7730;

    // 0x1417aa401: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t691;
    *(uint8_t*)0x7fff001fee4e = t692;
    *(uint8_t*)0x7fff001fee4d = t693;
    *(uint8_t*)0x7fff001fee4c = t694;
    *(uint8_t*)0x7fff001fee4b = t695;
    *(uint8_t*)0x7fff001fee4a = t696;
    *(uint8_t*)0x7fff001fee49 = t697;
    *(uint64_t*)0x7fff001fee48 = v8029;

    // 0x1417aa460: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t698;
    *(uint8_t*)0x7fff001fee76 = t699;
    *(uint8_t*)0x7fff001fee75 = t700;
    *(uint8_t*)0x7fff001fee74 = t701;
    *(uint8_t*)0x7fff001fee73 = t702;
    *(uint8_t*)0x7fff001fee72 = t703;
    *(uint8_t*)0x7fff001fee71 = t704;
    *(uint64_t*)0x7fff001fee70 = v8143;

    // 0x1417aa48b: movzx eax, al
    *(bytes<0>*)<sym> = t705;
    *(bytes<0>*)<sym> = t706;

    // 0x1417aa48e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t707;
    *(uint8_t*)0x7fff001fed8e = t708;
    *(uint8_t*)0x7fff001fed8d = t709;
    *(uint8_t*)0x7fff001fed8c = t710;
    *(uint8_t*)0x7fff001fed8b = t711;
    *(uint8_t*)0x7fff001fed8a = t712;
    *(uint8_t*)0x7fff001fed89 = t713;
    *(uint64_t*)0x7fff001fed88 = v8217;

    // 0x1417aa49f: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t714;
    *(uint8_t*)0x7fff001fee8e = t715;
    *(uint8_t*)0x7fff001fee8d = t716;
    *(uint8_t*)0x7fff001fee8c = t717;
    *(uint8_t*)0x7fff001fee8b = t718;
    *(uint8_t*)0x7fff001fee8a = t719;
    *(uint8_t*)0x7fff001fee89 = t720;
    *(uint64_t*)0x7fff001fee88 = v8241;

    // 0x1417aa4e2: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v8297;

    // 0x1417aa520: cmp r8, 0x20
    *(bytes<0>*)<sym> = t721;

    // 0x1417aa524: adc r15d, 0
    *(bytes<0>*)<sym> = t722;

    // 0x1417aa55c: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t723;
    *(uint8_t*)0x7fff001fee96 = t724;
    *(uint8_t*)0x7fff001fee95 = t725;
    *(uint8_t*)0x7fff001fee94 = t726;
    *(uint8_t*)0x7fff001fee93 = t727;
    *(uint8_t*)0x7fff001fee92 = t728;
    *(uint8_t*)0x7fff001fee91 = t729;
    *(uint64_t*)0x7fff001fee90 = v8452;

    // 0x1417aa5ee: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8611;

    // 0x1417aa5fd: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t730;
    *(uint8_t*)0x7fff001fef2e = t731;
    *(uint8_t*)0x7fff001fef2d = t732;
    *(uint8_t*)0x7fff001fef2c = t733;
    *(uint8_t*)0x7fff001fef2b = t734;
    *(uint8_t*)0x7fff001fef2a = t735;
    *(uint8_t*)0x7fff001fef29 = t736;
    *(uint64_t*)0x7fff001fef28 = v8630;

    // 0x1417aa6d4: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8896;

    // 0x1417aa6e2: mov qword ptr [r13 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8915;

    // 0x1417aa709: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t737;
    *(uint8_t*)0x7fff001fef96 = t738;
    *(uint8_t*)0x7fff001fef95 = t739;
    *(uint8_t*)0x7fff001fef94 = t740;
    *(uint8_t*)0x7fff001fef93 = t741;
    *(uint8_t*)0x7fff001fef92 = t742;
    *(uint8_t*)0x7fff001fef91 = t743;
    *(uint64_t*)0x7fff001fef90 = v8967;

    // 0x1417aa791: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t744;
    *(uint8_t*)0x7fff001fef9e = t745;
    *(uint8_t*)0x7fff001fef9d = t746;
    *(uint8_t*)0x7fff001fef9c = t747;
    *(uint8_t*)0x7fff001fef9b = t748;
    *(uint8_t*)0x7fff001fef9a = t749;
    *(uint8_t*)0x7fff001fef99 = t750;
    *(uint64_t*)0x7fff001fef98 = v9078;

    // 0x1417aa7ae: movzx esi, sil
    *(bytes<0>*)<sym> = t751;
    *(bytes<0>*)<sym> = t752;

    // 0x1417aa7b2: or esi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t753;

    // 0x1417aa7ff: mov qword ptr [r13 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9256;

    // 0x1417aa806: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9248;

    // 0x1417aa874: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t754;
    *(uint8_t*)0x7fff001fefb6 = t755;
    *(uint8_t*)0x7fff001fefb5 = t756;
    *(uint8_t*)0x7fff001fefb4 = t757;
    *(uint8_t*)0x7fff001fefb3 = t758;
    *(uint8_t*)0x7fff001fefb2 = t759;
    *(uint8_t*)0x7fff001fefb1 = t760;
    *(uint64_t*)0x7fff001fefb0 = v9382;

    // 0x1417aa941: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x40;
    *(uint8_t*)0x7fff001fefde = 0x2;
    *(uint8_t*)0x7fff001fefdd = 0x29;
    *(uint8_t*)0x7fff001fefdc = 0xc5;
    *(uint8_t*)0x7fff001fefdb = 0x44;
    *(uint8_t*)0x7fff001fefda = 0xfd;
    *(uint8_t*)0x7fff001fefd9 = 0x35;
    *(uint64_t*)0x7fff001fefd8 = v9623;

    // 0x1417aa9fd: mov qword ptr [r13 + 0x1a0], r14
    *(uint8_t*)0x7fff001fefe7 = 0x15;
    *(uint8_t*)0x7fff001fefe6 = 0xbe;
    *(uint8_t*)0x7fff001fefe5 = 0xb6;
    *(uint8_t*)0x7fff001fefe4 = 0x9a;
    *(uint8_t*)0x7fff001fefe3 = 0xd1;
    *(uint8_t*)0x7fff001fefe2 = 0x45;
    *(uint8_t*)0x7fff001fefe1 = 0x5c;
    *(uint64_t*)0x7fff001fefe0 = v9804;

    // 0x1417aaa1f: mov qword ptr [r13 + 0x1a8], r11
    *(uint8_t*)0x7fff001fefef = 0x5d;
    *(uint8_t*)0x7fff001fefee = 0x46;
    *(uint8_t*)0x7fff001fefed = 0x31;
    *(uint8_t*)0x7fff001fefec = 0xf2;
    *(uint8_t*)0x7fff001fefeb = 0xe9;
    *(uint8_t*)0x7fff001fefea = 0xb9;
    *(uint8_t*)0x7fff001fefe9 = 0xbc;
    *(uint64_t*)0x7fff001fefe8 = v9831;

    // 0x1417aaa3d: mov qword ptr [r13 + 0x1b0], r11
    *(uint8_t*)0x7fff001feff7 = 0x72;
    *(uint8_t*)0x7fff001feff6 = 0x9e;
    *(uint8_t*)0x7fff001feff5 = 0x81;
    *(uint8_t*)0x7fff001feff4 = 0x1c;
    *(uint8_t*)0x7fff001feff3 = 0xd4;
    *(uint8_t*)0x7fff001feff2 = 0xb3;
    *(uint8_t*)0x7fff001feff1 = 0x86;
    *(uint64_t*)0x7fff001feff0 = v9868;

    // 0x142ac6a32: push rbp
    *(uint8_t*)0x7fff001fee37 = t761;
    *(uint8_t*)0x7fff001fee36 = t762;
    *(uint8_t*)0x7fff001fee35 = t763;
    *(uint8_t*)0x7fff001fee34 = t764;
    *(uint8_t*)0x7fff001fee33 = t765;
    *(uint8_t*)0x7fff001fee32 = t766;
    *(uint8_t*)0x7fff001fee31 = t767;
    *(uint64_t*)0x7fff001fee30 = v9969;

    // 0x142ac6a45: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v9996;

    // 0x142ac6a54: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t768;
    *(uint8_t*)0x7fff001fec1e = t769;
    *(uint8_t*)0x7fff001fec1d = t770;
    *(uint8_t*)0x7fff001fec1c = t771;
    *(uint8_t*)0x7fff001fec1b = t772;
    *(uint8_t*)0x7fff001fec1a = t773;
    *(uint8_t*)0x7fff001fec19 = t774;
    *(uint64_t*)0x7fff001fec18 = v10009;

    // 0x142ac6a71: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = t775;
    *(uint8_t*)0x7fff001fec0e = t776;
    *(uint8_t*)0x7fff001fec0d = t777;
    *(uint8_t*)0x7fff001fec0c = t778;
    *(uint8_t*)0x7fff001fec0b = t779;
    *(uint8_t*)0x7fff001fec0a = t780;
    *(uint8_t*)0x7fff001fec09 = t781;
    *(uint64_t*)0x7fff001fec08 = v10026;

    // 0x142ac6a86: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = t782;
    *(uint8_t*)0x7fff001febe6 = t783;
    *(uint8_t*)0x7fff001febe5 = t784;
    *(uint8_t*)0x7fff001febe4 = t785;
    *(uint8_t*)0x7fff001febe3 = t786;
    *(uint8_t*)0x7fff001febe2 = t787;
    *(uint8_t*)0x7fff001febe1 = t788;
    *(uint64_t*)0x7fff001febe0 = v10043;

    // 0x142ac6aa3: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v10022;

    // 0x142ac6aaa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc233765f04a047ab;

    // 0x142ac6ab0: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v10096;

    // 0x142ac6ac3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc233765f04a047ac;

    // 0x142ac6ac9: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v10126;

    // 0x142ac6ad4: mov qword ptr [rbp - 0x1b8], rdx
    *(uint64_t*)0x7fff001fec78 = v10139;

    // 0x142ac6aec: mov dword ptr [rbp - 0x168], eax
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x142ac6afa: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v10178;

    // 0x142ac6b06: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v10200;

    // 0x142ac6b10: mov dword ptr [rbp - 0x178], eax
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x142ac6b1d: mov dword ptr [rbp - 0x1c8], r15d
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x142ac6b37: mov dword ptr [rbp - 0x170], eax
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x142ac6b45: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10282;

    // 0x142ac6b62: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v10301;

    // 0x142ac6b9a: cmp rdx, rcx
    *(bytes<0>*)<sym> = v10335;

    // 0x142ac6bb6: mov qword ptr [rbp - 0x1d8], rdi
    *(uint64_t*)0x7fff001fec58 = v10379;

    // 0x142ac6c4f: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v10608;

    // 0x142ac6c6b: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0xf8;
    *(uint8_t*)0x7fff001fec4e = 0xa7;
    *(uint8_t*)0x7fff001fec4d = 0x21;
    *(uint8_t*)0x7fff001fec4c = 0x31;
    *(uint8_t*)0x7fff001fec4b = 0x7d;
    *(uint8_t*)0x7fff001fec4a = 0x25;
    *(uint8_t*)0x7fff001fec49 = 0xfe;
    *(uint64_t*)0x7fff001fec48 = v10510;

    // 0x142ac6ccb: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac6cd7: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0xeb;

    // 0x142ac6ce0: cmp r9b, bl
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ac6ceb: mov qword ptr [rbp - 0x1c0], r14
    *(uint64_t*)0x7fff001fec70 = v10266;

    // 0x142ac6d21: cmp word ptr [rbp - 0x168], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac6d30: cmp bx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac6d72: cmp word ptr [rbp - 0x178], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac6d81: mov qword ptr [rbp - 0x210], r12
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xee;
    *(uint64_t*)0x7fff001fec20 = v9959;

    // 0x142ac6d8b: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac6d9f: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac6db0: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac6e56: cmp si, r14w
    *(bytes<0>*)<sym> = 0xfed3;

    // 0x142ac6e5d: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v11356;

    // 0x142ac6e76: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v11466;

    // 0x142ac6e80: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v11487;

    // 0x142ac6e90: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0xfca4;

    // 0x142ac6e9a: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x35c;

    // 0x142ac6ea9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11566;

    // 0x142ac6eec: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x142ac6f0f: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x142ac6f43: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v11832;

    // 0x142ac6f63: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v11878;

    // 0x142ac6f7c: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v11913;

    // 0x142ac6f92: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11945;

    // 0x142ac6f9f: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v11965;

    // 0x142ac6fa8: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v11982;

    // 0x142ac6feb: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v12088;

    // 0x142ac6ffc: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac700f: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7060: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0xfed3;

    // 0x142ac7068: mov dword ptr [rbp - 0x190], edi
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x142ac7070: cmp dx, r8w
    *(bytes<0>*)<sym> = 0xffb0;

    // 0x142ac7078: mov dword ptr [rbp - 0x198], esi
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x142ac70ab: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v12376;

    // 0x142ac70c9: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v12429;

    // 0x142ac70fb: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v12511;

    // 0x142ac710b: mov dword ptr [rbp - 0x188], r8d
    *(uint32_t*)0x7fff001feca8 = 0x7a4;

    // 0x142ac7117: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12556;

    // 0x142ac7122: mov dword ptr [rbp - 0x1ec], ebx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x142ac712f: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v12592;

    // 0x142ac713d: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x7d25fefd;

    // 0x142ac7145: cmp dx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7157: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac715e: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x142ac7179: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v12705;

    // 0x142ac7194: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12742;

    // 0x142ac71a9: mov dword ptr [rbp - 0x200], r9d
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x142ac71b6: mov dword ptr [rbp - 0x1a0], edx
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x142ac71d0: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v12826;

    // 0x142ac71db: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12846;

    // 0x142ac71f1: mov dword ptr [rbp - 0x1f8], eax
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x142ac71fa: mov dword ptr [rbp - 0x204], eax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x142ac7217: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac723d: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v12996;

    // 0x142ac724b: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7265: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v13055;

    // 0x142ac7276: mov dword ptr [rbp - 0x1fc], esi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x142ac7281: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v13097;

    // 0x142ac728e: mov dword ptr [rbp - 0x1f4], eax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x142ac72a9: mov qword ptr [rbp - 0x230], r15
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v13151;

    // 0x142ac72b9: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac72d1: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac730d: cmp word ptr [rbp - 0x114], bx
    *(bytes<0>*)<sym> = 0xfca4;

    // 0x142ac7325: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x35c;

    // 0x142ac7334: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xff70;

    // 0x142ac7351: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x770;

    // 0x142ac736c: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v13447;

    // 0x142ac73a5: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x13;
    *(uint32_t*)0x7fff001fed1c = 0x13;

    // 0x142ac73b7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13536;

    // 0x142ac73d7: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v13584;

    // 0x142ac73e8: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac73f2: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x142ac7409: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v13645;

    // 0x142ac7419: cmp word ptr [rbp - 0x38], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7424: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v13682;

    // 0x142ac746f: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x142ac747a: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x142ac74a5: mov dword ptr [rbp - 0x118], ebx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x142ac74bd: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v13901;

    // 0x142ac74cf: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v13924;

    // 0x142ac74e2: cmp word ptr [rbp - 8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac74f3: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7513: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac751b: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac752d: mov dword ptr [rbp - 0x124], eax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x142ac7588: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac759a: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac75e7: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac75f5: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7682: cmp r15w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac769a: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac76f0: cmp r13w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac76f7: cmp r10w, word ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7704: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7712: cmp ax, word ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac77b8: cmp dx, r9w
    *(bytes<0>*)<sym> = 0xf86b;

    // 0x142ac77c2: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7801: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0xf8ec;

    // 0x142ac780e: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x714;

    // 0x142ac7821: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac782f: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac78c1: cmp word ptr [rbp - 0x158], r13w
    *(bytes<0>*)<sym> = 0xfaef;

    // 0x142ac78d9: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v15477;

    // 0x142ac78e3: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v15498;

    // 0x142ac78f0: cmp di, r14w
    *(bytes<0>*)<sym> = 0xffc7;

    // 0x142ac78f7: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x39;

    // 0x142ac790b: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v15572;

    // 0x142ac792a: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v15633;

    // 0x142ac7995: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = 0x400000;

    // 0x142ac79a3: mov dword ptr [rbp - 0xa8], r8d
    *(uint32_t*)0x7fff001fed88 = 0x12;

    // 0x142ac79b3: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x142ac79bc: mov dword ptr [rbp - 0x108], ebx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x142ac79fa: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7a1a: mov dword ptr [rbp - 0x100], r14d
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x142ac7a2c: cmp r12w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7a38: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v16049;

    // 0x142ac7a49: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v16074;

    // 0x142ac7aa2: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x142ac7aca: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v16257;

    // 0x142ac7ad3: cmp di, r9w
    *(bytes<0>*)<sym> = 0xfa31;

    // 0x142ac7ada: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v16290;

    // 0x142ac7ae3: cmp r13w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7aea: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x142ac7b09: mov dword ptr [rbp - 0x12c], edx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x142ac7b30: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x48;

    // 0x142ac7b5f: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x142ac7b79: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x2c8;

    // 0x142ac7b87: cmp dx, word ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7b8f: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v16121;

    // 0x142ac7b9d: mov dword ptr [rbp - 0xe0], r12d
    *(uint32_t*)0x7fff001fed50 = 0xf;

    // 0x142ac7bce: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v16616;

    // 0x142ac7be3: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x142ac7be8: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7bfb: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v16682;

    // 0x142ac7c0a: cmp word ptr [rbp - 0xc], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7c12: mov dword ptr [rbp - 0x158], esi
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x142ac7c1b: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v16726;

    // 0x142ac7c28: mov dword ptr [rbp - 0x70], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142ac7c2b: mov dword ptr [rbp - 0x130], r12d
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x142ac7c56: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x6;
    *(uint8_t*)0x7fff001feda4 = 0xc8;
    *(uint32_t*)0x7fff001feda4 = 0x6c8;

    // 0x142ac7c78: mov dword ptr [rbp - 0x138], edx
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x142ac7c84: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7c8f: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v16901;

    // 0x142ac7cbd: cmp word ptr [rbp - 0x68], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7cc8: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v16985;

    // 0x142ac7ce4: cmp r8w, word ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7cef: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142ac7cfe: mov dword ptr [rbp - 0x1a8], esi
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x142ac7d4d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v17156;

    // 0x142ac7d58: mov dword ptr [rbp - 0xd8], edx
    *(uint32_t*)0x7fff001fed58 = 0x2c8;

    // 0x142ac7d72: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v17211;

    // 0x142ac7d78: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x320;

    // 0x142ac7d90: cmp dx, r10w
    *(bytes<0>*)<sym> = 0xfce0;

    // 0x142ac7d9c: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7da5: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7db3: mov dword ptr [rbp - 0xf0], edx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x142ac7dda: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x142ac7de8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v17398;

    // 0x142ac7df6: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x3c;

    // 0x142ac7e09: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x142ac7e21: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v17469;

    // 0x142ac7e3f: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0xb2;

    // 0x142ac7e46: shr dword ptr [rbp - 0x30], 5
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x142ac7e51: mov dword ptr [rbp - 0x48], ebx
    *(uint32_t*)0x7fff001fede8 = 0x2c8;

    // 0x142ac7e54: shr dword ptr [rbp - 0x38], 5
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x142ac7e6a: shr dword ptr [rbp - 0xb8], 5
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x142ac7e71: shr dword ptr [rbp - 0x88], 5
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142ac7e8a: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7e93: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7e9b: mov dword ptr [rbp - 0x80], edi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x142ac7ec7: cmp dx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7edb: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0xfd38;

    // 0x142ac7ee4: cmp r14w, r10w
    *(bytes<0>*)<sym> = 0xfd38;

    // 0x142ac7ef1: cmp di, word ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x280;

    // 0x142ac7f01: cmp word ptr [rbp - 0x48], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7f11: cmp di, word ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7f1a: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7f36: cmp r15w, word ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac7f74: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x6c;
    *(uint8_t*)0x7fff001fedca = 0x99;
    *(uint8_t*)0x7fff001fedc9 = 0x5;
    *(uint64_t*)0x7fff001fedc8 = v18027;

    // 0x142ac7f94: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t789;
    *(uint8_t*)0x7fff001fedd6 = t790;
    *(uint8_t*)0x7fff001fedd5 = t791;
    *(uint8_t*)0x7fff001fedd4 = t792;
    *(uint8_t*)0x7fff001fedd3 = t793;
    *(uint8_t*)0x7fff001fedd2 = t794;
    *(uint8_t*)0x7fff001fedd1 = t795;
    *(uint64_t*)0x7fff001fedd0 = v18053;

    // 0x142ac7f9b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x28;
    *(uint8_t*)0x7fff001fedde = 0x91;
    *(uint8_t*)0x7fff001feddd = 0x98;
    *(uint8_t*)0x7fff001feddc = 0x79;
    *(uint8_t*)0x7fff001feddb = 0xd7;
    *(uint8_t*)0x7fff001fedda = 0x64;
    *(uint8_t*)0x7fff001fedd9 = 0xca;
    *(uint64_t*)0x7fff001fedd8 = v18072;

    // 0x142ac7fa3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t796;
    *(uint8_t*)0x7fff001fed76 = t797;
    *(uint8_t*)0x7fff001fed75 = t798;
    *(uint8_t*)0x7fff001fed74 = t799;
    *(uint8_t*)0x7fff001fed73 = t800;
    *(uint8_t*)0x7fff001fed72 = t801;
    *(uint8_t*)0x7fff001fed71 = t802;
    *(uint64_t*)0x7fff001fed70 = v18085;

    // 0x142ac7fae: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t803;
    *(uint8_t*)0x7fff001fed86 = t804;
    *(uint8_t*)0x7fff001fed85 = t805;
    *(uint8_t*)0x7fff001fed84 = t806;
    *(uint8_t*)0x7fff001fed83 = t807;
    *(uint8_t*)0x7fff001fed82 = t808;
    *(uint8_t*)0x7fff001fed81 = t809;
    *(uint64_t*)0x7fff001fed80 = v18098;

    // 0x142ac7fb9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t810;
    *(uint8_t*)0x7fff001fee1e = t811;
    *(uint8_t*)0x7fff001fee1d = t812;
    *(uint8_t*)0x7fff001fee1c = t813;
    *(uint8_t*)0x7fff001fee1b = t814;
    *(uint8_t*)0x7fff001fee1a = t815;
    *(uint8_t*)0x7fff001fee19 = t816;
    *(uint64_t*)0x7fff001fee18 = v18111;

    // 0x142ac7fc1: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t817;
    *(uint8_t*)0x7fff001fed8e = t818;
    *(uint8_t*)0x7fff001fed8d = t819;
    *(uint8_t*)0x7fff001fed8c = t820;
    *(uint8_t*)0x7fff001fed8b = t821;
    *(uint8_t*)0x7fff001fed8a = t822;
    *(uint8_t*)0x7fff001fed89 = t823;
    *(uint64_t*)0x7fff001fed88 = v18124;

    // 0x142ac7fcf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t824;
    *(uint8_t*)0x7fff001fedc6 = t825;
    *(uint8_t*)0x7fff001fedc5 = t826;
    *(uint8_t*)0x7fff001fedc4 = t827;
    *(uint8_t*)0x7fff001fedc3 = t828;
    *(uint8_t*)0x7fff001fedc2 = t829;
    *(uint8_t*)0x7fff001fedc1 = t830;
    *(uint64_t*)0x7fff001fedc0 = v18137;

    // 0x142ac7fe1: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v18152;

    // 0x142ac7fef: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t831;
    *(uint8_t*)0x7fff001fedbe = t832;
    *(uint8_t*)0x7fff001fedbd = t833;
    *(uint8_t*)0x7fff001fedbc = t834;
    *(uint8_t*)0x7fff001fedbb = t835;
    *(uint8_t*)0x7fff001fedba = t836;
    *(uint8_t*)0x7fff001fedb9 = t837;
    *(uint64_t*)0x7fff001fedb8 = v18165;

    // 0x142ac7ffa: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t838;
    *(uint8_t*)0x7fff001fee2e = t839;
    *(uint8_t*)0x7fff001fee2d = t840;
    *(uint8_t*)0x7fff001fee2c = t841;
    *(uint8_t*)0x7fff001fee2b = t842;
    *(uint8_t*)0x7fff001fee2a = t843;
    *(uint8_t*)0x7fff001fee29 = t844;
    *(uint64_t*)0x7fff001fee28 = v18178;

    // 0x142ac8005: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t845;
    *(uint8_t*)0x7fff001fedae = t846;
    *(uint8_t*)0x7fff001fedad = t847;
    *(uint8_t*)0x7fff001fedac = t848;
    *(uint8_t*)0x7fff001fedab = t849;
    *(uint8_t*)0x7fff001fedaa = t850;
    *(uint8_t*)0x7fff001feda9 = t851;
    *(uint64_t*)0x7fff001feda8 = v18191;

    // 0x142ac8013: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t852;
    *(uint8_t*)0x7fff001fede6 = t853;
    *(uint8_t*)0x7fff001fede5 = t854;
    *(uint8_t*)0x7fff001fede4 = t855;
    *(uint8_t*)0x7fff001fede3 = t856;
    *(uint8_t*)0x7fff001fede2 = t857;
    *(uint8_t*)0x7fff001fede1 = t858;
    *(uint64_t*)0x7fff001fede0 = v18204;

    // 0x142ac8029: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18221;

    // 0x142ac804e: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v18150;

    // 0x142ac8083: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t859;
    *(uint8_t*)0x7fff001fed2e = t860;
    *(uint8_t*)0x7fff001fed2d = t861;
    *(uint8_t*)0x7fff001fed2c = t862;
    *(uint8_t*)0x7fff001fed2b = t863;
    *(uint8_t*)0x7fff001fed2a = t864;
    *(uint8_t*)0x7fff001fed29 = t865;
    *(uint64_t*)0x7fff001fed28 = v18305;

    // 0x142ac809b: cmp rdi, rcx
    *(bytes<0>*)<sym> = v18344;

    // 0x142ac809e: adc r13d, 0
    *(bytes<0>*)<sym> = t866;

    // 0x142ac80a2: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x142ac80a6: adc r13d, -1
    *(bytes<0>*)<sym> = t867;

    // 0x142ac811e: cmp rdi, rcx
    *(bytes<0>*)<sym> = t868;

    // 0x142ac8153: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t869;
    *(uint8_t*)0x7fff001fed4e = t870;
    *(uint8_t*)0x7fff001fed4d = t871;
    *(uint8_t*)0x7fff001fed4c = t872;
    *(uint8_t*)0x7fff001fed4b = t873;
    *(uint8_t*)0x7fff001fed4a = t874;
    *(uint8_t*)0x7fff001fed49 = t875;
    *(uint64_t*)0x7fff001fed48 = v18516;

    // 0x142ac8164: cmp r9, rcx
    *(bytes<0>*)<sym> = t876;

    // 0x142ac816f: and ecx, ebx
    *(bytes<0>*)<sym> = t877;

    // 0x142ac8173: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = t878;
    *(uint8_t*)0x7fff001fedf6 = t879;
    *(uint8_t*)0x7fff001fedf5 = t880;
    *(uint8_t*)0x7fff001fedf4 = t881;
    *(uint32_t*)0x7fff001fedf4 = v18620;

    // 0x142ac81af: cmp r9, rcx
    *(bytes<0>*)<sym> = t882;

    // 0x142ac81bb: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t883;
    *(uint32_t*)0x7fff001fee24 = t884;

    // 0x142ac81c0: and ecx, edi
    *(bytes<0>*)<sym> = t885;

    // 0x142ac81c2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t886;
    *(uint8_t*)0x7fff001fee16 = t887;
    *(uint8_t*)0x7fff001fee15 = t888;
    *(uint8_t*)0x7fff001fee14 = t889;
    *(uint8_t*)0x7fff001fee13 = t890;
    *(uint8_t*)0x7fff001fee12 = t891;
    *(uint8_t*)0x7fff001fee11 = t892;
    *(uint64_t*)0x7fff001fee10 = v18719;

    // 0x142ac8223: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t893;
    *(uint8_t*)0x7fff001fedb6 = t894;
    *(uint8_t*)0x7fff001fedb5 = t895;
    *(uint8_t*)0x7fff001fedb4 = t896;
    *(uint8_t*)0x7fff001fedb3 = t897;
    *(uint8_t*)0x7fff001fedb2 = t898;
    *(uint8_t*)0x7fff001fedb1 = t899;
    *(uint64_t*)0x7fff001fedb0 = v18832;

    // 0x142ac824c: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t900;
    *(uint8_t*)0x7fff001fedee = t901;
    *(uint8_t*)0x7fff001feded = t902;
    *(uint8_t*)0x7fff001fedec = t903;
    *(uint8_t*)0x7fff001fedeb = t904;
    *(uint8_t*)0x7fff001fedea = t905;
    *(uint8_t*)0x7fff001fede9 = t906;
    *(uint64_t*)0x7fff001fede8 = v18856;

    // 0x142ac8256: cmp r11, rsi
    *(bytes<0>*)<sym> = t907;

    // 0x142ac825d: add r15d, r10d
    *(bytes<0>*)<sym> = t908;

    // 0x142ac8260: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t909;
    *(uint8_t*)0x7fff001fed9e = t910;
    *(uint8_t*)0x7fff001fed9d = t911;
    *(uint8_t*)0x7fff001fed9c = t912;
    *(uint8_t*)0x7fff001fed9b = t913;
    *(uint8_t*)0x7fff001fed9a = t914;
    *(uint8_t*)0x7fff001fed99 = t915;
    *(uint64_t*)0x7fff001fed98 = v18902;

    // 0x142ac8267: cmp rdx, rsi
    *(bytes<0>*)<sym> = t916;

    // 0x142ac826a: adc r15d, edi
    *(bytes<0>*)<sym> = t917;

    // 0x142ac826d: dec r15d
    *(bytes<0>*)<sym> = t918;

    // 0x142ac8281: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x7ebc7ef173870cf9;

    // 0x142ac8295: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x7ebc7ef173870cfa;

    // 0x142ac82a4: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v19013;

    // 0x142ac82b2: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x1;
    *(uint8_t*)0x7fff001febd3 = 0x40;
    *(uint8_t*)0x7fff001febd2 = 0x1a;
    *(uint8_t*)0x7fff001febd1 = 0x6;
    *(uint64_t*)0x7fff001febd0 = v18816;

    // 0x142ac82c9: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = t919;
    *(uint8_t*)0x7fff001fec7e = t920;
    *(uint8_t*)0x7fff001fec7d = t921;
    *(uint8_t*)0x7fff001fec7c = t922;
    *(uint8_t*)0x7fff001fec7b = t923;
    *(uint8_t*)0x7fff001fec7a = t924;
    *(uint8_t*)0x7fff001fec79 = t925;
    *(uint64_t*)0x7fff001fec78 = v18978;

    // 0x142ac82da: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t926;
    *(uint8_t*)0x7fff001fecfe = t927;
    *(uint8_t*)0x7fff001fecfd = t928;
    *(uint8_t*)0x7fff001fecfc = t929;
    *(uint8_t*)0x7fff001fecfb = t930;
    *(uint8_t*)0x7fff001fecfa = t931;
    *(uint8_t*)0x7fff001fecf9 = t932;
    *(uint64_t*)0x7fff001fecf8 = v19073;

    // 0x142ac82f6: cmp rdx, rcx
    *(bytes<0>*)<sym> = t933;

    // 0x142ac82f9: adc r9d, r10d
    *(bytes<0>*)<sym> = t934;

    // 0x142ac8303: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t935;
    *(uint8_t*)0x7fff001fee2e = t936;
    *(uint8_t*)0x7fff001fee2d = t937;
    *(uint8_t*)0x7fff001fee2c = t938;
    *(uint8_t*)0x7fff001fee2b = t939;
    *(uint8_t*)0x7fff001fee2a = t940;
    *(uint8_t*)0x7fff001fee29 = t941;
    *(uint64_t*)0x7fff001fee28 = v19141;

    // 0x142ac8311: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t942;
    *(uint8_t*)0x7fff001fecde = t943;
    *(uint8_t*)0x7fff001fecdd = t944;
    *(uint8_t*)0x7fff001fecdc = t945;
    *(uint8_t*)0x7fff001fecdb = t946;
    *(uint8_t*)0x7fff001fecda = t947;
    *(uint8_t*)0x7fff001fecd9 = t948;
    *(uint64_t*)0x7fff001fecd8 = v19169;

    // 0x142ac831c: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v19184;

    // 0x142ac833d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v19217;

    // 0x142ac8361: cmp cl, 0x1f
    *(bytes<0>*)<sym> = 0xed;

    // 0x142ac836a: cmp dl, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x142ac83b1: cmp word ptr [rbp - 0x168], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac83bf: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac83ff: cmp word ptr [rbp - 0x178], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac8410: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac8422: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac8430: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac848e: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac84bf: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac84cd: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac84ec: mov dword ptr [rbp - 0x110], esi
    *(uint32_t*)0x7fff001fed20 = 0x29f;

    // 0x142ac851c: cmp cx, ax
    *(bytes<0>*)<sym> = 0xf9;

    // 0x142ac852d: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0xfa8b;

    // 0x142ac853d: cmp r9d, 0x28c
    *(bytes<0>*)<sym> = 0xfffffd75;

    // 0x142ac8558: cmp si, ax
    *(bytes<0>*)<sym> = 0xfbfc;

    // 0x142ac857a: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x577;

    // 0x142ac859b: cmp r15w, r10w
    *(bytes<0>*)<sym> = 0xfd77;

    // 0x142ac860d: cmp cx, si
    *(bytes<0>*)<sym> = 0x1b;

    // 0x142ac861f: cmp cx, ax
    *(bytes<0>*)<sym> = 0x32;

    // 0x142ac8630: cmp si, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac863a: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac8685: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xffffff4a;

    // 0x142ac86b2: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xffffff40;

    // 0x142ac86bc: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x740;

    // 0x142ac870f: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x55;
    *(uint8_t*)0x7fff001fed42 = 0xb2;
    *(uint8_t*)0x7fff001fed41 = 0x2a;
    *(uint64_t*)0x7fff001fed40 = v20835;

    // 0x142ac8748: cmp dl, byte ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac8750: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac8845: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = t949;
    *(uint8_t*)0x7fff001fec76 = t950;
    *(uint8_t*)0x7fff001fec75 = t951;
    *(uint8_t*)0x7fff001fec74 = t952;
    *(uint8_t*)0x7fff001fec73 = t953;
    *(uint8_t*)0x7fff001fec72 = t954;
    *(uint8_t*)0x7fff001fec71 = t955;
    *(uint64_t*)0x7fff001fec70 = v21232;

    // 0x142ac888c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t956;
    *(uint8_t*)0x7fff001fed3e = t957;
    *(uint8_t*)0x7fff001fed3d = t958;
    *(uint8_t*)0x7fff001fed3c = t959;
    *(uint8_t*)0x7fff001fed3b = t960;
    *(uint8_t*)0x7fff001fed3a = t961;
    *(uint8_t*)0x7fff001fed39 = t962;
    *(uint64_t*)0x7fff001fed38 = v21312;

    // 0x142ac889b: and ecx, esi
    *(bytes<0>*)<sym> = t963;

    // 0x142ac88a0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t964;
    *(uint8_t*)0x7fff001fedfe = t965;
    *(uint8_t*)0x7fff001fedfd = t966;
    *(uint8_t*)0x7fff001fedfc = t967;
    *(uint8_t*)0x7fff001fedfb = t968;
    *(uint8_t*)0x7fff001fedfa = t969;
    *(uint8_t*)0x7fff001fedf9 = t970;
    *(uint64_t*)0x7fff001fedf8 = v21335;

    // 0x142ac88d4: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t971;
    *(uint8_t*)0x7fff001fec66 = t972;
    *(uint8_t*)0x7fff001fec65 = t973;
    *(uint8_t*)0x7fff001fec64 = t974;
    *(uint8_t*)0x7fff001fec63 = t975;
    *(uint8_t*)0x7fff001fec62 = t976;
    *(uint8_t*)0x7fff001fec61 = t977;
    *(uint64_t*)0x7fff001fec60 = v21404;

    // 0x142ac898e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t978;
    *(uint8_t*)0x7fff001fed56 = t979;
    *(uint8_t*)0x7fff001fed55 = t980;
    *(uint8_t*)0x7fff001fed54 = t981;
    *(uint8_t*)0x7fff001fed53 = t982;
    *(uint8_t*)0x7fff001fed52 = t983;
    *(uint8_t*)0x7fff001fed51 = t984;
    *(uint64_t*)0x7fff001fed50 = v21611;

    // 0x142ac89ac: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t985;
    *(uint8_t*)0x7fff001fed4e = t986;
    *(uint8_t*)0x7fff001fed4d = t987;
    *(uint8_t*)0x7fff001fed4c = t988;
    *(uint8_t*)0x7fff001fed4b = t989;
    *(uint8_t*)0x7fff001fed4a = t990;
    *(uint8_t*)0x7fff001fed49 = t991;
    *(uint64_t*)0x7fff001fed48 = v21649;

    // 0x142ac89d3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21688;

    // 0x142ac8a28: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t992;
    *(uint8_t*)0x7fff001fed5e = t993;
    *(uint8_t*)0x7fff001fed5d = t994;
    *(uint8_t*)0x7fff001fed5c = t995;
    *(uint8_t*)0x7fff001fed5b = t996;
    *(uint8_t*)0x7fff001fed5a = t997;
    *(uint8_t*)0x7fff001fed59 = t998;
    *(uint64_t*)0x7fff001fed58 = v21792;

    // 0x142ac8a62: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v21856;

    // 0x142ac8a73: mov qword ptr [rbp - 0x1c8], rbx
    *(uint8_t*)0x7fff001fec6f = t999;
    *(uint8_t*)0x7fff001fec6e = t1000;
    *(uint8_t*)0x7fff001fec6d = t1001;
    *(uint8_t*)0x7fff001fec6c = t1002;
    *(uint8_t*)0x7fff001fec6b = t1003;
    *(uint8_t*)0x7fff001fec6a = t1004;
    *(uint8_t*)0x7fff001fec69 = t1005;
    *(uint64_t*)0x7fff001fec68 = v21887;

    // 0x142ac8b08: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v22064;

    // 0x142ac8b52: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v22151;

    // 0x142ac8b8f: mov byte ptr [r15 + rcx], r9b
    *(uint8_t*)0x7fff001febd8 = 0xa0;

    // 0x142ac8bad: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7cc46d72aa6b474d;

    // 0x142ac8bb4: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v22263;

    // 0x142ac8bce: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v22282;

    // 0x142ac8c01: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0xf6;
    *(uint8_t*)0x7fff001fec5e = 0x77;
    *(uint8_t*)0x7fff001fec5d = 0xde;
    *(uint8_t*)0x7fff001fec5c = 0xc0;
    *(uint8_t*)0x7fff001fec5b = 0x4d;
    *(uint8_t*)0x7fff001fec5a = 0xc6;
    *(uint8_t*)0x7fff001fec59 = 0x39;
    *(uint64_t*)0x7fff001fec58 = v22351;

    // 0x142ac8c29: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v22409;

    // 0x142ac8d3d: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v22720;

    // 0x142ac8d7e: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t1006;
    *(uint8_t*)0x7fff001fedc6 = t1007;
    *(uint8_t*)0x7fff001fedc5 = t1008;
    *(uint8_t*)0x7fff001fedc4 = t1009;
    *(uint8_t*)0x7fff001fedc3 = t1010;
    *(uint8_t*)0x7fff001fedc2 = t1011;
    *(uint8_t*)0x7fff001fedc1 = t1012;
    *(uint64_t*)0x7fff001fedc0 = v22811;

    // 0x142ac8dc3: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t1013;
    *(uint8_t*)0x7fff001fee2e = t1014;
    *(uint8_t*)0x7fff001fee2d = t1015;
    *(uint8_t*)0x7fff001fee2c = t1016;
    *(uint8_t*)0x7fff001fee2b = t1017;
    *(uint8_t*)0x7fff001fee2a = t1018;
    *(uint8_t*)0x7fff001fee29 = t1019;
    *(uint64_t*)0x7fff001fee28 = v22927;

    // 0x142ac8e83: movzx ecx, al
    *(bytes<0>*)<sym> = t1020;
    *(bytes<0>*)<sym> = t1021;

    // 0x142ac8e8e: and eax, edx
    *(bytes<0>*)<sym> = t1022;

    // 0x142ac8e96: and esi, ecx
    *(bytes<0>*)<sym> = t1023;

    // 0x142ac8eb4: and edx, esi
    *(bytes<0>*)<sym> = t1024;

    // 0x142ac8eb6: and edx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t1025;

    // 0x142ac8eb9: and edx, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t1026;

    // 0x142ac8edb: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t1027;
    *(uint8_t*)0x7fff001fecee = t1028;
    *(uint8_t*)0x7fff001feced = t1029;
    *(uint8_t*)0x7fff001fecec = t1030;
    *(uint8_t*)0x7fff001feceb = t1031;
    *(uint8_t*)0x7fff001fecea = t1032;
    *(uint8_t*)0x7fff001fece9 = t1033;
    *(uint64_t*)0x7fff001fece8 = v23261;

    // 0x142ac8ef4: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22753;

    // 0x142ac8efb: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v23297;

    // 0x142ac8f0d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t1034;
    *(uint8_t*)0x7fff001fed86 = t1035;
    *(uint8_t*)0x7fff001fed85 = t1036;
    *(uint8_t*)0x7fff001fed84 = t1037;
    *(uint8_t*)0x7fff001fed83 = t1038;
    *(uint8_t*)0x7fff001fed82 = t1039;
    *(uint8_t*)0x7fff001fed81 = t1040;
    *(uint64_t*)0x7fff001fed80 = v23319;

    // 0x142ac8f3a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1041;
    *(uint8_t*)0x7fff001fed8e = t1042;
    *(uint8_t*)0x7fff001fed8d = t1043;
    *(uint8_t*)0x7fff001fed8c = t1044;
    *(uint8_t*)0x7fff001fed8b = t1045;
    *(uint8_t*)0x7fff001fed8a = t1046;
    *(uint8_t*)0x7fff001fed89 = t1047;
    *(uint64_t*)0x7fff001fed88 = v23361;

    // 0x142ac8f5a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t1048;
    *(uint8_t*)0x7fff001fedbe = t1049;
    *(uint8_t*)0x7fff001fedbd = t1050;
    *(uint8_t*)0x7fff001fedbc = t1051;
    *(uint8_t*)0x7fff001fedbb = t1052;
    *(uint8_t*)0x7fff001fedba = t1053;
    *(uint8_t*)0x7fff001fedb9 = t1054;
    *(uint64_t*)0x7fff001fedb8 = v23388;

    // 0x142ac8fa0: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xffffffffaa4dd560;

    // 0x142ac8fb3: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x140;

    // 0x142ac9009: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x142ac9012: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x100;

    // 0x142ac9115: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x0;
```

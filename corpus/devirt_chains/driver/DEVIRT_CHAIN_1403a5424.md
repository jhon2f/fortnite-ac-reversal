# Devirtualized pseudocode — chain driver_1403a5424

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a5424` |
| seed | `0xe2839cffe860af57` |
| insns_emulated | `5085` |
| expected_insns | `1148` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb6bc8a2f05e51e6a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2688 |
| raw mem_writes | 7051 |
| stmts after lifting | 5673 |
| constant-only writes before fold | 3431 |
| constant-only writes after fold  | 3431 |
| byte-stores coalesced | 292 |
| stmts killed by DCE | 2752 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.23 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xff0bdb6eaf426c04
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb6bc8a2f05e51e6c
```

## CSE common sub-expressions

```
    t1 = (v5307 + v5305)
    t2 = (v5309 & v5313)
    t3 = (v5315 + v5315)
    t4 = (v5330 + v5307)
    t5 = (v5332 - v5322)
    t6 = (v5311 & v5365)
    t7 = (v5340 & v5365)
    t8 = (v5381 >> 0x27)
    t9 = concat(0x0, ((v5399 == 1) ? 0x1 : 0x0))
   t10 = (v5342 & v5365)
   t11 = zext<?>(v5414)
   t12 = zext<?>(v5417)
   t13 = zext<?>(v5420)
   t14 = concat(0x0, (((~(v5437) & ~(v5441)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v5445)
   t16 = zext<?>(v5474)
   t17 = zext<?>(v5483)
   t18 = zext<?>(v5492)
   t19 = (v5493 << 0x27)
   t20 = (v5501 | v5407)
   t21 = (v5530 - v5515)
   t22 = (v5559 + v5538)
   t23 = (v5882 + v5546)
   t24 = (v7121 * v7123)
   t25 = (v7135 * v7131)
   t26 = (v7137 + v7125)
   t27 = (v7160 * v7131)
   t28 = (v7166 * v5515)
   t29 = (v7174 * v7172)
   t30 = (v7176 + v7162)
   t31 = (v7168 + v7180)
   t32 = (v7211 * v7123)
   t33 = (v7162 - v7207)
   t34 = (v7213 + v7217)
   t35 = zext<?>(v7239)
   t36 = zext<?>(v7242)
   t37 = zext<?>(v7250)
   t38 = zext<?>(v7261)
   t39 = zext<?>(v7266)
   t40 = zext<?>(v7274)
   t41 = zext<?>(v7283)
   t42 = zext<?>(v7286)
   t43 = zext<?>(v7295)
   t44 = (v7305 >> 0x1f)
   t45 = (v7314 >> 0x1e)
   t46 = zext<?>(v7323)
   t47 = concat(0x0, ((v7340 == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, (((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v7365)
   t50 = zext<?>(v7376)
   t51 = zext<?>(v7381)
   t52 = zext<?>(v7389)
   t53 = zext<?>(v7398)
   t54 = zext<?>(v7407)
   t55 = (v7399 << 0x1f)
   t56 = (v7296 | v7415)
   t57 = (v7429 >> 0x3e)
   t58 = (v7237 >> 0x3d)
   t59 = concat(0x60a567, ((v7447 == 1) ? 0x1 : 0x0))
   t60 = concat(extract<63:8>(v7366), ((v7460 == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, (((v7340 == 1) ? 0x1 : 0x0) & ((v7460 == 1) ? 0x1 : 0x0)))
   t62 = concat(0x0, ((((v7340 == 1) ? 0x1 : 0x0) & ((v7460 == 1) ? 0x1 : 0x0)) | ((v7447 == 1) ? 0x1 : 0x0)))
   t63 = zext<?>(v7478)
   t64 = zext<?>(v7487)
   t65 = concat(extract<63:8>(v7488), ((v7501 == 1) ? 0x1 : 0x0))
   t66 = concat(0x0, ((((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0) & ((v7501 == 1) ? 0x1 : 0x0)))
   t67 = concat(extract<63:8>(v7488), (((~(v7514) & ~(v7518)) == 1) ? 0x1 : 0x0))
   t68 = concat(extract<63:8>(v7382), 0x8f)
   t69 = concat(extract<63:8>(v7488), ((((~(v7514) & ~(v7518)) == 1) ? 0x1 : 0x0) | ((((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0) & ((v7501 == 1) ? 0x1 : 0x0))))
   t70 = concat(extract<63:8>(v7488), (((((~(v7514) & ~(v7518)) == 1) ? 0x1 : 0x0) | ((((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0) & ((v7501 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7438)))
   t71 = concat(0x0, (((((v7340 == 1) ? 0x1 : 0x0) & ((v7460 == 1) ? 0x1 : 0x0)) | ((v7447 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7431)))
   t72 = concat(extract<63:8>(v7488), ~((((((~(v7514) & ~(v7518)) == 1) ? 0x1 : 0x0) | ((((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0) & ((v7501 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7438))))
   t73 = concat(extract<63:8>(v7488), (~((((((~(v7514) & ~(v7518)) == 1) ? 0x1 : 0x0) | ((((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0) & ((v7501 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7438))) + (((((v7340 == 1) ? 0x1 : 0x0) & ((v7460 == 1) ? 0x1 : 0x0)) | ((v7447 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7431))))
   t74 = (v7422 & v7565)
   t75 = (v7567 - v7207)
   t76 = zext<?>(v7591)
   t77 = (v7592 << 0x3e)
   t78 = (v7594 + v7180)
   t79 = (v7601 + v7582)
   t80 = (v7617 * v3026)
   t81 = (v7207 + v7141)
   t82 = (v7636 - v7654)
   t83 = (v7644 + v7654)
   t84 = (v7624 + v7658)
   t85 = (v7696 + v7706)
   t86 = concat(extract<63:8>(v7382), 0x0)
   t87 = (v8010 - v8014)
   t88 = (v8024 + v8016)
   t89 = (v8006 * v8014)
   t90 = (v8050 - v8046)
   t91 = (v8091 + v8046)
   t92 = (v8014 + v8095)
   t93 = -(v8095)
   t94 = (v8119 + v8103)
   t95 = (v8950 * v8937)
   t96 = (v9045 + v8924)
   t97 = (v9696 ^ v9692)
   t98 = (v9698 * v9692)
   t99 = (v9709 >> 0x3c)
  t100 = (v9718 >> 0x20)
  t101 = (v9720 >> (zext<64>(extract<7:0>(v9711)) & 0x3f))
  t102 = (v9736 ^ v9734)
  t103 = (v9738 * v9734)
  t104 = (v9749 >> 0x3c)
  t105 = (v9758 >> 0x20)
  t106 = (v9760 >> (zext<64>(extract<7:0>(v9751)) & 0x3f))
  t107 = (v9727 ^ v9705)
  t108 = (v9774 * v9692)
  t109 = (v9767 ^ v9745)
  t110 = (v9785 * v9734)
  t111 = (v9792 ^ v9781)
  t112 = (v9803 ^ v9796)
  t113 = (v9814 ^ v9812)
  t114 = (v9816 * v9812)
  t115 = (v9827 >> 0x3c)
  t116 = (v9836 >> 0x20)
  t117 = (v9838 >> (zext<64>(extract<7:0>(v9829)) & 0x3f))
  t118 = (v9845 ^ v9823)
  t119 = (v9852 * v9812)
  t120 = (v9859 ^ v9781)
  t121 = (v9870 ^ v9863)
  t122 = (v9872 | v9805)
  t123 = concat(0x0, ((v9891 == 1) ? 0x1 : 0x0))
  t124 = (v9897 ^ v9895)
  t125 = (v9899 * v9895)
  t126 = (v9910 >> 0x3c)
  t127 = (v9919 >> 0x20)
  t128 = (v9921 >> (zext<64>(extract<7:0>(v9912)) & 0x3f))
  t129 = (v9928 ^ v9906)
  t130 = (v9935 * v9895)
  t131 = (v9942 ^ v9781)
  t132 = concat(0x0, ((v9961 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v10044)
  t134 = (v10052 * v9047)
  t135 = (v10082 - v10067)
  t136 = (v9694 ^ v10117)
  t137 = (v10119 * v10117)
  t138 = (v10130 >> 0x3c)
  t139 = (v10139 >> 0x20)
  t140 = (v10141 >> (zext<64>(extract<7:0>(v10132)) & 0x3f))
  t141 = (v10148 ^ v10126)
  t142 = (v10155 * v10117)
  t143 = (v10202 ^ v9781)
  t144 = (v10360 + v10206)
  t145 = (v10362 * v10054)
  t146 = (v10385 - v10370)
  t147 = (v10609 - v10601)
  t148 = (v10619 + v10611)
  t149 = (v10633 - v10601)
  t150 = (v10655 ^ v10651)
  t151 = (v10657 * v10651)
  t152 = (v10668 >> 0x3c)
  t153 = (v10677 >> 0x20)
  t154 = (v10679 >> (zext<64>(extract<7:0>(v10670)) & 0x3f))
  t155 = (v10686 ^ v10664)
  t156 = (v10702 ^ v10700)
  t157 = (v10704 * v10700)
  t158 = (v10715 >> 0x3c)
  t159 = (v10724 >> 0x20)
  t160 = (v10726 >> (zext<64>(extract<7:0>(v10717)) & 0x3f))
  t161 = (v10693 * v10651)
  t162 = (v10733 ^ v10711)
  t163 = (v10744 * v10700)
  t164 = (v10751 ^ v10740)
  t165 = (v10764 ^ v10762)
  t166 = (v10766 * v10762)
  t167 = (v10777 >> 0x3c)
  t168 = (v10786 >> 0x20)
  t169 = (v10788 >> (zext<64>(extract<7:0>(v10779)) & 0x3f))
  t170 = (v10802 ^ v10755)
  t171 = (v10795 ^ v10773)
  t172 = (v10811 * v10762)
  t173 = (v10818 ^ v10740)
  t174 = (v10829 ^ v10822)
  t175 = (v10831 | v10804)
  t176 = (v10847 ^ v10845)
  t177 = (v10849 * v10845)
  t178 = (v10860 >> 0x3c)
  t179 = (v10869 >> 0x20)
  t180 = (v10871 >> (zext<64>(extract<7:0>(v10862)) & 0x3f))
  t181 = (v10878 ^ v10856)
  t182 = (v10885 * v10845)
  t183 = (v10892 ^ v10740)
  t184 = (v10903 ^ v10896)
  t185 = (v10905 | v10838)
  t186 = concat(0x0, ((v10954 == 1) ? 0x1 : 0x0))
  t187 = (v10962 ^ v10960)
  t188 = (v10964 * v10960)
  t189 = (v10975 >> 0x3c)
  t190 = (v10984 >> 0x20)
  t191 = (v10986 >> (zext<64>(extract<7:0>(v10977)) & 0x3f))
  t192 = (v10993 ^ v10971)
  t193 = (v11009 * v10960)
  t194 = (v11016 ^ v10740)
  t195 = (v11027 - v10601)
  t196 = (v11053 + v11045)
  t197 = (v10601 + v9097)
  t198 = (v11087 + v11079)
  t199 = (v11144 * v11146)
  t200 = (v11148 + v11152)
  t201 = (v11152 + v11146)
  t202 = (v11136 * v10045)
  t203 = (v11154 - v11180)
  t204 = (v11162 - v11180)
  t205 = (v11180 + v11172)
  t206 = (v10653 - v11301)
  t207 = (v11316 + v11308)
  t208 = concat(extract<63:8>(v11289), 0x1)
  t209 = (v11492 - v11494)
  t210 = (v11172 + v11494)
  t211 = (v11623 * v11625)
  t212 = (v11633 + v11627)
  t213 = (v11695 * v9007)
  t214 = (v11777 - v11770)
  t215 = (v11779 + v11787)
  t216 = (v11797 * v11693)
  t217 = (v11770 + v11799)
  t218 = -(v11803)
  t219 = (v11813 + v11787)
  t220 = (v11789 - v11799)
  t221 = (v11857 + v11849)
  t222 = (v10206 + v11913)
  t223 = -(v11915)
  t224 = (v11933 + v11925)
  t225 = (v11949 - v11915)
  t226 = (v11972 + v11964)
  t227 = (v11990 + v11982)
  t228 = (v12054 + v11020)
  t229 = (v12092 + v12084)
  t230 = (v12176 * v11693)
  t231 = (v12182 * v11693)
  t232 = (v12188 + v12184)
  t233 = (v12210 + v12202)
  t234 = (v12178 + v12032)
  t235 = (v12248 + v12240)
  t236 = (v12250 + v11101)
  t237 = concat(extract<63:8>(v12767), 0x0)
  t238 = (v14585 * v14570)
  t239 = (v14593 ^ v14591)
  t240 = (v14597 * v14591)
  t241 = (v14608 >> 0x3c)
  t242 = (v14617 >> 0x20)
  t243 = (v14619 >> (zext<64>(extract<7:0>(v14610)) & 0x3f))
  t244 = (v14635 ^ v14633)
  t245 = (v14639 * v14633)
  t246 = (v14650 >> 0x3c)
  t247 = (v14659 >> 0x20)
  t248 = (v14661 >> (zext<64>(extract<7:0>(v14652)) & 0x3f))
  t249 = (v14626 ^ v14604)
  t250 = (v14675 * v14591)
  t251 = (v14668 ^ v14646)
  t252 = (v14686 * v14633)
  t253 = (v14693 ^ v14682)
  t254 = (v14704 ^ v14697)
  t255 = (v14715 ^ v14713)
  t256 = (v14717 * v14713)
  t257 = (v14728 >> 0x3c)
  t258 = (v14737 >> 0x20)
  t259 = (v14739 >> (zext<64>(extract<7:0>(v14730)) & 0x3f))
  t260 = (v14746 ^ v14724)
  t261 = (v14753 * v14713)
  t262 = (v14760 ^ v14682)
  t263 = (v14771 ^ v14764)
  t264 = (v14773 | v14706)
  t265 = concat(extract<63:8>(v14706), ((v14823 == 1) ? 0x1 : 0x0))
  t266 = (v14829 ^ v14827)
  t267 = (v14842 * v14827)
  t268 = (v14853 >> 0x3c)
  t269 = (v14862 >> 0x20)
  t270 = (v14864 >> (zext<64>(extract<7:0>(v14855)) & 0x3f))
  t271 = concat(extract<63:8>(v14706), 0x0)
  t272 = (v14871 ^ v14849)
  t273 = (v14885 * v14827)
  t274 = (v14892 ^ v14682)
  t275 = concat(0x0, ((v14911 == 1) ? 0x1 : 0x0))
  t276 = (v14939 ^ v14937)
  t277 = (v14941 * v14937)
  t278 = (v14952 >> 0x3c)
  t279 = (v14961 >> 0x20)
  t280 = (v14963 >> (zext<64>(extract<7:0>(v14954)) & 0x3f))
  t281 = (v14970 ^ v14948)
  t282 = (v14977 * v14937)
  t283 = (v14984 ^ v14682)
  t284 = (v15006 - v14568)
  t285 = (v15048 + v15029)
  t286 = (v15062 ^ v15060)
  t287 = (v15064 * v15060)
  t288 = (v15075 >> 0x3c)
  t289 = (v15084 >> 0x20)
  t290 = (v15086 >> (zext<64>(extract<7:0>(v15077)) & 0x3f))
  t291 = (v15102 ^ v15100)
  t292 = (v15104 * v15100)
  t293 = (v15115 >> 0x3c)
  t294 = (v15124 >> 0x20)
  t295 = (v15126 >> (zext<64>(extract<7:0>(v15117)) & 0x3f))
  t296 = (v15093 ^ v15071)
  t297 = (v15140 * v15060)
  t298 = (v15133 ^ v15111)
  t299 = (v15151 * v15100)
  t300 = (v15158 ^ v15147)
  t301 = (v15169 ^ v15162)
  t302 = (v15180 ^ v15178)
  t303 = (v15182 * v15178)
  t304 = (v15193 >> 0x3c)
  t305 = (v15202 >> 0x20)
  t306 = (v15204 >> (zext<64>(extract<7:0>(v15195)) & 0x3f))
  t307 = (v15211 ^ v15189)
  t308 = (v15218 * v15178)
  t309 = (v15225 ^ v15147)
  t310 = (v15236 ^ v15229)
  t311 = (v15247 ^ v15245)
  t312 = (v15249 * v15245)
  t313 = (v15260 >> 0x3c)
  t314 = (v15269 >> 0x20)
  t315 = (v15271 >> (zext<64>(extract<7:0>(v15262)) & 0x3f))
  t316 = (v15238 | v15171)
  t317 = (v15278 ^ v15256)
  t318 = (v15292 * v15245)
  t319 = (v15299 ^ v15147)
  t320 = (v15310 ^ v15303)
  t321 = (v15312 | v15285)
  t322 = concat(0x0, ((v15378 == 1) ? 0x1 : 0x0))
  t323 = (v15529 ^ v15527)
  t324 = (v15531 * v15527)
  t325 = (v15542 >> 0x3c)
  t326 = (v15551 >> 0x20)
  t327 = (v15553 >> (zext<64>(extract<7:0>(v15544)) & 0x3f))
  t328 = (v15560 ^ v15538)
  t329 = (v15567 * v15527)
  t330 = (v15574 ^ v15147)
  t331 = (v15578 - v14568)
  t332 = (v15628 + v15620)
  t333 = (v15430 * v15820)
  t334 = (v15826 * v15820)
  t335 = (v15947 & v15058)
  t336 = (v15949 + v15949)
  t337 = (v15964 + v15058)
  t338 = (v15966 - v15956)
  t339 = (v15986 & v15984)
  t340 = (v15974 & v15984)
  t341 = (v16002 >> 0x24)
  t342 = (v16011 >> 0x23)
  t343 = zext<?>(v16020)
  t344 = zext<?>(v16036)
  t345 = (v15976 & v15984)
  t346 = zext<?>(v16060)
  t347 = zext<?>(v16069)
  t348 = (v16070 << 0x24)
  t349 = (v16078 | v16045)
  t350 = (v16092 - v16085)
  t351 = (v16108 - v16085)
  t352 = (v16131 + v16123)
  t353 = (v15058 - v16085)
  t354 = (v16487 & v16499)
  t355 = (v16476 >> 0x24)
  t356 = zext<?>(v16531)
  t357 = zext<?>(v16547)
  t358 = zext<?>(v16571)
  t359 = (v16572 << 0x24)
  t360 = -(v16604)
  t361 = (v16618 - v16604)
  t362 = (v17165 - v17167)
  t363 = (v17167 + v17177)
  t364 = (v17189 - v17181)
  t365 = (v17163 - v17002)
  t366 = (v17169 - v17689)
  t367 = (v17685 - v17203)
  t368 = (v17760 * v17762)
  t369 = (v17888 - v17886)
  t370 = (v17886 + v17898)
  t371 = (v17908 - v17900)
  t372 = (v17932 + v17930)
  t373 = (v17950 + v17942)
  t374 = (v18330 * v18328)
  t375 = (v18336 >> 0x20)
  t376 = (v18345 >> 0x3c)
  t377 = (v18338 >> (zext<64>(extract<7:0>(v18347)) & 0x3f))
  t378 = (v18354 ^ v18332)
  t379 = (v18363 * v18328)
  t380 = (v18370 ^ v18324)
  t381 = (v18395 * v18374)
  t382 = -(v18397)
  t383 = (v18413 * v18374)
  t384 = (v18419 ^ v18324)
  t385 = (v18421 ^ v18415)
  t386 = (v18435 * v18374)
  t387 = (v18441 - v18437)
  t388 = extract<63:56>(v2048)
  t389 = extract<55:48>(v2048)
  t390 = extract<47:40>(v2048)
  t391 = extract<39:32>(v2048)
  t392 = extract<31:24>(v2048)
  t393 = extract<23:16>(v2048)
  t394 = extract<15:8>(v2048)
  t395 = extract<63:56>(v2050)
  t396 = extract<55:48>(v2050)
  t397 = extract<47:40>(v2050)
  t398 = extract<39:32>(v2050)
  t399 = extract<31:24>(v2050)
  t400 = extract<23:16>(v2050)
  t401 = extract<15:8>(v2050)
  t402 = extract<63:56>(v2054)
  t403 = extract<55:48>(v2054)
  t404 = extract<47:40>(v2054)
  t405 = extract<39:32>(v2054)
  t406 = extract<31:24>(v2054)
  t407 = extract<23:16>(v2054)
  t408 = extract<15:8>(v2054)
  t409 = extract<63:56>(v2058)
  t410 = extract<55:48>(v2058)
  t411 = extract<47:40>(v2058)
  t412 = extract<39:32>(v2058)
  t413 = extract<31:24>(v2058)
  t414 = extract<23:16>(v2058)
  t415 = extract<15:8>(v2058)
  t416 = extract<63:56>(v2056)
  t417 = extract<55:48>(v2056)
  t418 = extract<47:40>(v2056)
  t419 = extract<39:32>(v2056)
  t420 = extract<31:24>(v2056)
  t421 = extract<23:16>(v2056)
  t422 = extract<15:8>(v2056)
  t423 = extract<63:56>(v2051)
  t424 = extract<55:48>(v2051)
  t425 = extract<47:40>(v2051)
  t426 = extract<39:32>(v2051)
  t427 = extract<31:24>(v2051)
  t428 = extract<23:16>(v2051)
  t429 = extract<15:8>(v2051)
  t430 = extract<63:56>(v2053)
  t431 = extract<55:48>(v2053)
  t432 = extract<47:40>(v2053)
  t433 = extract<39:32>(v2053)
  t434 = extract<31:24>(v2053)
  t435 = extract<23:16>(v2053)
  t436 = extract<15:8>(v2053)
  t437 = extract<63:56>(v2055)
  t438 = extract<55:48>(v2055)
  t439 = extract<47:40>(v2055)
  t440 = extract<39:32>(v2055)
  t441 = extract<31:24>(v2055)
  t442 = extract<23:16>(v2055)
  t443 = extract<15:8>(v2055)
  t444 = extract<63:56>(v2057)
  t445 = extract<55:48>(v2057)
  t446 = extract<47:40>(v2057)
  t447 = extract<39:32>(v2057)
  t448 = extract<31:24>(v2057)
  t449 = extract<23:16>(v2057)
  t450 = extract<15:8>(v2057)
  t451 = extract<63:56>(v2403)
  t452 = extract<55:48>(v2403)
  t453 = extract<47:40>(v2403)
  t454 = extract<39:32>(v2403)
  t455 = extract<31:24>(v2403)
  t456 = extract<23:16>(v2403)
  t457 = extract<15:8>(v2403)
  t458 = extract<63:56>(v2059)
  t459 = extract<55:48>(v2059)
  t460 = extract<47:40>(v2059)
  t461 = extract<39:32>(v2059)
  t462 = extract<31:24>(v2059)
  t463 = extract<23:16>(v2059)
  t464 = extract<15:8>(v2059)
  t465 = extract<63:56>(v2049)
  t466 = extract<55:48>(v2049)
  t467 = extract<47:40>(v2049)
  t468 = extract<39:32>(v2049)
  t469 = extract<31:24>(v2049)
  t470 = extract<23:16>(v2049)
  t471 = extract<15:8>(v2049)
  t472 = extract<63:56>(v3026)
  t473 = extract<55:48>(v3026)
  t474 = extract<47:40>(v3026)
  t475 = extract<39:32>(v3026)
  t476 = extract<31:24>(v3026)
  t477 = extract<23:16>(v3026)
  t478 = extract<15:8>(v3026)
  t479 = extract<63:56>(v3062)
  t480 = extract<55:48>(v3062)
  t481 = extract<47:40>(v3062)
  t482 = extract<39:32>(v3062)
  t483 = extract<31:24>(v3062)
  t484 = extract<23:16>(v3062)
  t485 = extract<15:8>(v3062)
  t486 = extract<63:56>(v3101)
  t487 = extract<55:48>(v3101)
  t488 = extract<47:40>(v3101)
  t489 = extract<39:32>(v3101)
  t490 = extract<31:24>(v3101)
  t491 = extract<23:16>(v3101)
  t492 = extract<15:8>(v3101)
  t493 = extract<63:56>(v3114)
  t494 = extract<55:48>(v3114)
  t495 = extract<47:40>(v3114)
  t496 = extract<39:32>(v3114)
  t497 = extract<31:24>(v3114)
  t498 = extract<23:16>(v3114)
  t499 = extract<15:8>(v3114)
  t500 = extract<63:56>(v3127)
  t501 = extract<55:48>(v3127)
  t502 = extract<47:40>(v3127)
  t503 = extract<39:32>(v3127)
  t504 = extract<31:24>(v3127)
  t505 = extract<23:16>(v3127)
  t506 = extract<15:8>(v3127)
  t507 = (v5367 - v5305)
  t508 = extract<31:0>((v5405 + v5383))
  t509 = extract<31:0>((0x1d1214 + (v5415 * 0x2)))
  t510 = (v5417 & 0xee5c50)
  t511 = (v5407 - v5374)
  t512 = (extract<31:0>(v5443) | v5420)
  t513 = (v5374 - v5313)
  t514 = ((extract<31:0>(v5405) + extract<31:0>(v5383)) + zext<?>(v5455))
  t515 = (v5474 - v5445)
  t516 = (v5483 + 0x85b732)
  t517 = extract<63:56>(v5515)
  t518 = extract<55:48>(v5515)
  t519 = extract<47:40>(v5515)
  t520 = extract<39:32>(v5515)
  t521 = extract<31:24>(v5515)
  t522 = extract<23:16>(v5515)
  t523 = extract<15:8>(v5515)
  t524 = extract<63:56>(v5886)
  t525 = extract<55:48>(v5886)
  t526 = extract<47:40>(v5886)
  t527 = extract<39:32>(v5886)
  t528 = extract<31:24>(v5886)
  t529 = extract<23:16>(v5886)
  t530 = extract<15:8>(v5886)
  t531 = extract<63:56>(v7141)
  t532 = extract<55:48>(v7141)
  t533 = extract<47:40>(v7141)
  t534 = extract<39:32>(v7141)
  t535 = extract<31:24>(v7141)
  t536 = extract<23:16>(v7141)
  t537 = extract<15:8>(v7141)
  t538 = extract<63:56>(v7180)
  t539 = extract<55:48>(v7180)
  t540 = extract<47:40>(v7180)
  t541 = extract<39:32>(v7180)
  t542 = extract<31:24>(v7180)
  t543 = extract<23:16>(v7180)
  t544 = extract<15:8>(v7180)
  t545 = extract<31:0>(v7237)
  t546 = (v7239 & 0x2254ff7c)
  t547 = (v7242 + v7242)
  t548 = extract<31:0>((v7237 + v7259))
  t549 = (v7261 & 0x7fffffff)
  t550 = -(v7250)
  t551 = extract<31:0>((v7237 + v7275))
  t552 = (v7283 + 0x6254ff7c)
  t553 = (v7286 & 0x7fffffff)
  t554 = (extract<31:0>(v7316) & 0x414acf39)
  t555 = (v7266 - 0x6254ff7c)
  t556 = (v7295 - v7266)
  t557 = (extract<31:0>(v7307) + extract<31:0>(v7346))
  t558 = extract<31:0>((v7366 + v7374))
  t559 = (v7376 & 0x7fffffff)
  t560 = (v7376 - v7323)
  t561 = (v7389 - extract<31:0>(v7363))
  t562 = (0x7fffffff & v7398)
  t563 = (v7381 - 0x60a5679c)
  t564 = (v7365 & 0x7fffffff)
  t565 = (v7323 + extract<31:0>(v7363))
  t566 = -(v7478)
  t567 = (v7487 & 0x7fffffff)
  t568 = (v7407 - v7381)
  t569 = (~((((((~(v7514) & ~(v7518)) == 1) ? 0x1 : 0x0) | ((((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0) & ((v7501 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7438))) + (((((v7340 == 1) ? 0x1 : 0x0) & ((v7460 == 1) ? 0x1 : 0x0)) | ((v7447 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7431)))
  t570 = zext<?>(v7590)
  t571 = extract<63:56>(v7710)
  t572 = extract<55:48>(v7710)
  t573 = extract<47:40>(v7710)
  t574 = extract<39:32>(v7710)
  t575 = extract<31:24>(v7710)
  t576 = extract<23:16>(v7710)
  t577 = extract<15:8>(v7710)
  t578 = extract<63:56>(v8123)
  t579 = extract<55:48>(v8123)
  t580 = extract<47:40>(v8123)
  t581 = extract<39:32>(v8123)
  t582 = extract<31:24>(v8123)
  t583 = extract<23:16>(v8123)
  t584 = extract<15:8>(v8123)
  t585 = extract<63:56>(v8174)
  t586 = extract<55:48>(v8174)
  t587 = extract<47:40>(v8174)
  t588 = extract<39:32>(v8174)
  t589 = extract<31:24>(v8174)
  t590 = extract<23:16>(v8174)
  t591 = extract<15:8>(v8174)
  t592 = extract<63:56>(v8207)
  t593 = extract<55:48>(v8207)
  t594 = extract<47:40>(v8207)
  t595 = extract<39:32>(v8207)
  t596 = extract<31:24>(v8207)
  t597 = extract<23:16>(v8207)
  t598 = extract<15:8>(v8207)
  t599 = extract<63:56>(v8502)
  t600 = extract<55:48>(v8502)
  t601 = extract<47:40>(v8502)
  t602 = extract<39:32>(v8502)
  t603 = extract<31:24>(v8502)
  t604 = extract<23:16>(v8502)
  t605 = extract<15:8>(v8502)
  t606 = extract<63:56>(v8937)
  t607 = extract<55:48>(v8937)
  t608 = extract<47:40>(v8937)
  t609 = extract<39:32>(v8937)
  t610 = extract<31:24>(v8937)
  t611 = extract<23:16>(v8937)
  t612 = extract<15:8>(v8937)
  t613 = extract<63:56>(v8956)
  t614 = extract<55:48>(v8956)
  t615 = extract<47:40>(v8956)
  t616 = extract<39:32>(v8956)
  t617 = extract<31:24>(v8956)
  t618 = extract<23:16>(v8956)
  t619 = extract<15:8>(v8956)
  t620 = extract<63:56>(v9007)
  t621 = extract<55:48>(v9007)
  t622 = extract<47:40>(v9007)
  t623 = extract<39:32>(v9007)
  t624 = extract<31:24>(v9007)
  t625 = extract<23:16>(v9007)
  t626 = extract<15:8>(v9007)
  t627 = extract<63:56>(v9026)
  t628 = extract<55:48>(v9026)
  t629 = extract<47:40>(v9026)
  t630 = extract<39:32>(v9026)
  t631 = extract<31:24>(v9026)
  t632 = extract<23:16>(v9026)
  t633 = extract<15:8>(v9026)
  t634 = extract<63:56>(v9047)
  t635 = extract<55:48>(v9047)
  t636 = extract<47:40>(v9047)
  t637 = extract<39:32>(v9047)
  t638 = extract<31:24>(v9047)
  t639 = extract<23:16>(v9047)
  t640 = extract<15:8>(v9047)
  t641 = extract<63:56>(v9110)
  t642 = extract<55:48>(v9110)
  t643 = extract<47:40>(v9110)
  t644 = extract<39:32>(v9110)
  t645 = extract<31:24>(v9110)
  t646 = extract<23:16>(v9110)
  t647 = extract<15:8>(v9110)
  t648 = extract<63:56>(v9123)
  t649 = extract<55:48>(v9123)
  t650 = extract<47:40>(v9123)
  t651 = extract<39:32>(v9123)
  t652 = extract<31:24>(v9123)
  t653 = extract<23:16>(v9123)
  t654 = extract<15:8>(v9123)
  t655 = extract<63:56>(v9149)
  t656 = extract<55:48>(v9149)
  t657 = extract<47:40>(v9149)
  t658 = extract<39:32>(v9149)
  t659 = extract<31:24>(v9149)
  t660 = extract<23:16>(v9149)
  t661 = extract<15:8>(v9149)
  t662 = extract<63:56>(v9162)
  t663 = extract<55:48>(v9162)
  t664 = extract<47:40>(v9162)
  t665 = extract<39:32>(v9162)
  t666 = extract<31:24>(v9162)
  t667 = extract<23:16>(v9162)
  t668 = extract<15:8>(v9162)
  t669 = extract<63:56>(v9175)
  t670 = extract<55:48>(v9175)
  t671 = extract<47:40>(v9175)
  t672 = extract<39:32>(v9175)
  t673 = extract<31:24>(v9175)
  t674 = extract<23:16>(v9175)
  t675 = extract<15:8>(v9175)
  t676 = (v9946 - v9953)
  t677 = (extract<31:0>(v10042) & extract<31:0>(v9893))
  t678 = extract<63:56>(v10045)
  t679 = extract<55:48>(v10045)
  t680 = extract<47:40>(v10045)
  t681 = extract<39:32>(v10045)
  t682 = extract<31:24>(v10044)
  t683 = extract<23:16>(v10044)
  t684 = extract<15:8>(v10044)
  t685 = extract<63:56>(v10067)
  t686 = extract<55:48>(v10067)
  t687 = extract<47:40>(v10067)
  t688 = extract<39:32>(v10067)
  t689 = extract<31:24>(v10067)
  t690 = extract<23:16>(v10067)
  t691 = extract<15:8>(v10067)
  t692 = extract<63:56>(v10094)
  t693 = extract<55:48>(v10094)
  t694 = extract<47:40>(v10094)
  t695 = extract<39:32>(v10094)
  t696 = extract<31:24>(v10094)
  t697 = extract<23:16>(v10094)
  t698 = extract<15:8>(v10094)
  t699 = extract<63:56>(v11101)
  t700 = extract<55:48>(v11101)
  t701 = extract<47:40>(v11101)
  t702 = extract<39:32>(v11101)
  t703 = extract<31:24>(v11101)
  t704 = extract<23:16>(v11101)
  t705 = extract<15:8>(v11101)
  t706 = extract<63:56>(v11407)
  t707 = extract<55:48>(v11407)
  t708 = extract<47:40>(v11407)
  t709 = extract<39:32>(v11407)
  t710 = extract<31:24>(v11407)
  t711 = extract<23:16>(v11407)
  t712 = extract<15:8>(v11407)
  t713 = extract<63:56>(v11289)
  t714 = extract<55:48>(v11289)
  t715 = extract<47:40>(v11289)
  t716 = extract<39:32>(v11289)
  t717 = extract<31:24>(v11289)
  t718 = extract<23:16>(v11289)
  t719 = extract<15:8>(v11289)
  t720 = extract<63:56>(v11540)
  t721 = extract<55:48>(v11540)
  t722 = extract<47:40>(v11540)
  t723 = extract<39:32>(v11540)
  t724 = extract<31:24>(v11540)
  t725 = extract<23:16>(v11540)
  t726 = extract<15:8>(v11540)
  t727 = extract<63:56>(v11575)
  t728 = extract<55:48>(v11575)
  t729 = extract<47:40>(v11575)
  t730 = extract<39:32>(v11575)
  t731 = extract<31:24>(v11575)
  t732 = extract<23:16>(v11575)
  t733 = extract<15:8>(v11575)
  t734 = extract<63:56>(v11637)
  t735 = extract<55:48>(v11637)
  t736 = extract<47:40>(v11637)
  t737 = extract<39:32>(v11637)
  t738 = extract<31:24>(v11637)
  t739 = extract<23:16>(v11637)
  t740 = extract<15:8>(v11637)
  t741 = extract<63:56>(v11672)
  t742 = extract<55:48>(v11672)
  t743 = extract<47:40>(v11672)
  t744 = extract<39:32>(v11672)
  t745 = extract<31:24>(v11672)
  t746 = extract<23:16>(v11672)
  t747 = extract<15:8>(v11672)
  t748 = extract<63:56>(v11716)
  t749 = extract<55:48>(v11716)
  t750 = extract<47:40>(v11716)
  t751 = extract<39:32>(v11716)
  t752 = extract<31:24>(v11716)
  t753 = extract<23:16>(v11716)
  t754 = extract<15:8>(v11716)
  t755 = extract<63:56>(v11749)
  t756 = extract<55:48>(v11749)
  t757 = extract<47:40>(v11749)
  t758 = extract<39:32>(v11749)
  t759 = extract<31:24>(v11749)
  t760 = extract<23:16>(v11749)
  t761 = extract<15:8>(v11749)
  t762 = extract<63:56>(v11871)
  t763 = extract<55:48>(v11871)
  t764 = extract<47:40>(v11871)
  t765 = extract<39:32>(v11871)
  t766 = extract<31:24>(v11871)
  t767 = extract<23:16>(v11871)
  t768 = extract<15:8>(v11871)
  t769 = extract<63:56>(v12004)
  t770 = extract<55:48>(v12004)
  t771 = extract<47:40>(v12004)
  t772 = extract<39:32>(v12004)
  t773 = extract<31:24>(v12004)
  t774 = extract<23:16>(v12004)
  t775 = extract<15:8>(v12004)
  t776 = extract<63:56>(v12294)
  t777 = extract<55:48>(v12294)
  t778 = extract<47:40>(v12294)
  t779 = extract<39:32>(v12294)
  t780 = extract<31:24>(v12294)
  t781 = extract<23:16>(v12294)
  t782 = extract<15:8>(v12294)
  t783 = extract<63:56>(v12306)
  t784 = extract<55:48>(v12306)
  t785 = extract<47:40>(v12306)
  t786 = extract<39:32>(v12306)
  t787 = extract<31:24>(v12306)
  t788 = extract<23:16>(v12306)
  t789 = extract<15:8>(v12306)
  t790 = extract<63:56>(v12314)
  t791 = extract<55:48>(v12314)
  t792 = extract<47:40>(v12314)
  t793 = extract<39:32>(v12314)
  t794 = extract<31:24>(v12314)
  t795 = extract<23:16>(v12314)
  t796 = extract<15:8>(v12314)
  t797 = extract<63:56>(v12344)
  t798 = extract<55:48>(v12344)
  t799 = extract<47:40>(v12344)
  t800 = extract<39:32>(v12344)
  t801 = extract<31:24>(v12344)
  t802 = extract<23:16>(v12344)
  t803 = extract<15:8>(v12344)
  t804 = extract<63:56>(v12328)
  t805 = extract<55:48>(v12328)
  t806 = extract<47:40>(v12328)
  t807 = extract<39:32>(v12328)
  t808 = extract<31:24>(v12328)
  t809 = extract<23:16>(v12328)
  t810 = extract<15:8>(v12328)
  t811 = extract<63:56>(v12330)
  t812 = extract<55:48>(v12330)
  t813 = extract<47:40>(v12330)
  t814 = extract<39:32>(v12330)
  t815 = extract<31:24>(v12330)
  t816 = extract<23:16>(v12330)
  t817 = extract<15:8>(v12330)
  t818 = extract<63:56>(v12336)
  t819 = extract<55:48>(v12336)
  t820 = extract<47:40>(v12336)
  t821 = extract<39:32>(v12336)
  t822 = extract<31:24>(v12336)
  t823 = extract<23:16>(v12336)
  t824 = extract<15:8>(v12336)
  t825 = extract<63:56>(v12767)
  t826 = extract<55:48>(v12767)
  t827 = extract<47:40>(v12767)
  t828 = extract<39:32>(v12767)
  t829 = extract<31:24>(v12767)
  t830 = extract<23:16>(v12767)
  t831 = extract<15:8>(v12767)
  t832 = extract<63:56>(v12346)
  t833 = extract<55:48>(v12346)
  t834 = extract<47:40>(v12346)
  t835 = extract<39:32>(v12346)
  t836 = extract<31:24>(v12346)
  t837 = extract<23:16>(v12346)
  t838 = extract<15:8>(v12346)
  t839 = extract<63:56>(v14570)
  t840 = extract<55:48>(v14570)
  t841 = extract<47:40>(v14570)
  t842 = extract<39:32>(v14570)
  t843 = extract<31:24>(v14570)
  t844 = extract<23:16>(v14570)
  t845 = extract<15:8>(v14570)
  t846 = extract<63:56>(v14637)
  t847 = extract<55:48>(v14637)
  t848 = extract<47:40>(v14637)
  t849 = extract<39:32>(v14637)
  t850 = extract<31:24>(v14637)
  t851 = extract<23:16>(v14637)
  t852 = extract<15:8>(v14637)
  t853 = (v14896 - v14903)
  t854 = extract<63:56>(v14988)
  t855 = extract<55:48>(v14988)
  t856 = extract<47:40>(v14988)
  t857 = extract<39:32>(v14988)
  t858 = extract<31:24>(v14988)
  t859 = extract<23:16>(v14988)
  t860 = extract<15:8>(v14988)
  t861 = extract<63:56>(v15404)
  t862 = extract<55:48>(v15404)
  t863 = extract<47:40>(v15404)
  t864 = extract<39:32>(v15404)
  t865 = extract<31:24>(v15404)
  t866 = extract<23:16>(v15404)
  t867 = extract<15:8>(v15404)
  t868 = extract<63:56>(v15445)
  t869 = extract<55:48>(v15445)
  t870 = extract<47:40>(v15445)
  t871 = extract<39:32>(v15445)
  t872 = extract<31:24>(v15445)
  t873 = extract<23:16>(v15445)
  t874 = extract<15:8>(v15445)
  t875 = extract<63:56>(v15458)
  t876 = extract<55:48>(v15458)
  t877 = extract<47:40>(v15458)
  t878 = extract<39:32>(v15458)
  t879 = extract<31:24>(v15458)
  t880 = extract<23:16>(v15458)
  t881 = extract<15:8>(v15458)
  t882 = extract<63:56>(v15471)
  t883 = extract<55:48>(v15471)
  t884 = extract<47:40>(v15471)
  t885 = extract<39:32>(v15471)
  t886 = extract<31:24>(v15471)
  t887 = extract<23:16>(v15471)
  t888 = extract<15:8>(v15471)
  t889 = extract<63:56>(v15578)
  t890 = extract<55:48>(v15578)
  t891 = extract<47:40>(v15578)
  t892 = extract<39:32>(v15578)
  t893 = extract<31:24>(v15578)
  t894 = extract<23:16>(v15578)
  t895 = extract<15:8>(v15578)
  t896 = (extract<31:0>(v16013) & 0x658efd)
  t897 = (v15995 - v15988)
  t898 = (extract<31:0>(v16004) + zext<?>(v16030))
  t899 = (v15995 - v16045)
  t900 = (v16036 - (v16020 + zext<?>(v16054)))
  t901 = (v16060 + 0x832c77e)
  t902 = extract<63:56>(v16219)
  t903 = extract<55:48>(v16219)
  t904 = extract<47:40>(v16219)
  t905 = extract<39:32>(v16219)
  t906 = extract<31:24>(v16219)
  t907 = extract<23:16>(v16219)
  t908 = extract<15:8>(v16219)
  t909 = extract<63:56>(v16390)
  t910 = extract<55:48>(v16390)
  t911 = extract<47:40>(v16390)
  t912 = extract<39:32>(v16390)
  t913 = extract<31:24>(v16390)
  t914 = extract<23:16>(v16390)
  t915 = extract<15:8>(v16390)
  t916 = extract<31:0>(v16522)
  t917 = (extract<31:0>(v16522) + zext<?>(v16541))
  t918 = (v16547 - (v16531 + zext<?>(v16565)))
  t919 = extract<63:56>(v16692)
  t920 = extract<55:48>(v16692)
  t921 = extract<47:40>(v16692)
  t922 = extract<39:32>(v16692)
  t923 = extract<31:24>(v16692)
  t924 = extract<23:16>(v16692)
  t925 = extract<15:8>(v16692)
  t926 = extract<63:56>(v16972)
  t927 = extract<55:48>(v16972)
  t928 = extract<47:40>(v16972)
  t929 = extract<39:32>(v16972)
  t930 = extract<31:24>(v16972)
  t931 = extract<23:16>(v16972)
  t932 = extract<15:8>(v16972)
  t933 = extract<63:56>(v17211)
  t934 = extract<55:48>(v17211)
  t935 = extract<47:40>(v17211)
  t936 = extract<39:32>(v17211)
  t937 = extract<31:24>(v17211)
  t938 = extract<23:16>(v17211)
  t939 = extract<15:8>(v17211)
  t940 = extract<63:56>(v17586)
  t941 = extract<55:48>(v17586)
  t942 = extract<47:40>(v17586)
  t943 = extract<39:32>(v17586)
  t944 = extract<31:24>(v17586)
  t945 = extract<23:16>(v17586)
  t946 = extract<15:8>(v17586)
  t947 = extract<63:56>(v17612)
  t948 = extract<55:48>(v17612)
  t949 = extract<47:40>(v17612)
  t950 = extract<39:32>(v17612)
  t951 = extract<31:24>(v17612)
  t952 = extract<23:16>(v17612)
  t953 = extract<15:8>(v17612)
  t954 = extract<63:56>(v17638)
  t955 = extract<55:48>(v17638)
  t956 = extract<47:40>(v17638)
  t957 = extract<39:32>(v17638)
  t958 = extract<31:24>(v17638)
  t959 = extract<23:16>(v17638)
  t960 = extract<15:8>(v17638)
  t961 = extract<63:56>(v17741)
  t962 = extract<55:48>(v17741)
  t963 = extract<47:40>(v17741)
  t964 = extract<39:32>(v17741)
  t965 = extract<31:24>(v17741)
  t966 = extract<23:16>(v17741)
  t967 = extract<15:8>(v17741)
  t968 = extract<63:56>(v17772)
  t969 = extract<55:48>(v17772)
  t970 = extract<47:40>(v17772)
  t971 = extract<39:32>(v17772)
  t972 = extract<31:24>(v17772)
  t973 = extract<23:16>(v17772)
  t974 = extract<15:8>(v17772)
  t975 = extract<63:56>(v17964)
  t976 = extract<55:48>(v17964)
  t977 = extract<47:40>(v17964)
  t978 = extract<39:32>(v17964)
  t979 = extract<31:24>(v17964)
  t980 = extract<23:16>(v17964)
  t981 = extract<15:8>(v17964)
  t982 = extract<63:56>(v18202)
  t983 = extract<55:48>(v18202)
  t984 = extract<47:40>(v18202)
  t985 = extract<39:32>(v18202)
  t986 = extract<31:24>(v18202)
  t987 = extract<23:16>(v18202)
  t988 = extract<15:8>(v18202)
  t989 = extract<63:56>(v18210)
  t990 = extract<55:48>(v18210)
  t991 = extract<47:40>(v18210)
  t992 = extract<39:32>(v18210)
  t993 = extract<31:24>(v18210)
  t994 = extract<23:16>(v18210)
  t995 = extract<15:8>(v18210)
  t996 = extract<63:56>(v18242)
  t997 = extract<55:48>(v18242)
  t998 = extract<47:40>(v18242)
  t999 = extract<39:32>(v18242)
  t1000 = extract<31:24>(v18242)
  t1001 = extract<23:16>(v18242)
  t1002 = extract<15:8>(v18242)
  t1003 = extract<63:56>(v18240)
  t1004 = extract<55:48>(v18240)
  t1005 = extract<47:40>(v18240)
  t1006 = extract<39:32>(v18240)
  t1007 = extract<31:24>(v18240)
  t1008 = extract<23:16>(v18240)
  t1009 = extract<15:8>(v18240)
  t1010 = extract<7:0>(v18388)
  t1011 = (0x2 * extract<7:0>(v18388))
  t1012 = (0x3 * extract<7:0>(v18388))
  t1013 = (0x4 * extract<7:0>(v18388))
  t1014 = (0x5 * extract<7:0>(v18388))
  t1015 = (0x6 * extract<7:0>(v18388))
  t1016 = (0x7 * extract<7:0>(v18388))
  t1017 = (0x8 * extract<7:0>(v18388))
  t1018 = (0x9 * extract<7:0>(v18388))
  t1019 = (0xa * extract<7:0>(v18388))
  t1020 = (0xb * extract<7:0>(v18388))
  t1021 = (0xc * extract<7:0>(v18388))
  t1022 = (0xd * extract<7:0>(v18388))
  t1023 = (0xe * extract<7:0>(v18388))
  t1024 = (0xf * extract<7:0>(v18388))
  t1025 = (0x10 * extract<7:0>(v18388))
  t1026 = (0x11 * extract<7:0>(v18388))
  t1027 = (0x12 * extract<7:0>(v18388))
  t1028 = (0x13 * extract<7:0>(v18388))
  t1029 = (0x14 * extract<7:0>(v18388))
  t1030 = (0x15 * extract<7:0>(v18388))
  t1031 = (0x16 * extract<7:0>(v18388))
  t1032 = (0x17 * extract<7:0>(v18388))
  t1033 = (0x18 * extract<7:0>(v18388))
  t1034 = (0x19 * extract<7:0>(v18388))
  t1035 = (0x1a * extract<7:0>(v18388))
  t1036 = (0x1b * extract<7:0>(v18388))
  t1037 = (0x1c * extract<7:0>(v18388))
  t1038 = (0x1d * extract<7:0>(v18388))
  t1039 = (0x1e * extract<7:0>(v18388))
  t1040 = (0x1f * extract<7:0>(v18388))
  t1041 = (0x20 * extract<7:0>(v18388))
  t1042 = (0x21 * extract<7:0>(v18388))
  t1043 = (0x22 * extract<7:0>(v18388))
  t1044 = (0x23 * extract<7:0>(v18388))
  t1045 = (0x24 * extract<7:0>(v18388))
  t1046 = (0x25 * extract<7:0>(v18388))
  t1047 = (0x26 * extract<7:0>(v18388))
  t1048 = (0x27 * extract<7:0>(v18388))
  t1049 = (0x28 * extract<7:0>(v18388))
  t1050 = (0x29 * extract<7:0>(v18388))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410dcb71: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412436f0: mov rbp, rsp
    rbp = v2770;

    // 0x1412436fa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141243705: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14124370d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141243729: mov rsi, rdx
    rsi = v2818;

    // 0x14124372c: mov rbx, rdx
    rbx = v2818;

    // 0x141243732: mov rdx, rsi
    rdx = v2824;

    // 0x141243735: mov r10, rsi
    r10 = v2824;

    // 0x1412437ad: imul rax, rdx
    rax = v2857;

    // 0x1412437b1: mov r11, rdx
    r11 = v2978;

    // 0x1412437b8: mov rdi, r9
    rdi = v2805;

    // 0x1412437c5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412437dd: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1412437ec: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1412437f8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141243804: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141243813: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141243822: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14124384b: mov rcx, rbx
    rcx = v2822;

    // 0x14124385e: imul rdx, r11
    rdx = v3167;

    // 0x141243880: mov rax, r10
    rax = v2834;

    // 0x141243893: imul rcx, r11
    rcx = v3212;

    // 0x1412438a7: mov rdi, r9
    rdi = v3189;

    // 0x1412438b1: mov rcx, rdi
    rcx = v3251;

    // 0x1412438b8: mov rdx, rdi
    rdx = v3251;

    // 0x1412438cc: mov r11, r9
    r11 = v3189;

    // 0x1412438d6: mov rcx, r11
    rcx = v3291;

    // 0x1412438dd: mov rbx, r11
    rbx = v3291;

    // 0x14124390f: mov r10, r9
    r10 = v3189;

    // 0x141243919: mov rcx, r10
    rcx = v3369;

    // 0x141243920: mov r11, r10
    r11 = v3369;

    // 0x14124394b: mov r11, r9
    r11 = v3189;

    // 0x141243955: mov rcx, r11
    rcx = v3436;

    // 0x14124395c: mov rbx, r11
    rbx = v3436;

    // 0x1412439a0: mov r14, r9
    r14 = v3189;

    // 0x141243a58: mov rcx, r9
    rcx = v3821;

    // 0x141243a5f: mov rax, r9
    rax = v3821;

    // 0x141243a69: or r15, r11
    r15 = v3781;

    // 0x141243a7d: mov r13, r14
    r13 = v3546;

    // 0x141243a80: mov rdx, r14
    rdx = v3546;

    // 0x141243a8a: mov rcx, r13
    rcx = v3881;

    // 0x141243a91: mov r11, r13
    r11 = v3881;

    // 0x141243ac3: mov rcx, r14
    rcx = v3946;

    // 0x141243aca: mov r13, r14
    r13 = v3946;

    // 0x141243b04: mov r12, rdx
    r12 = v3872;

    // 0x141243b12: mov rcx, r12
    rcx = v4051;

    // 0x141243b19: mov r13, r12
    r13 = v4051;

    // 0x141243bbb: lea rdi, [r11 + r15]
    rdi = v3850;

    // 0x141243bbf: sub rax, r11
    rax = v4276;

    // 0x141243bee: imul r9, rax
    r9 = v4296;

    // 0x141243c08: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3088;

    // 0x141243c16: mov rcx, rsi
    rcx = v4395;

    // 0x141243c19: mov rdi, rsi
    rdi = v4395;

    // 0x141243c2a: mov rax, rcx
    rax = v4436;

    // 0x141243c31: or rdx, rax
    rdx = v4401;

    // 0x141243c34: mov rax, rdi
    rax = v4410;

    // 0x141243c5f: or rdx, rax
    rdx = v4504;

    // 0x141243c62: mov rsi, rdi
    rsi = v4410;

    // 0x141243c65: mov r10, rdi
    r10 = v4410;

    // 0x141243c72: xor rsi, rax
    rsi = v4522;

    // 0x141243c79: mov rcx, rsi
    rcx = v4531;

    // 0x141243c80: mov rdi, rsi
    rdi = v4531;

    // 0x141243c8d: mov r9, r10
    r9 = v4520;

    // 0x141243c90: mov r11, r10
    r11 = v4520;

    // 0x141243c9d: xor r9, r10
    r9 = v4571;

    // 0x141243ca4: mov rcx, r9
    rcx = v4580;

    // 0x141243cab: mov rsi, r9
    rsi = v4580;

    // 0x141243cc3: mov rax, r11
    rax = v4569;

    // 0x141243cd0: xor rax, r9
    rax = v4633;

    // 0x141243cd7: mov rcx, rax
    rcx = v4642;

    // 0x141243cde: mov r10, rax
    r10 = v4642;

    // 0x141243d0c: mov rdi, rdx
    rdi = v4511;

    // 0x141243d1b: or r9, rcx
    r9 = v4673;

    // 0x141243d21: mov r9, r11
    r9 = v4569;

    // 0x141243d2e: xor r9, r10
    r9 = v4737;

    // 0x141243d35: mov rcx, r9
    rcx = v4746;

    // 0x141243d3c: mov r11, r9
    r11 = v4746;

    // 0x141243d6f: imul rcx, rsi
    rcx = v4821;

    // 0x141243d87: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2805;

    // 0x141243dab: mov r8, qword ptr [rbp - 0x80]
    r8 = v3075;

    // 0x141243dcc: mov r13, qword ptr [rbp - 0x30]
    r13 = v2912;

    // 0x141243dd0: imul rcx, r13
    rcx = v4833;

    // 0x141243de2: mov rbx, rdx
    rbx = v4942;

    // 0x141243de5: xor rbx, rax
    rbx = v4944;

    // 0x141243dec: mov rcx, rbx
    rcx = v4955;

    // 0x141243df3: mov r11, rbx
    r11 = v4955;

    // 0x141243e07: mov r14, rdx
    r14 = v4942;

    // 0x141243e0a: xor r14, r9
    r14 = v4984;

    // 0x141243e11: mov rcx, r14
    rcx = v4995;

    // 0x141243e18: mov r15, r14
    r15 = v4995;

    // 0x141243e4e: mov rbx, rdx
    rbx = v4942;

    // 0x141243e51: xor rbx, rax
    rbx = v5062;

    // 0x141243e58: mov rcx, rbx
    rcx = v5084;

    // 0x141243e5f: mov r14, rbx
    r14 = v5084;

    // 0x141243e80: imul r12, qword ptr [rbp - 0x18]
    r12 = v4881;

    // 0x141243e87: or rcx, r9
    rcx = v5055;

    // 0x141243e97: xor rdx, r9
    rdx = v5160;

    // 0x141243e9e: mov rcx, rdx
    rcx = v5169;

    // 0x141243ea5: mov r14, rdx
    r14 = v5169;

    // 0x141243ed6: mov rax, r8
    rax = v4898;

    // 0x141243ef6: imul rdi, rcx
    rdi = v4928;

    // 0x141243f07: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3101;

    // 0x141243f0e: lea rax, [rsi + r9]
    rax = t1;

    // 0x141243f12: mov rbx, rax
    rbx = v5309;

    // 0x141243f1f: and rax, rdi
    rax = t2;

    // 0x141243f22: add rax, rax
    rax = t3;

    // 0x141243f2f: add rcx, rsi
    rcx = t4;

    // 0x141243f32: mov r11, rcx
    r11 = v5332;

    // 0x141243f35: sub rcx, rax
    rcx = t5;

    // 0x141243f38: imul rdx, r13
    rdx = v5297;

    // 0x141243f4a: and rbx, r14
    rbx = t6;

    // 0x141243f4d: and r11, r14
    r11 = t7;

    // 0x141243f50: mov rax, rsi
    rax = v5307;

    // 0x141243f53: shr rax, 0x27
    rax = t8;

    // 0x141243f5c: setb sil
    rsi = t9;

    // 0x141243f60: and rcx, r14
    rcx = t10;

    // 0x141243f63: lea r9d, [rsi + rax]
    r9 = t11;

    // 0x141243f67: lea ebx, [r9*2 + 0x1d1214]
    rbx = t12;

    // 0x141243f6f: and ebx, 0xee5c50
    rbx = t13;

    // 0x141243f7b: seta r9b
    r9 = t14;

    // 0x141243f7f: or r9d, ebx
    r9 = t15;

    // 0x141243f8d: adc esi, eax
    rsi = t16;

    // 0x141243f8f: sub esi, r9d
    rsi = t17;

    // 0x141243f92: add esi, 0x85b732
    rsi = t18;

    // 0x141243f98: shl rsi, 0x27
    rsi = t19;

    // 0x141243f9c: or rsi, rcx
    rsi = t20;

    // 0x141243f9f: mov rdx, rsi
    rdx = v5508;

    // 0x141243fac: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x141243fb3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2805;

    // 0x141243fba: sub rax, rdx
    rax = t21;

    // 0x141243fbd: mov r10, rdx
    r10 = v5515;

    // 0x141243fce: add rdx, rax
    rdx = t22;

    // 0x141243fde: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2824;

    // 0x141243ff2: imul rax, qword ptr [rbp - 0x68]
    rax = v5590;

    // 0x141244005: mov r8, rcx
    r8 = v5602;

    // 0x141244008: mov r11, rcx
    r11 = v5602;

    // 0x14124400b: xor r8, rdi
    r8 = v5604;

    // 0x141244012: mov rcx, r8
    rcx = v5617;

    // 0x141244019: mov r9, r8
    r9 = v5617;

    // 0x141244037: mov rsi, r9
    rsi = v5680;

    // 0x141244044: mov r8, r11
    r8 = v5608;

    // 0x141244047: xor r8, rax
    r8 = v5686;

    // 0x14124404e: mov rcx, r8
    rcx = v5697;

    // 0x141244055: mov rdi, r8
    rdi = v5697;

    // 0x141244069: mov r14, r11
    r14 = v5608;

    // 0x14124406c: xor r11, r9
    r11 = v5726;

    // 0x141244073: mov rcx, r11
    rcx = v5737;

    // 0x14124407a: mov rbx, r11
    rbx = v5737;

    // 0x1412440ac: mov r9, r14
    r9 = v5728;

    // 0x1412440b6: xor r9, rax
    r9 = v5804;

    // 0x1412440bd: mov rcx, r9
    rcx = v5826;

    // 0x1412440c4: mov r11, r9
    r11 = v5826;

    // 0x1412440e5: imul rdx, r13
    rdx = v5561;

    // 0x1412440e9: add rdx, r10
    rdx = t23;

    // 0x141244102: or rcx, r8
    rcx = v5797;

    // 0x141244119: mov r9, r14
    r9 = v5728;

    // 0x14124411c: xor r9, r8
    r9 = v5949;

    // 0x141244123: mov rcx, r9
    rcx = v5960;

    // 0x14124412a: mov r11, r9
    r11 = v5960;

    // 0x14124415c: mov r15, rcx
    r15 = v6031;

    // 0x14124416d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3872;

    // 0x141244171: mov rbx, rsi
    rbx = v6053;

    // 0x14124417b: mov rcx, rbx
    rcx = v6064;

    // 0x141244182: mov r11, rbx
    r11 = v6064;

    // 0x141244196: mov r14, rsi
    r14 = v6053;

    // 0x1412441a0: mov rcx, r14
    rcx = v6104;

    // 0x1412441a7: mov rdi, r14
    rdi = v6104;

    // 0x1412441d9: mov r11, rsi
    r11 = v6053;

    // 0x1412441e3: mov rcx, r11
    rcx = v6182;

    // 0x1412441ea: mov rbx, r11
    rbx = v6182;

    // 0x14124420b: mov r9, rcx
    r9 = v6231;

    // 0x14124420e: imul rax, r15
    rax = v5914;

    // 0x14124421f: mov r15, qword ptr [rbp - 0x20]
    r15 = v2807;

    // 0x141244235: mov r14, qword ptr [rbp - 0x18]
    r14 = v2942;

    // 0x14124425b: mov r9, rsi
    r9 = v6053;

    // 0x141244265: mov rcx, r9
    rcx = v6333;

    // 0x14124426c: mov r11, r9
    r11 = v6333;

    // 0x141244276: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5350;

    // 0x14124427a: mov r13, qword ptr [rbp - 0x50]
    r13 = v5461;

    // 0x1412442b8: mov rcx, rsi
    rcx = v6440;

    // 0x1412442bf: mov r9, rsi
    r9 = v6440;

    // 0x1412442de: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2792;

    // 0x1412442ec: add rax, r12
    rax = v6240;

    // 0x1412442ef: mov rcx, r9
    rcx = v6489;

    // 0x14124430c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4942;

    // 0x141244310: mov r8, rbx
    r8 = v6558;

    // 0x141244313: xor r8, rdi
    r8 = v6556;

    // 0x14124431a: mov rcx, r8
    rcx = v6569;

    // 0x141244321: mov rdx, r8
    rdx = v6569;

    // 0x141244338: mov r11, rbx
    r11 = v6558;

    // 0x14124433b: xor r11, r9
    r11 = v6605;

    // 0x141244342: mov rcx, r11
    rcx = v6616;

    // 0x141244349: mov r8, r11
    r8 = v6616;

    // 0x14124436b: mov r9, rbx
    r9 = v6558;

    // 0x14124436e: xor r9, rdi
    r9 = v6667;

    // 0x141244375: mov rcx, r9
    rcx = v6678;

    // 0x14124437c: mov r11, r9
    r11 = v6678;

    // 0x1412443b2: mov r14, qword ptr [rbp - 0x30]
    r14 = v2912;

    // 0x1412443c1: add rax, r10
    rax = v6528;

    // 0x1412443d1: imul rdi, r9
    rdi = v6790;

    // 0x1412443e6: mov r11, rbx
    r11 = v6558;

    // 0x1412443e9: mov r15, rbx
    r15 = v6558;

    // 0x1412443ec: xor r11, r9
    r11 = v6811;

    // 0x1412443f3: mov rcx, r11
    rcx = v6824;

    // 0x1412443fa: mov rbx, r11
    rbx = v6824;

    // 0x14124442e: mov r11, r15
    r11 = v6815;

    // 0x141244431: xor r11, r9
    r11 = v6897;

    // 0x141244438: mov rcx, r11
    rcx = v6908;

    // 0x14124443f: mov rbx, r11
    rbx = v6908;

    // 0x14124444d: mov r8, rsi
    r8 = v6895;

    // 0x141244464: mov rcx, rbx
    rcx = v6970;

    // 0x14124446b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5237;

    // 0x141244476: add r12, qword ptr [rbp - 0x40]
    r12 = v6509;

    // 0x14124447a: add r12, r10
    r12 = v7010;

    // 0x14124449a: sub rax, rcx
    rax = v7064;

    // 0x14124449d: add r12, rcx
    r12 = v7034;

    // 0x1412444ad: imul rax, rdx
    rax = v7090;

    // 0x1412444c2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3026;

    // 0x1412444c9: imul rax, rsi
    rax = t24;

    // 0x1412444cd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6031;

    // 0x1412444d1: imul rcx, rsi
    rcx = v7123;

    // 0x1412444df: imul rdx, rcx
    rdx = t25;

    // 0x1412444e3: add rdx, rax
    rdx = t26;

    // 0x1412444f4: imul r9, rcx
    r9 = t27;

    // 0x141244502: imul rdi, qword ptr [rbp - 0x48]
    rdi = t28;

    // 0x141244511: mov rax, rsi
    rax = v7123;

    // 0x141244514: imul rax, r10
    rax = t29;

    // 0x141244518: add rax, r9
    rax = t30;

    // 0x14124451f: add rdi, rax
    rdi = t31;

    // 0x141244522: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7199;

    // 0x141244531: imul r15, rsi
    r15 = t32;

    // 0x141244535: sub r9, rdi
    r9 = t33;

    // 0x141244538: add r15, r9
    r15 = t34;

    // 0x14124453f: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3062;

    // 0x141244546: mov eax, r12d
    rax = t35;

    // 0x141244549: and eax, 0x2254ff7c
    rax = t36;

    // 0x14124454e: add eax, eax
    rax = t37;

    // 0x141244555: lea ebx, [r12 + rdx]
    rbx = t38;

    // 0x14124455e: and ebx, ecx
    rbx = t39;

    // 0x141244560: neg eax
    rax = t40;

    // 0x141244562: lea r8d, [r12 + rax]
    r8 = t41;

    // 0x141244566: add r8d, 0x6254ff7c
    r8 = t42;

    // 0x14124456d: and r8d, ecx
    r8 = t43;

    // 0x141244576: mov rsi, r12
    rsi = v7237;

    // 0x141244579: shr rsi, 0x1f
    rsi = t44;

    // 0x14124457d: mov rax, r12
    rax = v7237;

    // 0x141244580: shr rax, 0x1e
    rax = t45;

    // 0x141244584: and eax, 0x414acf39
    rax = t46;

    // 0x14124458d: setb cl
    rcx = t47;

    // 0x141244595: seta dl
    rdx = t48;

    // 0x141244598: add esi, ecx
    rsi = t49;

    // 0x1412445a0: lea r11d, [rsi + r14]
    r11 = t50;

    // 0x1412445a4: mov ebx, r11d
    rbx = t50;

    // 0x1412445a7: and ebx, r13d
    rbx = t51;

    // 0x1412445aa: sub r11d, eax
    r11 = t52;

    // 0x1412445ad: sub r11d, edx
    r11 = t53;

    // 0x1412445b0: and r13d, r11d
    r13 = t54;

    // 0x1412445b3: shl r11, 0x1f
    r11 = t55;

    // 0x1412445b7: or r8, r11
    r8 = t56;

    // 0x1412445ba: mov r11, r12
    r11 = v7237;

    // 0x1412445bd: shr r11, 0x3e
    r11 = t57;

    // 0x1412445c1: shr r12, 0x3d
    r12 = t58;

    // 0x1412445c8: setb r14b
    r14 = t59;

    // 0x1412445d2: sete sil
    rsi = t60;

    // 0x1412445d6: and cl, sil
    rcx = t61;

    // 0x1412445d9: or cl, r14b
    rcx = t62;

    // 0x1412445dc: add eax, edx
    rax = t63;

    // 0x1412445de: neg eax
    rax = t64;

    // 0x1412445e5: sete al
    rax = t65;

    // 0x1412445e8: and dl, al
    rdx = t66;

    // 0x1412445ed: seta al
    rax = t67;

    // 0x1412445fa: mov bl, byte ptr [rbp - 2]
    rbx = t68;

    // 0x1412445fd: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5654;

    // 0x141244608: or al, dl
    rax = t69;

    // 0x14124460a: add al, r12b
    rax = t70;

    // 0x14124460d: add cl, r11b
    rcx = t71;

    // 0x141244610: not al
    rax = t72;

    // 0x141244612: add al, cl
    rax = t73;

    // 0x14124461e: and r8, rcx
    r8 = t74;

    // 0x141244621: sub r8, rdi
    r8 = t75;

    // 0x141244624: sub r8, r15
    r8 = v7574;

    // 0x141244627: movzx eax, al
    rax = t76;

    // 0x14124462a: shl rax, 0x3e
    rax = t77;

    // 0x14124462e: add rax, qword ptr [rbp - 0x48]
    rax = t78;

    // 0x141244632: add rax, r8
    rax = t79;

    // 0x141244638: imul r10, qword ptr [rbp - 0x98]
    r10 = t80;

    // 0x141244640: add rdi, qword ptr [rbp - 0x40]
    rdi = t81;

    // 0x141244644: sub r9, r15
    r9 = v7217;

    // 0x141244647: add rdi, r15
    rdi = v7628;

    // 0x14124464a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6767;

    // 0x14124464e: imul rax, rcx
    rax = v7609;

    // 0x141244652: sub r9, rax
    r9 = t82;

    // 0x141244655: add rdi, rax
    rdi = t83;

    // 0x141244658: add r10, r9
    r10 = t84;

    // 0x14124465b: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6941;

    // 0x141244666: sub r10, r9
    r10 = v7674;

    // 0x141244669: add rdi, r9
    rdi = v7666;

    // 0x14124466c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6992;

    // 0x141244670: imul r10, rdx
    r10 = v7688;

    // 0x141244674: add rdi, r10
    rdi = t85;

    // 0x141244677: or rdx, r14
    rdx = v7704;

    // 0x14124467a: mov r11, rdx
    r11 = v7718;

    // 0x141244692: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6411;

    // 0x1412446a3: mov r8, qword ptr [rbp - 0xc0]
    r8 = v6009;

    // 0x1412446aa: or r8, qword ptr [rbp - 0xd0]
    r8 = v5929;

    // 0x1412446b1: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x1412446b8: mov r13, qword ptr [rbp - 0x30]
    r13 = v7102;

    // 0x1412446c5: setne bl
    rbx = t86;

    // 0x1412446c8: and bl, al
    rbx = t86;

    // 0x1412446ca: mov rax, qword ptr [rbp - 0x90]
    rax = v4355;

    // 0x1412446d6: and bl, cl
    rbx = t86;

    // 0x1412446e0: or rcx, r11
    rcx = v7727;

    // 0x1412446ed: imul rax, rcx
    rax = v7857;

    // 0x1412446fe: imul r8, qword ptr [rbp - 0x80]
    r8 = v3075;

    // 0x14124470d: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5728;

    // 0x141244714: mov rdi, rbx
    rdi = v7879;

    // 0x141244717: xor rdi, rax
    rdi = v7877;

    // 0x14124471e: mov rcx, rdi
    rcx = v7890;

    // 0x141244725: mov rsi, rdi
    rsi = v7890;

    // 0x141244741: xor rbx, r8
    rbx = v7930;

    // 0x141244748: mov rcx, rbx
    rcx = v7939;

    // 0x14124474f: mov r9, rbx
    r9 = v7939;

    // 0x141244789: mov r9, qword ptr [rbp - 0x88]
    r9 = v3101;

    // 0x141244790: sub rsi, r9
    rsi = t87;

    // 0x14124479d: add r8, rsi
    r8 = t88;

    // 0x1412447ae: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6031;

    // 0x1412447b2: imul r8, rbx
    r8 = v8026;

    // 0x1412447b6: imul rax, r9
    rax = t89;

    // 0x1412447ba: sub rax, r8
    rax = t90;

    // 0x1412447bd: imul rdi, rbx
    rdi = v8036;

    // 0x1412447ce: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6280;

    // 0x1412447d6: mov r15, qword ptr [rbp - 0x50]
    r15 = v6471;

    // 0x1412447da: or rcx, r15
    rcx = v8076;

    // 0x1412447dd: imul rax, rcx
    rax = v8054;

    // 0x1412447e1: add rax, r8
    rax = t91;

    // 0x1412447e4: add r9, rax
    r9 = t92;

    // 0x1412447e7: neg rax
    rax = t93;

    // 0x1412447ea: imul rax, r11
    rax = v8111;

    // 0x1412447ee: add rax, r9
    rax = t94;

    // 0x1412447f9: mov rax, qword ptr [rbp - 0x100]
    rax = v2882;

    // 0x141244800: or rax, r10
    rax = v7738;

    // 0x141244803: or rax, rdx
    rax = v7718;

    // 0x141244806: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3114;

    // 0x14124480d: mov r8, qword ptr [rbp - 0x78]
    r8 = v4942;

    // 0x141244811: sub rdx, r8
    rdx = v8158;

    // 0x141244814: imul rdx, rax
    rdx = v8162;

    // 0x141244818: add rdx, r8
    rdx = v8170;

    // 0x141244823: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3127;

    // 0x14124482a: sub rdx, r8
    rdx = v8193;

    // 0x14124482d: imul rdx, rax
    rdx = v8195;

    // 0x141244831: add rdx, r8
    rdx = v8203;

    // 0x14124483c: lea rax, [rdi + rsi]
    rax = v8062;

    // 0x141244840: mov r8, qword ptr [rbp - 0x60]
    r8 = v6489;

    // 0x141244858: add rax, rdx
    rax = v8226;

    // 0x14124485b: mov r8, qword ptr [rbp - 0x20]
    r8 = v6970;

    // 0x141244873: add rax, r8
    rax = v8252;

    // 0x141244876: mov r9, r8
    r9 = v8280;

    // 0x14124488d: add rdi, rsi
    rdi = v8304;

    // 0x141244890: add rdi, rdx
    rdi = v8312;

    // 0x141244893: add rdi, r9
    rdi = v8320;

    // 0x1412448a3: mov r9, qword ptr [rbp - 0x38]
    r9 = v6992;

    // 0x1412448a7: imul r8, r9
    r8 = v8296;

    // 0x1412448ca: imul rsi, rcx
    rsi = v8380;

    // 0x1412448db: imul rax, qword ptr [rbp - 0x18]
    rax = v8394;

    // 0x1412448ea: imul rcx, rdx
    rcx = v8406;

    // 0x1412448f5: sub rsi, r14
    rsi = v8412;

    // 0x1412448fb: imul rsi, r9
    rsi = v8432;

    // 0x141244906: add rcx, r14
    rcx = v8452;

    // 0x141244923: pop rbp
    rbp = v2057;

    // 0x1401a65e3: mov rbp, rsp
    rbp = v8507;

    // 0x1401a65ed: mov r10, qword ptr [r12 + 0xa8]
    r10 = v7873;

    // 0x1401a65f5: mov r9, qword ptr [r12 + 0x198]
    r9 = v8352;

    // 0x1401a6632: mov rbx, rdi
    rbx = v8575;

    // 0x1401a664d: mov rcx, rdi
    rcx = v8581;

    // 0x1401a665a: mov r13, rdi
    r13 = v8581;

    // 0x1401a665d: mov r11, rdi
    r11 = v8581;

    // 0x1401a66b1: sub rdi, rax
    rdi = v8719;

    // 0x1401a66bb: add rsi, rax
    rsi = v8735;

    // 0x1401a66c6: add rsi, rdi
    rsi = v8754;

    // 0x1401a66e3: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1401a6716: add rax, r8
    rax = v8844;

    // 0x1401a6748: mov r10, r8
    r10 = v8916;

    // 0x1401a674f: mov rdi, qword ptr [r12 + 0x150]
    rdi = v8123;

    // 0x1401a6768: imul r8, rdi
    r8 = t95;

    // 0x1401a676c: add r8, qword ptr [r12 + 0xf0]
    r8 = v8952;

    // 0x1401a679c: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1401a67a4: add r8, rdi
    r8 = v9005;

    // 0x1401a67ae: add rdi, qword ptr [r12 + 0x170]
    rdi = v8207;

    // 0x1401a67bd: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1401a67c2: add rdi, r10
    rdi = t96;

    // 0x1401a67d2: mov r10, rdx
    r10 = v8585;

    // 0x1401a67e2: mov rdi, qword ptr [r12]
    rdi = v7783;

    // 0x1401a67ed: mov rdi, qword ptr [r12 + 8]
    rdi = v7710;

    // 0x1401a67f9: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1401a6811: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1401a681d: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1401a682c: mov rdi, qword ptr [r12 + 0x158]
    rdi = v8174;

    // 0x1401a6861: mov rsi, rdx
    rsi = v9235;

    // 0x1401a686a: imul rsi, rax
    rsi = v9239;

    // 0x1401a6879: mov r8, r10
    r8 = v9070;

    // 0x1401a6897: mov rsi, rdx
    rsi = v9235;

    // 0x1401a689a: mov r10, rdx
    r10 = v9235;

    // 0x1401a68a0: imul rsi, rax
    rsi = v9322;

    // 0x1401a68b4: mov rdx, r8
    rdx = v9266;

    // 0x1401a68c8: mov rsi, r10
    rsi = v9320;

    // 0x1401a68ce: imul rsi, rax
    rsi = v9392;

    // 0x1401a68f2: mov rsi, r10
    rsi = v9320;

    // 0x1401a68f8: imul rsi, rax
    rsi = v9460;

    // 0x1401a691d: mov rsi, r10
    rsi = v9320;

    // 0x1401a6923: imul rsi, rax
    rsi = v9528;

    // 0x1401a692b: mov rsi, r11
    rsi = v8607;

    // 0x1401a695a: mov rdx, r10
    rdx = v9320;

    // 0x1401a6960: imul rdx, rax
    rdx = v9616;

    // 0x1401a6979: imul r10, rax
    r10 = v9669;

    // 0x1401a698b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9149;

    // 0x1401a698f: mov rsi, rdi
    rsi = v9694;

    // 0x1401a6992: xor rsi, r14
    rsi = t97;

    // 0x1401a6995: imul rsi, r14
    rsi = t98;

    // 0x1401a6999: mov rcx, rsi
    rcx = v9705;

    // 0x1401a699c: shr rcx, 0x3c
    rcx = t99;

    // 0x1401a69a0: mov r8, rsi
    r8 = v9705;

    // 0x1401a69a3: shr r8, 0x20
    r8 = t100;

    // 0x1401a69a7: shr r8, cl
    r8 = t101;

    // 0x1401a69b4: mov rdx, rdi
    rdx = v9694;

    // 0x1401a69b7: xor rdx, r10
    rdx = t102;

    // 0x1401a69ba: imul rdx, r10
    rdx = t103;

    // 0x1401a69be: mov rcx, rdx
    rcx = v9745;

    // 0x1401a69c1: shr rcx, 0x3c
    rcx = t104;

    // 0x1401a69c5: mov rax, rdx
    rax = v9745;

    // 0x1401a69c8: shr rax, 0x20
    rax = t105;

    // 0x1401a69cc: shr rax, cl
    rax = t106;

    // 0x1401a69cf: xor r8, rsi
    r8 = t107;

    // 0x1401a69d2: imul r8, r14
    r8 = t108;

    // 0x1401a69d6: xor rax, rdx
    rax = t109;

    // 0x1401a69d9: imul rax, r10
    rax = t110;

    // 0x1401a69dd: xor rax, r8
    rax = t111;

    // 0x1401a69ea: xor rdx, rax
    rdx = t112;

    // 0x1401a69f7: mov rsi, rdi
    rsi = v9694;

    // 0x1401a69fa: xor rsi, rax
    rsi = t113;

    // 0x1401a69fd: imul rsi, rax
    rsi = t114;

    // 0x1401a6a01: mov rcx, rsi
    rcx = v9823;

    // 0x1401a6a04: shr rcx, 0x3c
    rcx = t115;

    // 0x1401a6a08: mov r10, rsi
    r10 = v9823;

    // 0x1401a6a0b: shr r10, 0x20
    r10 = t116;

    // 0x1401a6a0f: shr r10, cl
    r10 = t117;

    // 0x1401a6a12: xor r10, rsi
    r10 = t118;

    // 0x1401a6a15: imul r10, rax
    r10 = t119;

    // 0x1401a6a19: xor r10, r8
    r10 = t120;

    // 0x1401a6a26: xor rcx, r10
    rcx = t121;

    // 0x1401a6a2b: or rcx, rdx
    rcx = t122;

    // 0x1401a6a2e: sete al
    rax = t123;

    // 0x1401a6a3b: mov rsi, rdi
    rsi = v9694;

    // 0x1401a6a3e: xor rsi, rdx
    rsi = t124;

    // 0x1401a6a41: imul rsi, rdx
    rsi = t125;

    // 0x1401a6a45: mov rcx, rsi
    rcx = v9906;

    // 0x1401a6a48: shr rcx, 0x3c
    rcx = t126;

    // 0x1401a6a4c: mov r10, rsi
    r10 = v9906;

    // 0x1401a6a4f: shr r10, 0x20
    r10 = t127;

    // 0x1401a6a53: shr r10, cl
    r10 = t128;

    // 0x1401a6a56: xor r10, rsi
    r10 = t129;

    // 0x1401a6a59: imul r10, rdx
    r10 = t130;

    // 0x1401a6a5d: xor r10, r8
    r10 = t131;

    // 0x1401a6a6d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9208;

    // 0x1401a6a71: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9249;

    // 0x1401a6a80: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9330;

    // 0x1401a6a8c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9400;

    // 0x1401a6a98: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9468;

    // 0x1401a6aa7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9536;

    // 0x1401a6ab8: sete cl
    rcx = t132;

    // 0x1401a6abb: and ecx, eax
    rcx = t133;

    // 0x1401a6abd: mov rax, rcx
    rax = v10045;

    // 0x1401a6ac0: mov r10, rcx
    r10 = v10045;

    // 0x1401a6ac7: imul rax, qword ptr [rbp - 0x78]
    rax = t134;

    // 0x1401a6ad0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8916;

    // 0x1401a6ad4: sub rcx, rax
    rcx = t135;

    // 0x1401a6ad7: mov rax, qword ptr [rbp - 0x38]
    rax = v9624;

    // 0x1401a6adb: add rcx, qword ptr [rax + r11]
    rcx = v10084;

    // 0x1401a6ae3: mov rax, qword ptr [rbp - 0x30]
    rax = v9677;

    // 0x1401a6af5: xor rdi, rax
    rdi = t136;

    // 0x1401a6af8: imul rdi, rax
    rdi = t137;

    // 0x1401a6afc: mov rcx, rdi
    rcx = v10126;

    // 0x1401a6aff: shr rcx, 0x3c
    rcx = t138;

    // 0x1401a6b03: mov r12, rdi
    r12 = v10126;

    // 0x1401a6b06: shr r12, 0x20
    r12 = t139;

    // 0x1401a6b0a: shr r12, cl
    r12 = t140;

    // 0x1401a6b0d: xor r12, rdi
    r12 = t141;

    // 0x1401a6b1a: mov r9, rdx
    r9 = v10115;

    // 0x1401a6b1d: xor r9, rsi
    r9 = v10162;

    // 0x1401a6b24: mov rcx, r9
    rcx = v10173;

    // 0x1401a6b2b: mov rdi, r9
    rdi = v10173;

    // 0x1401a6b35: imul r12, rax
    r12 = t142;

    // 0x1401a6b39: xor r12, r8
    r12 = t143;

    // 0x1401a6b4d: mov r8, rdx
    r8 = v10115;

    // 0x1401a6b50: xor r8, rsi
    r8 = v10224;

    // 0x1401a6b57: mov rcx, r8
    rcx = v10235;

    // 0x1401a6b5e: mov rax, r8
    rax = v10235;

    // 0x1401a6b7c: mov r8, rdx
    r8 = v10115;

    // 0x1401a6b7f: mov r11, rdx
    r11 = v10115;

    // 0x1401a6b82: xor r8, rsi
    r8 = v10282;

    // 0x1401a6b89: mov rcx, r8
    rcx = v10295;

    // 0x1401a6b90: mov r9, r8
    r9 = v10295;

    // 0x1401a6bc8: add rdi, r12
    rdi = t144;

    // 0x1401a6bcb: imul rdi, r10
    rdi = t145;

    // 0x1401a6bcf: mov r14, qword ptr [rbp - 0x68]
    r14 = v8531;

    // 0x1401a6bd3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8577;

    // 0x1401a6be4: sub rsi, rdi
    rsi = t146;

    // 0x1401a6c02: mov r9, r11
    r9 = v10286;

    // 0x1401a6c09: xor r9, r8
    r9 = v10419;

    // 0x1401a6c10: mov rcx, r9
    rcx = v10441;

    // 0x1401a6c17: mov r10, r9
    r10 = v10441;

    // 0x1401a6c28: mov rcx, rdx
    rcx = v10376;

    // 0x1401a6c51: mov r10, rdx
    r10 = v10523;

    // 0x1401a6c5e: mov r9, r11
    r9 = v10286;

    // 0x1401a6c61: xor r9, r8
    r9 = v10532;

    // 0x1401a6c68: mov rcx, r9
    rcx = v10543;

    // 0x1401a6c6f: mov rdx, r9
    rdx = v10543;

    // 0x1401a6c87: add rsi, rdi
    rsi = v10370;

    // 0x1401a6c8a: mov rax, rdx
    rax = v10583;

    // 0x1401a6c8d: sub rax, rsi
    rax = t147;

    // 0x1401a6c9a: add r9, rax
    r9 = t148;

    // 0x1401a6cab: sub rbx, rsi
    rbx = t149;

    // 0x1401a6cae: sub rbx, r9
    rbx = v10635;

    // 0x1401a6cbb: mov r13, qword ptr [rbp - 0xb0]
    r13 = v9123;

    // 0x1401a6cc2: mov rdi, r13
    rdi = v10653;

    // 0x1401a6cc5: xor rdi, rax
    rdi = t150;

    // 0x1401a6cc8: imul rdi, rax
    rdi = t151;

    // 0x1401a6ccc: mov rcx, rdi
    rcx = v10664;

    // 0x1401a6ccf: shr rcx, 0x3c
    rcx = t152;

    // 0x1401a6cd3: mov r8, rdi
    r8 = v10664;

    // 0x1401a6cd6: shr r8, 0x20
    r8 = t153;

    // 0x1401a6cda: shr r8, cl
    r8 = t154;

    // 0x1401a6cdd: xor r8, rdi
    r8 = t155;

    // 0x1401a6cea: mov r15, r13
    r15 = v10653;

    // 0x1401a6ced: xor r15, r11
    r15 = t156;

    // 0x1401a6cf0: imul r15, r11
    r15 = t157;

    // 0x1401a6cf4: mov rcx, r15
    rcx = v10711;

    // 0x1401a6cf7: shr rcx, 0x3c
    rcx = t158;

    // 0x1401a6cfb: mov rdi, r15
    rdi = v10711;

    // 0x1401a6cfe: shr rdi, 0x20
    rdi = t159;

    // 0x1401a6d02: shr rdi, cl
    rdi = t160;

    // 0x1401a6d05: imul r8, rax
    r8 = t161;

    // 0x1401a6d09: xor rdi, r15
    rdi = t162;

    // 0x1401a6d0c: imul rdi, r11
    rdi = t163;

    // 0x1401a6d10: xor rdi, r8
    rdi = t164;

    // 0x1401a6d1d: mov r11, r13
    r11 = v10653;

    // 0x1401a6d20: xor r11, rax
    r11 = t165;

    // 0x1401a6d23: imul r11, rax
    r11 = t166;

    // 0x1401a6d27: mov rcx, r11
    rcx = v10773;

    // 0x1401a6d2a: shr rcx, 0x3c
    rcx = t167;

    // 0x1401a6d2e: mov r15, r11
    r15 = v10773;

    // 0x1401a6d31: shr r15, 0x20
    r15 = t168;

    // 0x1401a6d35: shr r15, cl
    r15 = t169;

    // 0x1401a6d42: xor rcx, rdi
    rcx = t170;

    // 0x1401a6d45: xor r15, r11
    r15 = t171;

    // 0x1401a6d48: imul r15, rax
    r15 = t172;

    // 0x1401a6d4c: xor r15, r8
    r15 = t173;

    // 0x1401a6d59: xor rax, r15
    rax = t174;

    // 0x1401a6d5c: or rax, rcx
    rax = t175;

    // 0x1401a6d69: mov r11, r13
    r11 = v10653;

    // 0x1401a6d6c: xor r11, rdi
    r11 = t176;

    // 0x1401a6d6f: imul r11, rdi
    r11 = t177;

    // 0x1401a6d73: mov rcx, r11
    rcx = v10856;

    // 0x1401a6d76: shr rcx, 0x3c
    rcx = t178;

    // 0x1401a6d7a: mov r15, r11
    r15 = v10856;

    // 0x1401a6d7d: shr r15, 0x20
    r15 = t179;

    // 0x1401a6d81: shr r15, cl
    r15 = t180;

    // 0x1401a6d84: xor r15, r11
    r15 = t181;

    // 0x1401a6d87: imul r15, rdi
    r15 = t182;

    // 0x1401a6d8b: xor r15, r8
    r15 = t183;

    // 0x1401a6d98: xor rcx, r15
    rcx = t184;

    // 0x1401a6d9b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8531;

    // 0x1401a6da1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8707;

    // 0x1401a6db6: or rcx, rax
    rcx = t185;

    // 0x1401a6db9: sete dil
    rdi = t186;

    // 0x1401a6dbd: mov rax, rdi
    rax = v10956;

    // 0x1401a6dca: mov r15, r13
    r15 = v10653;

    // 0x1401a6dcd: xor r15, r11
    r15 = t187;

    // 0x1401a6dd0: imul r15, r11
    r15 = t188;

    // 0x1401a6dd4: mov rcx, r15
    rcx = v10971;

    // 0x1401a6dd7: shr rcx, 0x3c
    rcx = t189;

    // 0x1401a6ddb: mov rdi, r15
    rdi = v10971;

    // 0x1401a6dde: shr rdi, 0x20
    rdi = t190;

    // 0x1401a6de2: shr rdi, cl
    rdi = t191;

    // 0x1401a6de7: mov rdx, rax
    rdx = v11000;

    // 0x1401a6dea: xor rdi, r15
    rdi = t192;

    // 0x1401a6ded: imul rdi, r11
    rdi = t193;

    // 0x1401a6df1: xor rdi, r8
    rdi = t194;

    // 0x1401a6df4: mov rcx, rdi
    rcx = v11020;

    // 0x1401a6df7: sub rcx, rsi
    rcx = t195;

    // 0x1401a6dfa: sub rcx, r9
    rcx = v11029;

    // 0x1401a6dfd: sub rcx, rbx
    rcx = v11037;

    // 0x1401a6e0a: add r8, rcx
    r8 = t196;

    // 0x1401a6e0d: add rsi, qword ptr [rbp - 0x88]
    rsi = t197;

    // 0x1401a6e14: add rsi, r9
    rsi = v11063;

    // 0x1401a6e17: add rsi, rbx
    rsi = v11071;

    // 0x1401a6e24: add rax, rsi
    rax = t198;

    // 0x1401a6e2b: add rax, r8
    rax = v11089;

    // 0x1401a6e5f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9110;

    // 0x1401a6e66: imul rsi, rcx
    rsi = t199;

    // 0x1401a6e6a: mov rax, qword ptr [rbp - 0x28]
    rax = v8916;

    // 0x1401a6e6e: add rsi, rax
    rsi = t200;

    // 0x1401a6e71: add rax, rcx
    rax = t201;

    // 0x1401a6e85: imul r9, qword ptr [rbp - 0x20]
    r9 = t202;

    // 0x1401a6e8a: mov r15, r10
    r15 = v10530;

    // 0x1401a6e94: mov rcx, r10
    rcx = v10530;

    // 0x1401a6e97: or rcx, r14
    rcx = v10378;

    // 0x1401a6e9e: sub rsi, r9
    rsi = t203;

    // 0x1401a6ea5: sub rax, r9
    rax = t204;

    // 0x1401a6ea8: sub rax, rsi
    rax = v11229;

    // 0x1401a6eab: add r9, r8
    r9 = t205;

    // 0x1401a6eae: add r9, rsi
    r9 = v11245;

    // 0x1401a6eb1: mov rsi, rdx
    rsi = v11007;

    // 0x1401a6ebb: mov r10, rdx
    r10 = v11007;

    // 0x1401a6ebe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10925;

    // 0x1401a6ec2: or r10, rdx
    r10 = v11276;

    // 0x1401a6ec9: add r9, rax
    r9 = v11253;

    // 0x1401a6ed6: mov rax, qword ptr [rbp - 0x68]
    rax = v8531;

    // 0x1401a6edd: sub r13, r11
    r13 = t206;

    // 0x1401a6eea: add rbx, r13
    rbx = t207;

    // 0x1401a6efa: or r14, rdx
    r14 = v11276;

    // 0x1401a6efd: or r14, rsi
    r14 = v11261;

    // 0x1401a6f00: or r14, r15
    r14 = v11184;

    // 0x1401a6f07: add r13, rbx
    r13 = v11328;

    // 0x1401a6f0c: mov r15, rax
    r15 = v11299;

    // 0x1401a6f11: mov rax, qword ptr [rbp - 0xf0]
    rax = v9136;

    // 0x1401a6f18: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10012;

    // 0x1401a6f1f: sub rax, rdx
    rax = v11375;

    // 0x1401a6f27: mov r11, qword ptr [rbp - 0xa0]
    r11 = v10499;

    // 0x1401a6f35: mov r11, qword ptr [rbp - 0xe0]
    r11 = v7781;

    // 0x1401a6f3c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11101;

    // 0x1401a6f4b: mov r13, r11
    r13 = v11405;

    // 0x1401a6f4e: setne r9b
    r9 = t208;

    // 0x1401a6f52: or r9b, cl
    r9 = t208;

    // 0x1401a6f55: and r9b, bl
    r9 = t208;

    // 0x1401a6f5c: or r9, r10
    r9 = v11460;

    // 0x1401a6f5f: imul rax, r9
    rax = v11379;

    // 0x1401a6f63: add rax, rdx
    rax = v11469;

    // 0x1401a6f6a: mov rax, qword ptr [rbp - 0x78]
    rax = v9047;

    // 0x1401a6f6e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10067;

    // 0x1401a6f72: sub rax, rcx
    rax = t209;

    // 0x1401a6f75: add r8, rcx
    r8 = t210;

    // 0x1401a6f78: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10094;

    // 0x1401a6f7c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11199;

    // 0x1401a6f84: sub rax, rcx
    rax = v11496;

    // 0x1401a6f87: add r8, rcx
    r8 = v11504;

    // 0x1401a6f8e: add r8, rax
    r8 = v11528;

    // 0x1401a6f95: mov rax, qword ptr [rbp - 0x70]
    rax = v9149;

    // 0x1401a6f99: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9997;

    // 0x1401a6f9d: sub rax, rcx
    rax = v11559;

    // 0x1401a6fa0: imul rax, r9
    rax = v11563;

    // 0x1401a6fa4: add rax, rcx
    rax = v11571;

    // 0x1401a6fbd: imul r8, r9
    r8 = v11596;

    // 0x1401a6fd9: mov rax, qword ptr [rbp - 0x108]
    rax = v8937;

    // 0x1401a6fe0: imul r8, rax
    r8 = t211;

    // 0x1401a6fe4: mov r11, qword ptr [rbp - 0x100]
    r11 = v8956;

    // 0x1401a6feb: imul r11, r9
    r11 = v11631;

    // 0x1401a6fef: add r11, r8
    r11 = t212;

    // 0x1401a6ff9: mov r8, qword ptr [rbp - 0xf8]
    r8 = v9162;

    // 0x1401a7000: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10027;

    // 0x1401a7004: sub r8, rcx
    r8 = v11656;

    // 0x1401a7007: imul r8, r9
    r8 = v11660;

    // 0x1401a700b: add r8, rcx
    r8 = v11668;

    // 0x1401a7015: mov r11, r14
    r11 = v11350;

    // 0x1401a7018: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10045;

    // 0x1401a701c: or r11, rcx
    r11 = v11693;

    // 0x1401a701f: imul r11, qword ptr [rbp - 0x118]
    r11 = t213;

    // 0x1401a7038: add r11, r8
    r11 = v11702;

    // 0x1401a7042: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9967;

    // 0x1401a7049: sub rax, rdx
    rax = v11625;

    // 0x1401a704c: imul rax, r9
    rax = v11737;

    // 0x1401a7050: add rax, rdx
    rax = v11745;

    // 0x1401a7067: mov rax, qword ptr [rbp - 0x110]
    rax = v9175;

    // 0x1401a706e: sub rax, r9
    rax = t214;

    // 0x1401a707b: add rax, r11
    rax = t215;

    // 0x1401a707e: mov rbx, rax
    rbx = v11789;

    // 0x1401a7081: imul rbx, rcx
    rbx = t216;

    // 0x1401a7085: add r9, rbx
    r9 = t217;

    // 0x1401a7088: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9982;

    // 0x1401a708c: sub rdx, r9
    rdx = t218;

    // 0x1401a708f: add rdx, r11
    rdx = t219;

    // 0x1401a7092: sub rax, rbx
    rax = t220;

    // 0x1401a7099: sub rax, rdx
    rax = v11829;

    // 0x1401a709c: add rdx, r9
    rdx = v11803;

    // 0x1401a70a9: add r9, rdx
    r9 = t221;

    // 0x1401a70b0: add r9, rax
    r9 = v11859;

    // 0x1401a70c2: add r14, r8
    r14 = v11708;

    // 0x1401a70cc: mov r11, qword ptr [rbp - 0x88]
    r11 = v9097;

    // 0x1401a70d3: add r12, r11
    r12 = t222;

    // 0x1401a70d6: mov rax, qword ptr [rbp - 0x38]
    rax = v10286;

    // 0x1401a70da: sub rax, r12
    rax = t223;

    // 0x1401a70e7: add rdx, rax
    rdx = t224;

    // 0x1401a70fb: sub r8, r12
    r8 = t225;

    // 0x1401a70fe: sub r8, rdx
    r8 = v11956;

    // 0x1401a710b: add r9, r8
    r9 = t226;

    // 0x1401a710e: add rdx, r12
    rdx = v11915;

    // 0x1401a711b: add r8, rdx
    r8 = t227;

    // 0x1401a7122: add r8, r9
    r8 = v11992;

    // 0x1401a7139: mov rbx, qword ptr [rbp - 0x130]
    rbx = v8803;

    // 0x1401a7143: mov r9, r11
    r9 = v12034;

    // 0x1401a7168: add r9, rdi
    r9 = t228;

    // 0x1401a716b: sub r9, r11
    r9 = v12076;

    // 0x1401a7178: add rax, r9
    rax = t229;

    // 0x1401a7183: add r11, rdx
    r11 = v12025;

    // 0x1401a7193: add rdx, rax
    rdx = v12116;

    // 0x1401a71b3: add r8, rax
    r8 = v12046;

    // 0x1401a71c7: imul rax, rcx
    rax = t230;

    // 0x1401a71d5: imul rdx, rcx
    rdx = t231;

    // 0x1401a71e3: add rdi, rdx
    rdi = t232;

    // 0x1401a71ea: sub rdx, rdi
    rdx = v12184;

    // 0x1401a71f7: add r8, rdx
    r8 = t233;

    // 0x1401a71fe: add rax, rbx
    rax = t234;

    // 0x1401a7201: add rax, rdi
    rax = v12224;

    // 0x1401a7204: add rax, r8
    rax = v12232;

    // 0x1401a7211: add rdx, rax
    rdx = t235;

    // 0x1401a7214: add rdx, qword ptr [rbp - 0x10]
    rdx = t236;

    // 0x1401a7218: mov r12, r13
    r12 = v11442;

    // 0x1401a7222: pop rbp
    rbp = v8502;

    // 0x140421ebe: mov rsp, r12
    rsp = v12266;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11289;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11361;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11473;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11540;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11575;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11637;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11672;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11716;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11749;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11871;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11894;

    // 0x14038d0ae: pop rax
    rax = v12406;

    // 0x14038d0c9: pop rax
    rax = v12645;

    // 0x14038d18b: pop rbx
    rbx = v12344;

    // 0x14038d18c: pop rax
    rax = v12692;

    // 0x1410238f1: mov rax, qword ptr [r12]
    rax = v13041;

    // 0x142616a40: mov rbp, rsp
    rbp = v13147;

    // 0x142616a4a: mov r14, qword ptr [r12 + 0xa8]
    r14 = v12679;

    // 0x142616a52: mov r11, qword ptr [r12 + 0xc0]
    r11 = v12754;

    // 0x142616a5a: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v13108;

    // 0x142616a62: mov rdi, r12
    rdi = v13037;

    // 0x142616a79: mov r8, rcx
    r8 = v13186;

    // 0x142616a7f: mov rax, r8
    rax = v13190;

    // 0x142616ad4: setb bl
    rbx = t237;

    // 0x142616ada: or bl, sil
    rbx = t237;

    // 0x142616ae8: add r12, r9
    r12 = v13297;

    // 0x142616b13: mov rbx, r11
    rbx = v13171;

    // 0x142616b1d: add r13, r9
    r13 = v13355;

    // 0x142616b3b: mov r9, rcx
    r9 = v13186;

    // 0x142616b7d: imul rdx, r10
    rdx = v13435;

    // 0x142616b8b: mov rdx, r14
    rdx = v13169;

    // 0x142616bbe: imul r8, rax
    r8 = v13548;

    // 0x142616bd6: add r13, r8
    r13 = v13573;

    // 0x142616c13: mov rbx, rdx
    rbx = v13653;

    // 0x142616c1a: mov rcx, qword ptr [rdi + 0x48]
    rcx = v12304;

    // 0x142616c28: mov r11, rcx
    r11 = v13667;

    // 0x142616c2b: mov r14, rcx
    r14 = v13667;

    // 0x142616c35: mov rcx, r11
    rcx = v13682;

    // 0x142616c3c: mov rdx, r11
    rdx = v13682;

    // 0x142616c43: shr rdx, cl
    rdx = v13697;

    // 0x142616c46: add rbx, r8
    rbx = v13661;

    // 0x142616c61: mov r10, r14
    r10 = v13673;

    // 0x142616c6b: mov rcx, r10
    rcx = v13752;

    // 0x142616c72: mov r11, r10
    r11 = v13752;

    // 0x142616c79: shr r11, cl
    r11 = v13767;

    // 0x142616c9d: mov rbx, r14
    rbx = v13673;

    // 0x142616ca7: mov rcx, rbx
    rcx = v13820;

    // 0x142616cae: mov r8, rbx
    r8 = v13820;

    // 0x142616ccc: mov rbx, r14
    rbx = v13673;

    // 0x142616ccf: mov r12, r14
    r12 = v13673;

    // 0x142616ce0: mov rcx, rbx
    rcx = v13891;

    // 0x142616ce7: mov r14, rbx
    r14 = v13891;

    // 0x142616d47: mov r11, r12
    r11 = v13871;

    // 0x142616d51: mov rcx, r11
    rcx = v14027;

    // 0x142616d58: mov r14, r11
    r14 = v14027;

    // 0x142616d7e: mov r12, qword ptr [rdi + 0xf0]
    r12 = v12770;

    // 0x142616d8f: mov r14, r12
    r14 = v14093;

    // 0x142616d99: mov rcx, r14
    rcx = v14106;

    // 0x142616da0: mov r8, r14
    r8 = v14106;

    // 0x142616dc1: mov rbx, r12
    rbx = v14093;

    // 0x142616dcb: mov rcx, rbx
    rcx = v14168;

    // 0x142616dd2: mov r10, rbx
    r10 = v14168;

    // 0x142616dd9: shr r10, cl
    r10 = v14183;

    // 0x142616df0: mov rbx, r12
    rbx = v14093;

    // 0x142616dfa: mov rcx, rbx
    rcx = v14226;

    // 0x142616e01: mov r14, rbx
    r14 = v14226;

    // 0x142616e08: shr r14, cl
    r14 = v14241;

    // 0x142616e3b: mov r9, r15
    r9 = v13173;

    // 0x142616e58: sub r10, rdx
    r10 = v14337;

    // 0x142616e5b: imul r10, rbx
    r10 = v14339;

    // 0x142616e6f: mov r14, r12
    r14 = v14093;

    // 0x142616e80: mov rcx, r14
    rcx = v14382;

    // 0x142616e87: mov r15, r14
    r15 = v14382;

    // 0x142616eb7: mov r14, rcx
    r14 = v14452;

    // 0x142616ec8: mov r11, r12
    r11 = v14093;

    // 0x142616ed2: mov rcx, r11
    rcx = v14483;

    // 0x142616ed9: mov rbx, r11
    rbx = v14483;

    // 0x142616eed: add r10, rdx
    r10 = v14347;

    // 0x142616f04: add rax, r10
    rax = v14530;

    // 0x142616f07: mov r15, rax
    r15 = v14560;

    // 0x142616f0a: mov rcx, qword ptr [rdi + 0x100]
    rcx = v12330;

    // 0x142616f11: mov r12, rdi
    r12 = v13175;

    // 0x142616f22: imul rax, rcx
    rax = t238;

    // 0x142616f30: mov r8, rax
    r8 = v14587;

    // 0x142616f33: mov rbx, rax
    rbx = v14587;

    // 0x142616f36: xor r8, rdx
    r8 = t239;

    // 0x142616f39: imul r8, rdx
    r8 = t240;

    // 0x142616f3d: mov rcx, r8
    rcx = v14604;

    // 0x142616f40: shr rcx, 0x3c
    rcx = t241;

    // 0x142616f44: mov rax, r8
    rax = v14604;

    // 0x142616f47: shr rax, 0x20
    rax = t242;

    // 0x142616f4b: shr rax, cl
    rax = t243;

    // 0x142616f58: mov r11, rbx
    r11 = v14595;

    // 0x142616f5b: mov r14, rbx
    r14 = v14595;

    // 0x142616f5e: xor r11, r10
    r11 = t244;

    // 0x142616f61: imul r11, r10
    r11 = t245;

    // 0x142616f65: mov rcx, r11
    rcx = v14646;

    // 0x142616f68: shr rcx, 0x3c
    rcx = t246;

    // 0x142616f6c: mov rbx, r11
    rbx = v14646;

    // 0x142616f6f: shr rbx, 0x20
    rbx = t247;

    // 0x142616f73: shr rbx, cl
    rbx = t248;

    // 0x142616f76: xor rax, r8
    rax = t249;

    // 0x142616f79: imul rax, rdx
    rax = t250;

    // 0x142616f7d: xor rbx, r11
    rbx = t251;

    // 0x142616f80: imul rbx, r10
    rbx = t252;

    // 0x142616f84: xor rbx, rax
    rbx = t253;

    // 0x142616f91: xor rdx, rbx
    rdx = t254;

    // 0x142616f9e: mov r10, r14
    r10 = v14637;

    // 0x142616fa1: xor r10, r8
    r10 = t255;

    // 0x142616fa4: imul r10, r8
    r10 = t256;

    // 0x142616fa8: mov rcx, r10
    rcx = v14724;

    // 0x142616fab: shr rcx, 0x3c
    rcx = t257;

    // 0x142616faf: mov r11, r10
    r11 = v14724;

    // 0x142616fb2: shr r11, 0x20
    r11 = t258;

    // 0x142616fb6: shr r11, cl
    r11 = t259;

    // 0x142616fb9: xor r11, r10
    r11 = t260;

    // 0x142616fbc: imul r11, r8
    r11 = t261;

    // 0x142616fc0: xor r11, rax
    r11 = t262;

    // 0x142616fcd: xor rcx, r11
    rcx = t263;

    // 0x142616fef: mov rbx, rdi
    rbx = v14812;

    // 0x142616ff2: or rcx, rdx
    rcx = t264;

    // 0x142616ff5: sete dl
    rdx = t265;

    // 0x142617002: mov r10, r14
    r10 = v14637;

    // 0x14261700c: xor r10, r8
    r10 = t266;

    // 0x14261700f: imul r10, r8
    r10 = t267;

    // 0x142617013: mov rcx, r10
    rcx = v14849;

    // 0x142617016: shr rcx, 0x3c
    rcx = t268;

    // 0x14261701a: mov r11, r10
    r11 = v14849;

    // 0x14261701d: shr r11, 0x20
    r11 = t269;

    // 0x142617021: shr r11, cl
    r11 = t270;

    // 0x142617024: and dl, sil
    rdx = t271;

    // 0x142617027: xor r11, r10
    r11 = t272;

    // 0x14261702a: imul r11, r8
    r11 = t273;

    // 0x14261702e: xor r11, rax
    r11 = t274;

    // 0x142617044: sete r9b
    r9 = t275;

    // 0x14261705c: mov rsi, r14
    rsi = v14637;

    // 0x14261705f: xor rsi, rdx
    rsi = t276;

    // 0x142617062: imul rsi, rdx
    rsi = t277;

    // 0x142617066: mov rcx, rsi
    rcx = v14948;

    // 0x142617069: shr rcx, 0x3c
    rcx = t278;

    // 0x14261706d: mov r8, rsi
    r8 = v14948;

    // 0x142617070: shr r8, 0x20
    r8 = t279;

    // 0x142617074: shr r8, cl
    r8 = t280;

    // 0x142617077: xor r8, rsi
    r8 = t281;

    // 0x14261707a: imul r8, rdx
    r8 = t282;

    // 0x14261707e: xor r8, rax
    r8 = t283;

    // 0x142617088: mov rax, r8
    rax = v14988;

    // 0x14261708b: sub rax, r15
    rax = t284;

    // 0x14261708e: mov rdi, r15
    rdi = v14568;

    // 0x142617095: sub rax, rbx
    rax = v15008;

    // 0x1426170a6: add r8, rax
    r8 = t285;

    // 0x1426170a9: mov r13, qword ptr [r12 + 0x88]
    r13 = v12314;

    // 0x1426170bb: mov r10, r13
    r10 = v15058;

    // 0x1426170be: xor r10, rdx
    r10 = t286;

    // 0x1426170c1: imul r10, rdx
    r10 = t287;

    // 0x1426170c5: mov rcx, r10
    rcx = v15071;

    // 0x1426170c8: shr rcx, 0x3c
    rcx = t288;

    // 0x1426170cc: mov rsi, r10
    rsi = v15071;

    // 0x1426170cf: shr rsi, 0x20
    rsi = t289;

    // 0x1426170d3: shr rsi, cl
    rsi = t290;

    // 0x1426170e0: mov r14, r13
    r14 = v15058;

    // 0x1426170e3: xor r14, r11
    r14 = t291;

    // 0x1426170e6: imul r14, r11
    r14 = t292;

    // 0x1426170ea: mov rcx, r14
    rcx = v15111;

    // 0x1426170ed: shr rcx, 0x3c
    rcx = t293;

    // 0x1426170f1: mov r15, r14
    r15 = v15111;

    // 0x1426170f4: shr r15, 0x20
    r15 = t294;

    // 0x1426170f8: shr r15, cl
    r15 = t295;

    // 0x1426170fb: xor rsi, r10
    rsi = t296;

    // 0x1426170fe: imul rsi, rdx
    rsi = t297;

    // 0x142617102: xor r15, r14
    r15 = t298;

    // 0x142617105: imul r15, r11
    r15 = t299;

    // 0x142617109: xor r15, rsi
    r15 = t300;

    // 0x142617116: xor rdx, r15
    rdx = t301;

    // 0x142617123: mov r11, r13
    r11 = v15058;

    // 0x142617126: xor r11, r10
    r11 = t302;

    // 0x142617129: imul r11, r10
    r11 = t303;

    // 0x14261712d: mov rcx, r11
    rcx = v15189;

    // 0x142617130: shr rcx, 0x3c
    rcx = t304;

    // 0x142617134: mov r14, r11
    r14 = v15189;

    // 0x142617137: shr r14, 0x20
    r14 = t305;

    // 0x14261713b: shr r14, cl
    r14 = t306;

    // 0x14261713e: xor r14, r11
    r14 = t307;

    // 0x142617141: imul r14, r10
    r14 = t308;

    // 0x142617145: xor r14, rsi
    r14 = t309;

    // 0x142617152: xor r11, r14
    r11 = t310;

    // 0x14261715f: mov r14, r13
    r14 = v15058;

    // 0x142617162: xor r14, r10
    r14 = t311;

    // 0x142617165: imul r14, r10
    r14 = t312;

    // 0x142617169: mov rcx, r14
    rcx = v15256;

    // 0x14261716c: shr rcx, 0x3c
    rcx = t313;

    // 0x142617170: mov r15, r14
    r15 = v15256;

    // 0x142617173: shr r15, 0x20
    r15 = t314;

    // 0x142617177: shr r15, cl
    r15 = t315;

    // 0x14261717a: or r11, rdx
    r11 = t316;

    // 0x14261717d: xor r15, r14
    r15 = t317;

    // 0x142617180: imul r15, r10
    r15 = t318;

    // 0x142617184: xor r15, rsi
    r15 = t319;

    // 0x142617191: xor rcx, r15
    rcx = t320;

    // 0x142617198: mov r15, qword ptr [rbp - 0x88]
    r15 = v13173;

    // 0x1426171a2: mov r14, qword ptr [rbp - 0x28]
    r14 = v13474;

    // 0x1426171ad: add rax, rdi
    rax = v15016;

    // 0x1426171c8: or rcx, r11
    rcx = t321;

    // 0x1426171d2: mov rdx, qword ptr [r12]
    rdx = v13074;

    // 0x1426171dd: mov rcx, qword ptr [r12 + 8]
    rcx = v12294;

    // 0x1426171e6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v12300;

    // 0x1426171ef: mov r11, qword ptr [r12 + 0x50]
    r11 = v12306;

    // 0x1426171f4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v12380;

    // 0x142617200: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v12328;

    // 0x14261720f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v12767;

    // 0x14261721e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v12346;

    // 0x14261722d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v12350;

    // 0x14261723c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v13093;

    // 0x142617255: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13305;

    // 0x142617262: sete bl
    rbx = t322;

    // 0x142617272: mov r12, r13
    r12 = v15058;

    // 0x142617275: xor r12, r9
    r12 = t323;

    // 0x142617278: imul r12, r9
    r12 = t324;

    // 0x14261727c: mov rcx, r12
    rcx = v15538;

    // 0x14261727f: shr rcx, 0x3c
    rcx = t325;

    // 0x142617283: mov r14, r12
    r14 = v15538;

    // 0x142617286: shr r14, 0x20
    r14 = t326;

    // 0x14261728a: shr r14, cl
    r14 = t327;

    // 0x14261728d: xor r14, r12
    r14 = t328;

    // 0x142617290: imul r14, r9
    r14 = t329;

    // 0x142617294: xor r14, rsi
    r14 = t330;

    // 0x14261729e: sub r14, qword ptr [rbp - 0x38]
    r14 = t331;

    // 0x1426172a2: sub r14, qword ptr [rbp - 0x20]
    r14 = v15596;

    // 0x1426172a6: sub r14, r8
    r14 = v15604;

    // 0x1426172a9: sub r14, r10
    r14 = v15612;

    // 0x1426172b6: add rsi, r14
    rsi = t332;

    // 0x1426172bc: add rax, r10
    rax = v15638;

    // 0x1426172bf: mov r10, rbx
    r10 = v15520;

    // 0x1426172d7: add rax, rsi
    rax = v15673;

    // 0x1426172e7: mov rsi, rdi
    rsi = v15514;

    // 0x1426172ed: mov rdx, qword ptr [rbp - 0x78]
    rdx = v15404;

    // 0x1426172f1: mov rcx, rdx
    rcx = v15726;

    // 0x1426172f4: sub rcx, rsi
    rcx = v15728;

    // 0x142617305: mov r14, r12
    r14 = v15749;

    // 0x142617308: or r14, qword ptr [rbp - 0x18]
    r14 = v14452;

    // 0x14261730c: mov r9, rcx
    r9 = v15730;

    // 0x142617317: add rsi, r9
    rsi = v15767;

    // 0x14261731a: mov r8, r11
    r8 = v15430;

    // 0x14261731d: sub r8, rsi
    r8 = v15790;

    // 0x142617325: add r9, r8
    r9 = v15800;

    // 0x142617328: sub rcx, r9
    rcx = v15730;

    // 0x142617335: imul r11, r9
    r11 = t333;

    // 0x142617339: mov rax, rdx
    rax = v15726;

    // 0x14261733c: imul rax, r9
    rax = t334;

    // 0x142617340: sub r11, rsi
    r11 = v15822;

    // 0x142617343: sub rax, rsi
    rax = v15828;

    // 0x142617346: add rsi, r8
    rsi = v15800;

    // 0x142617349: sub r11, r8
    r11 = v15832;

    // 0x14261734c: sub rax, r8
    rax = v15840;

    // 0x14261734f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v14919;

    // 0x142617357: add rsi, r11
    rsi = v15874;

    // 0x14261735a: sub rcx, r11
    rcx = v15812;

    // 0x14261735d: sub rax, r11
    rax = v15864;

    // 0x142617360: mov rdx, qword ptr [rbp - 0x58]
    rdx = v15356;

    // 0x142617368: add rsi, rcx
    rsi = v15904;

    // 0x14261736b: sub rax, rcx
    rax = v15894;

    // 0x142617372: add rax, rsi
    rax = v15908;

    // 0x142617383: and rcx, r13
    rcx = t335;

    // 0x142617386: add rcx, rcx
    rcx = t336;

    // 0x142617393: add r8, r13
    r8 = t337;

    // 0x142617396: mov r9, r8
    r9 = v15966;

    // 0x142617399: sub r8, rcx
    r8 = t338;

    // 0x1426173a6: mov r10, r13
    r10 = v15058;

    // 0x1426173a9: and r10, rax
    r10 = t339;

    // 0x1426173ac: and r9, rax
    r9 = t340;

    // 0x1426173af: mov rsi, r13
    rsi = v15058;

    // 0x1426173b2: shr rsi, 0x24
    rsi = t341;

    // 0x1426173b6: mov r11, r13
    r11 = v15058;

    // 0x1426173b9: shr r11, 0x23
    r11 = t342;

    // 0x1426173bd: and r11d, 0x658efd
    r11 = t343;

    // 0x1426173c7: adc esi, 0
    rsi = t344;

    // 0x1426173ca: and r8, rax
    r8 = t345;

    // 0x1426173d0: sbb esi, r11d
    rsi = t346;

    // 0x1426173d3: add esi, 0x832c77e
    rsi = t347;

    // 0x1426173d9: shl rsi, 0x24
    rsi = t348;

    // 0x1426173dd: or rsi, r8
    rsi = t349;

    // 0x1426173e0: mov rax, qword ptr [rbp - 0x60]
    rax = v15417;

    // 0x1426173e4: sub rax, rsi
    rax = t350;

    // 0x1426173f8: sub r9, rsi
    r9 = t351;

    // 0x1426173fb: sub r9, r14
    r9 = v16115;

    // 0x142617408: add r10, r9
    r10 = t352;

    // 0x14261740b: sub rax, r14
    rax = v16094;

    // 0x14261740e: lea r8, [r14 + rsi]
    r8 = v16085;

    // 0x142617412: mov rcx, rbx
    rcx = v15872;

    // 0x142617415: mov r11, qword ptr [rbp - 0x70]
    r11 = v14799;

    // 0x142617419: or rcx, r11
    rcx = v16153;

    // 0x142617424: add r8, r10
    r8 = v16149;

    // 0x142617427: sub rax, r10
    rax = v16141;

    // 0x14261742a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v15520;

    // 0x14261742e: mov r9, rbx
    r9 = v16193;

    // 0x142617431: or r9, rdx
    r9 = v15902;

    // 0x14261743c: add rax, r8
    rax = v16177;

    // 0x14261744d: mov r15, qword ptr [rbp - 0x100]
    r15 = v13169;

    // 0x142617458: mov r14, qword ptr [rbp - 0xd8]
    r14 = v13673;

    // 0x14261748f: add rcx, r14
    rcx = v16246;

    // 0x142617492: add r9, rax
    r9 = v16258;

    // 0x142617499: add rcx, r9
    rcx = v16282;

    // 0x14261749c: sub rax, r9
    rax = v16272;

    // 0x1426174a3: add rax, rcx
    rax = v16302;

    // 0x1426174ad: sub r13, rsi
    r13 = t353;

    // 0x1426174b0: or r12, r11
    r12 = v16153;

    // 0x1426174b3: or r12, rdx
    r12 = v15902;

    // 0x1426174b6: or r12, qword ptr [rbp - 0x18]
    r12 = v14452;

    // 0x1426174ba: or r12, rbx
    r12 = v16193;

    // 0x1426174bd: mov r9, qword ptr [rbp - 0x68]
    r9 = v14919;

    // 0x1426174c1: or r12, r9
    r12 = v16377;

    // 0x1426174c8: add r12, rsi
    r12 = v16085;

    // 0x1426174f6: add rdx, r15
    rdx = v16240;

    // 0x1426174fd: mov rsi, rdi
    rsi = v15514;

    // 0x142617500: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v15471;

    // 0x142617507: or rsi, rcx
    rsi = v16476;

    // 0x14261750a: lea rax, [rdi + rcx]
    rax = v16476;

    // 0x14261750e: mov r9, rax
    r9 = v16485;

    // 0x142617514: mov rsi, rdi
    rsi = v15514;

    // 0x142617524: and r9, rdx
    r9 = t354;

    // 0x14261752b: shr rcx, 0x24
    rcx = t355;

    // 0x142617531: or ebx, ecx
    rbx = t356;

    // 0x142617536: adc edi, ecx
    rdi = t357;

    // 0x14261753e: sbb edi, ebx
    rdi = t358;

    // 0x14261754a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v13376;

    // 0x142617556: shl rdi, 0x24
    rdi = t359;

    // 0x14261755a: or rdi, rax
    rdi = v16597;

    // 0x142617564: mov rdx, qword ptr [rbp - 0x50]
    rdx = v15432;

    // 0x142617568: sub rdx, rdi
    rdx = t360;

    // 0x14261756b: mov rax, rdx
    rax = v16624;

    // 0x14261756e: mov r11, qword ptr [rbp - 0x20]
    r11 = v15758;

    // 0x142617576: sub r8, rdi
    r8 = t361;

    // 0x142617579: lea rcx, [rax + rdi]
    rcx = v16604;

    // 0x14261757d: sub r8, rax
    r8 = v16640;

    // 0x142617580: sub rdx, rax
    rdx = v16624;

    // 0x142617583: mov r13, qword ptr [rbp - 8]
    r13 = v16155;

    // 0x14261758b: add rcx, r8
    rcx = v16648;

    // 0x14261758e: sub rdx, r8
    rdx = v16658;

    // 0x142617596: add rdx, rcx
    rdx = v16672;

    // 0x1426175a7: mov rax, qword ptr [rbp - 0xd0]
    rax = v14093;

    // 0x1426175bf: mov r15, rax
    r15 = v16713;

    // 0x1426175d0: mov rsi, rax
    rsi = v16730;

    // 0x1426175d6: mov r8, rax
    r8 = v16741;

    // 0x1426175ed: mov r12, qword ptr [rbp - 0x88]
    r12 = v13173;

    // 0x14261760c: sub r10, rdi
    r10 = v16779;

    // 0x14261760f: mov r11, r10
    r11 = v16787;

    // 0x142617626: mov rax, rcx
    rax = v16721;

    // 0x14261762c: add rax, r8
    rax = v16821;

    // 0x14261764d: mov rcx, rsi
    rcx = v16861;

    // 0x142617653: mov r8, rax
    r8 = v16826;

    // 0x14261767e: mov r8, rsi
    r8 = v16865;

    // 0x142617694: mov rcx, qword ptr [rbp - 0x128]
    rcx = v13500;

    // 0x14261769b: mov r14, qword ptr [rbp - 0xb8]
    r14 = v15445;

    // 0x1426176ac: mov r14, rdx
    r14 = v16985;

    // 0x1426176ca: add rdi, rbx
    rdi = v16764;

    // 0x1426176cd: sub rax, r9
    rax = v17015;

    // 0x1426176d0: sub r10, r9
    r10 = v17023;

    // 0x1426176d3: add rdi, r9
    rdi = v17031;

    // 0x1426176db: sub r10, rax
    r10 = v17047;

    // 0x1426176de: add rdi, rax
    rdi = v17055;

    // 0x1426176f3: add r9, r10
    r9 = v17085;

    // 0x1426176f6: mov r10, qword ptr [rbp - 0x18]
    r10 = v14452;

    // 0x1426176fa: or r10, qword ptr [rbp - 0x108]
    r10 = v14319;

    // 0x14261772d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14570;

    // 0x142617731: mov r11, rcx
    r11 = v17163;

    // 0x142617734: mov r13, qword ptr [rbp - 0xc0]
    r13 = v15497;

    // 0x14261773b: sub r11, r13
    r11 = t362;

    // 0x14261773e: imul r10, r11
    r10 = v17169;

    // 0x142617742: add r13, r10
    r13 = t363;

    // 0x142617745: mov rdi, qword ptr [rbp - 0x90]
    rdi = v14637;

    // 0x14261774c: sub rdi, r13
    rdi = t364;

    // 0x142617754: add r13, rdi
    r13 = v17181;

    // 0x142617757: sub rcx, r14
    rcx = t365;

    // 0x142617778: mov rsi, rax
    rsi = v17260;

    // 0x142617782: mov rcx, rsi
    rcx = v17278;

    // 0x142617789: mov r8, rsi
    r8 = v17278;

    // 0x142617793: mov rcx, qword ptr [rbp - 0x130]
    rcx = v13711;

    // 0x14261779a: mov rbx, qword ptr [rbp - 0x120]
    rbx = v13958;

    // 0x1426177a1: mov r15, qword ptr [rbp - 0x118]
    r15 = v13985;

    // 0x1426177bd: mov rbx, rax
    rbx = v17260;

    // 0x1426177c7: mov rcx, rbx
    rcx = v17346;

    // 0x1426177ce: mov rdx, rbx
    rdx = v17346;

    // 0x1426177f9: mov rbx, rax
    rbx = v17260;

    // 0x142617803: mov rcx, rbx
    rcx = v17413;

    // 0x14261780a: mov r15, rbx
    r15 = v17413;

    // 0x142617844: mov rcx, rax
    rcx = v17494;

    // 0x14261784b: mov r8, rax
    r8 = v17494;

    // 0x14261786e: mov r15, qword ptr [rbp - 0x38]
    r15 = v15681;

    // 0x142617872: mov r12, qword ptr [rbp - 0xc8]
    r12 = v14572;

    // 0x14261787d: mov rax, qword ptr [rbp - 0x78]
    rax = v15928;

    // 0x142617886: mov rax, qword ptr [rbp - 0x60]
    rax = v16219;

    // 0x14261788f: mov rax, qword ptr [rbp - 0xb0]
    rax = v16322;

    // 0x14261789b: mov rax, qword ptr [rbp - 0xa8]
    rax = v16390;

    // 0x1426178aa: mov rax, qword ptr [rbp - 0x40]
    rax = v16455;

    // 0x1426178b6: mov rax, qword ptr [rbp - 0x50]
    rax = v16692;

    // 0x1426178d4: add rcx, r14
    rcx = v17002;

    // 0x1426178e5: add rdi, r10
    rdi = v17177;

    // 0x1426178e8: sub r11, rdi
    r11 = t366;

    // 0x1426178eb: sub rax, r13
    rax = t367;

    // 0x1426178ee: mov r9, qword ptr [rbp - 0x58]
    r9 = v15356;

    // 0x1426178f6: add r13, rax
    r13 = v17203;

    // 0x1426178f9: sub r11, rax
    r11 = v17697;

    // 0x1426178fc: mov r10, qword ptr [rbp - 0x10]
    r10 = v15520;

    // 0x142617904: add r11, r13
    r11 = v17719;

    // 0x142617919: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v15458;

    // 0x142617920: imul rax, rcx
    rax = t368;

    // 0x142617929: add rax, rcx
    rax = v17762;

    // 0x142617934: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v15484;

    // 0x14261793b: mov rax, qword ptr [rbp - 0x48]
    rax = v16584;

    // 0x14261793f: sub rdx, rax
    rdx = v17791;

    // 0x142617942: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15758;

    // 0x14261794a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v14637;

    // 0x142617951: sub rcx, rax
    rcx = v17809;

    // 0x142617954: sub rcx, rsi
    rcx = v17811;

    // 0x14261795c: add rax, rsi
    rax = v17805;

    // 0x14261795f: sub rdx, rsi
    rdx = v17795;

    // 0x142617962: add rax, rcx
    rax = v17827;

    // 0x142617965: sub rdx, rcx
    rdx = v17839;

    // 0x14261796d: add rdx, rax
    rdx = v17847;

    // 0x142617978: mov rax, qword ptr [rbp - 0x110]
    rax = v14988;

    // 0x14261797f: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v15578;

    // 0x142617986: sub rdx, rax
    rdx = t369;

    // 0x142617989: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v15391;

    // 0x142617990: add rax, rsi
    rax = t370;

    // 0x14261799d: sub rcx, rax
    rcx = t371;

    // 0x1426179a4: sub rdx, rcx
    rdx = v17890;

    // 0x1426179a7: mov rdi, rdx
    rdi = v17922;

    // 0x1426179b4: add rdx, rdi
    rdx = t372;

    // 0x1426179b7: add rcx, rax
    rcx = v17900;

    // 0x1426179c4: add rax, rcx
    rax = t373;

    // 0x1426179cb: add rax, rdx
    rax = v17952;

    // 0x1426179f5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17107;

    // 0x1426179f9: imul rax, rcx
    rax = v18004;

    // 0x142617a0e: imul r8, rcx
    r8 = v18014;

    // 0x142617a24: sub r8, rcx
    r8 = v18022;

    // 0x142617a3a: sub r8, rsi
    r8 = v18040;

    // 0x142617a55: sub r8, rdi
    r8 = v18056;

    // 0x142617a66: add rax, rcx
    rax = v18106;

    // 0x142617a69: add rax, rsi
    rax = v18114;

    // 0x142617a6c: add rax, rdi
    rax = v18122;

    // 0x142617a6f: add rax, r8
    rax = v18130;

    // 0x142617a89: pop rbp
    rbp = v12336;

    // 0x14038d904: mov rsp, r12
    rsp = v17560;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17573;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v17586;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v17599;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12306;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v17612;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v17638;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v17097;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12328;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v17741;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12332;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12336;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12338;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v17772;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12346;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v17867;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v18196;

    // 0x14014ff7b: mov rax, rcx
    rax = v18190;

    // 0x14014ff88: mov r10, rsi
    r10 = v18324;

    // 0x14014ff8b: imul r10, r8
    r10 = t374;

    // 0x14014ff8f: mov rbx, r10
    rbx = v18332;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t375;

    // 0x14014ff96: mov rcx, r10
    rcx = v18332;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t376;

    // 0x14014ff9d: shr rbx, cl
    rbx = t377;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v18246;

    // 0x14014ffa3: xor rbx, r10
    rbx = t378;

    // 0x14014ffa6: imul rbx, r8
    rbx = t379;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t380;

    // 0x14014ffb1: or rax, r9
    rax = v18220;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t381;

    // 0x14014ffc9: neg rcx
    rcx = t382;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t383;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t384;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t385;

    // 0x14014fff8: imul rdx, rbx
    rdx = t386;

    // 0x140150003: sub r9, rdx
    r9 = t387;

    // 0x140150006: mov rdx, rax
    rdx = v18388;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t388;
    *(uint8_t*)0x7fff001fee4e = t389;
    *(uint8_t*)0x7fff001fee4d = t390;
    *(uint8_t*)0x7fff001fee4c = t391;
    *(uint8_t*)0x7fff001fee4b = t392;
    *(uint8_t*)0x7fff001fee4a = t393;
    *(uint8_t*)0x7fff001fee49 = t394;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t395;
    *(uint8_t*)0x7fff001fee76 = t396;
    *(uint8_t*)0x7fff001fee75 = t397;
    *(uint8_t*)0x7fff001fee74 = t398;
    *(uint8_t*)0x7fff001fee73 = t399;
    *(uint8_t*)0x7fff001fee72 = t400;
    *(uint8_t*)0x7fff001fee71 = t401;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t402;
    *(uint8_t*)0x7fff001fee96 = t403;
    *(uint8_t*)0x7fff001fee95 = t404;
    *(uint8_t*)0x7fff001fee94 = t405;
    *(uint8_t*)0x7fff001fee93 = t406;
    *(uint8_t*)0x7fff001fee92 = t407;
    *(uint8_t*)0x7fff001fee91 = t408;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t409;
    *(uint8_t*)0x7fff001feece = t410;
    *(uint8_t*)0x7fff001feecd = t411;
    *(uint8_t*)0x7fff001feecc = t412;
    *(uint8_t*)0x7fff001feecb = t413;
    *(uint8_t*)0x7fff001feeca = t414;
    *(uint8_t*)0x7fff001feec9 = t415;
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
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t423;
    *(uint8_t*)0x7fff001fef2e = t424;
    *(uint8_t*)0x7fff001fef2d = t425;
    *(uint8_t*)0x7fff001fef2c = t426;
    *(uint8_t*)0x7fff001fef2b = t427;
    *(uint8_t*)0x7fff001fef2a = t428;
    *(uint8_t*)0x7fff001fef29 = t429;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t430;
    *(uint8_t*)0x7fff001fef3e = t431;
    *(uint8_t*)0x7fff001fef3d = t432;
    *(uint8_t*)0x7fff001fef3c = t433;
    *(uint8_t*)0x7fff001fef3b = t434;
    *(uint8_t*)0x7fff001fef3a = t435;
    *(uint8_t*)0x7fff001fef39 = t436;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t437;
    *(uint8_t*)0x7fff001fef46 = t438;
    *(uint8_t*)0x7fff001fef45 = t439;
    *(uint8_t*)0x7fff001fef44 = t440;
    *(uint8_t*)0x7fff001fef43 = t441;
    *(uint8_t*)0x7fff001fef42 = t442;
    *(uint8_t*)0x7fff001fef41 = t443;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t451;
    *(uint8_t*)0x7fff001fef96 = t452;
    *(uint8_t*)0x7fff001fef95 = t453;
    *(uint8_t*)0x7fff001fef94 = t454;
    *(uint8_t*)0x7fff001fef93 = t455;
    *(uint8_t*)0x7fff001fef92 = t456;
    *(uint8_t*)0x7fff001fef91 = t457;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t458;
    *(uint8_t*)0x7fff001fef9e = t459;
    *(uint8_t*)0x7fff001fef9d = t460;
    *(uint8_t*)0x7fff001fef9c = t461;
    *(uint8_t*)0x7fff001fef9b = t462;
    *(uint8_t*)0x7fff001fef9a = t463;
    *(uint8_t*)0x7fff001fef99 = t464;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403a543b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410dcb82: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410dcb93: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412436ef: push rbp
    *(uint8_t*)0x7fff001fee37 = t444;
    *(uint8_t*)0x7fff001fee36 = t445;
    *(uint8_t*)0x7fff001fee35 = t446;
    *(uint8_t*)0x7fff001fee34 = t447;
    *(uint8_t*)0x7fff001fee33 = t448;
    *(uint8_t*)0x7fff001fee32 = t449;
    *(uint8_t*)0x7fff001fee31 = t450;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412436fe: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x141243738: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2824;

    // 0x141243758: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xea46935dc1c94f1;

    // 0x14124375f: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v2882;

    // 0x141243772: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xea46935dc1c94f2;

    // 0x141243779: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2912;

    // 0x141243789: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x550a6bd6521dc55e;

    // 0x141243790: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2942;

    // 0x14124379e: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x550a6bd6521dc55d;

    // 0x1412437b4: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2978;

    // 0x1412437bb: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1412437ca: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t472;
    *(uint8_t*)0x7fff001fed9e = t473;
    *(uint8_t*)0x7fff001fed9d = t474;
    *(uint8_t*)0x7fff001fed9c = t475;
    *(uint8_t*)0x7fff001fed9b = t476;
    *(uint8_t*)0x7fff001fed9a = t477;
    *(uint8_t*)0x7fff001fed99 = t478;
    *(uint64_t*)0x7fff001fed98 = v3026;

    // 0x1412437e5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t479;
    *(uint8_t*)0x7fff001fed4e = t480;
    *(uint8_t*)0x7fff001fed4d = t481;
    *(uint8_t*)0x7fff001fed4c = t482;
    *(uint8_t*)0x7fff001fed4b = t483;
    *(uint8_t*)0x7fff001fed4a = t484;
    *(uint8_t*)0x7fff001fed49 = t485;
    *(uint64_t*)0x7fff001fed48 = v3062;

    // 0x1412437f4: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3075;

    // 0x141243800: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3088;

    // 0x14124380c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t486;
    *(uint8_t*)0x7fff001fedae = t487;
    *(uint8_t*)0x7fff001fedad = t488;
    *(uint8_t*)0x7fff001fedac = t489;
    *(uint8_t*)0x7fff001fedab = t490;
    *(uint8_t*)0x7fff001fedaa = t491;
    *(uint8_t*)0x7fff001feda9 = t492;
    *(uint64_t*)0x7fff001feda8 = v3101;

    // 0x14124381b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t493;
    *(uint8_t*)0x7fff001fed46 = t494;
    *(uint8_t*)0x7fff001fed45 = t495;
    *(uint8_t*)0x7fff001fed44 = t496;
    *(uint8_t*)0x7fff001fed43 = t497;
    *(uint8_t*)0x7fff001fed42 = t498;
    *(uint8_t*)0x7fff001fed41 = t499;
    *(uint64_t*)0x7fff001fed40 = v3114;

    // 0x14124382a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t500;
    *(uint8_t*)0x7fff001fed3e = t501;
    *(uint8_t*)0x7fff001fed3d = t502;
    *(uint8_t*)0x7fff001fed3c = t503;
    *(uint8_t*)0x7fff001fed3b = t504;
    *(uint8_t*)0x7fff001fed3a = t505;
    *(uint8_t*)0x7fff001fed39 = t506;
    *(uint64_t*)0x7fff001fed38 = v3127;

    // 0x1412439b3: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xffffff71;

    // 0x1412439bc: test eax, 0xfff
    *(bytes<0>*)<sym> = 0xf71;

    // 0x1412439d8: cmp r13w, 5
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412439e1: test r15d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412439f2: test eax, 0xfff
    *(bytes<0>*)<sym> = 0xfff;

    // 0x141243a3b: cmp r11, 0x32
    *(bytes<0>*)<sym> = 0x0;

    // 0x141243afd: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141243b07: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3872;

    // 0x141243b82: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xffffff71;

    // 0x141243b8e: test eax, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141243b9e: cmp ax, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x141243be7: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4355;

    // 0x141243bff: mov qword ptr [rax + rsi], r9
    *(uint64_t*)0x7fff001fed88 = v4372;

    // 0x141243c22: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141243c3b: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141243d5c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141243d80: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x141243e4a: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4942;

    // 0x141243ec3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141243ed2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5237;

    // 0x141243f3c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5350;

    // 0x141243f59: cmp rbx, r9
    *(bytes<0>*)<sym> = t507;

    // 0x141243f63: lea r9d, [rsi + rax]
    *(bytes<0>*)<sym> = t508;

    // 0x141243f67: lea ebx, [r9*2 + 0x1d1214]
    *(bytes<0>*)<sym> = t509;

    // 0x141243f6f: and ebx, 0xee5c50
    *(bytes<0>*)<sym> = t510;

    // 0x141243f78: cmp rcx, r11
    *(bytes<0>*)<sym> = t511;

    // 0x141243f7f: or r9d, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x141243f82: cmp r11, rdi
    *(bytes<0>*)<sym> = t513;

    // 0x141243f89: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5461;

    // 0x141243f8d: adc esi, eax
    *(bytes<0>*)<sym> = t514;

    // 0x141243f8f: sub esi, r9d
    *(bytes<0>*)<sym> = t515;

    // 0x141243f92: add esi, 0x85b732
    *(bytes<0>*)<sym> = t516;

    // 0x141243fc0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t517;
    *(uint8_t*)0x7fff001fedee = t518;
    *(uint8_t*)0x7fff001feded = t519;
    *(uint8_t*)0x7fff001fedec = t520;
    *(uint8_t*)0x7fff001fedeb = t521;
    *(uint8_t*)0x7fff001fedea = t522;
    *(uint8_t*)0x7fff001fede9 = t523;
    *(uint64_t*)0x7fff001fede8 = v5515;

    // 0x141244029: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v5654;

    // 0x1412440af: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v5728;

    // 0x1412440ef: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5894;

    // 0x141244105: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5929;

    // 0x14124414b: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6009;

    // 0x14124415f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6031;

    // 0x14124423c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6280;

    // 0x141244247: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v6302;

    // 0x14124427e: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x7fff001fed2f = t524;
    *(uint8_t*)0x7fff001fed2e = t525;
    *(uint8_t*)0x7fff001fed2d = t526;
    *(uint8_t*)0x7fff001fed2c = t527;
    *(uint8_t*)0x7fff001fed2b = t528;
    *(uint8_t*)0x7fff001fed2a = t529;
    *(uint8_t*)0x7fff001fed29 = t530;
    *(uint64_t*)0x7fff001fed28 = v5886;

    // 0x14124429f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v6411;

    // 0x1412442da: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6489;

    // 0x1412442e8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6509;

    // 0x1412443ae: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v6471;

    // 0x1412443bd: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6767;

    // 0x14124441d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf9b00aebef79f9bd;

    // 0x141244453: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v6941;

    // 0x141244467: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6970;

    // 0x141244472: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6992;

    // 0x1412444b4: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v7102;

    // 0x1412444e6: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t531;
    *(uint8_t*)0x7fff001fedf6 = t532;
    *(uint8_t*)0x7fff001fedf5 = t533;
    *(uint8_t*)0x7fff001fedf4 = t534;
    *(uint8_t*)0x7fff001fedf3 = t535;
    *(uint8_t*)0x7fff001fedf2 = t536;
    *(uint8_t*)0x7fff001fedf1 = t537;
    *(uint64_t*)0x7fff001fedf0 = v7141;

    // 0x14124451b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t538;
    *(uint8_t*)0x7fff001fedee = t539;
    *(uint8_t*)0x7fff001feded = t540;
    *(uint8_t*)0x7fff001fedec = t541;
    *(uint8_t*)0x7fff001fedeb = t542;
    *(uint8_t*)0x7fff001fedea = t543;
    *(uint8_t*)0x7fff001fede9 = t544;
    *(uint64_t*)0x7fff001fede8 = v7180;

    // 0x141244546: mov eax, r12d
    *(bytes<0>*)<sym> = t545;

    // 0x141244549: and eax, 0x2254ff7c
    *(bytes<0>*)<sym> = t546;

    // 0x14124454e: add eax, eax
    *(bytes<0>*)<sym> = t547;

    // 0x141244555: lea ebx, [r12 + rdx]
    *(bytes<0>*)<sym> = t548;

    // 0x14124455e: and ebx, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x141244560: neg eax
    *(bytes<0>*)<sym> = t550;

    // 0x141244562: lea r8d, [r12 + rax]
    *(bytes<0>*)<sym> = t551;

    // 0x141244566: add r8d, 0x6254ff7c
    *(bytes<0>*)<sym> = t552;

    // 0x14124456d: and r8d, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x141244584: and eax, 0x414acf39
    *(bytes<0>*)<sym> = t554;

    // 0x14124458b: cmp ebx, edx
    *(bytes<0>*)<sym> = t555;

    // 0x141244592: cmp r8d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x141244598: add esi, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x1412445a0: lea r11d, [rsi + r14]
    *(bytes<0>*)<sym> = t558;

    // 0x1412445a7: and ebx, r13d
    *(bytes<0>*)<sym> = t559;

    // 0x1412445aa: sub r11d, eax
    *(bytes<0>*)<sym> = t560;

    // 0x1412445ad: sub r11d, edx
    *(bytes<0>*)<sym> = t561;

    // 0x1412445b0: and r13d, r11d
    *(bytes<0>*)<sym> = t562;

    // 0x1412445c5: cmp ebx, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x1412445cc: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t564;

    // 0x1412445dc: add eax, edx
    *(bytes<0>*)<sym> = t565;

    // 0x1412445de: neg eax
    *(bytes<0>*)<sym> = t566;

    // 0x1412445e0: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t567;

    // 0x1412445ea: cmp r13d, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x141244627: movzx eax, al
    *(bytes<0>*)<sym> = t569;
    *(bytes<0>*)<sym> = t570;

    // 0x1412446bc: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v7783;

    // 0x1412446c0: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t571;
    *(uint8_t*)0x7fff001fee4e = t572;
    *(uint8_t*)0x7fff001fee4d = t573;
    *(uint8_t*)0x7fff001fee4c = t574;
    *(uint8_t*)0x7fff001fee4b = t575;
    *(uint8_t*)0x7fff001fee4a = t576;
    *(uint8_t*)0x7fff001fee49 = t577;
    *(uint64_t*)0x7fff001fee48 = v7710;

    // 0x14124472f: mov qword ptr [r12 + 0xa8], r8
    *(uint64_t*)0x7fff001feee8 = v7873;

    // 0x1412447f1: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t578;
    *(uint8_t*)0x7fff001fef96 = t579;
    *(uint8_t*)0x7fff001fef95 = t580;
    *(uint8_t*)0x7fff001fef94 = t581;
    *(uint8_t*)0x7fff001fef93 = t582;
    *(uint8_t*)0x7fff001fef92 = t583;
    *(uint8_t*)0x7fff001fef91 = t584;
    *(uint64_t*)0x7fff001fef90 = v8123;

    // 0x14124481b: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t585;
    *(uint8_t*)0x7fff001fef9e = t586;
    *(uint8_t*)0x7fff001fef9d = t587;
    *(uint8_t*)0x7fff001fef9c = t588;
    *(uint8_t*)0x7fff001fef9b = t589;
    *(uint8_t*)0x7fff001fef9a = t590;
    *(uint8_t*)0x7fff001fef99 = t591;
    *(uint64_t*)0x7fff001fef98 = v8174;

    // 0x141244834: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t592;
    *(uint8_t*)0x7fff001fefb6 = t593;
    *(uint8_t*)0x7fff001fefb5 = t594;
    *(uint8_t*)0x7fff001fefb4 = t595;
    *(uint8_t*)0x7fff001fefb3 = t596;
    *(uint8_t*)0x7fff001fefb2 = t597;
    *(uint8_t*)0x7fff001fefb1 = t598;
    *(uint64_t*)0x7fff001fefb0 = v8207;

    // 0x1412448ae: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8352;

    // 0x1401a65e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t599;
    *(uint8_t*)0x7fff001fee36 = t600;
    *(uint8_t*)0x7fff001fee35 = t601;
    *(uint8_t*)0x7fff001fee34 = t602;
    *(uint8_t*)0x7fff001fee33 = t603;
    *(uint8_t*)0x7fff001fee32 = t604;
    *(uint8_t*)0x7fff001fee31 = t605;
    *(uint64_t*)0x7fff001fee30 = v8502;

    // 0x1401a6614: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfb2471689abb8793;

    // 0x1401a662b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfb2471689abb8794;

    // 0x1401a6664: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x60;

    // 0x1401a668c: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v8577;

    // 0x1401a669d: cmp r9, r8
    *(bytes<0>*)<sym> = 0x9f267a432a4e74e4;

    // 0x1401a66b7: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v8529;

    // 0x1401a66c2: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v8707;

    // 0x1401a66eb: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v8803;

    // 0x1401a6723: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v8531;

    // 0x1401a672a: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v8877;

    // 0x1401a6734: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v8895;

    // 0x1401a674b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v8916;

    // 0x1401a6757: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t606;
    *(uint8_t*)0x7fff001fed2e = t607;
    *(uint8_t*)0x7fff001fed2d = t608;
    *(uint8_t*)0x7fff001fed2c = t609;
    *(uint8_t*)0x7fff001fed2b = t610;
    *(uint8_t*)0x7fff001fed2a = t611;
    *(uint8_t*)0x7fff001fed29 = t612;
    *(uint64_t*)0x7fff001fed28 = v8937;

    // 0x1401a6774: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t613;
    *(uint8_t*)0x7fff001fed36 = t614;
    *(uint8_t*)0x7fff001fed35 = t615;
    *(uint8_t*)0x7fff001fed34 = t616;
    *(uint8_t*)0x7fff001fed33 = t617;
    *(uint8_t*)0x7fff001fed32 = t618;
    *(uint8_t*)0x7fff001fed31 = t619;
    *(uint64_t*)0x7fff001fed30 = v8956;

    // 0x1401a6788: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v8977;

    // 0x1401a67a7: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t620;
    *(uint8_t*)0x7fff001fed1e = t621;
    *(uint8_t*)0x7fff001fed1d = t622;
    *(uint8_t*)0x7fff001fed1c = t623;
    *(uint8_t*)0x7fff001fed1b = t624;
    *(uint8_t*)0x7fff001fed1a = t625;
    *(uint8_t*)0x7fff001fed19 = t626;
    *(uint64_t*)0x7fff001fed18 = v9007;

    // 0x1401a67b6: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t627;
    *(uint8_t*)0x7fff001fed0e = t628;
    *(uint8_t*)0x7fff001fed0d = t629;
    *(uint8_t*)0x7fff001fed0c = t630;
    *(uint8_t*)0x7fff001fed0b = t631;
    *(uint8_t*)0x7fff001fed0a = t632;
    *(uint8_t*)0x7fff001fed09 = t633;
    *(uint64_t*)0x7fff001fed08 = v9026;

    // 0x1401a67c5: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t634;
    *(uint8_t*)0x7fff001fedbe = t635;
    *(uint8_t*)0x7fff001fedbd = t636;
    *(uint8_t*)0x7fff001fedbc = t637;
    *(uint8_t*)0x7fff001fedbb = t638;
    *(uint8_t*)0x7fff001fedba = t639;
    *(uint8_t*)0x7fff001fedb9 = t640;
    *(uint64_t*)0x7fff001fedb8 = v9047;

    // 0x1401a67d8: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x10f971000;

    // 0x1401a67e6: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v9097;

    // 0x1401a67f2: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t641;
    *(uint8_t*)0x7fff001fed6e = t642;
    *(uint8_t*)0x7fff001fed6d = t643;
    *(uint8_t*)0x7fff001fed6c = t644;
    *(uint8_t*)0x7fff001fed6b = t645;
    *(uint8_t*)0x7fff001fed6a = t646;
    *(uint8_t*)0x7fff001fed69 = t647;
    *(uint64_t*)0x7fff001fed68 = v9110;

    // 0x1401a67fe: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t648;
    *(uint8_t*)0x7fff001fed86 = t649;
    *(uint8_t*)0x7fff001fed85 = t650;
    *(uint8_t*)0x7fff001fed84 = t651;
    *(uint8_t*)0x7fff001fed83 = t652;
    *(uint8_t*)0x7fff001fed82 = t653;
    *(uint8_t*)0x7fff001fed81 = t654;
    *(uint64_t*)0x7fff001fed80 = v9123;

    // 0x1401a680a: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v9136;

    // 0x1401a6819: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t655;
    *(uint8_t*)0x7fff001fedc6 = t656;
    *(uint8_t*)0x7fff001fedc5 = t657;
    *(uint8_t*)0x7fff001fedc4 = t658;
    *(uint8_t*)0x7fff001fedc3 = t659;
    *(uint8_t*)0x7fff001fedc2 = t660;
    *(uint8_t*)0x7fff001fedc1 = t661;
    *(uint64_t*)0x7fff001fedc0 = v9149;

    // 0x1401a6825: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t662;
    *(uint8_t*)0x7fff001fed3e = t663;
    *(uint8_t*)0x7fff001fed3d = t664;
    *(uint8_t*)0x7fff001fed3c = t665;
    *(uint8_t*)0x7fff001fed3b = t666;
    *(uint8_t*)0x7fff001fed3a = t667;
    *(uint8_t*)0x7fff001fed39 = t668;
    *(uint64_t*)0x7fff001fed38 = v9162;

    // 0x1401a6834: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t669;
    *(uint8_t*)0x7fff001fed26 = t670;
    *(uint8_t*)0x7fff001fed25 = t671;
    *(uint8_t*)0x7fff001fed24 = t672;
    *(uint8_t*)0x7fff001fed23 = t673;
    *(uint8_t*)0x7fff001fed22 = t674;
    *(uint8_t*)0x7fff001fed21 = t675;
    *(uint64_t*)0x7fff001fed20 = v9175;

    // 0x1401a6845: mov qword ptr [rdi + rsi], rax
    *(uint64_t*)0x7fff001ff008 = v8856;

    // 0x1401a6850: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v9208;

    // 0x1401a686e: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v9249;

    // 0x1401a687f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x4d8;

    // 0x1401a6882: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v7781;

    // 0x1401a68a4: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v9330;

    // 0x1401a68b7: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x10f971000;

    // 0x1401a68d2: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v9400;

    // 0x1401a68e2: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x10f971000;

    // 0x1401a68fc: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v9468;

    // 0x1401a690c: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x10f971000;

    // 0x1401a6927: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v9536;

    // 0x1401a692e: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v8607;

    // 0x1401a693f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4f8;

    // 0x1401a6964: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v9624;

    // 0x1401a6968: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x500;

    // 0x1401a697d: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v9677;

    // 0x1401a6a6a: cmp r10, rcx
    *(bytes<0>*)<sym> = t676;

    // 0x1401a6a79: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v9967;

    // 0x1401a6a88: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v9982;

    // 0x1401a6a94: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9997;

    // 0x1401a6aa0: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v10012;

    // 0x1401a6aaf: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v10027;

    // 0x1401a6abb: and ecx, eax
    *(bytes<0>*)<sym> = t677;

    // 0x1401a6ac3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t678;
    *(uint8_t*)0x7fff001fee16 = t679;
    *(uint8_t*)0x7fff001fee15 = t680;
    *(uint8_t*)0x7fff001fee14 = t681;
    *(uint8_t*)0x7fff001fee13 = t682;
    *(uint8_t*)0x7fff001fee12 = t683;
    *(uint8_t*)0x7fff001fee11 = t684;
    *(uint64_t*)0x7fff001fee10 = v10045;

    // 0x1401a6acc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t685;
    *(uint8_t*)0x7fff001fedf6 = t686;
    *(uint8_t*)0x7fff001fedf5 = t687;
    *(uint8_t*)0x7fff001fedf4 = t688;
    *(uint8_t*)0x7fff001fedf3 = t689;
    *(uint8_t*)0x7fff001fedf2 = t690;
    *(uint8_t*)0x7fff001fedf1 = t691;
    *(uint64_t*)0x7fff001fedf0 = v10067;

    // 0x1401a6adf: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t692;
    *(uint8_t*)0x7fff001fedee = t693;
    *(uint8_t*)0x7fff001feded = t694;
    *(uint8_t*)0x7fff001fedec = t695;
    *(uint8_t*)0x7fff001fedeb = t696;
    *(uint8_t*)0x7fff001fedea = t697;
    *(uint8_t*)0x7fff001fede9 = t698;
    *(uint64_t*)0x7fff001fede8 = v10094;

    // 0x1401a6bee: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v10399;

    // 0x1401a6c05: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v10286;

    // 0x1401a6c3d: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v10499;

    // 0x1401a6c83: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10583;

    // 0x1401a6dac: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10925;

    // 0x1401a6e2e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t699;
    *(uint8_t*)0x7fff001fee26 = t700;
    *(uint8_t*)0x7fff001fee25 = t701;
    *(uint8_t*)0x7fff001fee24 = t702;
    *(uint8_t*)0x7fff001fee23 = t703;
    *(uint8_t*)0x7fff001fee22 = t704;
    *(uint8_t*)0x7fff001fee21 = t705;
    *(uint64_t*)0x7fff001fee20 = v11101;

    // 0x1401a6e8d: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v10530;

    // 0x1401a6e9a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11199;

    // 0x1401a6eb4: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v11007;

    // 0x1401a6f40: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t706;
    *(uint8_t*)0x7fff001fee46 = t707;
    *(uint8_t*)0x7fff001fee45 = t708;
    *(uint8_t*)0x7fff001fee44 = t709;
    *(uint8_t*)0x7fff001fee43 = t710;
    *(uint8_t*)0x7fff001fee42 = t711;
    *(uint8_t*)0x7fff001fee41 = t712;
    *(uint64_t*)0x7fff001fee40 = v11407;

    // 0x1401a6f43: mov qword ptr [r11 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t713;
    *(uint8_t*)0x7fff001fee4e = t714;
    *(uint8_t*)0x7fff001fee4d = t715;
    *(uint8_t*)0x7fff001fee4c = t716;
    *(uint8_t*)0x7fff001fee4b = t717;
    *(uint8_t*)0x7fff001fee4a = t718;
    *(uint8_t*)0x7fff001fee49 = t719;
    *(uint64_t*)0x7fff001fee48 = v11289;

    // 0x1401a6f47: mov qword ptr [r11 + 0x30], r13
    *(uint64_t*)0x7fff001fee70 = v11361;

    // 0x1401a6f66: mov qword ptr [r11 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v11473;

    // 0x1401a6f91: mov qword ptr [r11 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t720;
    *(uint8_t*)0x7fff001fee96 = t721;
    *(uint8_t*)0x7fff001fee95 = t722;
    *(uint8_t*)0x7fff001fee94 = t723;
    *(uint8_t*)0x7fff001fee93 = t724;
    *(uint8_t*)0x7fff001fee92 = t725;
    *(uint8_t*)0x7fff001fee91 = t726;
    *(uint64_t*)0x7fff001fee90 = v11540;

    // 0x1401a6fa7: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t727;
    *(uint8_t*)0x7fff001feece = t728;
    *(uint8_t*)0x7fff001feecd = t729;
    *(uint8_t*)0x7fff001feecc = t730;
    *(uint8_t*)0x7fff001feecb = t731;
    *(uint8_t*)0x7fff001feeca = t732;
    *(uint8_t*)0x7fff001feec9 = t733;
    *(uint64_t*)0x7fff001feec8 = v11575;

    // 0x1401a6fc8: mov qword ptr [r11 + 0xa8], r8
    *(uint64_t*)0x7fff001feee8 = v11604;

    // 0x1401a6ff2: mov qword ptr [r13 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t734;
    *(uint8_t*)0x7fff001fef36 = t735;
    *(uint8_t*)0x7fff001fef35 = t736;
    *(uint8_t*)0x7fff001fef34 = t737;
    *(uint8_t*)0x7fff001fef33 = t738;
    *(uint8_t*)0x7fff001fef32 = t739;
    *(uint8_t*)0x7fff001fef31 = t740;
    *(uint64_t*)0x7fff001fef30 = v11637;

    // 0x1401a700e: mov qword ptr [r13 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t741;
    *(uint8_t*)0x7fff001fef3e = t742;
    *(uint8_t*)0x7fff001fef3d = t743;
    *(uint8_t*)0x7fff001fef3c = t744;
    *(uint8_t*)0x7fff001fef3b = t745;
    *(uint8_t*)0x7fff001fef3a = t746;
    *(uint8_t*)0x7fff001fef39 = t747;
    *(uint64_t*)0x7fff001fef38 = v11672;

    // 0x1401a703b: mov qword ptr [r13 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t748;
    *(uint8_t*)0x7fff001fef46 = t749;
    *(uint8_t*)0x7fff001fef45 = t750;
    *(uint8_t*)0x7fff001fef44 = t751;
    *(uint8_t*)0x7fff001fef43 = t752;
    *(uint8_t*)0x7fff001fef42 = t753;
    *(uint8_t*)0x7fff001fef41 = t754;
    *(uint64_t*)0x7fff001fef40 = v11716;

    // 0x1401a7053: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t755;
    *(uint8_t*)0x7fff001fef96 = t756;
    *(uint8_t*)0x7fff001fef95 = t757;
    *(uint8_t*)0x7fff001fef94 = t758;
    *(uint8_t*)0x7fff001fef93 = t759;
    *(uint8_t*)0x7fff001fef92 = t760;
    *(uint8_t*)0x7fff001fef91 = t761;
    *(uint64_t*)0x7fff001fef90 = v11749;

    // 0x1401a70b3: mov qword ptr [r13 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t762;
    *(uint8_t*)0x7fff001fef9e = t763;
    *(uint8_t*)0x7fff001fef9d = t764;
    *(uint8_t*)0x7fff001fef9c = t765;
    *(uint8_t*)0x7fff001fef9b = t766;
    *(uint8_t*)0x7fff001fef9a = t767;
    *(uint8_t*)0x7fff001fef99 = t768;
    *(uint64_t*)0x7fff001fef98 = v11871;

    // 0x1401a70c5: mov qword ptr [r13 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v11894;

    // 0x1401a7125: mov qword ptr [r13 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t769;
    *(uint8_t*)0x7fff001fefde = t770;
    *(uint8_t*)0x7fff001fefdd = t771;
    *(uint8_t*)0x7fff001fefdc = t772;
    *(uint8_t*)0x7fff001fefdb = t773;
    *(uint8_t*)0x7fff001fefda = t774;
    *(uint8_t*)0x7fff001fefd9 = t775;
    *(uint64_t*)0x7fff001fefd8 = v12004;

    // 0x1401a7196: mov qword ptr [r13 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v12124;

    // 0x1401a71b6: mov qword ptr [r13 + 0x1a8], r8
    *(uint64_t*)0x7fff001fefe8 = v12157;

    // 0x14025c070: test rcx, rcx
    *(bytes<0>*)<sym> = v12294;

    // 0x14025c078: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14025c0a6: cmp r8d, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x14025c0ac: mov dword ptr [rcx], edx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint32_t*)0x7fff001ff034 = 0x0;

    // 0x14025c0b3: mov dword ptr [rcx + 4], r8d
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x2;
    *(uint32_t*)0x7fff001ff038 = 0x2;

    // 0x14025c0b7: mov dword ptr [rcx + 8], 0x378
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x3;
    *(uint8_t*)0x7fff001ff03c = 0x78;
    *(uint32_t*)0x7fff001ff03c = 0x378;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t776;
    *(uint8_t*)0x7fff001fee4e = t777;
    *(uint8_t*)0x7fff001fee4d = t778;
    *(uint8_t*)0x7fff001fee4c = t779;
    *(uint8_t*)0x7fff001fee4b = t780;
    *(uint8_t*)0x7fff001fee4a = t781;
    *(uint8_t*)0x7fff001fee49 = t782;
    *(uint64_t*)0x7fff001fee48 = v12294;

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
    *(uint64_t*)0x7fff001fee70 = v12300;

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
    *(uint64_t*)0x7fff001fee88 = v12304;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t783;
    *(uint8_t*)0x7fff001fee96 = t784;
    *(uint8_t*)0x7fff001fee95 = t785;
    *(uint8_t*)0x7fff001fee94 = t786;
    *(uint8_t*)0x7fff001fee93 = t787;
    *(uint8_t*)0x7fff001fee92 = t788;
    *(uint8_t*)0x7fff001fee91 = t789;
    *(uint64_t*)0x7fff001fee90 = v12306;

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
    *(uint8_t*)0x7fff001feecf = t790;
    *(uint8_t*)0x7fff001feece = t791;
    *(uint8_t*)0x7fff001feecd = t792;
    *(uint8_t*)0x7fff001feecc = t793;
    *(uint8_t*)0x7fff001feecb = t794;
    *(uint8_t*)0x7fff001feeca = t795;
    *(uint8_t*)0x7fff001feec9 = t796;
    *(uint64_t*)0x7fff001feec8 = v12314;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v12406;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v12631;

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
    *(uint64_t*)0x7fff001fee30 = v12645;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v12679;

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
    *(uint64_t*)0x7fff001fee28 = v12692;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t797;
    *(uint8_t*)0x7fff001fee26 = t798;
    *(uint8_t*)0x7fff001fee25 = t799;
    *(uint8_t*)0x7fff001fee24 = t800;
    *(uint8_t*)0x7fff001fee23 = t801;
    *(uint8_t*)0x7fff001fee22 = t802;
    *(uint8_t*)0x7fff001fee21 = t803;
    *(uint64_t*)0x7fff001fee20 = v12344;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v12754;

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
    *(uint64_t*)0x7fff001fef28 = v12380;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v12770;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t804;
    *(uint8_t*)0x7fff001fef3e = t805;
    *(uint8_t*)0x7fff001fef3d = t806;
    *(uint8_t*)0x7fff001fef3c = t807;
    *(uint8_t*)0x7fff001fef3b = t808;
    *(uint8_t*)0x7fff001fef3a = t809;
    *(uint8_t*)0x7fff001fef39 = t810;
    *(uint64_t*)0x7fff001fef38 = v12328;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t811;
    *(uint8_t*)0x7fff001fef46 = t812;
    *(uint8_t*)0x7fff001fef45 = t813;
    *(uint8_t*)0x7fff001fef44 = t814;
    *(uint8_t*)0x7fff001fef43 = t815;
    *(uint8_t*)0x7fff001fef42 = t816;
    *(uint8_t*)0x7fff001fef41 = t817;
    *(uint64_t*)0x7fff001fef40 = v12330;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v12332;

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
    *(uint8_t*)0x7fff001fef67 = t818;
    *(uint8_t*)0x7fff001fef66 = t819;
    *(uint8_t*)0x7fff001fef65 = t820;
    *(uint8_t*)0x7fff001fef64 = t821;
    *(uint8_t*)0x7fff001fef63 = t822;
    *(uint8_t*)0x7fff001fef62 = t823;
    *(uint8_t*)0x7fff001fef61 = t824;
    *(uint64_t*)0x7fff001fef60 = v12336;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12338;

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
    *(uint8_t*)0x7fff001fef97 = t825;
    *(uint8_t*)0x7fff001fef96 = t826;
    *(uint8_t*)0x7fff001fef95 = t827;
    *(uint8_t*)0x7fff001fef94 = t828;
    *(uint8_t*)0x7fff001fef93 = t829;
    *(uint8_t*)0x7fff001fef92 = t830;
    *(uint8_t*)0x7fff001fef91 = t831;
    *(uint64_t*)0x7fff001fef90 = v12767;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t832;
    *(uint8_t*)0x7fff001fef9e = t833;
    *(uint8_t*)0x7fff001fef9d = t834;
    *(uint8_t*)0x7fff001fef9c = t835;
    *(uint8_t*)0x7fff001fef9b = t836;
    *(uint8_t*)0x7fff001fef9a = t837;
    *(uint8_t*)0x7fff001fef99 = t838;
    *(uint64_t*)0x7fff001fef98 = v12346;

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
    *(uint64_t*)0x7fff001fefb0 = v12350;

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

    // 0x140421ee9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v13041;

    // 0x141023902: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v13074;

    // 0x141023910: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13093;

    // 0x141023925: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v13108;

    // 0x142616a3f: push rbp
    *(uint8_t*)0x7fff001fee37 = t818;
    *(uint8_t*)0x7fff001fee36 = t819;
    *(uint8_t*)0x7fff001fee35 = t820;
    *(uint8_t*)0x7fff001fee34 = t821;
    *(uint8_t*)0x7fff001fee33 = t822;
    *(uint8_t*)0x7fff001fee32 = t823;
    *(uint8_t*)0x7fff001fee31 = t824;
    *(uint64_t*)0x7fff001fee30 = v12336;

    // 0x142616a9c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xec72d91fe458e64d;

    // 0x142616aae: cmp r15, rax
    *(bytes<0>*)<sym> = 0xec72d91fe458e64e;

    // 0x142616ac1: cmp r15, r10
    *(bytes<0>*)<sym> = 0x60d6e1a486603e6;

    // 0x142616ad1: cmp r15, r10
    *(bytes<0>*)<sym> = 0x60d6e1a486603e5;

    // 0x142616aeb: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v13305;

    // 0x142616b16: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v13171;

    // 0x142616b20: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v13376;

    // 0x142616b31: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v13169;

    // 0x142616b58: cmp r15, r9
    *(bytes<0>*)<sym> = 0x8972a844a0e49355;

    // 0x142616b6c: cmp r15, r11
    *(bytes<0>*)<sym> = 0x8972a844a0e49356;

    // 0x142616b76: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v13474;

    // 0x142616b84: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x46;
    *(uint8_t*)0x7fff001fed0e = 0x45;
    *(uint8_t*)0x7fff001fed0d = 0xd3;
    *(uint8_t*)0x7fff001fed0c = 0x21;
    *(uint8_t*)0x7fff001fed0b = 0x65;
    *(uint8_t*)0x7fff001fed0a = 0x72;
    *(uint8_t*)0x7fff001fed09 = 0xc9;
    *(uint64_t*)0x7fff001fed08 = v13500;

    // 0x142616c49: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x14;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v13711;

    // 0x142616cd2: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v13673;

    // 0x142616d20: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v13958;

    // 0x142616d2e: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13985;

    // 0x142616d78: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4cff9a2c95d4e83f;

    // 0x142616e3e: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x5b;
    *(uint8_t*)0x7fff001fedae = 0xa3;
    *(uint8_t*)0x7fff001fedad = 0x83;
    *(uint8_t*)0x7fff001fedac = 0xee;
    *(uint8_t*)0x7fff001fedab = 0xe2;
    *(uint8_t*)0x7fff001fedaa = 0xc0;
    *(uint8_t*)0x7fff001feda9 = 0xed;
    *(uint64_t*)0x7fff001feda8 = v13173;

    // 0x142616e47: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v14319;

    // 0x142616e72: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x10;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14093;

    // 0x142616ea7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6fa86219df967e8d;

    // 0x142616eba: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v14452;

    // 0x142616f14: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t839;
    *(uint8_t*)0x7fff001fedb6 = t840;
    *(uint8_t*)0x7fff001fedb5 = t841;
    *(uint8_t*)0x7fff001fedb4 = t842;
    *(uint8_t*)0x7fff001fedb3 = t843;
    *(uint8_t*)0x7fff001fedb2 = t844;
    *(uint8_t*)0x7fff001fedb1 = t845;
    *(uint64_t*)0x7fff001fedb0 = v14570;

    // 0x142616fe7: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14799;

    // 0x142617005: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t846;
    *(uint8_t*)0x7fff001feda6 = t847;
    *(uint8_t*)0x7fff001feda5 = t848;
    *(uint8_t*)0x7fff001feda4 = t849;
    *(uint8_t*)0x7fff001feda3 = t850;
    *(uint8_t*)0x7fff001feda2 = t851;
    *(uint8_t*)0x7fff001feda1 = t852;
    *(uint64_t*)0x7fff001feda0 = v14637;

    // 0x14261703b: cmp r11, rcx
    *(bytes<0>*)<sym> = t853;

    // 0x14261704e: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14919;

    // 0x142617081: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t854;
    *(uint8_t*)0x7fff001fed26 = t855;
    *(uint8_t*)0x7fff001fed25 = t856;
    *(uint8_t*)0x7fff001fed24 = t857;
    *(uint8_t*)0x7fff001fed23 = t858;
    *(uint8_t*)0x7fff001fed22 = t859;
    *(uint8_t*)0x7fff001fed21 = t860;
    *(uint64_t*)0x7fff001fed20 = v14988;

    // 0x142617091: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v14568;

    // 0x142617098: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v14816;

    // 0x1426171c0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v15356;

    // 0x1426171cb: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v14572;

    // 0x1426171d6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xd4;
    *(uint8_t*)0x7fff001fed56 = 0x9c;
    *(uint8_t*)0x7fff001fed55 = 0xf3;
    *(uint8_t*)0x7fff001fed54 = 0x9f;
    *(uint8_t*)0x7fff001fed53 = 0xf;
    *(uint8_t*)0x7fff001fed52 = 0xc;
    *(uint8_t*)0x7fff001fed51 = 0x3a;
    *(uint64_t*)0x7fff001fed50 = v15391;

    // 0x1426171e2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t861;
    *(uint8_t*)0x7fff001fedbe = t862;
    *(uint8_t*)0x7fff001fedbd = t863;
    *(uint8_t*)0x7fff001fedbc = t864;
    *(uint8_t*)0x7fff001fedbb = t865;
    *(uint8_t*)0x7fff001fedba = t866;
    *(uint8_t*)0x7fff001fedb9 = t867;
    *(uint64_t*)0x7fff001fedb8 = v15404;

    // 0x1426171eb: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v15417;

    // 0x1426171fc: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v15432;

    // 0x142617208: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t868;
    *(uint8_t*)0x7fff001fed7e = t869;
    *(uint8_t*)0x7fff001fed7d = t870;
    *(uint8_t*)0x7fff001fed7c = t871;
    *(uint8_t*)0x7fff001fed7b = t872;
    *(uint8_t*)0x7fff001fed7a = t873;
    *(uint8_t*)0x7fff001fed79 = t874;
    *(uint64_t*)0x7fff001fed78 = v15445;

    // 0x142617217: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t875;
    *(uint8_t*)0x7fff001fed4e = t876;
    *(uint8_t*)0x7fff001fed4d = t877;
    *(uint8_t*)0x7fff001fed4c = t878;
    *(uint8_t*)0x7fff001fed4b = t879;
    *(uint8_t*)0x7fff001fed4a = t880;
    *(uint8_t*)0x7fff001fed49 = t881;
    *(uint64_t*)0x7fff001fed48 = v15458;

    // 0x142617226: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t882;
    *(uint8_t*)0x7fff001fed96 = t883;
    *(uint8_t*)0x7fff001fed95 = t884;
    *(uint8_t*)0x7fff001fed94 = t885;
    *(uint8_t*)0x7fff001fed93 = t886;
    *(uint8_t*)0x7fff001fed92 = t887;
    *(uint8_t*)0x7fff001fed91 = t888;
    *(uint64_t*)0x7fff001fed90 = v15471;

    // 0x142617235: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v15484;

    // 0x142617244: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x23;
    *(uint8_t*)0x7fff001fed76 = 0xb7;
    *(uint8_t*)0x7fff001fed75 = 0x83;
    *(uint8_t*)0x7fff001fed74 = 0x13;
    *(uint8_t*)0x7fff001fed73 = 0x6;
    *(uint8_t*)0x7fff001fed72 = 0x8a;
    *(uint8_t*)0x7fff001fed71 = 0xcc;
    *(uint64_t*)0x7fff001fed70 = v15497;

    // 0x142617297: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t889;
    *(uint8_t*)0x7fff001fed3e = t890;
    *(uint8_t*)0x7fff001fed3d = t891;
    *(uint8_t*)0x7fff001fed3c = t892;
    *(uint8_t*)0x7fff001fed3b = t893;
    *(uint8_t*)0x7fff001fed3a = t894;
    *(uint8_t*)0x7fff001fed39 = t895;
    *(uint64_t*)0x7fff001fed38 = v15578;

    // 0x1426172c2: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15520;

    // 0x1426172da: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x24;
    *(uint8_t*)0x7fff001fedfe = 0x5c;
    *(uint8_t*)0x7fff001fedfd = 0x18;
    *(uint8_t*)0x7fff001fedfc = 0xd9;
    *(uint8_t*)0x7fff001fedfb = 0xe8;
    *(uint8_t*)0x7fff001fedfa = 0x19;
    *(uint8_t*)0x7fff001fedf9 = 0x8;
    *(uint64_t*)0x7fff001fedf8 = v15681;

    // 0x142617313: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15758;

    // 0x142617375: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v15928;

    // 0x1426173bd: and r11d, 0x658efd
    *(bytes<0>*)<sym> = t896;

    // 0x1426173c4: cmp r9, r10
    *(bytes<0>*)<sym> = t897;

    // 0x1426173c7: adc esi, 0
    *(bytes<0>*)<sym> = t898;

    // 0x1426173cd: cmp r9, r8
    *(bytes<0>*)<sym> = t899;

    // 0x1426173d0: sbb esi, r11d
    *(bytes<0>*)<sym> = t900;

    // 0x1426173d3: add esi, 0x832c77e
    *(bytes<0>*)<sym> = t901;

    // 0x142617420: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v16155;

    // 0x142617434: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16197;

    // 0x14261743f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t902;
    *(uint8_t*)0x7fff001fedd6 = t903;
    *(uint8_t*)0x7fff001fedd5 = t904;
    *(uint8_t*)0x7fff001fedd4 = t905;
    *(uint8_t*)0x7fff001fedd3 = t906;
    *(uint8_t*)0x7fff001fedd2 = t907;
    *(uint8_t*)0x7fff001fedd1 = t908;
    *(uint64_t*)0x7fff001fedd0 = v16219;

    // 0x1426174a6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v16322;

    // 0x1426174cb: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t909;
    *(uint8_t*)0x7fff001fed8e = t910;
    *(uint8_t*)0x7fff001fed8d = t911;
    *(uint8_t*)0x7fff001fed8c = t912;
    *(uint8_t*)0x7fff001fed8b = t913;
    *(uint8_t*)0x7fff001fed8a = t914;
    *(uint8_t*)0x7fff001fed89 = t915;
    *(uint64_t*)0x7fff001fed88 = v16390;

    // 0x1426174e0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16427;

    // 0x1426174f9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v16455;

    // 0x142617531: or ebx, ecx
    *(bytes<0>*)<sym> = t916;

    // 0x142617533: cmp r9, rsi
    *(bytes<0>*)<sym> = v16508;

    // 0x142617536: adc edi, ecx
    *(bytes<0>*)<sym> = t917;

    // 0x14261753b: cmp r9, rax
    *(bytes<0>*)<sym> = v16508;

    // 0x14261753e: sbb edi, ebx
    *(bytes<0>*)<sym> = t918;

    // 0x142617552: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16584;

    // 0x142617599: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t919;
    *(uint8_t*)0x7fff001fede6 = t920;
    *(uint8_t*)0x7fff001fede5 = t921;
    *(uint8_t*)0x7fff001fede4 = t922;
    *(uint8_t*)0x7fff001fede3 = t923;
    *(uint8_t*)0x7fff001fede2 = t924;
    *(uint8_t*)0x7fff001fede1 = t925;
    *(uint64_t*)0x7fff001fede0 = v16692;

    // 0x142617678: cmp rcx, r14
    *(bytes<0>*)<sym> = 0x220300000;

    // 0x142617684: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x400000;

    // 0x1426176a2: mov qword ptr [rax + rcx], r14
    *(uint8_t*)0x7fff001fecff = t926;
    *(uint8_t*)0x7fff001fecfe = t927;
    *(uint8_t*)0x7fff001fecfd = t928;
    *(uint8_t*)0x7fff001fecfc = t929;
    *(uint8_t*)0x7fff001fecfb = t930;
    *(uint8_t*)0x7fff001fecfa = t931;
    *(uint8_t*)0x7fff001fecf9 = t932;
    *(uint64_t*)0x7fff001fecf8 = v16972;

    // 0x142617701: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17107;

    // 0x14261775a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t933;
    *(uint8_t*)0x7fff001fedb6 = t934;
    *(uint8_t*)0x7fff001fedb5 = t935;
    *(uint8_t*)0x7fff001fedb4 = t936;
    *(uint8_t*)0x7fff001fedb3 = t937;
    *(uint8_t*)0x7fff001fedb2 = t938;
    *(uint8_t*)0x7fff001fedb1 = t939;
    *(uint64_t*)0x7fff001fedb0 = v17211;

    // 0x142617762: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xfffffff9a692c53d;

    // 0x1426177a8: mov qword ptr [r15 + rbx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v17307;

    // 0x14261786b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8ade82cb0f727030;

    // 0x142617879: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0x24;
    *(uint8_t*)0x7fff001fee46 = 0x5c;
    *(uint8_t*)0x7fff001fee45 = 0x18;
    *(uint8_t*)0x7fff001fee44 = 0xd9;
    *(uint8_t*)0x7fff001fee43 = 0xe8;
    *(uint8_t*)0x7fff001fee42 = 0x19;
    *(uint8_t*)0x7fff001fee41 = 0x8;
    *(uint64_t*)0x7fff001fee40 = v17558;

    // 0x142617881: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v17573;

    // 0x14261788a: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t940;
    *(uint8_t*)0x7fff001fee76 = t941;
    *(uint8_t*)0x7fff001fee75 = t942;
    *(uint8_t*)0x7fff001fee74 = t943;
    *(uint8_t*)0x7fff001fee73 = t944;
    *(uint8_t*)0x7fff001fee72 = t945;
    *(uint8_t*)0x7fff001fee71 = t946;
    *(uint64_t*)0x7fff001fee70 = v17586;

    // 0x142617896: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v17599;

    // 0x1426178a2: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t947;
    *(uint8_t*)0x7fff001feece = t948;
    *(uint8_t*)0x7fff001feecd = t949;
    *(uint8_t*)0x7fff001feecc = t950;
    *(uint8_t*)0x7fff001feecb = t951;
    *(uint8_t*)0x7fff001feeca = t952;
    *(uint8_t*)0x7fff001feec9 = t953;
    *(uint64_t*)0x7fff001feec8 = v17612;

    // 0x1426178ae: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v17625;

    // 0x1426178ba: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t954;
    *(uint8_t*)0x7fff001fef2e = t955;
    *(uint8_t*)0x7fff001fef2d = t956;
    *(uint8_t*)0x7fff001fef2c = t957;
    *(uint8_t*)0x7fff001fef2b = t958;
    *(uint8_t*)0x7fff001fef2a = t959;
    *(uint8_t*)0x7fff001fef29 = t960;
    *(uint64_t*)0x7fff001fef28 = v17638;

    // 0x1426178c2: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x83;
    *(uint8_t*)0x7fff001fef36 = 0x2c;
    *(uint8_t*)0x7fff001fef35 = 0x77;
    *(uint8_t*)0x7fff001fef34 = 0xeb;
    *(uint8_t*)0x7fff001fef33 = 0xe4;
    *(uint8_t*)0x7fff001fef32 = 0x65;
    *(uint8_t*)0x7fff001fef31 = 0xe0;
    *(uint64_t*)0x7fff001fef30 = v17097;

    // 0x142617907: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t961;
    *(uint8_t*)0x7fff001fef46 = t962;
    *(uint8_t*)0x7fff001fef45 = t963;
    *(uint8_t*)0x7fff001fef44 = t964;
    *(uint8_t*)0x7fff001fef43 = t965;
    *(uint8_t*)0x7fff001fef42 = t966;
    *(uint8_t*)0x7fff001fef41 = t967;
    *(uint64_t*)0x7fff001fef40 = v17741;

    // 0x14261792c: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t968;
    *(uint8_t*)0x7fff001fef96 = t969;
    *(uint8_t*)0x7fff001fef95 = t970;
    *(uint8_t*)0x7fff001fef94 = t971;
    *(uint8_t*)0x7fff001fef93 = t972;
    *(uint8_t*)0x7fff001fef92 = t973;
    *(uint8_t*)0x7fff001fef91 = t974;
    *(uint64_t*)0x7fff001fef90 = v17772;

    // 0x142617970: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v17867;

    // 0x1426179ce: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t975;
    *(uint8_t*)0x7fff001fefde = t976;
    *(uint8_t*)0x7fff001fefdd = t977;
    *(uint8_t*)0x7fff001fefdc = t978;
    *(uint8_t*)0x7fff001fefdb = t979;
    *(uint8_t*)0x7fff001fefda = t980;
    *(uint8_t*)0x7fff001fefd9 = t981;
    *(uint64_t*)0x7fff001fefd8 = v17964;

    // 0x1426179e3: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v17985;

    // 0x14038d907: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x14038d90c;

    // 0x14038d914: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x14038d918;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t982;
    *(uint8_t*)0x7fff001feff6 = t983;
    *(uint8_t*)0x7fff001feff5 = t984;
    *(uint8_t*)0x7fff001feff4 = t985;
    *(uint8_t*)0x7fff001feff3 = t986;
    *(uint8_t*)0x7fff001feff2 = t987;
    *(uint8_t*)0x7fff001feff1 = t988;
    *(uint64_t*)0x7fff001feff0 = v18202;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t989;
    *(uint8_t*)0x7fff001fefee = t990;
    *(uint8_t*)0x7fff001fefed = t991;
    *(uint8_t*)0x7fff001fefec = t992;
    *(uint8_t*)0x7fff001fefeb = t993;
    *(uint8_t*)0x7fff001fefea = t994;
    *(uint8_t*)0x7fff001fefe9 = t995;
    *(uint64_t*)0x7fff001fefe8 = v18210;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t996;
    *(uint8_t*)0x7fff001fefe6 = t997;
    *(uint8_t*)0x7fff001fefe5 = t998;
    *(uint8_t*)0x7fff001fefe4 = t999;
    *(uint8_t*)0x7fff001fefe3 = t1000;
    *(uint8_t*)0x7fff001fefe2 = t1001;
    *(uint8_t*)0x7fff001fefe1 = t1002;
    *(uint64_t*)0x7fff001fefe0 = v18242;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1003;
    *(uint8_t*)0x7fff001fefde = t1004;
    *(uint8_t*)0x7fff001fefdd = t1005;
    *(uint8_t*)0x7fff001fefdc = t1006;
    *(uint8_t*)0x7fff001fefdb = t1007;
    *(uint8_t*)0x7fff001fefda = t1008;
    *(uint8_t*)0x7fff001fefd9 = t1009;
    *(uint64_t*)0x7fff001fefd8 = v18240;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xb6bc8a2f05e50e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0xb6bc8a2f05e50e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0xb6bc8a2f05e50e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0xb6bc8a2f05e50e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0xb6bc8a2f05e50e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0xb6bc8a2f05e50e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0xb6bc8a2f05e50e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0xb6bc8a2f05e50e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0xb6bc8a2f05e50e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0xb6bc8a2f05e50e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0xb6bc8a2f05e50e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0xb6bc8a2f05e50e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0xb6bc8a2f05e50e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0xb6bc8a2f05e50e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0xb6bc8a2f05e50e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0xb6bc8a2f05e50e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0xb6bc8a2f05e50e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0xb6bc8a2f05e50e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0xb6bc8a2f05e50e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0xb6bc8a2f05e50e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0xb6bc8a2f05e50e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0xb6bc8a2f05e50e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0xb6bc8a2f05e50e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0xb6bc8a2f05e50e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0xb6bc8a2f05e50e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0xb6bc8a2f05e50e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0xb6bc8a2f05e50e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0xb6bc8a2f05e50e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0xb6bc8a2f05e50e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0xb6bc8a2f05e50e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0xb6bc8a2f05e50e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0xb6bc8a2f05e50e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0xb6bc8a2f05e50e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0xb6bc8a2f05e50e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0xb6bc8a2f05e50e7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0xb6bc8a2f05e50e7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0xb6bc8a2f05e50e80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0xb6bc8a2f05e50e82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0xb6bc8a2f05e50e84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0xb6bc8a2f05e50e86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0xb6bc8a2f05e50e88: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;
```

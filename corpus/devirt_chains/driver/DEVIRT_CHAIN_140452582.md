# Devirtualized pseudocode — chain driver_140452582

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140452582` |
| seed | `0xe2e044b5b210bf3d` |
| insns_emulated | `4000` |
| expected_insns | `2578` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25068` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2471 |
| raw mem_writes | 4497 |
| stmts after lifting | 4402 |
| constant-only writes before fold | 2463 |
| constant-only writes after fold  | 2463 |
| byte-stores coalesced | 187 |
| stmts killed by DCE | 1805 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.88 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2506a
```

## CSE common sub-expressions

```
    t1 = (v4518 & v4503)
    t2 = (v4516 >> 0x1f)
    t3 = (v4527 & v4503)
    t4 = (v4585 ^ v3113)
    t5 = (v4604 * v4490)
    t6 = zext<?>(v4628)
    t7 = zext<?>(v4631)
    t8 = zext<?>(v4738)
    t9 = zext<?>(v4754)
   t10 = (v4762 >> 0x1c)
   t11 = zext<?>(v4771)
   t12 = zext<?>(v4774)
   t13 = zext<?>(v4819)
   t14 = (v4820 << 0x1c)
   t15 = (v4755 | v4830)
   t16 = zext<?>(v4846)
   t17 = (v4622 >> 0x38)
   t18 = concat(extract<63:8>(v4847), 0x0)
   t19 = (v4897 >> 0x3e)
   t20 = zext<?>(v5058)
   t21 = (v5059 << 0x38)
   t22 = (v4837 & v5068)
   t23 = (v5070 | v5061)
   t24 = (v5086 ^ v5084)
   t25 = (v5088 * v5084)
   t26 = (v5099 >> 0x3c)
   t27 = (v5108 >> 0x20)
   t28 = (v5110 >> (zext<64>(extract<7:0>(v5101)) & 0x3f))
   t29 = (v5126 ^ v5124)
   t30 = (v5128 * v5124)
   t31 = (v5139 >> 0x3c)
   t32 = (v5148 >> 0x20)
   t33 = (v5150 >> (zext<64>(extract<7:0>(v5141)) & 0x3f))
   t34 = (v5117 ^ v5095)
   t35 = (v5164 * v5084)
   t36 = (v5157 ^ v5135)
   t37 = (v5175 * v5124)
   t38 = (v5171 ^ v5182)
   t39 = concat(0x0, ((v5201 == 1) ? 0x1 : 0x0))
   t40 = (v5211 ^ v5209)
   t41 = (v5213 * v5209)
   t42 = (v5224 >> 0x3c)
   t43 = (v5233 >> 0x20)
   t44 = (v5235 >> (zext<64>(extract<7:0>(v5226)) & 0x3f))
   t45 = (v5242 ^ v5220)
   t46 = (v5249 * v5209)
   t47 = (v5256 ^ v5182)
   t48 = concat(extract<63:8>(v5260), ((v5275 == 1) ? 0x1 : 0x0))
   t49 = (v5077 ^ v5283)
   t50 = (v5285 * v5283)
   t51 = (v5296 >> 0x3c)
   t52 = (v5305 >> 0x20)
   t53 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
   t54 = (v5314 ^ v5292)
   t55 = (v5321 * v5283)
   t56 = (v5328 ^ v5182)
   t57 = zext<?>(v5339)
   t58 = concat(extract<63:8>(v5340), (((v5275 == 1) ? 0x1 : 0x0) & ((v5201 == 1) ? 0x1 : 0x0)))
   t59 = concat(0x0, ((v5364 == 1) ? 0x1 : 0x0))
   t60 = (v5375 * v3113)
   t61 = zext<?>(v5382)
   t62 = zext<?>(v5392)
   t63 = zext<?>(v5400)
   t64 = zext<?>(v5405)
   t65 = zext<?>(v5415)
   t66 = zext<?>(v5418)
   t67 = (v5426 >> 0x1c)
   t68 = zext<?>(v5437)
   t69 = zext<?>(v5440)
   t70 = zext<?>(v5475)
   t71 = (v5476 << 0x1c)
   t72 = (v5419 | v5488)
   t73 = zext<?>(v5502)
   t74 = (v5428 >> 0x38)
   t75 = concat(extract<63:8>(v5503), 0x0)
   t76 = concat(extract<63:8>(v5488), 0x1)
   t77 = zext<?>(v5567)
   t78 = (v5568 << 0x38)
   t79 = (v5495 & v5068)
   t80 = (v5577 | v5570)
   t81 = (v5593 ^ v5591)
   t82 = (v5595 * v5591)
   t83 = (v5606 >> 0x3c)
   t84 = (v5615 >> 0x20)
   t85 = (v5617 >> (zext<64>(extract<7:0>(v5608)) & 0x3f))
   t86 = (v5624 ^ v5602)
   t87 = (v5631 * v5591)
   t88 = (v5644 ^ v5642)
   t89 = (v5646 * v5642)
   t90 = (v5657 >> 0x3c)
   t91 = (v5666 >> 0x20)
   t92 = (v5668 >> (zext<64>(extract<7:0>(v5659)) & 0x3f))
   t93 = (v5675 ^ v5653)
   t94 = (v5682 * v5642)
   t95 = (v5689 ^ v5638)
   t96 = (v5700 ^ v5693)
   t97 = (v5711 ^ v5709)
   t98 = (v5713 * v5709)
   t99 = (v5724 >> 0x3c)
  t100 = (v5733 >> 0x20)
  t101 = (v5735 >> (zext<64>(extract<7:0>(v5726)) & 0x3f))
  t102 = (v5742 ^ v5720)
  t103 = (v5749 * v5709)
  t104 = (v5756 ^ v5638)
  t105 = (v5767 ^ v5760)
  t106 = (v5769 | v5702)
  t107 = concat(0x0, ((v5788 == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v5792)
  t109 = (v5584 ^ v5802)
  t110 = (v5804 * v5802)
  t111 = (v5815 >> 0x3c)
  t112 = (v5824 >> 0x20)
  t113 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
  t114 = (v5833 ^ v5811)
  t115 = (v5840 * v5802)
  t116 = (v5847 ^ v5638)
  t117 = concat(0x0, ((v5866 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v5881)
  t119 = zext<?>(v5889)
  t120 = (v5908 * v5890)
  t121 = (v5914 + v5910)
  t122 = (v5916 + v5938)
  t123 = (v7860 * v7858)
  t124 = (v7870 * v7854)
  t125 = (v7872 + v7864)
  t126 = (v7886 * v7876)
  t127 = (v7868 * v7862)
  t128 = (v7907 + v7892)
  t129 = (v7900 + v7909)
  t130 = (v7925 + v7917)
  t131 = (v7927 + v7888)
  t132 = (v7976 + v7909)
  t133 = zext<?>(v7992)
  t134 = (v7995 & 0xffffffffffffff00)
  t135 = (v7993 | v7997)
  t136 = (v8004 * v7858)
  t137 = (v8011 + v7892)
  t138 = (v7983 + v7966)
  t139 = (v8015 + v7966)
  t140 = (v8084 + v8076)
  t141 = (v8146 - v8144)
  t142 = (v8216 - v8144)
  t143 = (v8223 - v8210)
  t144 = (v8239 + v8231)
  t145 = (v8210 + v8144)
  t146 = (v8532 * v8534)
  t147 = (v8542 * v8540)
  t148 = (v8550 + v8546)
  t149 = (v8576 * v8534)
  t150 = (v8651 + v8620)
  t151 = (v8528 + v8620)
  t152 = (v8687 + v8679)
  t153 = (v8721 * v8544)
  t154 = (v8870 - v8628)
  t155 = (v8872 - v8861)
  t156 = (v8890 + v8888)
  t157 = (v8934 + v8920)
  t158 = zext<?>(v8982)
  t159 = concat(extract<63:8>(v8983), (((v5866 == 1) ? 0x1 : 0x0) & v5799))
  t160 = zext<?>(v8994)
  t161 = concat(extract<63:8>(v8992), (v5381 & ((v5364 == 1) ? 0x1 : 0x0)))
  t162 = concat(0xfbf7ff759ddfbf, ((v5275 == 1) ? 0x1 : 0x0))
  t163 = concat(0xfbf7ff759ddfbf, (((v5275 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)))
  t164 = concat(0xfbf7ff759ddfbf, ((((v5275 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)) & ((v5201 == 1) ? 0x1 : 0x0)))
  t165 = concat(extract<63:8>(v8992), ((v5381 & ((v5364 == 1) ? 0x1 : 0x0)) + (((v5866 == 1) ? 0x1 : 0x0) & v5799)))
  t166 = concat(0xfbf7ff759ddfbf, (((((v5275 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)) & ((v5201 == 1) ? 0x1 : 0x0)) & (((v5866 == 1) ? 0x1 : 0x0) & v5799)))
  t167 = zext<?>(v9035)
  t168 = zext<?>(v9038)
  t169 = concat(extract<63:8>(v9036), (((v5381 & ((v5364 == 1) ? 0x1 : 0x0)) + (((v5866 == 1) ? 0x1 : 0x0) & v5799)) - (((((v5275 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)) & ((v5201 == 1) ? 0x1 : 0x0)) & (((v5866 == 1) ? 0x1 : 0x0) & v5799))))
  t170 = concat(extract<63:8>(v8983), (((~(v9086) & ~(v9090)) == 1) ? 0x1 : 0x0))
  t171 = concat(extract<63:8>(v9036), ((((v5381 & ((v5364 == 1) ? 0x1 : 0x0)) + (((v5866 == 1) ? 0x1 : 0x0) & v5799)) - (((((v5275 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)) & ((v5201 == 1) ? 0x1 : 0x0)) & (((v5866 == 1) ? 0x1 : 0x0) & v5799))) & 0x7))
  t172 = zext<?>(v9109)
  t173 = concat(extract<63:8>(v9110), ((((~(v9086) & ~(v9090)) == 1) ? 0x1 : 0x0) - zext<?>(v9103)))
  t174 = zext<?>(v9120)
  t175 = concat(extract<63:8>(v9121), (extract<7:0>((v9112 * 0x8)) | ((((v5381 & ((v5364 == 1) ? 0x1 : 0x0)) + (((v5866 == 1) ? 0x1 : 0x0) & v5799)) - (((((v5275 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)) & ((v5201 == 1) ? 0x1 : 0x0)) & (((v5866 == 1) ? 0x1 : 0x0) & v5799))) & 0x7)))
  t176 = concat(extract<63:8>(v9036), (((~(v9132) & ~(v9136)) == 1) ? 0x1 : 0x0))
  t177 = concat(extract<63:8>(v9121), ((extract<7:0>((v9112 * 0x8)) | ((((v5381 & ((v5364 == 1) ? 0x1 : 0x0)) + (((v5866 == 1) ? 0x1 : 0x0) & v5799)) - (((((v5275 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)) & ((v5201 == 1) ? 0x1 : 0x0)) & (((v5866 == 1) ? 0x1 : 0x0) & v5799))) & 0x7)) & 0x3f))
  t178 = concat(extract<63:8>(v9036), ((((~(v9132) & ~(v9136)) == 1) ? 0x1 : 0x0) << 0x6))
  t179 = concat(extract<63:8>(v9121), (((extract<7:0>((v9112 * 0x8)) | ((((v5381 & ((v5364 == 1) ? 0x1 : 0x0)) + (((v5866 == 1) ? 0x1 : 0x0) & v5799)) - (((((v5275 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)) & ((v5201 == 1) ? 0x1 : 0x0)) & (((v5866 == 1) ? 0x1 : 0x0) & v5799))) & 0x7)) & 0x3f) - ((((~(v9132) & ~(v9136)) == 1) ? 0x1 : 0x0) << 0x6)))
  t180 = zext<?>(v9172)
  t181 = zext<?>(v9265)
  t182 = zext<?>(v9274)
  t183 = zext<?>(v9279)
  t184 = zext<?>(v9287)
  t185 = (v9295 >> 0x1c)
  t186 = zext<?>(v9304)
  t187 = zext<?>(v9307)
  t188 = zext<?>(v9323)
  t189 = zext<?>(v9349)
  t190 = (v9324 << 0x1c)
  t191 = (v9288 | v9357)
  t192 = (v9371 >> 0x38)
  t193 = (v9481 & v9483)
  t194 = zext<?>(v9493)
  t195 = (v9494 << 0x38)
  t196 = (v9485 | v9496)
  t197 = (v9510 * v9503)
  t198 = (v9518 * v9516)
  t199 = (v9520 + v9261)
  t200 = (v9555 - v4564)
  t201 = (v9565 + v9557)
  t202 = (v9615 + v4585)
  t203 = (v9638 - v9640)
  t204 = (v9650 + v9642)
  t205 = (v9675 - v9671)
  t206 = (v9691 + v9683)
  t207 = (v9652 - v9671)
  t208 = (v9671 + v9640)
  t209 = (v9731 + v9739)
  t210 = (v11592 ^ v11590)
  t211 = (v11596 * v11590)
  t212 = (v11607 >> 0x3c)
  t213 = (v11616 >> 0x20)
  t214 = (v11618 >> (zext<64>(extract<7:0>(v11609)) & 0x3f))
  t215 = (v11634 ^ v11632)
  t216 = (v11638 * v11632)
  t217 = (v11649 >> 0x3c)
  t218 = (v11658 >> 0x20)
  t219 = (v11660 >> (zext<64>(extract<7:0>(v11651)) & 0x3f))
  t220 = (v11625 ^ v11603)
  t221 = (v11674 * v11590)
  t222 = (v11667 ^ v11645)
  t223 = (v11685 * v11632)
  t224 = (v11692 ^ v11681)
  t225 = (v11703 ^ v11696)
  t226 = (v11725 ^ v11712)
  t227 = (v11727 * v11712)
  t228 = (v11738 >> 0x3c)
  t229 = (v11747 >> 0x20)
  t230 = (v11749 >> (zext<64>(extract<7:0>(v11740)) & 0x3f))
  t231 = (v11756 ^ v11734)
  t232 = (v11763 * v11712)
  t233 = (v11770 ^ v11681)
  t234 = (v11781 ^ v11774)
  t235 = (v11783 | v11705)
  t236 = concat(0x0, ((v11866 == 1) ? 0x1 : 0x0))
  t237 = (v11872 ^ v11870)
  t238 = (v11874 * v11870)
  t239 = (v11885 >> 0x3c)
  t240 = (v11894 >> 0x20)
  t241 = (v11896 >> (zext<64>(extract<7:0>(v11887)) & 0x3f))
  t242 = (v11903 ^ v11881)
  t243 = (v11910 * v11870)
  t244 = (v11917 ^ v11681)
  t245 = concat(0x0, ((v11943 == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v11947)
  t247 = (v11948 | v12411)
  t248 = (v13672 ^ v13668)
  t249 = (v13674 * v13668)
  t250 = (v13685 >> 0x3c)
  t251 = (v13694 >> 0x20)
  t252 = (v13696 >> (zext<64>(extract<7:0>(v13687)) & 0x3f))
  t253 = (v13703 ^ v13681)
  t254 = (v13720 * v13668)
  t255 = (v13733 ^ v13731)
  t256 = (v13735 * v13731)
  t257 = (v13746 >> 0x3c)
  t258 = (v13755 >> 0x20)
  t259 = (v13757 >> (zext<64>(extract<7:0>(v13748)) & 0x3f))
  t260 = (v13764 ^ v13742)
  t261 = (v13771 * v13731)
  t262 = (v13727 ^ v13778)
  t263 = (v13791 ^ v13789)
  t264 = (v13793 * v13789)
  t265 = (v13804 >> 0x3c)
  t266 = (v13813 >> 0x20)
  t267 = (v13815 >> (zext<64>(extract<7:0>(v13806)) & 0x3f))
  t268 = (v13829 ^ v13782)
  t269 = (v13822 ^ v13800)
  t270 = (v13838 * v13789)
  t271 = (v13845 ^ v13778)
  t272 = (v13856 ^ v13849)
  t273 = (v13858 | v13831)
  t274 = (v13874 ^ v13872)
  t275 = (v13876 * v13872)
  t276 = (v13887 >> 0x3c)
  t277 = (v13896 >> 0x20)
  t278 = (v13898 >> (zext<64>(extract<7:0>(v13889)) & 0x3f))
  t279 = (v13905 ^ v13883)
  t280 = (v13912 * v13872)
  t281 = (v13919 ^ v13778)
  t282 = (v13930 ^ v13923)
  t283 = (v13932 | v13865)
  t284 = concat(0x0, ((v13981 == 1) ? 0x1 : 0x0))
  t285 = (v14116 ^ v14114)
  t286 = (v14118 * v14114)
  t287 = (v14129 >> 0x3c)
  t288 = (v14138 >> 0x20)
  t289 = (v14140 >> (zext<64>(extract<7:0>(v14131)) & 0x3f))
  t290 = zext<?>(v14169)
  t291 = (v14147 ^ v14125)
  t292 = (v14188 * v14114)
  t293 = (v14195 ^ v13778)
  t294 = (v14238 - v13656)
  t295 = (v14240 - v13965)
  t296 = (v14256 + v14248)
  t297 = (v14258 * v14170)
  t298 = (v14284 + v14292)
  t299 = (v14445 & 0xffffffffffffff00)
  t300 = (v14454 | v14447)
  t301 = (v14463 * v14456)
  t302 = (v14484 | v14447)
  t303 = (v14486 * v14506)
  t304 = (v14508 + v14465)
  t305 = (v14648 | v14493)
  t306 = (v14650 * v14506)
  t307 = (v14657 + v14661)
  t308 = (v14805 | v14807)
  t309 = (v14809 * v14816)
  t310 = (v14818 + v14661)
  t311 = (v14456 * v14816)
  t312 = (v15006 | v14807)
  t313 = (v15008 * v15015)
  t314 = (v15017 + v14661)
  t315 = (v15183 | v14807)
  t316 = (v15185 * v15192)
  t317 = (v15194 + v14661)
  t318 = (v13985 + v14661)
  t319 = (v15366 + v15392)
  t320 = (v15382 - v15392)
  t321 = (v15414 | v15416)
  t322 = (v15404 * v15418)
  t323 = (v15425 + v15396)
  t324 = (v15465 - v15463)
  t325 = (v15467 * v15418)
  t326 = (v15475 + v15463)
  t327 = (v15502 * v15418)
  t328 = (v15506 + v15500)
  t329 = (v15529 * v15531)
  t330 = (v15533 * v15418)
  t331 = (v15537 + v15531)
  t332 = -(v15656)
  t333 = (v15666 * v15418)
  t334 = (v15674 + v15656)
  t335 = (v15718 * v15418)
  t336 = (v15749 * v15751)
  t337 = (v15753 * v15418)
  t338 = (v15757 + v15751)
  t339 = -(v15780)
  t340 = (v15784 * v15418)
  t341 = (v15792 + v15780)
  t342 = (v14230 - v15825)
  t343 = (v15837 + v15829)
  t344 = (v15839 * v15412)
  t345 = (v15857 + v15865)
  t346 = (v15928 * v15412)
  t347 = (v15948 + v15936)
  t348 = (v15964 + v15956)
  t349 = (v15966 + v15439)
  t350 = (v16148 * v16146)
  t351 = (v16154 >> 0x20)
  t352 = (v16163 >> 0x3c)
  t353 = (v16156 >> (zext<64>(extract<7:0>(v16165)) & 0x3f))
  t354 = (v16172 ^ v16150)
  t355 = (v16181 * v16146)
  t356 = (v16188 ^ v16142)
  t357 = (v16144 << 0x30)
  t358 = (v16199 | v16038)
  t359 = (v16213 * v16192)
  t360 = -(v16215)
  t361 = (v16231 * v16192)
  t362 = (v16237 ^ v16142)
  t363 = (v16239 ^ v16233)
  t364 = (v16253 * v16192)
  t365 = (v16259 - v16255)
  t366 = extract<63:56>(v2048)
  t367 = extract<55:48>(v2048)
  t368 = extract<47:40>(v2048)
  t369 = extract<39:32>(v2048)
  t370 = extract<31:24>(v2048)
  t371 = extract<23:16>(v2048)
  t372 = extract<15:8>(v2048)
  t373 = extract<63:56>(v2050)
  t374 = extract<55:48>(v2050)
  t375 = extract<47:40>(v2050)
  t376 = extract<39:32>(v2050)
  t377 = extract<31:24>(v2050)
  t378 = extract<23:16>(v2050)
  t379 = extract<15:8>(v2050)
  t380 = extract<63:56>(v2054)
  t381 = extract<55:48>(v2054)
  t382 = extract<47:40>(v2054)
  t383 = extract<39:32>(v2054)
  t384 = extract<31:24>(v2054)
  t385 = extract<23:16>(v2054)
  t386 = extract<15:8>(v2054)
  t387 = extract<63:56>(v2058)
  t388 = extract<55:48>(v2058)
  t389 = extract<47:40>(v2058)
  t390 = extract<39:32>(v2058)
  t391 = extract<31:24>(v2058)
  t392 = extract<23:16>(v2058)
  t393 = extract<15:8>(v2058)
  t394 = extract<63:56>(v2056)
  t395 = extract<55:48>(v2056)
  t396 = extract<47:40>(v2056)
  t397 = extract<39:32>(v2056)
  t398 = extract<31:24>(v2056)
  t399 = extract<23:16>(v2056)
  t400 = extract<15:8>(v2056)
  t401 = extract<63:56>(v2051)
  t402 = extract<55:48>(v2051)
  t403 = extract<47:40>(v2051)
  t404 = extract<39:32>(v2051)
  t405 = extract<31:24>(v2051)
  t406 = extract<23:16>(v2051)
  t407 = extract<15:8>(v2051)
  t408 = extract<63:56>(v2053)
  t409 = extract<55:48>(v2053)
  t410 = extract<47:40>(v2053)
  t411 = extract<39:32>(v2053)
  t412 = extract<31:24>(v2053)
  t413 = extract<23:16>(v2053)
  t414 = extract<15:8>(v2053)
  t415 = extract<63:56>(v2055)
  t416 = extract<55:48>(v2055)
  t417 = extract<47:40>(v2055)
  t418 = extract<39:32>(v2055)
  t419 = extract<31:24>(v2055)
  t420 = extract<23:16>(v2055)
  t421 = extract<15:8>(v2055)
  t422 = extract<63:56>(v2057)
  t423 = extract<55:48>(v2057)
  t424 = extract<47:40>(v2057)
  t425 = extract<39:32>(v2057)
  t426 = extract<31:24>(v2057)
  t427 = extract<23:16>(v2057)
  t428 = extract<15:8>(v2057)
  t429 = extract<63:56>(v2403)
  t430 = extract<55:48>(v2403)
  t431 = extract<47:40>(v2403)
  t432 = extract<39:32>(v2403)
  t433 = extract<31:24>(v2403)
  t434 = extract<23:16>(v2403)
  t435 = extract<15:8>(v2403)
  t436 = extract<63:56>(v2059)
  t437 = extract<55:48>(v2059)
  t438 = extract<47:40>(v2059)
  t439 = extract<39:32>(v2059)
  t440 = extract<31:24>(v2059)
  t441 = extract<23:16>(v2059)
  t442 = extract<15:8>(v2059)
  t443 = extract<63:56>(v2049)
  t444 = extract<55:48>(v2049)
  t445 = extract<47:40>(v2049)
  t446 = extract<39:32>(v2049)
  t447 = extract<31:24>(v2049)
  t448 = extract<23:16>(v2049)
  t449 = extract<15:8>(v2049)
  t450 = extract<63:56>(v2988)
  t451 = extract<55:48>(v2988)
  t452 = extract<47:40>(v2988)
  t453 = extract<39:32>(v2988)
  t454 = extract<31:24>(v2988)
  t455 = extract<23:16>(v2988)
  t456 = extract<15:8>(v2988)
  t457 = extract<63:56>(v3035)
  t458 = extract<55:48>(v3035)
  t459 = extract<47:40>(v3035)
  t460 = extract<39:32>(v3035)
  t461 = extract<31:24>(v3035)
  t462 = extract<23:16>(v3035)
  t463 = extract<15:8>(v3035)
  t464 = extract<63:56>(v3061)
  t465 = extract<55:48>(v3061)
  t466 = extract<47:40>(v3061)
  t467 = extract<39:32>(v3061)
  t468 = extract<31:24>(v3061)
  t469 = extract<23:16>(v3061)
  t470 = extract<15:8>(v3061)
  t471 = extract<63:56>(v3087)
  t472 = extract<55:48>(v3087)
  t473 = extract<47:40>(v3087)
  t474 = extract<39:32>(v3087)
  t475 = extract<31:24>(v3087)
  t476 = extract<23:16>(v3087)
  t477 = extract<15:8>(v3087)
  t478 = extract<63:56>(v3100)
  t479 = extract<55:48>(v3100)
  t480 = extract<47:40>(v3100)
  t481 = extract<39:32>(v3100)
  t482 = extract<31:24>(v3100)
  t483 = extract<23:16>(v3100)
  t484 = extract<15:8>(v3100)
  t485 = extract<63:56>(v3113)
  t486 = extract<55:48>(v3113)
  t487 = extract<47:40>(v3113)
  t488 = extract<39:32>(v3113)
  t489 = extract<31:24>(v3113)
  t490 = extract<23:16>(v3113)
  t491 = extract<15:8>(v3113)
  t492 = extract<63:56>(v3126)
  t493 = extract<55:48>(v3126)
  t494 = extract<47:40>(v3126)
  t495 = extract<39:32>(v3126)
  t496 = extract<31:24>(v3126)
  t497 = extract<23:16>(v3126)
  t498 = extract<15:8>(v3126)
  t499 = extract<63:56>(v3139)
  t500 = extract<55:48>(v3139)
  t501 = extract<47:40>(v3139)
  t502 = extract<39:32>(v3139)
  t503 = extract<31:24>(v3139)
  t504 = extract<23:16>(v3139)
  t505 = extract<15:8>(v3139)
  t506 = extract<63:56>(v4604)
  t507 = extract<55:48>(v4604)
  t508 = extract<47:40>(v4604)
  t509 = extract<39:32>(v4604)
  t510 = extract<31:24>(v4604)
  t511 = extract<23:16>(v4604)
  t512 = extract<15:8>(v4604)
  t513 = extract<31:0>(v4622)
  t514 = (v4628 & 0xfffffff)
  t515 = extract<63:56>(v4520)
  t516 = extract<55:48>(v4520)
  t517 = extract<47:40>(v4520)
  t518 = extract<39:32>(v4520)
  t519 = extract<31:24>(v4520)
  t520 = extract<23:16>(v4520)
  t521 = extract<15:8>(v4520)
  t522 = (v4738 & 0xfffffff)
  t523 = extract<31:0>(v4764)
  t524 = (v4771 & 0xfffffff)
  t525 = (v4819 & 0xfffffff)
  t526 = extract<7:0>(v5049)
  t527 = zext<?>(v5057)
  t528 = (v5186 - v5193)
  t529 = (v5260 - v5267)
  t530 = extract<31:0>(v5277)
  t531 = (v5332 - v5349)
  t532 = ((v5364 == 1) ? 0x1 : 0x0)
  t533 = extract<31:0>(v5366)
  t534 = (((v5275 == 1) ? 0x1 : 0x0) & ((v5201 == 1) ? 0x1 : 0x0))
  t535 = zext<?>(v5381)
  t536 = extract<31:24>(v5382)
  t537 = extract<23:16>(v5382)
  t538 = extract<15:8>(v5382)
  t539 = (v5382 & extract<31:0>(v5366))
  t540 = extract<31:0>(v5377)
  t541 = (v5400 & 0xfffffff)
  t542 = (v5415 & 0xfffffff)
  t543 = extract<31:0>(v5430)
  t544 = (v5437 & 0xfffffff)
  t545 = (v5475 & 0xfffffff)
  t546 = extract<7:0>(v5558)
  t547 = zext<?>(v5566)
  t548 = extract<31:0>(v5790)
  t549 = (v5851 - v5858)
  t550 = ((v5866 == 1) ? 0x1 : 0x0)
  t551 = extract<31:0>(v5870)
  t552 = (v5792 & extract<31:0>(v5870))
  t553 = (v5881 | v5392)
  t554 = extract<63:56>(v5890)
  t555 = extract<55:48>(v5890)
  t556 = extract<47:40>(v5890)
  t557 = extract<39:32>(v5890)
  t558 = extract<31:24>(v5889)
  t559 = extract<23:16>(v5889)
  t560 = extract<15:8>(v5889)
  t561 = extract<7:0>(v7862)
  t562 = zext<?>(v7991)
  t563 = extract<63:56>(v8304)
  t564 = extract<55:48>(v8304)
  t565 = extract<47:40>(v8304)
  t566 = extract<39:32>(v8304)
  t567 = extract<31:24>(v8304)
  t568 = extract<23:16>(v8304)
  t569 = extract<15:8>(v8304)
  t570 = extract<31:0>(v9020)
  t571 = ((((v5866 == 1) ? 0x1 : 0x0) & v5799) - ((v5381 & ((v5364 == 1) ? 0x1 : 0x0)) + (((v5866 == 1) ? 0x1 : 0x0) & v5799)))
  t572 = (((v5381 & ((v5364 == 1) ? 0x1 : 0x0)) + (((v5866 == 1) ? 0x1 : 0x0) & v5799)) - ((((v5381 & ((v5364 == 1) ? 0x1 : 0x0)) + (((v5866 == 1) ? 0x1 : 0x0) & v5799)) - (((((v5275 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)) & ((v5201 == 1) ? 0x1 : 0x0)) & (((v5866 == 1) ? 0x1 : 0x0) & v5799))) & 0x7))
  t573 = extract<31:0>(v9092)
  t574 = extract<31:0>((v9112 * 0x8))
  t575 = (((((~(v9086) & ~(v9090)) == 1) ? 0x1 : 0x0) - zext<?>(v9103)) - (((~(v9086) & ~(v9090)) == 1) ? 0x1 : 0x0))
  t576 = (((extract<7:0>((v9112 * 0x8)) | ((((v5381 & ((v5364 == 1) ? 0x1 : 0x0)) + (((v5866 == 1) ? 0x1 : 0x0) & v5799)) - (((((v5275 == 1) ? 0x1 : 0x0) & ((v5364 == 1) ? 0x1 : 0x0)) & ((v5201 == 1) ? 0x1 : 0x0)) & (((v5866 == 1) ? 0x1 : 0x0) & v5799))) & 0x7)) & 0x3f) - ((((~(v9132) & ~(v9136)) == 1) ? 0x1 : 0x0) << 0x6))
  t577 = zext<?>(v9171)
  t578 = extract<31:0>(v9261)
  t579 = (v9274 & 0xfffffff)
  t580 = (v9265 & 0xfffffff)
  t581 = extract<31:0>(v9297)
  t582 = (v9304 & 0xfffffff)
  t583 = (0xfffffff & v9323)
  t584 = extract<63:56>(v8136)
  t585 = extract<55:48>(v8136)
  t586 = extract<47:40>(v8136)
  t587 = extract<39:32>(v8136)
  t588 = extract<31:24>(v8136)
  t589 = extract<23:16>(v8136)
  t590 = extract<15:8>(v8136)
  t591 = extract<63:56>(v9414)
  t592 = extract<55:48>(v9414)
  t593 = extract<47:40>(v9414)
  t594 = extract<39:32>(v9414)
  t595 = extract<31:24>(v9414)
  t596 = extract<23:16>(v9414)
  t597 = extract<15:8>(v9414)
  t598 = extract<63:56>(v8851)
  t599 = extract<55:48>(v8851)
  t600 = extract<47:40>(v8851)
  t601 = extract<39:32>(v8851)
  t602 = extract<31:24>(v8851)
  t603 = extract<23:16>(v8851)
  t604 = extract<15:8>(v8851)
  t605 = extract<63:56>(v8942)
  t606 = extract<55:48>(v8942)
  t607 = extract<47:40>(v8942)
  t608 = extract<39:32>(v8942)
  t609 = extract<31:24>(v8942)
  t610 = extract<23:16>(v8942)
  t611 = extract<15:8>(v8942)
  t612 = extract<7:0>(v9473)
  t613 = zext<?>(v9492)
  t614 = extract<63:56>(v9536)
  t615 = extract<55:48>(v9536)
  t616 = extract<47:40>(v9536)
  t617 = extract<39:32>(v9536)
  t618 = extract<31:24>(v9536)
  t619 = extract<23:16>(v9536)
  t620 = extract<15:8>(v9536)
  t621 = extract<63:56>(v9619)
  t622 = extract<55:48>(v9619)
  t623 = extract<47:40>(v9619)
  t624 = extract<39:32>(v9619)
  t625 = extract<31:24>(v9619)
  t626 = extract<23:16>(v9619)
  t627 = extract<15:8>(v9619)
  t628 = extract<63:56>(v9753)
  t629 = extract<55:48>(v9753)
  t630 = extract<47:40>(v9753)
  t631 = extract<39:32>(v9753)
  t632 = extract<31:24>(v9753)
  t633 = extract<23:16>(v9753)
  t634 = extract<15:8>(v9753)
  t635 = extract<63:56>(v10176)
  t636 = extract<55:48>(v10176)
  t637 = extract<47:40>(v10176)
  t638 = extract<39:32>(v10176)
  t639 = extract<31:24>(v10176)
  t640 = extract<23:16>(v10176)
  t641 = extract<15:8>(v10176)
  t642 = extract<63:56>(v11636)
  t643 = extract<55:48>(v11636)
  t644 = extract<47:40>(v11636)
  t645 = extract<39:32>(v11636)
  t646 = extract<31:24>(v11636)
  t647 = extract<23:16>(v11636)
  t648 = extract<15:8>(v11636)
  t649 = (v11921 - v11928)
  t650 = (extract<31:0>(v11945) & extract<31:0>(v11868))
  t651 = extract<63:56>(v12639)
  t652 = extract<55:48>(v12639)
  t653 = extract<47:40>(v12639)
  t654 = extract<39:32>(v12639)
  t655 = extract<31:24>(v12639)
  t656 = extract<23:16>(v12639)
  t657 = extract<15:8>(v12639)
  t658 = extract<63:56>(v13987)
  t659 = extract<55:48>(v13987)
  t660 = extract<47:40>(v13987)
  t661 = extract<39:32>(v13987)
  t662 = extract<31:24>(v13987)
  t663 = extract<23:16>(v13987)
  t664 = extract<15:8>(v13987)
  t665 = extract<63:56>(v14013)
  t666 = extract<55:48>(v14013)
  t667 = extract<47:40>(v14013)
  t668 = extract<39:32>(v14013)
  t669 = extract<31:24>(v14013)
  t670 = extract<23:16>(v14013)
  t671 = extract<15:8>(v14013)
  t672 = extract<63:56>(v14026)
  t673 = extract<55:48>(v14026)
  t674 = extract<47:40>(v14026)
  t675 = extract<39:32>(v14026)
  t676 = extract<31:24>(v14026)
  t677 = extract<23:16>(v14026)
  t678 = extract<15:8>(v14026)
  t679 = extract<63:56>(v14039)
  t680 = extract<55:48>(v14039)
  t681 = extract<47:40>(v14039)
  t682 = extract<39:32>(v14039)
  t683 = extract<31:24>(v14039)
  t684 = extract<23:16>(v14039)
  t685 = extract<15:8>(v14039)
  t686 = extract<63:56>(v14052)
  t687 = extract<55:48>(v14052)
  t688 = extract<47:40>(v14052)
  t689 = extract<39:32>(v14052)
  t690 = extract<31:24>(v14052)
  t691 = extract<23:16>(v14052)
  t692 = extract<15:8>(v14052)
  t693 = extract<63:56>(v14065)
  t694 = extract<55:48>(v14065)
  t695 = extract<47:40>(v14065)
  t696 = extract<39:32>(v14065)
  t697 = extract<31:24>(v14065)
  t698 = extract<23:16>(v14065)
  t699 = extract<15:8>(v14065)
  t700 = (extract<31:0>(v14112) & 0x1)
  t701 = extract<63:56>(v14170)
  t702 = extract<55:48>(v14170)
  t703 = extract<47:40>(v14170)
  t704 = extract<39:32>(v14170)
  t705 = extract<31:24>(v14169)
  t706 = extract<23:16>(v14169)
  t707 = extract<15:8>(v14169)
  t708 = extract<63:56>(v14296)
  t709 = extract<55:48>(v14296)
  t710 = extract<47:40>(v14296)
  t711 = extract<39:32>(v14296)
  t712 = extract<31:24>(v14296)
  t713 = extract<23:16>(v14296)
  t714 = extract<15:8>(v14296)
  t715 = extract<63:56>(v14447)
  t716 = extract<55:48>(v14447)
  t717 = extract<47:40>(v14447)
  t718 = extract<39:32>(v14447)
  t719 = extract<31:24>(v14447)
  t720 = extract<23:16>(v14447)
  t721 = extract<15:8>(v14447)
  t722 = extract<63:56>(v15439)
  t723 = extract<55:48>(v15439)
  t724 = extract<47:40>(v15439)
  t725 = extract<39:32>(v15439)
  t726 = extract<31:24>(v15439)
  t727 = extract<23:16>(v15439)
  t728 = extract<15:8>(v15439)
  t729 = extract<63:56>(v15429)
  t730 = extract<55:48>(v15429)
  t731 = extract<47:40>(v15429)
  t732 = extract<39:32>(v15429)
  t733 = extract<31:24>(v15429)
  t734 = extract<23:16>(v15429)
  t735 = extract<15:8>(v15429)
  t736 = extract<63:56>(v15479)
  t737 = extract<55:48>(v15479)
  t738 = extract<47:40>(v15479)
  t739 = extract<39:32>(v15479)
  t740 = extract<31:24>(v15479)
  t741 = extract<23:16>(v15479)
  t742 = extract<15:8>(v15479)
  t743 = extract<63:56>(v15510)
  t744 = extract<55:48>(v15510)
  t745 = extract<47:40>(v15510)
  t746 = extract<39:32>(v15510)
  t747 = extract<31:24>(v15510)
  t748 = extract<23:16>(v15510)
  t749 = extract<15:8>(v15510)
  t750 = extract<63:56>(v15541)
  t751 = extract<55:48>(v15541)
  t752 = extract<47:40>(v15541)
  t753 = extract<39:32>(v15541)
  t754 = extract<31:24>(v15541)
  t755 = extract<23:16>(v15541)
  t756 = extract<15:8>(v15541)
  t757 = extract<63:56>(v15678)
  t758 = extract<55:48>(v15678)
  t759 = extract<47:40>(v15678)
  t760 = extract<39:32>(v15678)
  t761 = extract<31:24>(v15678)
  t762 = extract<23:16>(v15678)
  t763 = extract<15:8>(v15678)
  t764 = extract<63:56>(v15730)
  t765 = extract<55:48>(v15730)
  t766 = extract<47:40>(v15730)
  t767 = extract<39:32>(v15730)
  t768 = extract<31:24>(v15730)
  t769 = extract<23:16>(v15730)
  t770 = extract<15:8>(v15730)
  t771 = extract<63:56>(v15761)
  t772 = extract<55:48>(v15761)
  t773 = extract<47:40>(v15761)
  t774 = extract<39:32>(v15761)
  t775 = extract<31:24>(v15761)
  t776 = extract<23:16>(v15761)
  t777 = extract<15:8>(v15761)
  t778 = extract<63:56>(v15796)
  t779 = extract<55:48>(v15796)
  t780 = extract<47:40>(v15796)
  t781 = extract<39:32>(v15796)
  t782 = extract<31:24>(v15796)
  t783 = extract<23:16>(v15796)
  t784 = extract<15:8>(v15796)
  t785 = extract<63:56>(v15869)
  t786 = extract<55:48>(v15869)
  t787 = extract<47:40>(v15869)
  t788 = extract<39:32>(v15869)
  t789 = extract<31:24>(v15869)
  t790 = extract<23:16>(v15869)
  t791 = extract<15:8>(v15869)
  t792 = extract<63:56>(v16020)
  t793 = extract<55:48>(v16020)
  t794 = extract<47:40>(v16020)
  t795 = extract<39:32>(v16020)
  t796 = extract<31:24>(v16020)
  t797 = extract<23:16>(v16020)
  t798 = extract<15:8>(v16020)
  t799 = extract<63:56>(v16028)
  t800 = extract<55:48>(v16028)
  t801 = extract<47:40>(v16028)
  t802 = extract<39:32>(v16028)
  t803 = extract<31:24>(v16028)
  t804 = extract<23:16>(v16028)
  t805 = extract<15:8>(v16028)
  t806 = extract<63:56>(v16060)
  t807 = extract<55:48>(v16060)
  t808 = extract<47:40>(v16060)
  t809 = extract<39:32>(v16060)
  t810 = extract<31:24>(v16060)
  t811 = extract<23:16>(v16060)
  t812 = extract<15:8>(v16060)
  t813 = extract<63:56>(v16058)
  t814 = extract<55:48>(v16058)
  t815 = extract<47:40>(v16058)
  t816 = extract<39:32>(v16058)
  t817 = extract<31:24>(v16058)
  t818 = extract<23:16>(v16058)
  t819 = extract<15:8>(v16058)
  t820 = extract<7:0>(v16206)
  t821 = (0x2 * extract<7:0>(v16206))
  t822 = (0x3 * extract<7:0>(v16206))
  t823 = (0x4 * extract<7:0>(v16206))
  t824 = (0x5 * extract<7:0>(v16206))
  t825 = (0x6 * extract<7:0>(v16206))
  t826 = (0x7 * extract<7:0>(v16206))
  t827 = (0x8 * extract<7:0>(v16206))
  t828 = (0x9 * extract<7:0>(v16206))
  t829 = (0xa * extract<7:0>(v16206))
  t830 = (0xb * extract<7:0>(v16206))
  t831 = (0xc * extract<7:0>(v16206))
  t832 = (0xd * extract<7:0>(v16206))
  t833 = (0xe * extract<7:0>(v16206))
  t834 = (0xf * extract<7:0>(v16206))
  t835 = (0x10 * extract<7:0>(v16206))
  t836 = (0x11 * extract<7:0>(v16206))
  t837 = (0x12 * extract<7:0>(v16206))
  t838 = (0x13 * extract<7:0>(v16206))
  t839 = (0x14 * extract<7:0>(v16206))
  t840 = (0x15 * extract<7:0>(v16206))
  t841 = (0x16 * extract<7:0>(v16206))
  t842 = (0x17 * extract<7:0>(v16206))
  t843 = (0x18 * extract<7:0>(v16206))
  t844 = (0x19 * extract<7:0>(v16206))
  t845 = (0x1a * extract<7:0>(v16206))
  t846 = (0x1b * extract<7:0>(v16206))
  t847 = (0x1c * extract<7:0>(v16206))
  t848 = (0x1d * extract<7:0>(v16206))
  t849 = (0x1e * extract<7:0>(v16206))
  t850 = (0x1f * extract<7:0>(v16206))
  t851 = (0x20 * extract<7:0>(v16206))
  t852 = (0x21 * extract<7:0>(v16206))
  t853 = (0x22 * extract<7:0>(v16206))
  t854 = (0x23 * extract<7:0>(v16206))
  t855 = (0x24 * extract<7:0>(v16206))
  t856 = (0x25 * extract<7:0>(v16206))
  t857 = (0x26 * extract<7:0>(v16206))
  t858 = (0x27 * extract<7:0>(v16206))
  t859 = (0x28 * extract<7:0>(v16206))
  t860 = (0x29 * extract<7:0>(v16206))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14283225c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416d494b: mov rbp, rsp
    rbp = v2770;

    // 0x1416d4955: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1416d4960: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1416d4968: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1416d4974: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1416d49f2: sub rdx, rsi
    rdx = v2945;

    // 0x1416d49f8: add rcx, rsi
    rcx = v2972;

    // 0x1416d49fb: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1416d4a0c: add rcx, rdx
    rcx = v2980;

    // 0x1416d4a16: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1416d4a2e: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1416d4a3a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1416d4a49: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1416d4a58: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1416d4a67: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1416d4a73: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1416d4a82: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1416d4ac9: mov rdi, rcx
    rdi = v3154;

    // 0x1416d4acc: mov r11, rcx
    r11 = v3154;

    // 0x1416d4acf: xor rdi, rsi
    rdi = v3193;

    // 0x1416d4ad6: mov rcx, rdi
    rcx = v3206;

    // 0x1416d4add: mov r10, rdi
    r10 = v3206;

    // 0x1416d4ae4: shr r10, cl
    r10 = v3221;

    // 0x1416d4b05: mov rsi, r11
    rsi = v3197;

    // 0x1416d4b08: mov r14, r11
    r14 = v3197;

    // 0x1416d4b0b: xor rsi, rdx
    rsi = v3256;

    // 0x1416d4b12: mov rcx, rsi
    rcx = v3269;

    // 0x1416d4b19: mov rdi, rsi
    rdi = v3269;

    // 0x1416d4b2d: mov r11, r10
    r11 = v3252;

    // 0x1416d4b47: mov rsi, r14
    rsi = v3260;

    // 0x1416d4b4e: xor rsi, rdx
    rsi = v3327;

    // 0x1416d4b55: mov rcx, rsi
    rcx = v3349;

    // 0x1416d4b5c: mov rdi, rsi
    rdi = v3349;

    // 0x1416d4b93: mov r10, r14
    r10 = v3260;

    // 0x1416d4b96: xor r10, rdi
    r10 = v3432;

    // 0x1416d4b9d: mov rcx, r10
    rcx = v3443;

    // 0x1416d4ba4: mov r14, r10
    r14 = v3443;

    // 0x1416d4be8: sub rdx, rbx
    rdx = v3535;

    // 0x1416d4bee: sub rcx, rbx
    rcx = v3545;

    // 0x1416d4bf1: mov r12, qword ptr [rbp - 0x60]
    r12 = v2805;

    // 0x1416d4bf8: add r9, rbx
    r9 = v3563;

    // 0x1416d4c00: sub rcx, rdx
    rcx = v3553;

    // 0x1416d4c03: add r9, rdx
    r9 = v3571;

    // 0x1416d4c0a: add r9, rcx
    r9 = v3591;

    // 0x1416d4c26: mov r9, rcx
    r9 = v3613;

    // 0x1416d4c29: mov r10, rcx
    r10 = v3613;

    // 0x1416d4c2c: xor r9, rdi
    r9 = v3615;

    // 0x1416d4c33: mov rcx, r9
    rcx = v3628;

    // 0x1416d4c3a: mov rdx, r9
    rdx = v3628;

    // 0x1416d4c55: mov r9, r10
    r9 = v3619;

    // 0x1416d4c58: mov r14, r10
    r14 = v3619;

    // 0x1416d4c5b: xor r9, rdi
    r9 = v3668;

    // 0x1416d4c62: mov rcx, r9
    rcx = v3681;

    // 0x1416d4c69: mov rbx, r9
    rbx = v3681;

    // 0x1416d4c94: mov r9, r14
    r9 = v3672;

    // 0x1416d4c9e: xor r9, rdi
    r9 = v3737;

    // 0x1416d4ca5: mov rcx, r9
    rcx = v3759;

    // 0x1416d4cac: mov rbx, r9
    rbx = v3759;

    // 0x1416d4cd7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2820;

    // 0x1416d4ced: or rcx, r10
    rcx = v3730;

    // 0x1416d4cfd: xor r14, r10
    r14 = v3852;

    // 0x1416d4d04: mov rcx, r14
    rcx = v3861;

    // 0x1416d4d0b: mov r15, r14
    r15 = v3861;

    // 0x1416d4d45: mov r13, qword ptr [rbp - 0x30]
    r13 = v2831;

    // 0x1416d4d49: or rcx, r13
    rcx = v3948;

    // 0x1416d4d53: imul rcx, rdx
    rcx = v3977;

    // 0x1416d4d69: add rdi, r9
    rdi = v4007;

    // 0x1416d4d87: mov rbx, rsi
    rbx = v3817;

    // 0x1416d4d91: mov rcx, r8
    rcx = v2851;

    // 0x1416d4da8: add rdx, qword ptr [rbp - 0x18]
    rdx = v3260;

    // 0x1416d4db6: mov rsi, rdx
    rsi = v4091;

    // 0x1416d4db9: xor rsi, rdi
    rsi = v4099;

    // 0x1416d4dc0: mov rcx, rsi
    rcx = v4110;

    // 0x1416d4dc7: mov r9, rsi
    r9 = v4110;

    // 0x1416d4dde: mov r11, rdx
    r11 = v4091;

    // 0x1416d4de1: xor r11, r10
    r11 = v4146;

    // 0x1416d4de8: mov rcx, r11
    rcx = v4157;

    // 0x1416d4def: mov rsi, r11
    rsi = v4157;

    // 0x1416d4e24: mov r10, rdx
    r10 = v4091;

    // 0x1416d4e27: xor r10, r9
    r10 = v4227;

    // 0x1416d4e2e: mov rcx, r10
    rcx = v4238;

    // 0x1416d4e35: mov r11, r10
    r11 = v4238;

    // 0x1416d4e67: xor rdx, r10
    rdx = v4304;

    // 0x1416d4e6e: mov rcx, rdx
    rcx = v4313;

    // 0x1416d4e75: mov r11, rdx
    r11 = v4313;

    // 0x1416d4e9b: or rdx, r9
    rdx = v4377;

    // 0x1416d4e9e: or r14, r13
    r14 = v3927;

    // 0x1416d4ea7: imul r14, rax
    r14 = v4076;

    // 0x1416d4ef1: mov rsi, rcx
    rsi = v4482;

    // 0x1416d4f00: mov r13, qword ptr [rbp - 0x58]
    r13 = v2807;

    // 0x1416d4f04: mov rdi, r13
    rdi = v4505;

    // 0x1416d4f0a: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3126;

    // 0x1416d4f11: mov r14, r11
    r14 = v4516;

    // 0x1416d4f14: and r14, rax
    r14 = t1;

    // 0x1416d4f17: shr r11, 0x1f
    r11 = t2;

    // 0x1416d4f1b: and r11, rax
    r11 = t3;

    // 0x1416d4f54: xor rdx, qword ptr [rbp - 8]
    rdx = t4;

    // 0x1416d4f5f: imul rdx, rsi
    rdx = t5;

    // 0x1416d4f68: mov eax, edx
    rax = t6;

    // 0x1416d4f6a: and eax, ecx
    rax = t7;

    // 0x1416d4f73: mov rcx, r14
    rcx = v4520;

    // 0x1416d4f88: mov r10, r11
    r10 = v4534;

    // 0x1416d4f8f: mov r9, r10
    r9 = v4680;

    // 0x1416d4f96: add r9, rcx
    r9 = v4663;

    // 0x1416d4f9d: mov rsi, r14
    rsi = v4701;

    // 0x1416d4fa4: add rsi, r9
    rsi = v4693;

    // 0x1416d4fb7: lea r12d, [rdx + rsi]
    r12 = t8;

    // 0x1416d4fc7: and r12d, ebx
    r12 = t9;

    // 0x1416d4fca: mov rcx, rdx
    rcx = v4622;

    // 0x1416d4fcd: shr rcx, 0x1c
    rcx = t10;

    // 0x1416d4fd1: mov edi, ecx
    rdi = t11;

    // 0x1416d4fd3: and edi, ebx
    rdi = t12;

    // 0x1416d4feb: add ecx, ebx
    rcx = t13;

    // 0x1416d4fed: mov eax, ecx
    rax = t13;

    // 0x1416d4fef: shl rcx, 0x1c
    rcx = t14;

    // 0x1416d4ff3: or r12, rcx
    r12 = t15;

    // 0x1416d4ffb: and eax, ecx
    rax = t16;

    // 0x1416d4ffd: shr rdx, 0x38
    rdx = t17;

    // 0x1416d5003: seta al
    rax = t18;

    // 0x1416d5013: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2807;

    // 0x1416d5023: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3126;

    // 0x1416d502a: shr r11, 0x3e
    r11 = t19;

    // 0x1416d503c: mov rcx, r15
    rcx = v4731;

    // 0x1416d5057: add rdi, r13
    rdi = v4880;

    // 0x1416d505a: add rdi, r10
    rdi = v4933;

    // 0x1416d505d: add r11, r14
    r11 = v4940;

    // 0x1416d5060: add r11, rdi
    r11 = v4972;

    // 0x1416d5078: add dl, cl
    rdx = v4854;

    // 0x1416d507a: mov r10, rcx
    r10 = v5032;

    // 0x1416d507d: add dl, r8b
    rdx = v5039;

    // 0x1416d5080: movzx eax, dl
    rax = t20;

    // 0x1416d5083: shl rax, 0x38
    rax = t21;

    // 0x1416d5091: and r12, r11
    r12 = t22;

    // 0x1416d5094: or r12, rax
    r12 = t23;

    // 0x1416d50a1: mov r9, r12
    r9 = v5077;

    // 0x1416d50a4: xor r9, rdi
    r9 = t24;

    // 0x1416d50a7: imul r9, rdi
    r9 = t25;

    // 0x1416d50ab: mov rcx, r9
    rcx = v5095;

    // 0x1416d50ae: shr rcx, 0x3c
    rcx = t26;

    // 0x1416d50b2: mov rsi, r9
    rsi = v5095;

    // 0x1416d50b5: shr rsi, 0x20
    rsi = t27;

    // 0x1416d50b9: shr rsi, cl
    rsi = t28;

    // 0x1416d50c6: mov r8, r12
    r8 = v5077;

    // 0x1416d50c9: xor r8, rdx
    r8 = t29;

    // 0x1416d50cc: imul r8, rdx
    r8 = t30;

    // 0x1416d50d0: mov rcx, r8
    rcx = v5135;

    // 0x1416d50d3: shr rcx, 0x3c
    rcx = t31;

    // 0x1416d50d7: mov rax, r8
    rax = v5135;

    // 0x1416d50da: shr rax, 0x20
    rax = t32;

    // 0x1416d50de: shr rax, cl
    rax = t33;

    // 0x1416d50e1: xor rsi, r9
    rsi = t34;

    // 0x1416d50e4: imul rsi, rdi
    rsi = t35;

    // 0x1416d50e8: xor rax, r8
    rax = t36;

    // 0x1416d50eb: imul rax, rdx
    rax = t37;

    // 0x1416d50ef: xor rsi, rax
    rsi = t38;

    // 0x1416d50ff: sete bl
    rbx = t39;

    // 0x1416d5112: mov rsi, r12
    rsi = v5077;

    // 0x1416d5115: xor rsi, rdx
    rsi = t40;

    // 0x1416d5118: imul rsi, rdx
    rsi = t41;

    // 0x1416d511c: mov rcx, rsi
    rcx = v5220;

    // 0x1416d511f: shr rcx, 0x3c
    rcx = t42;

    // 0x1416d5123: mov rdi, rsi
    rdi = v5220;

    // 0x1416d5126: shr rdi, 0x20
    rdi = t43;

    // 0x1416d512a: shr rdi, cl
    rdi = t44;

    // 0x1416d512d: xor rdi, rsi
    rdi = t45;

    // 0x1416d5130: imul rdi, rdx
    rdi = t46;

    // 0x1416d5134: xor rdi, rax
    rdi = t47;

    // 0x1416d5144: sete dil
    rdi = t48;

    // 0x1416d5159: xor r12, rdx
    r12 = t49;

    // 0x1416d515c: imul r12, rdx
    r12 = t50;

    // 0x1416d5160: mov rcx, r12
    rcx = v5292;

    // 0x1416d5163: shr rcx, 0x3c
    rcx = t51;

    // 0x1416d5167: mov rsi, r12
    rsi = v5292;

    // 0x1416d516a: shr rsi, 0x20
    rsi = t52;

    // 0x1416d516e: shr rsi, cl
    rsi = t53;

    // 0x1416d5171: xor rsi, r12
    rsi = t54;

    // 0x1416d5174: imul rsi, rdx
    rsi = t55;

    // 0x1416d5178: xor rsi, rax
    rsi = t56;

    // 0x1416d517b: mov eax, edi
    rax = t57;

    // 0x1416d517d: and al, bl
    rax = t58;

    // 0x1416d518e: sete dl
    rdx = t59;

    // 0x1416d5197: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4482;

    // 0x1416d519e: imul rsi, qword ptr [rbp - 8]
    rsi = t60;

    // 0x1416d51a3: movzx edi, al
    rdi = t61;

    // 0x1416d51ac: and edi, edx
    rdi = t62;

    // 0x1416d51ae: mov ecx, esi
    rcx = t63;

    // 0x1416d51b5: and ecx, ebx
    rcx = t64;

    // 0x1416d51b7: mov rax, qword ptr [rbp - 0xf8]
    rax = v4714;

    // 0x1416d51be: lea r12d, [rax + rsi]
    r12 = t65;

    // 0x1416d51c2: and r12d, ebx
    r12 = t66;

    // 0x1416d51c5: mov rdx, rsi
    rdx = v5377;

    // 0x1416d51c8: mov r8, rsi
    r8 = v5377;

    // 0x1416d51cb: shr rdx, 0x1c
    rdx = t67;

    // 0x1416d51cf: mov esi, edx
    rsi = t68;

    // 0x1416d51d1: and esi, ebx
    rsi = t69;

    // 0x1416d51db: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4782;

    // 0x1416d51e1: add edx, ecx
    rdx = t70;

    // 0x1416d51e3: mov r9, rcx
    r9 = v5467;

    // 0x1416d51e6: mov ecx, edx
    rcx = t70;

    // 0x1416d51e8: shl rdx, 0x1c
    rdx = t71;

    // 0x1416d51ec: or r12, rdx
    r12 = t72;

    // 0x1416d51ef: and ecx, ebx
    rcx = t73;

    // 0x1416d51f1: shr r8, 0x38
    r8 = t74;

    // 0x1416d51f7: seta cl
    rcx = t75;

    // 0x1416d5201: sete dl
    rdx = t76;

    // 0x1416d5204: add r8b, r10b
    r8 = v5510;

    // 0x1416d520b: add r8b, al
    r8 = v5536;

    // 0x1416d520e: movzx eax, r8b
    rax = t77;

    // 0x1416d5212: shl rax, 0x38
    rax = t78;

    // 0x1416d5216: and r12, r11
    r12 = t79;

    // 0x1416d5219: or r12, rax
    r12 = t80;

    // 0x1416d5226: mov rsi, r12
    rsi = v5584;

    // 0x1416d5229: xor rsi, rdx
    rsi = t81;

    // 0x1416d522c: imul rsi, rdx
    rsi = t82;

    // 0x1416d5230: mov rcx, rsi
    rcx = v5602;

    // 0x1416d5233: shr rcx, 0x3c
    rcx = t83;

    // 0x1416d5237: mov rax, rsi
    rax = v5602;

    // 0x1416d523a: shr rax, 0x20
    rax = t84;

    // 0x1416d523e: shr rax, cl
    rax = t85;

    // 0x1416d5241: xor rax, rsi
    rax = t86;

    // 0x1416d5244: imul rax, rdx
    rax = t87;

    // 0x1416d5252: mov rsi, r12
    rsi = v5584;

    // 0x1416d5255: xor rsi, rdx
    rsi = t88;

    // 0x1416d5258: imul rsi, rdx
    rsi = t89;

    // 0x1416d525c: mov rcx, rsi
    rcx = v5653;

    // 0x1416d525f: shr rcx, 0x3c
    rcx = t90;

    // 0x1416d5263: mov r8, rsi
    r8 = v5653;

    // 0x1416d5266: shr r8, 0x20
    r8 = t91;

    // 0x1416d526a: shr r8, cl
    r8 = t92;

    // 0x1416d526d: xor r8, rsi
    r8 = t93;

    // 0x1416d5270: imul r8, rdx
    r8 = t94;

    // 0x1416d5274: xor r8, rax
    r8 = t95;

    // 0x1416d5281: xor rdx, r8
    rdx = t96;

    // 0x1416d528e: mov r8, r12
    r8 = v5584;

    // 0x1416d5291: xor r8, rsi
    r8 = t97;

    // 0x1416d5294: imul r8, rsi
    r8 = t98;

    // 0x1416d5298: mov rcx, r8
    rcx = v5720;

    // 0x1416d529b: shr rcx, 0x3c
    rcx = t99;

    // 0x1416d529f: mov r9, r8
    r9 = v5720;

    // 0x1416d52a2: shr r9, 0x20
    r9 = t100;

    // 0x1416d52a6: shr r9, cl
    r9 = t101;

    // 0x1416d52a9: xor r9, r8
    r9 = t102;

    // 0x1416d52ac: imul r9, rsi
    r9 = t103;

    // 0x1416d52b0: xor r9, rax
    r9 = t104;

    // 0x1416d52bd: xor rcx, r9
    rcx = t105;

    // 0x1416d52c2: or rcx, rdx
    rcx = t106;

    // 0x1416d52c5: sete sil
    rsi = t107;

    // 0x1416d52c9: mov ebx, esi
    rbx = t108;

    // 0x1416d52db: xor r12, rdx
    r12 = t109;

    // 0x1416d52de: imul r12, rdx
    r12 = t110;

    // 0x1416d52e2: mov rcx, r12
    rcx = v5811;

    // 0x1416d52e5: shr rcx, 0x3c
    rcx = t111;

    // 0x1416d52e9: mov rsi, r12
    rsi = v5811;

    // 0x1416d52ec: shr rsi, 0x20
    rsi = t112;

    // 0x1416d52f0: shr rsi, cl
    rsi = t113;

    // 0x1416d52f3: xor rsi, r12
    rsi = t114;

    // 0x1416d52f6: imul rsi, rdx
    rsi = t115;

    // 0x1416d52fa: xor rsi, rax
    rsi = t116;

    // 0x1416d530f: sete cl
    rcx = t117;

    // 0x1416d5318: mov eax, ebx
    rax = t108;

    // 0x1416d531a: and eax, ecx
    rax = t118;

    // 0x1416d531c: or eax, edi
    rax = t119;

    // 0x1416d5322: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4452;

    // 0x1416d5326: imul rcx, rax
    rcx = t120;

    // 0x1416d5334: add rax, rcx
    rax = t121;

    // 0x1416d5337: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4046;

    // 0x1416d533b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4424;

    // 0x1416d5345: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4407;

    // 0x1416d534c: add rax, rsi
    rax = t122;

    // 0x1416d5356: mov r12, qword ptr [rbp - 0x10]
    r12 = v2922;

    // 0x1416d535e: add rcx, rax
    rcx = v5962;

    // 0x1416d536f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2820;

    // 0x1416d53ab: add rcx, rdx
    rcx = v6043;

    // 0x1416d53bc: mov r9, qword ptr [rbp - 0x18]
    r9 = v3260;

    // 0x1416d53c0: mov rdx, r9
    rdx = v6076;

    // 0x1416d53c3: xor rdx, rax
    rdx = v6074;

    // 0x1416d53ca: mov rcx, rdx
    rcx = v6087;

    // 0x1416d53d1: mov rsi, rdx
    rsi = v6087;

    // 0x1416d53de: mov r8, rsi
    r8 = v6116;

    // 0x1416d53eb: mov rdi, r9
    rdi = v6076;

    // 0x1416d53ee: mov r13, r9
    r13 = v6076;

    // 0x1416d53f1: xor rdi, rsi
    rdi = v6125;

    // 0x1416d53f8: mov rcx, rdi
    rcx = v6138;

    // 0x1416d53ff: mov rdx, rdi
    rdx = v6138;

    // 0x1416d5411: mov r9, r8
    r9 = v6171;

    // 0x1416d542c: mov rdi, r13
    rdi = v6129;

    // 0x1416d542f: xor rdi, rsi
    rdi = v6202;

    // 0x1416d5436: mov rcx, rdi
    rcx = v6213;

    // 0x1416d543d: mov rax, rdi
    rax = v6213;

    // 0x1416d545b: mov rdi, r13
    rdi = v6129;

    // 0x1416d545e: xor rdi, rsi
    rdi = v6260;

    // 0x1416d5465: mov rcx, rdi
    rcx = v6271;

    // 0x1416d546c: mov r8, rdi
    r8 = v6271;

    // 0x1416d5473: shr r8, cl
    r8 = v6286;

    // 0x1416d54c6: mov r8, r13
    r8 = v6129;

    // 0x1416d54c9: xor r8, rdi
    r8 = v6377;

    // 0x1416d54d0: mov rcx, r8
    rcx = v6388;

    // 0x1416d54d7: mov r9, r8
    r9 = v6388;

    // 0x1416d5504: mov r9, rcx
    r9 = v6462;

    // 0x1416d5511: mov r8, r13
    r8 = v6129;

    // 0x1416d5514: xor r8, rdi
    r8 = v6466;

    // 0x1416d551b: mov rcx, r8
    rcx = v6477;

    // 0x1416d5522: mov r10, r8
    r10 = v6477;

    // 0x1416d552f: mov r14, r9
    r14 = v6506;

    // 0x1416d5544: mov rcx, r10
    rcx = v6537;

    // 0x1416d5547: sub rcx, rdx
    rcx = v6555;

    // 0x1416d5557: mov rdi, r13
    rdi = v6129;

    // 0x1416d555e: add rdi, qword ptr [rbp - 0x48]
    rdi = v4029;

    // 0x1416d556c: mov r9, rdi
    r9 = v6584;

    // 0x1416d556f: xor r9, rsi
    r9 = v6592;

    // 0x1416d5576: mov rcx, r9
    rcx = v6603;

    // 0x1416d557d: mov r8, r9
    r8 = v6603;

    // 0x1416d5591: mov r11, rdi
    r11 = v6584;

    // 0x1416d5594: xor r11, r10
    r11 = v6632;

    // 0x1416d559b: mov rcx, r11
    rcx = v6643;

    // 0x1416d55a2: mov rbx, r11
    rbx = v6643;

    // 0x1416d55a9: shr rbx, cl
    rbx = v6658;

    // 0x1416d55d4: mov r10, rdi
    r10 = v6584;

    // 0x1416d55d7: xor r10, rsi
    r10 = v6710;

    // 0x1416d55de: mov rcx, r10
    rcx = v6721;

    // 0x1416d55e5: mov r11, r10
    r11 = v6721;

    // 0x1416d5621: mov r10, rdi
    r10 = v6584;

    // 0x1416d5624: xor r10, r9
    r10 = v6808;

    // 0x1416d562b: mov rcx, r10
    rcx = v6819;

    // 0x1416d5632: mov r11, r10
    r11 = v6819;

    // 0x1416d566b: xor rdi, r9
    rdi = v6895;

    // 0x1416d5672: mov rcx, rdi
    rcx = v6904;

    // 0x1416d5679: mov r10, rdi
    r10 = v6904;

    // 0x1416d5690: add rax, rdx
    rax = v6346;

    // 0x1416d5693: sub r10, rax
    r10 = v6951;

    // 0x1416d56a3: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3672;

    // 0x1416d56ae: or rdi, r13
    rdi = v6129;

    // 0x1416d56bb: mov r10, rdi
    r10 = v6993;

    // 0x1416d56be: xor r10, r9
    r10 = v7000;

    // 0x1416d56c5: mov rcx, r10
    rcx = v7011;

    // 0x1416d56cc: mov rsi, r10
    rsi = v7011;

    // 0x1416d56e0: mov rbx, rdi
    rbx = v6993;

    // 0x1416d56e3: xor rbx, r11
    rbx = v7040;

    // 0x1416d56ea: mov rcx, rbx
    rcx = v7051;

    // 0x1416d56f1: mov r8, rbx
    r8 = v7051;

    // 0x1416d5723: mov r10, rdi
    r10 = v6993;

    // 0x1416d5726: xor r10, rsi
    r10 = v7118;

    // 0x1416d572d: mov rcx, r10
    rcx = v7129;

    // 0x1416d5734: mov r11, r10
    r11 = v7129;

    // 0x1416d5759: mov r13, r14
    r13 = v6933;

    // 0x1416d576f: mov r10, rdi
    r10 = v6993;

    // 0x1416d5772: xor r10, r9
    r10 = v7207;

    // 0x1416d5779: mov rcx, r10
    rcx = v7218;

    // 0x1416d5780: mov r11, r10
    r11 = v7218;

    // 0x1416d5787: shr r11, cl
    r11 = v7233;

    // 0x1416d57ab: mov r14, rcx
    r14 = v7279;

    // 0x1416d57b8: xor rdi, rsi
    rdi = v7288;

    // 0x1416d57bf: mov rcx, rdi
    rcx = v7297;

    // 0x1416d57c6: mov r9, rdi
    r9 = v7297;

    // 0x1416d57e1: add rdx, rax
    rdx = v6958;

    // 0x1416d57e4: mov rcx, r9
    rcx = v7337;

    // 0x1416d57e7: sub rcx, rdx
    rcx = v7363;

    // 0x1416d5801: mov r10, qword ptr [rbp - 0x58]
    r10 = v2807;

    // 0x1416d5805: mov r8, r10
    r8 = v7385;

    // 0x1416d5808: xor r8, rsi
    r8 = v7383;

    // 0x1416d580f: mov rcx, r8
    rcx = v7396;

    // 0x1416d5816: mov rdi, r8
    rdi = v7396;

    // 0x1416d5824: add rax, rdx
    rax = v7355;

    // 0x1416d5838: mov r8, r10
    r8 = v7385;

    // 0x1416d583b: xor r8, rsi
    r8 = v7448;

    // 0x1416d5842: mov rcx, r8
    rcx = v7459;

    // 0x1416d5849: mov rdx, r8
    rdx = v7459;

    // 0x1416d5867: mov r8, r10
    r8 = v7385;

    // 0x1416d586a: xor r8, rsi
    r8 = v7506;

    // 0x1416d5871: mov rcx, r8
    rcx = v7517;

    // 0x1416d5878: mov r9, r8
    r9 = v7517;

    // 0x1416d58a9: mov r9, rdx
    r9 = v7582;

    // 0x1416d58bd: mov rsi, r10
    rsi = v7385;

    // 0x1416d58c0: xor rsi, rdx
    rsi = v7602;

    // 0x1416d58c7: mov rcx, rsi
    rcx = v7613;

    // 0x1416d58ce: mov r8, rsi
    r8 = v7613;

    // 0x1416d58d5: shr r8, cl
    r8 = v7628;

    // 0x1416d58ec: mov rcx, rdx
    rcx = v7660;

    // 0x1416d58ef: mov rdi, rdx
    rdi = v7660;

    // 0x1416d58f2: sub rcx, rax
    rcx = v7662;

    // 0x1416d58f5: mov r15, qword ptr [rbp - 0x30]
    r15 = v2831;

    // 0x1416d5921: mov rdx, r12
    rdx = v5970;

    // 0x1416d5927: mov r8, qword ptr [rbp - 8]
    r8 = v5890;

    // 0x1416d5940: sub rsi, rdx
    rsi = v7756;

    // 0x1416d5947: add rdx, rsi
    rdx = v7766;

    // 0x1416d594a: sub rdi, rdx
    rdi = v7664;

    // 0x1416d594d: add rax, qword ptr [rbp - 0x108]
    rax = v2792;

    // 0x1416d5954: add rax, rcx
    rax = v7786;

    // 0x1416d5957: add rax, rsi
    rax = v7794;

    // 0x1416d596b: add rcx, rdi
    rcx = v7812;

    // 0x1416d5972: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3948;

    // 0x1416d5979: or rdi, qword ptr [rbp - 0x20]
    rdi = v7843;

    // 0x1416d597d: mov rax, qword ptr [rbp - 0x38]
    rax = v2988;

    // 0x1416d5981: imul rdi, rax
    rdi = v7852;

    // 0x1416d598f: mov rsi, rax
    rsi = v7852;

    // 0x1416d5992: mov r11, rax
    r11 = v7852;

    // 0x1416d5995: imul rsi, rcx
    rsi = t123;

    // 0x1416d59a7: imul rax, rdi
    rax = t124;

    // 0x1416d59ab: mov r8, rdi
    r8 = v7854;

    // 0x1416d59ae: add rax, rsi
    rax = t125;

    // 0x1416d59b5: imul rdi, r8
    rdi = t126;

    // 0x1416d59b9: imul rdx, r11
    rdx = t127;

    // 0x1416d59c7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2820;

    // 0x1416d59ce: mov r8, qword ptr [rbp - 0x60]
    r8 = v2805;

    // 0x1416d59d2: add r8, rdx
    r8 = t128;

    // 0x1416d59d5: add rsi, r8
    rsi = t129;

    // 0x1416d59e2: add r9, rsi
    r9 = t130;

    // 0x1416d59e5: add r9, rdi
    r9 = t131;

    // 0x1416d59f0: add rax, r9
    rax = v7878;

    // 0x1416d59f3: sub rdi, r9
    rdi = v7888;

    // 0x1416d5a03: add rsi, r8
    rsi = t132;

    // 0x1416d5a06: movzx r12d, r11b
    r12 = t133;

    // 0x1416d5a0a: mov r8, qword ptr [rbp - 0x88]
    r8 = v4604;

    // 0x1416d5a11: and r8, 0xffffffffffffff00
    r8 = t134;

    // 0x1416d5a18: or r12, r8
    r12 = t135;

    // 0x1416d5a1b: imul r12, rcx
    r12 = t136;

    // 0x1416d5a1f: add r12, rdx
    r12 = t137;

    // 0x1416d5a26: mov rcx, r14
    rcx = v7286;

    // 0x1416d5a29: or rcx, r15
    rcx = v7674;

    // 0x1416d5a2c: add rsi, rdi
    rsi = t138;

    // 0x1416d5a2f: add r12, rdi
    r12 = t139;

    // 0x1416d5a36: mov r9, rcx
    r9 = v8036;

    // 0x1416d5a3d: sub rsi, rdi
    rsi = v8043;

    // 0x1416d5a4a: add rcx, rsi
    rcx = t140;

    // 0x1416d5a4d: add rax, rdi
    rax = v7958;

    // 0x1416d5a50: sub r12, rdi
    r12 = v8051;

    // 0x1416d5a57: add rax, rcx
    rax = v8094;

    // 0x1416d5a5a: sub r12, rcx
    r12 = v8102;

    // 0x1416d5a5d: mov r8, qword ptr [rbp - 8]
    r8 = v7736;

    // 0x1416d5a65: add r12, rax
    r12 = v8114;

    // 0x1416d5a68: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3100;

    // 0x1416d5a6f: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3035;

    // 0x1416d5a76: sub rdi, rsi
    rdi = t141;

    // 0x1416d5a7b: mov rax, qword ptr [rbp - 0x118]
    rax = v6875;

    // 0x1416d5a94: or rax, r14
    rax = v8190;

    // 0x1416d5a9b: imul rax, rdi
    rax = v8148;

    // 0x1416d5aac: sub rcx, rsi
    rcx = t142;

    // 0x1416d5aaf: sub rcx, rax
    rcx = t143;

    // 0x1416d5abc: add rdx, rcx
    rdx = t144;

    // 0x1416d5abf: mov rcx, rdi
    rcx = v8148;

    // 0x1416d5ac5: add rax, rsi
    rax = t145;

    // 0x1416d5ad3: add rax, rdx
    rax = v8259;

    // 0x1416d5ad6: sub rcx, rdx
    rcx = v8251;

    // 0x1416d5ad9: mov rdx, r8
    rdx = v8130;

    // 0x1416d5ae0: add rcx, rax
    rcx = v8282;

    // 0x1416d5aea: mov r11, qword ptr [rbp - 0x20]
    r11 = v6506;

    // 0x1416d5aee: or r10, r11
    r10 = v8323;

    // 0x1416d5af1: mov r8, qword ptr [rbp - 0x68]
    r8 = v3503;

    // 0x1416d5af5: or r10, r8
    r10 = v8332;

    // 0x1416d5af8: or r10, r9
    r10 = v8063;

    // 0x1416d5afb: or r10, rdx
    r10 = v8298;

    // 0x1416d5afe: or r10, r13
    r10 = v7189;

    // 0x1416d5b20: add rcx, rax
    rcx = v8379;

    // 0x1416d5b23: mov r9, rcx
    r9 = v8381;

    // 0x1416d5b30: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3672;

    // 0x1416d5b37: mov rsi, rdi
    rsi = v8393;

    // 0x1416d5b3a: xor rsi, rdx
    rsi = v8391;

    // 0x1416d5b41: mov rcx, rsi
    rcx = v8404;

    // 0x1416d5b48: mov rax, rsi
    rax = v8404;

    // 0x1416d5b4f: shr rax, cl
    rax = v8419;

    // 0x1416d5b72: mov rsi, rdi
    rsi = v8393;

    // 0x1416d5b75: xor rsi, rdx
    rsi = v8459;

    // 0x1416d5b7c: mov rcx, rsi
    rcx = v8470;

    // 0x1416d5b83: mov rdi, rsi
    rdi = v8470;

    // 0x1416d5bbc: mov rax, qword ptr [rbp - 0x158]
    rax = v3061;

    // 0x1416d5bc3: imul r9, rax
    r9 = t146;

    // 0x1416d5bd1: mov rdx, rax
    rdx = v8534;

    // 0x1416d5bd4: mov r15, rax
    r15 = v8534;

    // 0x1416d5bd7: imul rdx, r14
    rdx = t147;

    // 0x1416d5be5: add rcx, rdx
    rcx = t148;

    // 0x1416d5be8: mov r10, r8
    r10 = v8332;

    // 0x1416d5beb: mov r13, r8
    r13 = v8332;

    // 0x1416d5bf2: add r9, r10
    r9 = v8536;

    // 0x1416d5bf8: imul r14, rax
    r14 = t149;

    // 0x1416d5bfc: sub r14, r10
    r14 = v8583;

    // 0x1416d5bff: mov r8, r14
    r8 = v8587;

    // 0x1416d5c10: mov r11, rbx
    r11 = v7898;

    // 0x1416d5c16: add r10, r8
    r10 = v8597;

    // 0x1416d5c19: sub rdx, r10
    rdx = v8546;

    // 0x1416d5c1c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2805;

    // 0x1416d5c37: add rdi, rdx
    rdi = t150;

    // 0x1416d5c3a: add rsi, rdx
    rsi = t151;

    // 0x1416d5c42: sub rsi, rdi
    rsi = v8667;

    // 0x1416d5c4f: add rdx, rsi
    rdx = t152;

    // 0x1416d5c52: add r8, rdi
    r8 = v8675;

    // 0x1416d5c55: add r9, r8
    r9 = v8568;

    // 0x1416d5c58: sub r14, r8
    r14 = v8587;

    // 0x1416d5c65: imul r8, r15
    r8 = t153;

    // 0x1416d5c69: sub rcx, r10
    rcx = v8552;

    // 0x1416d5c6c: sub r8, r10
    r8 = v8723;

    // 0x1416d5c6f: sub rcx, rdi
    rcx = v8727;

    // 0x1416d5c72: sub r8, rdi
    r8 = v8735;

    // 0x1416d5c7a: add r9, rdx
    r9 = v8705;

    // 0x1416d5c7d: sub rcx, rdx
    rcx = v8743;

    // 0x1416d5c80: sub r14, rdx
    r14 = v8713;

    // 0x1416d5c83: sub r8, rdx
    r8 = v8751;

    // 0x1416d5c8b: add r9, rcx
    r9 = v8763;

    // 0x1416d5c8e: sub r14, rcx
    r14 = v8779;

    // 0x1416d5c91: sub r8, rcx
    r8 = v8787;

    // 0x1416d5c94: mov r15, qword ptr [rbp - 0x110]
    r15 = v7727;

    // 0x1416d5c9f: add r9, r14
    r9 = v8799;

    // 0x1416d5ca2: sub r8, r14
    r8 = v8815;

    // 0x1416d5ca5: mov rdi, qword ptr [rbp - 8]
    rdi = v7736;

    // 0x1416d5cad: add r8, r9
    r8 = v8829;

    // 0x1416d5cbd: mov rsi, rbx
    rsi = v8628;

    // 0x1416d5cc0: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3087;

    // 0x1416d5cc7: sub rcx, rbx
    rcx = t154;

    // 0x1416d5cca: sub rcx, rax
    rcx = t155;

    // 0x1416d5ccd: mov rdx, rcx
    rdx = v8880;

    // 0x1416d5cda: add rcx, rdx
    rcx = t156;

    // 0x1416d5cdd: mov rdx, r15
    rdx = v8823;

    // 0x1416d5ce0: mov rbx, r15
    rbx = v8823;

    // 0x1416d5ce3: or rdx, rdi
    rdx = v8845;

    // 0x1416d5ce6: mov r11, rdi
    r11 = v8845;

    // 0x1416d5ce9: or rdx, qword ptr [rbp - 0x38]
    rdx = v8192;

    // 0x1416d5ced: imul rdx, rcx
    rdx = v8892;

    // 0x1416d5d01: add r15, rdx
    r15 = t157;

    // 0x1416d5d06: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6444;

    // 0x1416d5d1d: mov edi, dword ptr [rbp - 0xe4]
    rdi = t158;

    // 0x1416d5d23: and dil, byte ptr [rbp - 0xe8]
    rdi = t159;

    // 0x1416d5d2a: mov edx, dword ptr [rbp - 0x90]
    rdx = t61;

    // 0x1416d5d30: mov esi, dword ptr [rbp - 0xec]
    rsi = t160;

    // 0x1416d5d36: and dl, sil
    rdx = t161;

    // 0x1416d5d39: mov cl, byte ptr [rbp - 0xa0]
    rcx = t162;

    // 0x1416d5d3f: and cl, sil
    rcx = t163;

    // 0x1416d5d42: and cl, byte ptr [rbp - 0xa8]
    rcx = t164;

    // 0x1416d5d48: add dl, dil
    rdx = t165;

    // 0x1416d5d4b: and cl, dil
    rcx = t166;

    // 0x1416d5d4e: mov esi, edx
    rsi = t167;

    // 0x1416d5d50: mov r9d, edx
    r9 = t168;

    // 0x1416d5d53: sub sil, cl
    rsi = t169;

    // 0x1416d5d56: or rax, qword ptr [rbp - 0x10]
    rax = v8036;

    // 0x1416d5d5a: mov r10, qword ptr [rbp - 0x58]
    r10 = v2807;

    // 0x1416d5d70: mov rcx, rax
    rcx = v9058;

    // 0x1416d5d81: add rcx, r10
    rcx = v9056;

    // 0x1416d5d87: seta dil
    rdi = t170;

    // 0x1416d5d8b: and sil, 7
    rsi = t171;

    // 0x1416d5d92: mov r9d, edi
    r9 = t172;

    // 0x1416d5d95: sbb r9b, 0
    r9 = t173;

    // 0x1416d5d99: lea eax, [r9*8]
    rax = t174;

    // 0x1416d5da1: or al, sil
    rax = t175;

    // 0x1416d5da7: seta sil
    rsi = t176;

    // 0x1416d5dbc: and al, 0x3f
    rax = t177;

    // 0x1416d5dbe: shl sil, 6
    rsi = t178;

    // 0x1416d5dc2: sub al, sil
    rax = t179;

    // 0x1416d5dc5: movzx eax, al
    rax = t180;

    // 0x1416d5dc8: or rax, rdi
    rax = v9173;

    // 0x1416d5dcb: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5004;

    // 0x1416d5dd6: sub rdi, r10
    rdi = v9184;

    // 0x1416d5dd9: add rdi, rax
    rdi = v9175;

    // 0x1416d5de0: add rdi, rdx
    rdi = v9199;

    // 0x1416d5de3: add r10, rdx
    r10 = v9064;

    // 0x1416d5dea: add rcx, rdi
    rcx = v9227;

    // 0x1416d5ded: sub r10, rdi
    r10 = v9219;

    // 0x1416d5df4: add r10, rcx
    r10 = v9231;

    // 0x1416d5df7: mov rsi, r10
    rsi = v9251;

    // 0x1416d5dfa: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3100;

    // 0x1416d5e01: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3672;

    // 0x1416d5e08: add r9d, edi
    r9 = t181;

    // 0x1416d5e0b: mov eax, edi
    rax = t182;

    // 0x1416d5e13: and eax, r10d
    rax = t183;

    // 0x1416d5e16: and r9d, r10d
    r9 = t184;

    // 0x1416d5e19: mov rcx, rdi
    rcx = v9261;

    // 0x1416d5e1c: shr rcx, 0x1c
    rcx = t185;

    // 0x1416d5e20: mov edx, ecx
    rdx = t186;

    // 0x1416d5e22: and edx, r10d
    rdx = t187;

    // 0x1416d5e28: adc ecx, 0
    rcx = t188;

    // 0x1416d5e35: mov r14, qword ptr [rbp - 0x28]
    r14 = v5976;

    // 0x1416d5e39: mov r13, qword ptr [rbp - 0x80]
    r13 = v6055;

    // 0x1416d5e41: and r10d, ecx
    r10 = t189;

    // 0x1416d5e44: shl rcx, 0x1c
    rcx = t190;

    // 0x1416d5e48: or r9, rcx
    r9 = t191;

    // 0x1416d5e4b: mov rax, rdi
    rax = v9261;

    // 0x1416d5e4e: shr rax, 0x38
    rax = t192;

    // 0x1416d5e55: mov r13, qword ptr [rbp - 0x168]
    r13 = v2673;

    // 0x1416d5e5c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7824;

    // 0x1416d5e68: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8304;

    // 0x1416d5e73: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8433;

    // 0x1416d5e90: adc al, 0
    rax = v9373;

    // 0x1416d5e92: mov rcx, r9
    rcx = v9364;

    // 0x1416d5e9f: and rcx, rdx
    rcx = t193;

    // 0x1416d5ea2: movzx eax, al
    rax = t194;

    // 0x1416d5ea5: shl rax, 0x38
    rax = t195;

    // 0x1416d5ea9: or rcx, rax
    rcx = t196;

    // 0x1416d5eb6: imul rax, rcx
    rax = t197;

    // 0x1416d5eba: mov rdx, rcx
    rdx = v9503;

    // 0x1416d5ec7: imul rcx, rdx
    rcx = t198;

    // 0x1416d5ecb: add rcx, rdi
    rcx = t199;

    // 0x1416d5ed6: add rcx, rax
    rcx = v9512;

    // 0x1416d5ee0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3126;

    // 0x1416d5ee7: sub rcx, qword ptr [rbp - 0x148]
    rcx = t200;

    // 0x1416d5ef8: add rax, rcx
    rax = t201;

    // 0x1416d5f08: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7696;

    // 0x1416d5f11: or rdx, qword ptr [rbp - 0x178]
    rdx = v2892;

    // 0x1416d5f18: or rdx, r11
    rdx = v9601;

    // 0x1416d5f1b: imul rdx, rax
    rdx = v9567;

    // 0x1416d5f1f: add rdx, qword ptr [rbp - 0x150]
    rdx = t202;

    // 0x1416d5f2d: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3139;

    // 0x1416d5f34: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8630;

    // 0x1416d5f3b: sub rcx, rdi
    rcx = t203;

    // 0x1416d5f48: add rax, rcx
    rax = t204;

    // 0x1416d5f59: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8192;

    // 0x1416d5f5d: imul rsi, rax
    rsi = v9652;

    // 0x1416d5f64: sub rcx, rsi
    rcx = t205;

    // 0x1416d5f71: add rdx, rcx
    rdx = t206;

    // 0x1416d5f74: sub rax, rsi
    rax = t207;

    // 0x1416d5f77: add rsi, rdi
    rsi = t208;

    // 0x1416d5f7a: mov r8, rbx
    r8 = v8902;

    // 0x1416d5f81: sub rax, rdx
    rax = v9701;

    // 0x1416d5f84: add rsi, rdx
    rsi = v9709;

    // 0x1416d5f91: add rsi, rcx
    rsi = t209;

    // 0x1416d5f98: add rsi, rax
    rsi = v9741;

    // 0x1416d5fac: mov rbx, qword ptr [rbp - 0x108]
    rbx = v2792;

    // 0x1416d5fb6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3503;

    // 0x1416d5fba: mov rax, rdx
    rax = v9784;

    // 0x1416d5fc1: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6537;

    // 0x1416d5fc5: sub rdi, rax
    rdi = v9792;

    // 0x1416d5fea: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6506;

    // 0x1416d5ffc: add rsi, r12
    rsi = v9832;

    // 0x1416d6003: sub r12, rsi
    r12 = v9822;

    // 0x1416d6010: add rdi, r12
    rdi = v9854;

    // 0x1416d6018: sub r12, rdi
    r12 = v9846;

    // 0x1416d6025: lea r9, [r12 + r15]
    r9 = v9876;

    // 0x1416d6029: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8036;

    // 0x1416d6031: sub r12, r9
    r12 = v9868;

    // 0x1416d603e: add r10, r12
    r10 = v9894;

    // 0x1416d6045: mov r8, qword ptr [rbp - 0x30]
    r8 = v2831;

    // 0x1416d6049: or r8, r11
    r8 = v8911;

    // 0x1416d604c: sub r12, r10
    r12 = v9886;

    // 0x1416d604f: add r12, r15
    r12 = v9876;

    // 0x1416d6056: or r11, rdx
    r11 = v9880;

    // 0x1416d6059: sub rcx, rax
    rcx = v9776;

    // 0x1416d605c: sub rcx, r14
    rcx = v9944;

    // 0x1416d6063: add rax, rbx
    rax = v9774;

    // 0x1416d6066: add rax, r14
    rax = v9964;

    // 0x1416d6076: add rcx, r11
    rcx = v9982;

    // 0x1416d6080: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6171;

    // 0x1416d6087: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7337;

    // 0x1416d60a3: add rax, rcx
    rax = v10009;

    // 0x1416d60c7: add rcx, r8
    rcx = v10067;

    // 0x1416d60d1: mov rax, qword ptr [rbp - 0x68]
    rax = v3503;

    // 0x1416d60d9: add rax, qword ptr [rbp - 0xe0]
    rax = v3074;

    // 0x1416d60e0: add rax, rsi
    rax = v10100;

    // 0x1416d60e3: add rax, rdi
    rax = v10108;

    // 0x1416d60e6: add rax, r9
    rax = v10116;

    // 0x1416d60e9: add rax, r10
    rax = v10124;

    // 0x1416d60ec: add rax, r12
    rax = v10132;

    // 0x1416d6100: mov r12, r13
    r12 = v9388;

    // 0x1416d610a: pop rbp
    rbp = v2057;

    // 0x140f2c3ea: mov rbp, rsp
    rbp = v10181;

    // 0x140f2c3f8: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140f2c404: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v9259;

    // 0x140f2c410: mov r13, qword ptr [r12 + 0x198]
    r13 = v9990;

    // 0x140f2c43d: mov r12, rdx
    r12 = v10214;

    // 0x140f2c453: mov rax, rdx
    rax = v10292;

    // 0x140f2c462: mov rsi, rcx
    rsi = v10302;

    // 0x140f2c465: mov rbx, rcx
    rbx = v10302;

    // 0x140f2c468: xor rsi, rdx
    rsi = v10304;

    // 0x140f2c46f: mov rcx, rsi
    rcx = v10317;

    // 0x140f2c476: mov rdi, rsi
    rdi = v10317;

    // 0x140f2c48d: mov r10, rbx
    r10 = v10308;

    // 0x140f2c490: xor r10, r9
    r10 = v10353;

    // 0x140f2c497: mov rcx, r10
    rcx = v10364;

    // 0x140f2c49e: mov rsi, r10
    rsi = v10364;

    // 0x140f2c4c0: mov r10, rbx
    r10 = v10308;

    // 0x140f2c4c3: xor r10, r9
    r10 = v10415;

    // 0x140f2c4ca: mov rcx, r10
    rcx = v10426;

    // 0x140f2c4d1: mov r11, r10
    r11 = v10426;

    // 0x140f2c509: mov r10, rbx
    r10 = v10308;

    // 0x140f2c50c: xor r10, rdi
    r10 = v10492;

    // 0x140f2c513: mov rcx, r10
    rcx = v10503;

    // 0x140f2c51a: mov r11, r10
    r11 = v10503;

    // 0x140f2c53b: imul rax, r15
    rax = v10300;

    // 0x140f2c556: mov r10, rbx
    r10 = v10308;

    // 0x140f2c559: xor r10, r9
    r10 = v10590;

    // 0x140f2c560: mov rcx, r10
    rcx = v10601;

    // 0x140f2c567: mov r11, r10
    r11 = v10601;

    // 0x140f2c592: mov r14, rcx
    r14 = v10662;

    // 0x140f2c5a6: mov r10, rbx
    r10 = v10308;

    // 0x140f2c5a9: xor r10, r9
    r10 = v10682;

    // 0x140f2c5b0: mov rcx, r10
    rcx = v10693;

    // 0x140f2c5b7: mov rdi, r10
    rdi = v10693;

    // 0x140f2c5cb: mov rax, rbx
    rax = v10308;

    // 0x140f2c5ce: xor rbx, r11
    rbx = v10722;

    // 0x140f2c5d5: mov rcx, rbx
    rcx = v10733;

    // 0x140f2c5dc: mov rsi, rbx
    rsi = v10733;

    // 0x140f2c60e: mov r10, rax
    r10 = v10724;

    // 0x140f2c611: xor r10, rdi
    r10 = v10800;

    // 0x140f2c618: mov rcx, r10
    rcx = v10811;

    // 0x140f2c61f: mov r11, r10
    r11 = v10811;

    // 0x140f2c657: mov r10, rax
    r10 = v10724;

    // 0x140f2c65a: mov r8, rax
    r8 = v10724;

    // 0x140f2c65d: xor r10, r9
    r10 = v10887;

    // 0x140f2c664: mov rcx, r10
    rcx = v10900;

    // 0x140f2c66b: mov r11, r10
    r11 = v10900;

    // 0x140f2c69b: mov r10, r8
    r10 = v10891;

    // 0x140f2c69e: xor r10, r9
    r10 = v10966;

    // 0x140f2c6a5: mov rcx, r10
    rcx = v10977;

    // 0x140f2c6ac: mov r11, r10
    r11 = v10977;

    // 0x140f2c6c9: sub r11, rdx
    r11 = v11035;

    // 0x140f2c6e3: mov r11, r8
    r11 = v10891;

    // 0x140f2c6e6: xor r11, r10
    r11 = v11060;

    // 0x140f2c6ed: mov rcx, r11
    rcx = v11071;

    // 0x140f2c6f4: mov r9, r11
    r9 = v11071;

    // 0x140f2c708: mov r14, r8
    r14 = v10891;

    // 0x140f2c70b: xor r14, rbx
    r14 = v11100;

    // 0x140f2c712: mov rcx, r14
    rcx = v11111;

    // 0x140f2c719: mov rdi, r14
    rdi = v11111;

    // 0x140f2c74b: mov r11, r8
    r11 = v10891;

    // 0x140f2c74e: xor r11, r9
    r11 = v11178;

    // 0x140f2c755: mov rcx, r11
    rcx = v11189;

    // 0x140f2c75c: mov rbx, r11
    rbx = v11189;

    // 0x140f2c793: mov r10, r8
    r10 = v10891;

    // 0x140f2c79a: xor r10, r9
    r10 = v11265;

    // 0x140f2c7a1: mov rcx, r10
    rcx = v11287;

    // 0x140f2c7a8: mov r11, r10
    r11 = v11287;

    // 0x140f2c7d8: mov r10, r8
    r10 = v10891;

    // 0x140f2c7db: xor r10, r9
    r10 = v11353;

    // 0x140f2c7e2: mov rcx, r10
    rcx = v11364;

    // 0x140f2c7e9: mov r11, r10
    r11 = v11364;

    // 0x140f2c806: add rsi, rdx
    rsi = v10867;

    // 0x140f2c809: sub r11, rsi
    r11 = v11422;

    // 0x140f2c81d: add r8, rsi
    r8 = v11429;

    // 0x140f2c83d: mov rbx, rax
    rbx = v11486;

    // 0x140f2c851: mov r12, qword ptr [rbp - 0x40]
    r12 = v10166;

    // 0x140f2c855: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140f2c874: mov r10, rax
    r10 = v11540;

    // 0x140f2c899: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140f2c8ab: mov rsi, rax
    rsi = v11588;

    // 0x140f2c8ae: mov r11, rax
    r11 = v11588;

    // 0x140f2c8b1: xor rsi, rdx
    rsi = t210;

    // 0x140f2c8b4: imul rsi, rdx
    rsi = t211;

    // 0x140f2c8b8: mov rcx, rsi
    rcx = v11603;

    // 0x140f2c8bb: shr rcx, 0x3c
    rcx = t212;

    // 0x140f2c8bf: mov rax, rsi
    rax = v11603;

    // 0x140f2c8c2: shr rax, 0x20
    rax = t213;

    // 0x140f2c8c6: shr rax, cl
    rax = t214;

    // 0x140f2c8d3: mov r9, r11
    r9 = v11594;

    // 0x140f2c8d6: mov r14, r11
    r14 = v11594;

    // 0x140f2c8d9: xor r9, rdi
    r9 = t215;

    // 0x140f2c8dc: imul r9, rdi
    r9 = t216;

    // 0x140f2c8e0: mov rcx, r9
    rcx = v11645;

    // 0x140f2c8e3: shr rcx, 0x3c
    rcx = t217;

    // 0x140f2c8e7: mov r11, r9
    r11 = v11645;

    // 0x140f2c8ea: shr r11, 0x20
    r11 = t218;

    // 0x140f2c8ee: shr r11, cl
    r11 = t219;

    // 0x140f2c8f1: xor rax, rsi
    rax = t220;

    // 0x140f2c8f4: imul rax, rdx
    rax = t221;

    // 0x140f2c8f8: xor r11, r9
    r11 = t222;

    // 0x140f2c8fb: imul r11, rdi
    r11 = t223;

    // 0x140f2c8ff: xor r11, rax
    r11 = t224;

    // 0x140f2c90c: xor rsi, r11
    rsi = t225;

    // 0x140f2c920: mov rdi, r14
    rdi = v11636;

    // 0x140f2c923: xor rdi, rdx
    rdi = t226;

    // 0x140f2c926: imul rdi, rdx
    rdi = t227;

    // 0x140f2c92a: mov rcx, rdi
    rcx = v11734;

    // 0x140f2c92d: shr rcx, 0x3c
    rcx = t228;

    // 0x140f2c931: mov r9, rdi
    r9 = v11734;

    // 0x140f2c934: shr r9, 0x20
    r9 = t229;

    // 0x140f2c938: shr r9, cl
    r9 = t230;

    // 0x140f2c93b: xor r9, rdi
    r9 = t231;

    // 0x140f2c93e: imul r9, rdx
    r9 = t232;

    // 0x140f2c942: xor r9, rax
    r9 = t233;

    // 0x140f2c94f: xor rcx, r9
    rcx = t234;

    // 0x140f2c952: mov rdx, qword ptr [r12]
    rdx = v9390;

    // 0x140f2c956: add rdx, r8
    rdx = v11790;

    // 0x140f2c959: mov r13, r8
    r13 = v11459;

    // 0x140f2c967: imul rbx, r15
    rbx = v11494;

    // 0x140f2c96f: imul r10, r15
    r10 = v11548;

    // 0x140f2c979: or rcx, rsi
    rcx = t235;

    // 0x140f2c97c: sete dl
    rdx = t236;

    // 0x140f2c989: mov rdi, r14
    rdi = v11636;

    // 0x140f2c98c: xor rdi, rsi
    rdi = t237;

    // 0x140f2c98f: imul rdi, rsi
    rdi = t238;

    // 0x140f2c993: mov rcx, rdi
    rcx = v11881;

    // 0x140f2c996: shr rcx, 0x3c
    rcx = t239;

    // 0x140f2c99a: mov r9, rdi
    r9 = v11881;

    // 0x140f2c99d: shr r9, 0x20
    r9 = t240;

    // 0x140f2c9a1: shr r9, cl
    r9 = t241;

    // 0x140f2c9a4: xor r9, rdi
    r9 = t242;

    // 0x140f2c9a7: imul r9, rsi
    r9 = t243;

    // 0x140f2c9ab: xor r9, rax
    r9 = t244;

    // 0x140f2c9be: sete r12b
    r12 = t245;

    // 0x140f2c9c2: and r12d, edx
    r12 = t246;

    // 0x140f2c9ca: mov r15, qword ptr [rbp - 0x58]
    r15 = v10227;

    // 0x140f2ca1c: mov r8, qword ptr [rbp - 8]
    r8 = v10891;

    // 0x140f2ca20: mov r11, r8
    r11 = v12077;

    // 0x140f2ca23: xor r11, r9
    r11 = v12075;

    // 0x140f2ca2a: mov rcx, r11
    rcx = v12088;

    // 0x140f2ca31: mov rdi, r11
    rdi = v12088;

    // 0x140f2ca4f: mov r11, r8
    r11 = v12077;

    // 0x140f2ca52: xor r11, r9
    r11 = v12135;

    // 0x140f2ca59: mov rcx, r11
    rcx = v12146;

    // 0x140f2ca60: mov rsi, r11
    rsi = v12146;

    // 0x140f2ca8b: mov r11, r8
    r11 = v12077;

    // 0x140f2ca8e: xor r11, rdi
    r11 = v12202;

    // 0x140f2ca95: mov rcx, r11
    rcx = v12213;

    // 0x140f2ca9c: mov r14, r11
    r14 = v12213;

    // 0x140f2cad0: mov r11, r8
    r11 = v12077;

    // 0x140f2cad3: xor r11, r9
    r11 = v12285;

    // 0x140f2cada: mov rcx, r11
    rcx = v12296;

    // 0x140f2cae1: mov r14, r11
    r14 = v12296;

    // 0x140f2cb14: mov r11, r8
    r11 = v12077;

    // 0x140f2cb17: xor r11, r9
    r11 = v12369;

    // 0x140f2cb1e: mov rcx, r11
    rcx = v12380;

    // 0x140f2cb25: mov rdi, r11
    rdi = v12380;

    // 0x140f2cb32: or rsi, rcx
    rsi = v12409;

    // 0x140f2cb46: mov rbx, r8
    rbx = v12077;

    // 0x140f2cb49: mov r15, r8
    r15 = v12077;

    // 0x140f2cb4c: xor rbx, r11
    rbx = v12429;

    // 0x140f2cb53: mov rcx, rbx
    rcx = v12442;

    // 0x140f2cb5a: mov r9, rbx
    r9 = v12442;

    // 0x140f2cb78: mov rbx, r8
    rbx = v12077;

    // 0x140f2cb7b: xor rbx, r11
    rbx = v12489;

    // 0x140f2cb82: mov rcx, rbx
    rcx = v12500;

    // 0x140f2cb89: mov r14, rbx
    r14 = v12500;

    // 0x140f2cbc4: mov rbx, r8
    rbx = v12077;

    // 0x140f2cbc7: xor rbx, r11
    rbx = v12572;

    // 0x140f2cbce: mov rcx, rbx
    rcx = v12583;

    // 0x140f2cbd5: mov r14, rbx
    r14 = v12583;

    // 0x140f2cbf6: or r12, rsi
    r12 = t247;

    // 0x140f2cc00: mov rdx, r13
    rdx = v11800;

    // 0x140f2cc20: mov rbx, r8
    rbx = v12077;

    // 0x140f2cc23: xor rbx, r11
    rbx = v12698;

    // 0x140f2cc2a: mov rcx, rbx
    rcx = v12709;

    // 0x140f2cc31: mov r9, rbx
    r9 = v12709;

    // 0x140f2cc45: sub r9, r13
    r9 = v12749;

    // 0x140f2cc4c: sub r9, rdx
    r9 = v12756;

    // 0x140f2cc59: mov r14, r8
    r14 = v12077;

    // 0x140f2cc5c: xor r14, rdi
    r14 = v12783;

    // 0x140f2cc63: mov rcx, r14
    rcx = v12794;

    // 0x140f2cc6a: mov r11, r14
    r11 = v12794;

    // 0x140f2cc92: mov r14, r15
    r14 = v12433;

    // 0x140f2cc95: mov rbx, r15
    rbx = v12433;

    // 0x140f2cc98: xor r14, r9
    r14 = v12844;

    // 0x140f2cc9f: mov rcx, r14
    rcx = v12857;

    // 0x140f2cca6: mov rdi, r14
    rdi = v12857;

    // 0x140f2ccd1: xor r15, r14
    r15 = v12913;

    // 0x140f2ccd8: mov rcx, r15
    rcx = v12922;

    // 0x140f2ccdf: mov r11, r15
    r11 = v12922;

    // 0x140f2ccfd: mov r15, rbx
    r15 = v12848;

    // 0x140f2cd00: xor r15, r14
    r15 = v12969;

    // 0x140f2cd07: mov rcx, r15
    rcx = v12980;

    // 0x140f2cd0e: mov r12, r15
    r12 = v12980;

    // 0x140f2cd54: mov r12, r8
    r12 = v13070;

    // 0x140f2cd5b: mov r8, qword ptr [rbp - 0x10]
    r8 = v11792;

    // 0x140f2cd5f: add r8, r9
    r8 = v13100;

    // 0x140f2cd6f: mov r15, rax
    r15 = v13121;

    // 0x140f2cd83: mov r11, rbx
    r11 = v12848;

    // 0x140f2cd86: xor r11, rsi
    r11 = v13141;

    // 0x140f2cd8d: mov rcx, r11
    rcx = v13152;

    // 0x140f2cd94: mov r14, r11
    r14 = v13152;

    // 0x140f2cda8: sub r14, r13
    r14 = v13192;

    // 0x140f2cdab: sub r14, rdx
    r14 = v13199;

    // 0x140f2cdae: sub r14, r12
    r14 = v13207;

    // 0x140f2cddb: mov r14, rbx
    r14 = v12848;

    // 0x140f2cdde: xor r14, r11
    r14 = v13265;

    // 0x140f2cde5: mov rcx, r14
    rcx = v13276;

    // 0x140f2cdec: mov rdi, r14
    rdi = v13276;

    // 0x140f2ce0d: mov r11, rbx
    r11 = v12848;

    // 0x140f2ce10: xor r11, rdx
    r11 = v13330;

    // 0x140f2ce17: mov rcx, r11
    rcx = v13341;

    // 0x140f2ce1e: mov rax, r11
    rax = v13341;

    // 0x140f2ce3c: mov r11, rbx
    r11 = v12848;

    // 0x140f2ce3f: xor r11, rdx
    r11 = v13388;

    // 0x140f2ce46: mov rcx, r11
    rcx = v13399;

    // 0x140f2ce4d: mov r14, r11
    r14 = v13399;

    // 0x140f2ce7f: add r8, r12
    r8 = v13102;

    // 0x140f2ce98: mov r11, rbx
    r11 = v12848;

    // 0x140f2ce9b: xor r11, rdx
    r11 = v13503;

    // 0x140f2cea2: mov rcx, r11
    rcx = v13514;

    // 0x140f2cea9: mov r14, r11
    r14 = v13514;

    // 0x140f2ced5: or rdx, rax
    rdx = v13587;

    // 0x140f2cedc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12659;

    // 0x140f2cee0: sub rcx, r9
    rcx = v13607;

    // 0x140f2cee3: sub rcx, r12
    rcx = v13609;

    // 0x140f2cef0: add rax, rcx
    rax = v13625;

    // 0x140f2cef9: mov rsi, rcx
    rsi = v13617;

    // 0x140f2cf00: imul rax, rdx
    rax = v13635;

    // 0x140f2cf11: mov r10, qword ptr [rbp - 0xd0]
    r10 = v11636;

    // 0x140f2cf18: mov r11, r10
    r11 = v13670;

    // 0x140f2cf1b: xor r11, r9
    r11 = t248;

    // 0x140f2cf1e: imul r11, r9
    r11 = t249;

    // 0x140f2cf22: mov rcx, r11
    rcx = v13681;

    // 0x140f2cf25: shr rcx, 0x3c
    rcx = t250;

    // 0x140f2cf29: mov rdi, r11
    rdi = v13681;

    // 0x140f2cf2c: shr rdi, 0x20
    rdi = t251;

    // 0x140f2cf30: shr rdi, cl
    rdi = t252;

    // 0x140f2cf40: xor rdi, r11
    rdi = t253;

    // 0x140f2cf43: imul rdi, r9
    rdi = t254;

    // 0x140f2cf51: mov r11, r10
    r11 = v13670;

    // 0x140f2cf54: xor r11, r9
    r11 = t255;

    // 0x140f2cf57: imul r11, r9
    r11 = t256;

    // 0x140f2cf5b: mov rcx, r11
    rcx = v13742;

    // 0x140f2cf5e: shr rcx, 0x3c
    rcx = t257;

    // 0x140f2cf62: mov rsi, r11
    rsi = v13742;

    // 0x140f2cf65: shr rsi, 0x20
    rsi = t258;

    // 0x140f2cf69: shr rsi, cl
    rsi = t259;

    // 0x140f2cf6c: xor rsi, r11
    rsi = t260;

    // 0x140f2cf6f: imul rsi, r9
    rsi = t261;

    // 0x140f2cf73: xor rdi, rsi
    rdi = t262;

    // 0x140f2cf80: mov r11, r10
    r11 = v13670;

    // 0x140f2cf83: xor r11, r9
    r11 = t263;

    // 0x140f2cf86: imul r11, r9
    r11 = t264;

    // 0x140f2cf8a: mov rcx, r11
    rcx = v13800;

    // 0x140f2cf8d: shr rcx, 0x3c
    rcx = t265;

    // 0x140f2cf91: mov r14, r11
    r14 = v13800;

    // 0x140f2cf94: shr r14, 0x20
    r14 = t266;

    // 0x140f2cf98: shr r14, cl
    r14 = t267;

    // 0x140f2cfa5: xor rcx, rdi
    rcx = t268;

    // 0x140f2cfa8: xor r14, r11
    r14 = t269;

    // 0x140f2cfab: imul r14, r9
    r14 = t270;

    // 0x140f2cfaf: xor r14, rsi
    r14 = t271;

    // 0x140f2cfbc: xor rdi, r14
    rdi = t272;

    // 0x140f2cfbf: or rdi, rcx
    rdi = t273;

    // 0x140f2cfcc: mov r11, r10
    r11 = v13670;

    // 0x140f2cfcf: xor r11, r9
    r11 = t274;

    // 0x140f2cfd2: imul r11, r9
    r11 = t275;

    // 0x140f2cfd6: mov rcx, r11
    rcx = v13883;

    // 0x140f2cfd9: shr rcx, 0x3c
    rcx = t276;

    // 0x140f2cfdd: mov r14, r11
    r14 = v13883;

    // 0x140f2cfe0: shr r14, 0x20
    r14 = t277;

    // 0x140f2cfe4: shr r14, cl
    r14 = t278;

    // 0x140f2cfe7: xor r14, r11
    r14 = t279;

    // 0x140f2cfea: imul r14, r9
    r14 = t280;

    // 0x140f2cfee: xor r14, rsi
    r14 = t281;

    // 0x140f2cffb: xor rcx, r14
    rcx = t282;

    // 0x140f2cffe: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10259;

    // 0x140f2d008: mov r13, qword ptr [rbp - 0x50]
    r13 = v10240;

    // 0x140f2d01a: imul rbx, r8
    rbx = v13712;

    // 0x140f2d021: or rcx, rdi
    rcx = t283;

    // 0x140f2d024: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10166;

    // 0x140f2d028: mov r15, qword ptr [rcx + 8]
    r15 = v8136;

    // 0x140f2d02c: mov rdi, qword ptr [rcx + 0x30]
    rdi = v9414;

    // 0x140f2d037: mov rdi, qword ptr [rcx + 0x48]
    rdi = v9427;

    // 0x140f2d042: mov rdi, qword ptr [rcx + 0x50]
    rdi = v8851;

    // 0x140f2d04d: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v8942;

    // 0x140f2d05b: mov rdi, qword ptr [rcx + 0x100]
    rdi = v9536;

    // 0x140f2d069: mov rdi, qword ptr [rcx + 0x158]
    rdi = v2059;

    // 0x140f2d077: mov rdi, qword ptr [rcx + 0x170]
    rdi = v9753;

    // 0x140f2d089: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10559;

    // 0x140f2d098: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11824;

    // 0x140f2d0a4: sete r11b
    r11 = t284;

    // 0x140f2d0a8: mov rdi, r11
    rdi = v14110;

    // 0x140f2d0b5: mov r11, r10
    r11 = v13670;

    // 0x140f2d0b8: xor r11, r8
    r11 = t285;

    // 0x140f2d0bb: imul r11, r8
    r11 = t286;

    // 0x140f2d0bf: mov rcx, r11
    rcx = v14125;

    // 0x140f2d0c2: shr rcx, 0x3c
    rcx = t287;

    // 0x140f2d0c6: mov r14, r11
    r14 = v14125;

    // 0x140f2d0c9: shr r14, 0x20
    r14 = t288;

    // 0x140f2d0cd: shr r14, cl
    r14 = t289;

    // 0x140f2d0d0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11569;

    // 0x140f2d0d4: mov r10, qword ptr [rbp - 0x28]
    r10 = v11839;

    // 0x140f2d0dc: and edi, edx
    rdi = t290;

    // 0x140f2d0e2: xor r14, r11
    r14 = t291;

    // 0x140f2d0e5: imul r14, r8
    r14 = t292;

    // 0x140f2d0e9: xor r14, rsi
    r14 = t293;

    // 0x140f2d0ec: sub r14, qword ptr [rbp - 0x78]
    r14 = v14199;

    // 0x140f2d0f0: sub r14, qword ptr [rbp - 0x80]
    r14 = v14206;

    // 0x140f2d0f4: sub r14, qword ptr [rbp - 0x70]
    r14 = v14214;

    // 0x140f2d0f8: sub r14, r12
    r14 = v14222;

    // 0x140f2d0fb: mov rcx, r14
    rcx = v14230;

    // 0x140f2d0fe: sub rcx, rax
    rcx = t294;

    // 0x140f2d101: sub rcx, rbx
    rcx = t295;

    // 0x140f2d10e: add rsi, rcx
    rsi = t296;

    // 0x140f2d125: imul rsi, rdi
    rsi = t297;

    // 0x140f2d129: add rcx, rsi
    rcx = t298;

    // 0x140f2d13a: mov r12, qword ptr [rbp - 8]
    r12 = v10891;

    // 0x140f2d13e: mov rsi, r12
    rsi = v14317;

    // 0x140f2d141: xor rsi, rax
    rsi = v14315;

    // 0x140f2d148: mov rcx, rsi
    rcx = v14328;

    // 0x140f2d14f: mov rdi, rsi
    rdi = v14328;

    // 0x140f2d163: mov r10, r12
    r10 = v14317;

    // 0x140f2d166: mov r9, r12
    r9 = v14317;

    // 0x140f2d169: xor r10, rdx
    r10 = v14357;

    // 0x140f2d170: mov rcx, r10
    rcx = v14370;

    // 0x140f2d177: mov rbx, r10
    rbx = v14370;

    // 0x140f2d196: mov rcx, r15
    rcx = v13985;

    // 0x140f2d199: and rcx, 0xffffffffffffff00
    rcx = t299;

    // 0x140f2d1a4: or r13, rcx
    r13 = t300;

    // 0x140f2d1b1: imul r12, r13
    r12 = t301;

    // 0x140f2d1bf: or r10, rcx
    r10 = t302;

    // 0x140f2d1c2: mov r8, rcx
    r8 = v14447;

    // 0x140f2d1d3: imul r10, rbx
    r10 = t303;

    // 0x140f2d1e1: mov rdx, r9
    rdx = v14361;

    // 0x140f2d1e4: xor rdx, rax
    rdx = v14512;

    // 0x140f2d1eb: mov rcx, rdx
    rcx = v14523;

    // 0x140f2d1f2: mov rsi, rdx
    rsi = v14523;

    // 0x140f2d1fc: add r10, r12
    r10 = t304;

    // 0x140f2d216: mov rsi, r9
    rsi = v14361;

    // 0x140f2d219: xor rsi, rdx
    rsi = v14575;

    // 0x140f2d220: mov rcx, rsi
    rcx = v14586;

    // 0x140f2d227: mov rdi, rsi
    rdi = v14586;

    // 0x140f2d242: or r11, r8
    r11 = t305;

    // 0x140f2d245: imul r11, rbx
    r11 = t306;

    // 0x140f2d249: sub r12, r10
    r12 = v14465;

    // 0x140f2d24c: add r11, r12
    r11 = t307;

    // 0x140f2d261: mov r8, r9
    r8 = v14361;

    // 0x140f2d264: mov rdx, r9
    rdx = v14361;

    // 0x140f2d267: xor rdx, rdi
    rdx = v14681;

    // 0x140f2d26e: mov rcx, rdx
    rcx = v14694;

    // 0x140f2d275: mov rsi, rdx
    rsi = v14694;

    // 0x140f2d28b: xor r8, rsi
    r8 = v14730;

    // 0x140f2d292: mov rcx, r8
    rcx = v14739;

    // 0x140f2d299: mov rax, r8
    rax = v14739;

    // 0x140f2d2bb: mov rbx, qword ptr [rbp - 0x20]
    rbx = v14447;

    // 0x140f2d2bf: or r9, rbx
    r9 = t308;

    // 0x140f2d2cc: imul r9, rax
    r9 = t309;

    // 0x140f2d2d0: add r9, r12
    r9 = t310;

    // 0x140f2d2d3: sub r9, r11
    r9 = v14822;

    // 0x140f2d2de: imul r13, rax
    r13 = t311;

    // 0x140f2d2e2: add r10, r11
    r10 = v14677;

    // 0x140f2d2e5: add r10, r9
    r10 = v14838;

    // 0x140f2d2e8: add r13, r10
    r13 = v14842;

    // 0x140f2d300: mov r8, qword ptr [rbp - 8]
    r8 = v10891;

    // 0x140f2d304: mov rdx, r8
    rdx = v14884;

    // 0x140f2d307: xor rdx, rsi
    rdx = v14882;

    // 0x140f2d30e: mov rcx, rdx
    rcx = v14895;

    // 0x140f2d315: mov rdi, rdx
    rdi = v14895;

    // 0x140f2d32b: xor r8, rdi
    r8 = v14931;

    // 0x140f2d332: mov rcx, r8
    rcx = v14940;

    // 0x140f2d339: mov rax, r8
    rax = v14940;

    // 0x140f2d35b: or rax, rbx
    rax = t312;

    // 0x140f2d368: imul rax, rcx
    rax = t313;

    // 0x140f2d36c: add rax, r12
    rax = t314;

    // 0x140f2d36f: sub rax, r11
    rax = v15021;

    // 0x140f2d372: sub rax, r9
    rax = v15029;

    // 0x140f2d37f: mov r8, qword ptr [rbp - 8]
    r8 = v10891;

    // 0x140f2d383: mov rsi, r8
    rsi = v15047;

    // 0x140f2d386: xor rsi, rdx
    rsi = v15045;

    // 0x140f2d38d: mov rcx, rsi
    rcx = v15058;

    // 0x140f2d394: mov rdi, rsi
    rdi = v15058;

    // 0x140f2d39e: sub rax, r10
    rax = v15037;

    // 0x140f2d3b8: mov rdi, r8
    rdi = v15047;

    // 0x140f2d3bb: xor rdi, rsi
    rdi = v15110;

    // 0x140f2d3c2: mov rcx, rdi
    rcx = v15121;

    // 0x140f2d3c5: mov r8, rdi
    r8 = v15121;

    // 0x140f2d3e8: or r8, rbx
    r8 = t315;

    // 0x140f2d3f5: imul r8, rcx
    r8 = t316;

    // 0x140f2d3f9: add r8, r12
    r8 = t317;

    // 0x140f2d3fc: sub r8, r11
    r8 = v15198;

    // 0x140f2d3ff: sub r8, r9
    r8 = v15206;

    // 0x140f2d402: sub r8, r10
    r8 = v15214;

    // 0x140f2d405: sub r8, rax
    r8 = v15222;

    // 0x140f2d408: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10240;

    // 0x140f2d412: mov rsi, qword ptr [rbp - 0x88]
    rsi = v14082;

    // 0x140f2d419: mov rdx, rsi
    rdx = v15255;

    // 0x140f2d427: add r15, r12
    r15 = t318;

    // 0x140f2d42a: add rdx, r12
    rdx = v14661;

    // 0x140f2d42d: sub r15, r11
    r15 = v15270;

    // 0x140f2d430: sub rdx, r11
    rdx = v15278;

    // 0x140f2d433: sub r15, r9
    r15 = v15286;

    // 0x140f2d436: sub rdx, r9
    rdx = v15294;

    // 0x140f2d439: add r13, r10
    r13 = v14862;

    // 0x140f2d43c: sub r15, r10
    r15 = v15302;

    // 0x140f2d43f: sub rdx, r10
    rdx = v15310;

    // 0x140f2d442: add r13, rax
    r13 = v15318;

    // 0x140f2d445: sub r15, rax
    r15 = v15326;

    // 0x140f2d448: sub rdx, rax
    rdx = v15334;

    // 0x140f2d44b: add r13, r8
    r13 = v15342;

    // 0x140f2d44e: sub r15, r8
    r15 = v15350;

    // 0x140f2d451: sub rdx, r8
    rdx = v15358;

    // 0x140f2d454: mov r10, qword ptr [rbp - 0x18]
    r10 = v13589;

    // 0x140f2d458: imul r15, r10
    r15 = v15374;

    // 0x140f2d45c: add r13, r15
    r13 = t319;

    // 0x140f2d45f: sub rdx, r15
    rdx = t320;

    // 0x140f2d462: mov rbx, qword ptr [rbp - 0x28]
    rbx = v14170;

    // 0x140f2d466: mov rax, rbx
    rax = v15412;

    // 0x140f2d469: mov r11, qword ptr [rbp - 0x98]
    r11 = v13952;

    // 0x140f2d470: or rax, r11
    rax = t321;

    // 0x140f2d473: imul rdx, rax
    rdx = t322;

    // 0x140f2d477: add rdx, r13
    rdx = t323;

    // 0x140f2d47a: mov r12, qword ptr [rbp - 0x40]
    r12 = v10166;

    // 0x140f2d47e: mov r13, qword ptr [rbp - 0x30]
    r13 = v14296;

    // 0x140f2d48b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v13987;

    // 0x140f2d492: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14052;

    // 0x140f2d499: sub rdx, rcx
    rdx = t324;

    // 0x140f2d49c: imul rdx, rax
    rdx = t325;

    // 0x140f2d4a0: add rdx, rcx
    rdx = t326;

    // 0x140f2d4b2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v14000;

    // 0x140f2d4bd: imul rcx, rax
    rcx = t327;

    // 0x140f2d4c1: add rcx, rdx
    rcx = t328;

    // 0x140f2d4d3: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v14013;

    // 0x140f2d4da: imul rcx, rdx
    rcx = t329;

    // 0x140f2d4de: imul rcx, rax
    rcx = t330;

    // 0x140f2d4e2: add rcx, rdx
    rcx = t331;

    // 0x140f2d4ea: mov r15, rsi
    r15 = v15255;

    // 0x140f2d4ed: mov rcx, rsi
    rcx = v15255;

    // 0x140f2d50b: and rdi, r8
    rdi = v15584;

    // 0x140f2d52b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v14026;

    // 0x140f2d532: sub r15, rcx
    r15 = t332;

    // 0x140f2d535: add r15, r9
    r15 = v15658;

    // 0x140f2d538: imul r15, rax
    r15 = t333;

    // 0x140f2d53c: add r15, rcx
    r15 = t334;

    // 0x140f2d555: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10227;

    // 0x140f2d559: sub rcx, rsi
    rcx = v15699;

    // 0x140f2d569: imul rdx, rax
    rdx = t335;

    // 0x140f2d56d: add rdx, rsi
    rdx = v15726;

    // 0x140f2d582: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v14039;

    // 0x140f2d589: imul rcx, rdx
    rcx = t336;

    // 0x140f2d58d: imul rcx, rax
    rcx = t337;

    // 0x140f2d591: add rcx, rdx
    rcx = t338;

    // 0x140f2d59c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v14065;

    // 0x140f2d5a3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14097;

    // 0x140f2d5a7: sub rdx, rcx
    rdx = t339;

    // 0x140f2d5aa: imul rdx, rax
    rdx = t340;

    // 0x140f2d5ae: add rdx, rcx
    rdx = t341;

    // 0x140f2d5c3: add rax, qword ptr [rbp - 0x48]
    rax = v15815;

    // 0x140f2d5c7: imul rax, r10
    rax = v15817;

    // 0x140f2d5cb: sub r14, rax
    r14 = t342;

    // 0x140f2d5d8: add rcx, r14
    rcx = t343;

    // 0x140f2d5ec: imul rcx, rbx
    rcx = t344;

    // 0x140f2d5f0: add rdx, rcx
    rdx = t345;

    // 0x140f2d605: mov rdx, r10
    rdx = v15390;

    // 0x140f2d608: imul rax, r10
    rax = v15888;

    // 0x140f2d616: imul rdx, rcx
    rdx = v15896;

    // 0x140f2d627: imul rcx, r11
    rcx = v15904;

    // 0x140f2d62e: mov rsi, rdx
    rsi = v15916;

    // 0x140f2d63e: imul rdx, rbx
    rdx = t346;

    // 0x140f2d649: add rax, rdx
    rax = t347;

    // 0x140f2d656: add rcx, rax
    rcx = t348;

    // 0x140f2d659: add rcx, r13
    rcx = t349;

    // 0x140f2d663: pop rbp
    rbp = v10176;

    // 0x1403a4b1a: mov rsp, r12
    rsp = v15437;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15429;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15479;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v15510;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v15541;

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
    r9 = v15678;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15730;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15761;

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
    rbx = v9619;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15796;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16014;

    // 0x14014ff7b: mov rax, rcx
    rax = v16008;

    // 0x14014ff88: mov r10, rsi
    r10 = v16142;

    // 0x14014ff8b: imul r10, r8
    r10 = t350;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16150;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t351;

    // 0x14014ff96: mov rcx, r10
    rcx = v16150;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t352;

    // 0x14014ff9d: shr rbx, cl
    rbx = t353;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16064;

    // 0x14014ffa3: xor rbx, r10
    rbx = t354;

    // 0x14014ffa6: imul rbx, r8
    rbx = t355;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t356;

    // 0x14014ffad: shl rax, 0x30
    rax = t357;

    // 0x14014ffb1: or rax, r9
    rax = t358;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t359;

    // 0x14014ffc9: neg rcx
    rcx = t360;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t361;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t362;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t363;

    // 0x14014fff8: imul rdx, rbx
    rdx = t364;

    // 0x140150003: sub r9, rdx
    r9 = t365;

    // 0x140150006: mov rdx, rax
    rdx = v16206;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t366;
    *(uint8_t*)0x7fff001fee4e = t367;
    *(uint8_t*)0x7fff001fee4d = t368;
    *(uint8_t*)0x7fff001fee4c = t369;
    *(uint8_t*)0x7fff001fee4b = t370;
    *(uint8_t*)0x7fff001fee4a = t371;
    *(uint8_t*)0x7fff001fee49 = t372;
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
    *(uint8_t*)0x7fff001fee77 = t373;
    *(uint8_t*)0x7fff001fee76 = t374;
    *(uint8_t*)0x7fff001fee75 = t375;
    *(uint8_t*)0x7fff001fee74 = t376;
    *(uint8_t*)0x7fff001fee73 = t377;
    *(uint8_t*)0x7fff001fee72 = t378;
    *(uint8_t*)0x7fff001fee71 = t379;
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
    *(uint8_t*)0x7fff001fee97 = t380;
    *(uint8_t*)0x7fff001fee96 = t381;
    *(uint8_t*)0x7fff001fee95 = t382;
    *(uint8_t*)0x7fff001fee94 = t383;
    *(uint8_t*)0x7fff001fee93 = t384;
    *(uint8_t*)0x7fff001fee92 = t385;
    *(uint8_t*)0x7fff001fee91 = t386;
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
    *(uint8_t*)0x7fff001feecf = t387;
    *(uint8_t*)0x7fff001feece = t388;
    *(uint8_t*)0x7fff001feecd = t389;
    *(uint8_t*)0x7fff001feecc = t390;
    *(uint8_t*)0x7fff001feecb = t391;
    *(uint8_t*)0x7fff001feeca = t392;
    *(uint8_t*)0x7fff001feec9 = t393;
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
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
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
    *(uint8_t*)0x7fff001fef2f = t401;
    *(uint8_t*)0x7fff001fef2e = t402;
    *(uint8_t*)0x7fff001fef2d = t403;
    *(uint8_t*)0x7fff001fef2c = t404;
    *(uint8_t*)0x7fff001fef2b = t405;
    *(uint8_t*)0x7fff001fef2a = t406;
    *(uint8_t*)0x7fff001fef29 = t407;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t408;
    *(uint8_t*)0x7fff001fef3e = t409;
    *(uint8_t*)0x7fff001fef3d = t410;
    *(uint8_t*)0x7fff001fef3c = t411;
    *(uint8_t*)0x7fff001fef3b = t412;
    *(uint8_t*)0x7fff001fef3a = t413;
    *(uint8_t*)0x7fff001fef39 = t414;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t415;
    *(uint8_t*)0x7fff001fef46 = t416;
    *(uint8_t*)0x7fff001fef45 = t417;
    *(uint8_t*)0x7fff001fef44 = t418;
    *(uint8_t*)0x7fff001fef43 = t419;
    *(uint8_t*)0x7fff001fef42 = t420;
    *(uint8_t*)0x7fff001fef41 = t421;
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
    *(uint8_t*)0x7fff001fef67 = t422;
    *(uint8_t*)0x7fff001fef66 = t423;
    *(uint8_t*)0x7fff001fef65 = t424;
    *(uint8_t*)0x7fff001fef64 = t425;
    *(uint8_t*)0x7fff001fef63 = t426;
    *(uint8_t*)0x7fff001fef62 = t427;
    *(uint8_t*)0x7fff001fef61 = t428;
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
    *(uint8_t*)0x7fff001fef97 = t429;
    *(uint8_t*)0x7fff001fef96 = t430;
    *(uint8_t*)0x7fff001fef95 = t431;
    *(uint8_t*)0x7fff001fef94 = t432;
    *(uint8_t*)0x7fff001fef93 = t433;
    *(uint8_t*)0x7fff001fef92 = t434;
    *(uint8_t*)0x7fff001fef91 = t435;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t436;
    *(uint8_t*)0x7fff001fef9e = t437;
    *(uint8_t*)0x7fff001fef9d = t438;
    *(uint8_t*)0x7fff001fef9c = t439;
    *(uint8_t*)0x7fff001fef9b = t440;
    *(uint8_t*)0x7fff001fef9a = t441;
    *(uint8_t*)0x7fff001fef99 = t442;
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
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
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

    // 0x140452599: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14283226d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14283227e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416d494a: push rbp
    *(uint8_t*)0x7fff001fee37 = t422;
    *(uint8_t*)0x7fff001fee36 = t423;
    *(uint8_t*)0x7fff001fee35 = t424;
    *(uint8_t*)0x7fff001fee34 = t425;
    *(uint8_t*)0x7fff001fee33 = t426;
    *(uint8_t*)0x7fff001fee32 = t427;
    *(uint8_t*)0x7fff001fee31 = t428;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416d4959: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x1416d4970: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x1416d498c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x1416d49bb: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa5f71cbe68261d31;

    // 0x1416d49c2: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2892;

    // 0x1416d49d6: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa5f71cbe68261d32;

    // 0x1416d49e4: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1416d49ee: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2937;

    // 0x1416d4a00: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t450;
    *(uint8_t*)0x7fff001fedfe = t451;
    *(uint8_t*)0x7fff001fedfd = t452;
    *(uint8_t*)0x7fff001fedfc = t453;
    *(uint8_t*)0x7fff001fedfb = t454;
    *(uint8_t*)0x7fff001fedfa = t455;
    *(uint8_t*)0x7fff001fedf9 = t456;
    *(uint64_t*)0x7fff001fedf8 = v2988;

    // 0x1416d4a08: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2922;

    // 0x1416d4a0f: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x1416d4a1b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t457;
    *(uint8_t*)0x7fff001fed5e = t458;
    *(uint8_t*)0x7fff001fed5d = t459;
    *(uint8_t*)0x7fff001fed5c = t460;
    *(uint8_t*)0x7fff001fed5b = t461;
    *(uint8_t*)0x7fff001fed5a = t462;
    *(uint8_t*)0x7fff001fed59 = t463;
    *(uint64_t*)0x7fff001fed58 = v3035;

    // 0x1416d4a27: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3048;

    // 0x1416d4a33: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t464;
    *(uint8_t*)0x7fff001fecde = t465;
    *(uint8_t*)0x7fff001fecdd = t466;
    *(uint8_t*)0x7fff001fecdc = t467;
    *(uint8_t*)0x7fff001fecdb = t468;
    *(uint8_t*)0x7fff001fecda = t469;
    *(uint8_t*)0x7fff001fecd9 = t470;
    *(uint64_t*)0x7fff001fecd8 = v3061;

    // 0x1416d4a42: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3074;

    // 0x1416d4a51: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t471;
    *(uint8_t*)0x7fff001fecd6 = t472;
    *(uint8_t*)0x7fff001fecd5 = t473;
    *(uint8_t*)0x7fff001fecd4 = t474;
    *(uint8_t*)0x7fff001fecd3 = t475;
    *(uint8_t*)0x7fff001fecd2 = t476;
    *(uint8_t*)0x7fff001fecd1 = t477;
    *(uint64_t*)0x7fff001fecd0 = v3087;

    // 0x1416d4a60: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t478;
    *(uint8_t*)0x7fff001fed36 = t479;
    *(uint8_t*)0x7fff001fed35 = t480;
    *(uint8_t*)0x7fff001fed34 = t481;
    *(uint8_t*)0x7fff001fed33 = t482;
    *(uint8_t*)0x7fff001fed32 = t483;
    *(uint8_t*)0x7fff001fed31 = t484;
    *(uint64_t*)0x7fff001fed30 = v3100;

    // 0x1416d4a6f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t485;
    *(uint8_t*)0x7fff001fee2e = t486;
    *(uint8_t*)0x7fff001fee2d = t487;
    *(uint8_t*)0x7fff001fee2c = t488;
    *(uint8_t*)0x7fff001fee2b = t489;
    *(uint8_t*)0x7fff001fee2a = t490;
    *(uint8_t*)0x7fff001fee29 = t491;
    *(uint64_t*)0x7fff001fee28 = v3113;

    // 0x1416d4a7b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t492;
    *(uint8_t*)0x7fff001fed66 = t493;
    *(uint8_t*)0x7fff001fed65 = t494;
    *(uint8_t*)0x7fff001fed64 = t495;
    *(uint8_t*)0x7fff001fed63 = t496;
    *(uint8_t*)0x7fff001fed62 = t497;
    *(uint8_t*)0x7fff001fed61 = t498;
    *(uint64_t*)0x7fff001fed60 = v3126;

    // 0x1416d4a8a: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t499;
    *(uint8_t*)0x7fff001fecc6 = t500;
    *(uint8_t*)0x7fff001fecc5 = t501;
    *(uint8_t*)0x7fff001fecc4 = t502;
    *(uint8_t*)0x7fff001fecc3 = t503;
    *(uint8_t*)0x7fff001fecc2 = t504;
    *(uint8_t*)0x7fff001fecc1 = t505;
    *(uint64_t*)0x7fff001fecc0 = v3139;

    // 0x1416d4aa8: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x1416d4b4a: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3260;

    // 0x1416d4b70: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3316;

    // 0x1416d4bcf: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3503;

    // 0x1416d4c97: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v3672;

    // 0x1416d4d2c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416d4d3e: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3948;

    // 0x1416d4d79: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4029;

    // 0x1416d4d8d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4046;

    // 0x1416d4e13: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x76c9af582410a9ef;

    // 0x1416d4e56: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf8edd7affd04d473;

    // 0x1416d4e95: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1f7e6bda5d652731;

    // 0x1416d4eab: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v4407;

    // 0x1416d4ebc: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4424;

    // 0x1416d4ed3: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4452;

    // 0x1416d4ef4: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4482;

    // 0x1416d4f39: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xad;
    *(uint8_t*)0x7fff001fecee = 0xa0;
    *(uint8_t*)0x7fff001feced = 0xe9;
    *(uint8_t*)0x7fff001fecec = 0x6b;
    *(uint8_t*)0x7fff001feceb = 0xc7;
    *(uint8_t*)0x7fff001fecea = 0xf4;
    *(uint8_t*)0x7fff001fece9 = 0x94;
    *(uint64_t*)0x7fff001fece8 = v4564;

    // 0x1416d4f4d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xe4;
    *(uint8_t*)0x7fff001fece6 = 0x62;
    *(uint8_t*)0x7fff001fece5 = 0x78;
    *(uint8_t*)0x7fff001fece4 = 0xea;
    *(uint8_t*)0x7fff001fece3 = 0x23;
    *(uint8_t*)0x7fff001fece2 = 0xef;
    *(uint8_t*)0x7fff001fece1 = 0x72;
    *(uint64_t*)0x7fff001fece0 = v4585;

    // 0x1416d4f58: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t506;
    *(uint8_t*)0x7fff001fedae = t507;
    *(uint8_t*)0x7fff001fedad = t508;
    *(uint8_t*)0x7fff001fedac = t509;
    *(uint8_t*)0x7fff001fedab = t510;
    *(uint8_t*)0x7fff001fedaa = t511;
    *(uint8_t*)0x7fff001feda9 = t512;
    *(uint64_t*)0x7fff001feda8 = v4604;

    // 0x1416d4f68: mov eax, edx
    *(bytes<0>*)<sym> = t513;

    // 0x1416d4f6a: and eax, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x1416d4f6c: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t515;
    *(uint8_t*)0x7fff001fed96 = t516;
    *(uint8_t*)0x7fff001fed95 = t517;
    *(uint8_t*)0x7fff001fed94 = t518;
    *(uint8_t*)0x7fff001fed93 = t519;
    *(uint8_t*)0x7fff001fed92 = t520;
    *(uint8_t*)0x7fff001fed91 = t521;
    *(uint64_t*)0x7fff001fed90 = v4520;

    // 0x1416d4f76: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4509;

    // 0x1416d4f81: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4663;

    // 0x1416d4fb7: lea r12d, [rdx + rsi]
    *(bytes<0>*)<sym> = t513;

    // 0x1416d4fbb: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v4714;

    // 0x1416d4fc7: and r12d, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x1416d4fd1: mov edi, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1416d4fd3: and edi, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x1416d4fd9: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4782;

    // 0x1416d4fe0: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416d4feb: add ecx, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x1416d4ffb: and eax, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x1416d5001: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416d5006: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416d504d: cmp qword ptr [rbp - 0xb8], r9
    *(bytes<0>*)<sym> = v4663;

    // 0x1416d5063: cmp r15, r9
    *(bytes<0>*)<sym> = v4731;

    // 0x1416d5069: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v5004;

    // 0x1416d5080: movzx eax, dl
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x1416d50fc: cmp rsi, rcx
    *(bytes<0>*)<sym> = t528;

    // 0x1416d5141: cmp rdi, rcx
    *(bytes<0>*)<sym> = t529;

    // 0x1416d517b: mov eax, edi
    *(bytes<0>*)<sym> = t530;

    // 0x1416d518b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t531;

    // 0x1416d5191: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed44 = t532;
    *(uint32_t*)0x7fff001fed44 = t533;

    // 0x1416d51a3: movzx edi, al
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x1416d51a6: mov dword ptr [rbp - 0x90], edi
    *(uint8_t*)0x7fff001feda3 = t536;
    *(uint8_t*)0x7fff001feda2 = t537;
    *(uint8_t*)0x7fff001feda1 = t538;
    *(uint32_t*)0x7fff001feda0 = v5382;

    // 0x1416d51ac: and edi, edx
    *(bytes<0>*)<sym> = t539;

    // 0x1416d51ae: mov ecx, esi
    *(bytes<0>*)<sym> = t540;

    // 0x1416d51b5: and ecx, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x1416d51be: lea r12d, [rax + rsi]
    *(bytes<0>*)<sym> = t540;

    // 0x1416d51c2: and r12d, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x1416d51cf: mov esi, edx
    *(bytes<0>*)<sym> = t543;

    // 0x1416d51d1: and esi, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x1416d51d5: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416d51e1: add edx, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x1416d51ef: and ecx, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x1416d51f5: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416d51fa: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416d520e: movzx eax, r8b
    *(bytes<0>*)<sym> = t546;
    *(bytes<0>*)<sym> = t547;

    // 0x1416d52c9: mov ebx, esi
    *(bytes<0>*)<sym> = t548;

    // 0x1416d52cb: mov dword ptr [rbp - 0xe8], esi
    *(uint32_t*)0x7fff001fed48 = t548;

    // 0x1416d5307: cmp rsi, rax
    *(bytes<0>*)<sym> = t549;

    // 0x1416d5312: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4c = t550;
    *(uint32_t*)0x7fff001fed4c = t551;

    // 0x1416d531a: and eax, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x1416d531c: or eax, edi
    *(bytes<0>*)<sym> = t553;

    // 0x1416d531e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t554;
    *(uint8_t*)0x7fff001fee2e = t555;
    *(uint8_t*)0x7fff001fee2d = t556;
    *(uint8_t*)0x7fff001fee2c = t557;
    *(uint8_t*)0x7fff001fee2b = t558;
    *(uint8_t*)0x7fff001fee2a = t559;
    *(uint8_t*)0x7fff001fee29 = t560;
    *(uint64_t*)0x7fff001fee28 = v5890;

    // 0x1416d5361: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5976;

    // 0x1416d53ae: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6055;

    // 0x1416d5414: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v6171;

    // 0x1416d54b1: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xf2;
    *(uint8_t*)0x7fff001fecfe = 0xf7;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0x75;
    *(uint8_t*)0x7fff001fecfb = 0x95;
    *(uint8_t*)0x7fff001fecfa = 0xd7;
    *(uint8_t*)0x7fff001fecf9 = 0xbf;
    *(uint64_t*)0x7fff001fecf8 = v6357;

    // 0x1416d54fa: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xab;
    *(uint8_t*)0x7fff001fed06 = 0x52;
    *(uint8_t*)0x7fff001fed05 = 0x7c;
    *(uint8_t*)0x7fff001fed04 = 0x50;
    *(uint8_t*)0x7fff001fed03 = 0x88;
    *(uint8_t*)0x7fff001fed02 = 0xcf;
    *(uint8_t*)0x7fff001fed01 = 0x2d;
    *(uint64_t*)0x7fff001fed00 = v6444;

    // 0x1416d5532: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6506;

    // 0x1416d5540: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v6537;

    // 0x1416d560f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6788;

    // 0x1416d5656: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x8;
    *(uint8_t*)0x7fff001fed1e = 0xb7;
    *(uint8_t*)0x7fff001fed1d = 0x68;
    *(uint8_t*)0x7fff001fed1c = 0x7b;
    *(uint8_t*)0x7fff001fed1b = 0x73;
    *(uint8_t*)0x7fff001fed1a = 0xf;
    *(uint8_t*)0x7fff001fed19 = 0xb5;
    *(uint64_t*)0x7fff001fed18 = v6875;

    // 0x1416d579e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2e5be6056b185df2;

    // 0x1416d57da: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0xe6;
    *(uint8_t*)0x7fff001fecf6 = 0x1c;
    *(uint8_t*)0x7fff001fecf5 = 0x84;
    *(uint8_t*)0x7fff001fecf4 = 0x35;
    *(uint8_t*)0x7fff001fecf3 = 0xe6;
    *(uint8_t*)0x7fff001fecf2 = 0x1c;
    *(uint8_t*)0x7fff001fecf1 = 0x55;
    *(uint64_t*)0x7fff001fecf0 = v7337;

    // 0x1416d58ac: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xfa;
    *(uint8_t*)0x7fff001fed16 = 0x6b;
    *(uint8_t*)0x7fff001fed15 = 0xeb;
    *(uint8_t*)0x7fff001fed14 = 0x35;
    *(uint8_t*)0x7fff001fed13 = 0x8d;
    *(uint8_t*)0x7fff001fed12 = 0xe6;
    *(uint8_t*)0x7fff001fed11 = 0xfa;
    *(uint64_t*)0x7fff001fed10 = v7582;

    // 0x1416d5910: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7696;

    // 0x1416d592e: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v7736;

    // 0x1416d596e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7824;

    // 0x1416d59ec: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v7189;

    // 0x1416d5a06: movzx r12d, r11b
    *(bytes<0>*)<sym> = t561;
    *(bytes<0>*)<sym> = t562;

    // 0x1416d5a22: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v7286;

    // 0x1416d5a39: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8036;

    // 0x1416d5a89: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1416d5a97: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8192;

    // 0x1416d5ac8: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7727;

    // 0x1416d5ae3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t563;
    *(uint8_t*)0x7fff001fed5e = t564;
    *(uint8_t*)0x7fff001fed5d = t565;
    *(uint8_t*)0x7fff001fed5c = t566;
    *(uint8_t*)0x7fff001fed5b = t567;
    *(uint8_t*)0x7fff001fed5a = t568;
    *(uint8_t*)0x7fff001fed59 = t569;
    *(uint64_t*)0x7fff001fed58 = v8304;

    // 0x1416d5b01: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v8355;

    // 0x1416d5b5a: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v8433;

    // 0x1416d5c23: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v8630;

    // 0x1416d5d1d: mov edi, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t551;

    // 0x1416d5d30: mov esi, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t533;

    // 0x1416d5d4e: mov esi, edx
    *(bytes<0>*)<sym> = t570;

    // 0x1416d5d50: mov r9d, edx
    *(bytes<0>*)<sym> = t570;

    // 0x1416d5d84: cmp dil, r9b
    *(bytes<0>*)<sym> = t571;

    // 0x1416d5d8f: cmp r9b, sil
    *(bytes<0>*)<sym> = t572;

    // 0x1416d5d92: mov r9d, edi
    *(bytes<0>*)<sym> = t573;

    // 0x1416d5d99: lea eax, [r9*8]
    *(bytes<0>*)<sym> = t574;

    // 0x1416d5da4: cmp r9b, dil
    *(bytes<0>*)<sym> = t575;

    // 0x1416d5dc5: movzx eax, al
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x1416d5e08: add r9d, edi
    *(bytes<0>*)<sym> = t578;

    // 0x1416d5e0b: mov eax, edi
    *(bytes<0>*)<sym> = t578;

    // 0x1416d5e13: and eax, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x1416d5e16: and r9d, r10d
    *(bytes<0>*)<sym> = t580;

    // 0x1416d5e20: mov edx, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x1416d5e22: and edx, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x1416d5e25: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416d5e28: adc ecx, 0
    *(bytes<0>*)<sym> = t581;

    // 0x1416d5e3d: mov qword ptr [rax + r14], r13
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x25;
    *(uint8_t*)0x7fff001feca9 = 0xf8;
    *(uint64_t*)0x7fff001feca8 = v9336;

    // 0x1416d5e41: and r10d, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x1416d5e52: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416d5e60: mov qword ptr [r13], rcx
    *(uint64_t*)0x7fff001fee40 = v9390;

    // 0x1416d5e64: mov qword ptr [r13 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t584;
    *(uint8_t*)0x7fff001fee4e = t585;
    *(uint8_t*)0x7fff001fee4d = t586;
    *(uint8_t*)0x7fff001fee4c = t587;
    *(uint8_t*)0x7fff001fee4b = t588;
    *(uint8_t*)0x7fff001fee4a = t589;
    *(uint8_t*)0x7fff001fee49 = t590;
    *(uint64_t*)0x7fff001fee48 = v8136;

    // 0x1416d5e6f: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t591;
    *(uint8_t*)0x7fff001fee76 = t592;
    *(uint8_t*)0x7fff001fee75 = t593;
    *(uint8_t*)0x7fff001fee74 = t594;
    *(uint8_t*)0x7fff001fee73 = t595;
    *(uint8_t*)0x7fff001fee72 = t596;
    *(uint8_t*)0x7fff001fee71 = t597;
    *(uint64_t*)0x7fff001fee70 = v9414;

    // 0x1416d5e7a: mov qword ptr [r13 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v9427;

    // 0x1416d5e7e: mov qword ptr [r13 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t598;
    *(uint8_t*)0x7fff001fee96 = t599;
    *(uint8_t*)0x7fff001fee95 = t600;
    *(uint8_t*)0x7fff001fee94 = t601;
    *(uint8_t*)0x7fff001fee93 = t602;
    *(uint8_t*)0x7fff001fee92 = t603;
    *(uint8_t*)0x7fff001fee91 = t604;
    *(uint64_t*)0x7fff001fee90 = v8851;

    // 0x1416d5e82: mov qword ptr [r13 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t605;
    *(uint8_t*)0x7fff001fef2e = t606;
    *(uint8_t*)0x7fff001fef2d = t607;
    *(uint8_t*)0x7fff001fef2c = t608;
    *(uint8_t*)0x7fff001fef2b = t609;
    *(uint8_t*)0x7fff001fef2a = t610;
    *(uint8_t*)0x7fff001fef29 = t611;
    *(uint64_t*)0x7fff001fef28 = v8942;

    // 0x1416d5e89: mov qword ptr [r13 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v9259;

    // 0x1416d5ea2: movzx eax, al
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x1416d5ed9: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t614;
    *(uint8_t*)0x7fff001fef46 = t615;
    *(uint8_t*)0x7fff001fef45 = t616;
    *(uint8_t*)0x7fff001fef44 = t617;
    *(uint8_t*)0x7fff001fef43 = t618;
    *(uint8_t*)0x7fff001fef42 = t619;
    *(uint8_t*)0x7fff001fef41 = t620;
    *(uint64_t*)0x7fff001fef40 = v9536;

    // 0x1416d5efd: cmp qword ptr [rbp - 0x120], 0
    *(bytes<0>*)<sym> = v7582;

    // 0x1416d5f26: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t621;
    *(uint8_t*)0x7fff001fef96 = t622;
    *(uint8_t*)0x7fff001fef95 = t623;
    *(uint8_t*)0x7fff001fef94 = t624;
    *(uint8_t*)0x7fff001fef93 = t625;
    *(uint8_t*)0x7fff001fef92 = t626;
    *(uint8_t*)0x7fff001fef91 = t627;
    *(uint64_t*)0x7fff001fef90 = v9619;

    // 0x1416d5f9b: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t628;
    *(uint8_t*)0x7fff001fefb6 = t629;
    *(uint8_t*)0x7fff001fefb5 = t630;
    *(uint8_t*)0x7fff001fefb4 = t631;
    *(uint8_t*)0x7fff001fefb3 = t632;
    *(uint8_t*)0x7fff001fefb2 = t633;
    *(uint8_t*)0x7fff001fefb1 = t634;
    *(uint64_t*)0x7fff001fefb0 = v9753;

    // 0x1416d6079: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9990;

    // 0x1416d60ca: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10075;

    // 0x140f2c3e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t635;
    *(uint8_t*)0x7fff001fee36 = t636;
    *(uint8_t*)0x7fff001fee35 = t637;
    *(uint8_t*)0x7fff001fee34 = t638;
    *(uint8_t*)0x7fff001fee33 = t639;
    *(uint8_t*)0x7fff001fee32 = t640;
    *(uint8_t*)0x7fff001fee31 = t641;
    *(uint64_t*)0x7fff001fee30 = v10176;

    // 0x140f2c3f4: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v10166;

    // 0x140f2c400: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v10214;

    // 0x140f2c40c: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10227;

    // 0x140f2c425: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd3b05c2be149de;

    // 0x140f2c53f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10559;

    // 0x140f2c585: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x46c58805649d4e98;

    // 0x140f2c595: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10662;

    // 0x140f2c68b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5441087b9831f333;

    // 0x140f2c6b8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11006;

    // 0x140f2c796: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10891;

    // 0x140f2c7c8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xedc5a3a334e62849;

    // 0x140f2c7f5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11393;

    // 0x140f2c84d: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x9e;
    *(uint8_t*)0x7fff001fede6 = 0xc1;
    *(uint8_t*)0x7fff001fede5 = 0x23;
    *(uint8_t*)0x7fff001fede4 = 0x12;
    *(uint8_t*)0x7fff001fede3 = 0x75;
    *(uint8_t*)0x7fff001fede2 = 0xa2;
    *(uint8_t*)0x7fff001fede1 = 0x57;
    *(uint64_t*)0x7fff001fede0 = v10240;

    // 0x140f2c895: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11569;

    // 0x140f2c919: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t642;
    *(uint8_t*)0x7fff001fed66 = t643;
    *(uint8_t*)0x7fff001fed65 = t644;
    *(uint8_t*)0x7fff001fed64 = t645;
    *(uint8_t*)0x7fff001fed63 = t646;
    *(uint8_t*)0x7fff001fed62 = t647;
    *(uint8_t*)0x7fff001fed61 = t648;
    *(uint64_t*)0x7fff001fed60 = v11636;

    // 0x140f2c95c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v11792;

    // 0x140f2c960: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10259;

    // 0x140f2c96b: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v11824;

    // 0x140f2c973: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v11839;

    // 0x140f2c9bb: cmp r9, rax
    *(bytes<0>*)<sym> = t649;

    // 0x140f2c9c2: and r12d, edx
    *(bytes<0>*)<sym> = t650;

    // 0x140f2c9eb: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x1fa7a4;

    // 0x140f2c9f5: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1f9a0d;

    // 0x140f2ca08: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140f2cb01: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x296b31538f91b631;

    // 0x140f2cbf9: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t651;
    *(uint8_t*)0x7fff001fed46 = t652;
    *(uint8_t*)0x7fff001fed45 = t653;
    *(uint8_t*)0x7fff001fed44 = t654;
    *(uint8_t*)0x7fff001fed43 = t655;
    *(uint8_t*)0x7fff001fed42 = t656;
    *(uint8_t*)0x7fff001fed41 = t657;
    *(uint64_t*)0x7fff001fed40 = v12639;

    // 0x140f2cc06: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v12659;

    // 0x140f2cc48: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11800;

    // 0x140f2cd41: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13052;

    // 0x140f2cd4c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12678;

    // 0x140f2cd57: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13070;

    // 0x140f2cd72: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13121;

    // 0x140f2ce82: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0xe7;
    *(uint8_t*)0x7fff001fee26 = 0x5f;
    *(uint8_t*)0x7fff001fee25 = 0x86;
    *(uint8_t*)0x7fff001fee24 = 0xcd;
    *(uint8_t*)0x7fff001fee23 = 0x4d;
    *(uint8_t*)0x7fff001fee22 = 0x68;
    *(uint8_t*)0x7fff001fee21 = 0xb4;
    *(uint64_t*)0x7fff001fee20 = v13468;

    // 0x140f2cec9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xac5f4156066e2872;

    // 0x140f2ced8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13589;

    // 0x140f2cefc: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13617;

    // 0x140f2d013: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13952;

    // 0x140f2d030: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t658;
    *(uint8_t*)0x7fff001fed96 = t659;
    *(uint8_t*)0x7fff001fed95 = t660;
    *(uint8_t*)0x7fff001fed94 = t661;
    *(uint8_t*)0x7fff001fed93 = t662;
    *(uint8_t*)0x7fff001fed92 = t663;
    *(uint8_t*)0x7fff001fed91 = t664;
    *(uint64_t*)0x7fff001fed90 = v13987;

    // 0x140f2d03b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xa7;
    *(uint8_t*)0x7fff001fed8e = 0xfc;
    *(uint8_t*)0x7fff001fed8d = 0x40;
    *(uint8_t*)0x7fff001fed8c = 0xe8;
    *(uint8_t*)0x7fff001fed8b = 0x15;
    *(uint8_t*)0x7fff001fed8a = 0xa;
    *(uint8_t*)0x7fff001fed89 = 0x8c;
    *(uint64_t*)0x7fff001fed88 = v14000;

    // 0x140f2d046: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t665;
    *(uint8_t*)0x7fff001fed86 = t666;
    *(uint8_t*)0x7fff001fed85 = t667;
    *(uint8_t*)0x7fff001fed84 = t668;
    *(uint8_t*)0x7fff001fed83 = t669;
    *(uint8_t*)0x7fff001fed82 = t670;
    *(uint8_t*)0x7fff001fed81 = t671;
    *(uint64_t*)0x7fff001fed80 = v14013;

    // 0x140f2d054: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t672;
    *(uint8_t*)0x7fff001fed7e = t673;
    *(uint8_t*)0x7fff001fed7d = t674;
    *(uint8_t*)0x7fff001fed7c = t675;
    *(uint8_t*)0x7fff001fed7b = t676;
    *(uint8_t*)0x7fff001fed7a = t677;
    *(uint8_t*)0x7fff001fed79 = t678;
    *(uint64_t*)0x7fff001fed78 = v14026;

    // 0x140f2d062: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t679;
    *(uint8_t*)0x7fff001fed76 = t680;
    *(uint8_t*)0x7fff001fed75 = t681;
    *(uint8_t*)0x7fff001fed74 = t682;
    *(uint8_t*)0x7fff001fed73 = t683;
    *(uint8_t*)0x7fff001fed72 = t684;
    *(uint8_t*)0x7fff001fed71 = t685;
    *(uint64_t*)0x7fff001fed70 = v14039;

    // 0x140f2d070: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t686;
    *(uint8_t*)0x7fff001feda6 = t687;
    *(uint8_t*)0x7fff001feda5 = t688;
    *(uint8_t*)0x7fff001feda4 = t689;
    *(uint8_t*)0x7fff001feda3 = t690;
    *(uint8_t*)0x7fff001feda2 = t691;
    *(uint8_t*)0x7fff001feda1 = t692;
    *(uint64_t*)0x7fff001feda0 = v14052;

    // 0x140f2d07e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t693;
    *(uint8_t*)0x7fff001fed6e = t694;
    *(uint8_t*)0x7fff001fed6d = t695;
    *(uint8_t*)0x7fff001fed6c = t696;
    *(uint8_t*)0x7fff001fed6b = t697;
    *(uint8_t*)0x7fff001fed6a = t698;
    *(uint8_t*)0x7fff001fed69 = t699;
    *(uint64_t*)0x7fff001fed68 = v14065;

    // 0x140f2d091: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14082;

    // 0x140f2d0a0: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14097;

    // 0x140f2d0d8: mov qword ptr [r10 + r9], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v14154;

    // 0x140f2d0dc: and edi, edx
    *(bytes<0>*)<sym> = t700;

    // 0x140f2d0de: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t701;
    *(uint8_t*)0x7fff001fee0e = t702;
    *(uint8_t*)0x7fff001fee0d = t703;
    *(uint8_t*)0x7fff001fee0c = t704;
    *(uint8_t*)0x7fff001fee0b = t705;
    *(uint8_t*)0x7fff001fee0a = t706;
    *(uint8_t*)0x7fff001fee09 = t707;
    *(uint64_t*)0x7fff001fee08 = v14170;

    // 0x140f2d12c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t708;
    *(uint8_t*)0x7fff001fee06 = t709;
    *(uint8_t*)0x7fff001fee05 = t710;
    *(uint8_t*)0x7fff001fee04 = t711;
    *(uint8_t*)0x7fff001fee03 = t712;
    *(uint8_t*)0x7fff001fee02 = t713;
    *(uint8_t*)0x7fff001fee01 = t714;
    *(uint64_t*)0x7fff001fee00 = v14296;

    // 0x140f2d1c5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t715;
    *(uint8_t*)0x7fff001fee16 = t716;
    *(uint8_t*)0x7fff001fee15 = t717;
    *(uint8_t*)0x7fff001fee14 = t718;
    *(uint8_t*)0x7fff001fee13 = t719;
    *(uint8_t*)0x7fff001fee12 = t720;
    *(uint8_t*)0x7fff001fee11 = t721;
    *(uint64_t*)0x7fff001fee10 = v14447;

    // 0x140f2d482: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t722;
    *(uint8_t*)0x7fff001fee46 = t723;
    *(uint8_t*)0x7fff001fee45 = t724;
    *(uint8_t*)0x7fff001fee44 = t725;
    *(uint8_t*)0x7fff001fee43 = t726;
    *(uint8_t*)0x7fff001fee42 = t727;
    *(uint8_t*)0x7fff001fee41 = t728;
    *(uint64_t*)0x7fff001fee40 = v15439;

    // 0x140f2d486: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t729;
    *(uint8_t*)0x7fff001fee4e = t730;
    *(uint8_t*)0x7fff001fee4d = t731;
    *(uint8_t*)0x7fff001fee4c = t732;
    *(uint8_t*)0x7fff001fee4b = t733;
    *(uint8_t*)0x7fff001fee4a = t734;
    *(uint8_t*)0x7fff001fee49 = t735;
    *(uint64_t*)0x7fff001fee48 = v15429;

    // 0x140f2d4a3: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t736;
    *(uint8_t*)0x7fff001fee76 = t737;
    *(uint8_t*)0x7fff001fee75 = t738;
    *(uint8_t*)0x7fff001fee74 = t739;
    *(uint8_t*)0x7fff001fee73 = t740;
    *(uint8_t*)0x7fff001fee72 = t741;
    *(uint8_t*)0x7fff001fee71 = t742;
    *(uint64_t*)0x7fff001fee70 = v15479;

    // 0x140f2d4c4: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t743;
    *(uint8_t*)0x7fff001fee8e = t744;
    *(uint8_t*)0x7fff001fee8d = t745;
    *(uint8_t*)0x7fff001fee8c = t746;
    *(uint8_t*)0x7fff001fee8b = t747;
    *(uint8_t*)0x7fff001fee8a = t748;
    *(uint8_t*)0x7fff001fee89 = t749;
    *(uint64_t*)0x7fff001fee88 = v15510;

    // 0x140f2d4e5: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t750;
    *(uint8_t*)0x7fff001fee96 = t751;
    *(uint8_t*)0x7fff001fee95 = t752;
    *(uint8_t*)0x7fff001fee94 = t753;
    *(uint8_t*)0x7fff001fee93 = t754;
    *(uint8_t*)0x7fff001fee92 = t755;
    *(uint8_t*)0x7fff001fee91 = t756;
    *(uint64_t*)0x7fff001fee90 = v15541;

    // 0x140f2d511: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f2d51e: cmp rdi, r15
    *(bytes<0>*)<sym> = v15586;

    // 0x140f2d53f: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t757;
    *(uint8_t*)0x7fff001fef2e = t758;
    *(uint8_t*)0x7fff001fef2d = t759;
    *(uint8_t*)0x7fff001fef2c = t760;
    *(uint8_t*)0x7fff001fef2b = t761;
    *(uint8_t*)0x7fff001fef2a = t762;
    *(uint8_t*)0x7fff001fef29 = t763;
    *(uint64_t*)0x7fff001fef28 = v15678;

    // 0x140f2d570: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t764;
    *(uint8_t*)0x7fff001fef36 = t765;
    *(uint8_t*)0x7fff001fef35 = t766;
    *(uint8_t*)0x7fff001fef34 = t767;
    *(uint8_t*)0x7fff001fef33 = t768;
    *(uint8_t*)0x7fff001fef32 = t769;
    *(uint8_t*)0x7fff001fef31 = t770;
    *(uint64_t*)0x7fff001fef30 = v15730;

    // 0x140f2d594: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t771;
    *(uint8_t*)0x7fff001fef46 = t772;
    *(uint8_t*)0x7fff001fef45 = t773;
    *(uint8_t*)0x7fff001fef44 = t774;
    *(uint8_t*)0x7fff001fef43 = t775;
    *(uint8_t*)0x7fff001fef42 = t776;
    *(uint8_t*)0x7fff001fef41 = t777;
    *(uint64_t*)0x7fff001fef40 = v15761;

    // 0x140f2d5b1: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t778;
    *(uint8_t*)0x7fff001fefb6 = t779;
    *(uint8_t*)0x7fff001fefb5 = t780;
    *(uint8_t*)0x7fff001fefb4 = t781;
    *(uint8_t*)0x7fff001fefb3 = t782;
    *(uint8_t*)0x7fff001fefb2 = t783;
    *(uint8_t*)0x7fff001fefb1 = t784;
    *(uint64_t*)0x7fff001fefb0 = v15796;

    // 0x140f2d5f3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t785;
    *(uint8_t*)0x7fff001fefde = t786;
    *(uint8_t*)0x7fff001fefdd = t787;
    *(uint8_t*)0x7fff001fefdc = t788;
    *(uint8_t*)0x7fff001fefdb = t789;
    *(uint8_t*)0x7fff001fefda = t790;
    *(uint8_t*)0x7fff001fefd9 = t791;
    *(uint64_t*)0x7fff001fefd8 = v15869;

    // 0x1403a4b1d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x1403a4b22;

    // 0x1403a4b2a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x1403a4b2e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t792;
    *(uint8_t*)0x7fff001feff6 = t793;
    *(uint8_t*)0x7fff001feff5 = t794;
    *(uint8_t*)0x7fff001feff4 = t795;
    *(uint8_t*)0x7fff001feff3 = t796;
    *(uint8_t*)0x7fff001feff2 = t797;
    *(uint8_t*)0x7fff001feff1 = t798;
    *(uint64_t*)0x7fff001feff0 = v16020;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t799;
    *(uint8_t*)0x7fff001fefee = t800;
    *(uint8_t*)0x7fff001fefed = t801;
    *(uint8_t*)0x7fff001fefec = t802;
    *(uint8_t*)0x7fff001fefeb = t803;
    *(uint8_t*)0x7fff001fefea = t804;
    *(uint8_t*)0x7fff001fefe9 = t805;
    *(uint64_t*)0x7fff001fefe8 = v16028;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t806;
    *(uint8_t*)0x7fff001fefe6 = t807;
    *(uint8_t*)0x7fff001fefe5 = t808;
    *(uint8_t*)0x7fff001fefe4 = t809;
    *(uint8_t*)0x7fff001fefe3 = t810;
    *(uint8_t*)0x7fff001fefe2 = t811;
    *(uint8_t*)0x7fff001fefe1 = t812;
    *(uint64_t*)0x7fff001fefe0 = v16060;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t813;
    *(uint8_t*)0x7fff001fefde = t814;
    *(uint8_t*)0x7fff001fefdd = t815;
    *(uint8_t*)0x7fff001fefdc = t816;
    *(uint8_t*)0x7fff001fefdb = t817;
    *(uint8_t*)0x7fff001fefda = t818;
    *(uint8_t*)0x7fff001fefd9 = t819;
    *(uint64_t*)0x7fff001fefd8 = v16058;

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
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;
```
